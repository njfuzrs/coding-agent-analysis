#!/usr/bin/env python3
"""把 OpenCode 线上文档（https://opencode.ai/docs/）按抓取日同步为不可变截面。

站点提供每页的 `.md` 孪生（`text/markdown`），因此直接落盘渲染正文，不做 HTML→MD 转换。
页面清单来自站点 sitemap（含全部语言前缀）；`llms.txt` 作为英文目录索引另行落盘。

落盘结构（每次完整快照，旧截面不覆盖）：
  upstream-docs/<YYYY-MM-DD>/sitemap.xml       # 页面清单原文
  upstream-docs/<YYYY-MM-DD>/llms.txt          # 英文目录索引原文
  upstream-docs/<YYYY-MM-DD>/manifest.json     # 逐页 url/status/bytes/sha256
  upstream-docs/<YYYY-MM-DD>/docs/...md        # 英文页（URL 去掉域名）
  upstream-docs/<YYYY-MM-DD>/<lang>/docs/...md # 其它语言页
每个 `.md` 前置 YAML front matter：url、snapshot_date、fetched_at、last_verified、source_sha256；
正文保持远端原样（UTF-8 字节不变），front matter 只增不改。

用法：
    python3 scripts/sync-open-code-docs.py                      # 抓今天
    python3 scripts/sync-open-code-docs.py --date 2026-12-14
    python3 scripts/sync-open-code-docs.py --lang en            # 只抓英文
    python3 scripts/sync-open-code-docs.py --lang en,zh,zht     # 指定语言
    python3 scripts/sync-open-code-docs.py --resume             # 补齐缺页，不重抓已有页
    python3 scripts/sync-open-code-docs.py --force              # 覆盖同日截面

约束：
  - 只读远端，不改旧截面；同日目录已存在时默认拒绝，除非 --resume/--force。
  - 纯标准库；并发抓取，带重试与退避。
  - 站点生成页（如 `docs/build/api`）没有 `.md` 孪生，记 HTTP 404，不写文件。
  - 页面数骤降（sitemap 少于 500 条）视为站点改版，中止而不是清空镜像。

退出码：0 = 全部成功；1 = 参数错误 / 有页面抓取失败；2 = 有页面缺 `.md` 孪生（404）。
"""
import argparse
import hashlib
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime

ORIGIN = 'https://opencode.ai'
SITEMAP_URL = ORIGIN + '/docs/sitemap.xml'
LLMS_URL = ORIGIN + '/docs/llms.txt'
UA = 'opencode-research/1.0 (+offline docs mirror)'
LOC_RE = re.compile(r'<loc>(.*?)</loc>')
MIN_LOCS = 500
RETRIES = 4

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_ROOT = os.path.normpath(os.path.join(HERE, '..', 'upstream-docs'))
LOCK = threading.Lock()


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def fetch(url, timeout=40):
    last = None
    for attempt in range(1, RETRIES + 1):
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.headers.get('content-type', ''), resp.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504):
                raise
            last = e
        except (urllib.error.URLError, TimeoutError) as e:
            last = e
        time.sleep(0.8 * 2 ** (attempt - 1))
    raise last  # type: ignore[misc]


def locale_of(path):
    """`/zh/docs/...` → zh；`/docs/...` → en。"""
    m = re.match(r'^/([a-z]{2,3})/docs(?:/|$)', path)
    return m.group(1) if m else 'en'


def page_path(url):
    """URL → 截面内相对路径（无 `.md`）；不是 /docs 页返回 None。"""
    path = ('/' + urlsplit(url).path.lstrip('/')).rstrip('/')
    if not re.search(r'(?:^|/)docs$|(?:^|/)docs/', path):
        return None
    return path.lstrip('/')


def md_url(url):
    return url.rstrip('/') + '.md'


def load_sitemap(force=False):
    status, ctype, raw = fetch(SITEMAP_URL)
    if status != 200:
        raise SystemExit(f'sitemap HTTP {status}: {SITEMAP_URL}')
    text = raw.decode('utf-8')
    locs = []
    seen = set()
    for loc in LOC_RE.findall(text):
        loc = loc.strip()
        if loc in seen:
            continue
        seen.add(loc)
        locs.append(loc)
    if len(locs) < MIN_LOCS and not force:
        raise SystemExit(
            f'sitemap 只有 {len(locs)} 条（< {MIN_LOCS}）；疑似站点改版，中止。'
            ' 确认后用 --force 跳过保护'
        )
    return raw, locs


def write_file(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(data)


def main():
    ap = argparse.ArgumentParser(description='同步 OpenCode 线上文档为按日截面')
    ap.add_argument('--date', default=date.today().isoformat(), help='截面日期 YYYY-MM-DD（默认今天）')
    ap.add_argument('--lang', default='all', help='语言过滤：all 或逗号分隔（en,zh,zht）')
    ap.add_argument('--out', default=None, help='输出根目录（默认 attachment/upstream-docs）')
    ap.add_argument('--jobs', type=int, default=16, help='并发数（默认 16）')
    ap.add_argument('--resume', action='store_true', help='只补缺页，不重抓已有页')
    ap.add_argument('--force', action='store_true', help='允许写入已存在的同日截面 + 跳过页数保护')
    args = ap.parse_args()

    try:
        date.fromisoformat(args.date)
    except ValueError:
        ap.error('--date 必须是 YYYY-MM-DD')

    outroot = args.out or OUT_ROOT
    outdir = os.path.join(outroot, args.date)
    if os.path.isdir(outdir) and os.listdir(outdir) and not (args.resume or args.force):
        raise SystemExit(f'{outdir} 已存在；换 --date、或显式 --resume/--force')
    os.makedirs(outdir, exist_ok=True)
    prev = {}
    prev_manifest = os.path.join(outdir, 'manifest.json')
    if args.resume and os.path.exists(prev_manifest):
        try:
            with open(prev_manifest, encoding='utf-8') as f:
                prev = {p['url']: p for p in json.load(f).get('pages', [])}
        except (OSError, json.JSONDecodeError, KeyError):
            prev = {}

    sitemap_raw, locs = load_sitemap(args.force)
    want = None if args.lang.lower() == 'all' else {x.strip() for x in args.lang.split(',') if x.strip()}
    pages = []
    for url in locs:
        path = page_path(url)
        if path is None:
            continue
        loc = locale_of(urlsplit(url).path)
        if want is not None and loc not in want:
            continue
        pages.append({'url': url, 'path': path + '.md', 'locale': loc})
    # 同一落盘路径只留一条（无尾斜杠/有尾斜杠的 URL 变体）
    uniq, seen = [], set()
    for p in pages:
        if p['path'] in seen:
            continue
        seen.add(p['path'])
        uniq.append(p)
    pages = uniq
    if not pages:
        raise SystemExit('过滤后没有页面；检查 --lang')

    sitemap_file = os.path.join(outdir, 'sitemap.xml')
    write_file(sitemap_file, sitemap_raw)
    llms_raw = b''
    try:
        st, ct, llms_raw = fetch(LLMS_URL)
        if st == 200:
            write_file(os.path.join(outdir, 'llms.txt'), llms_raw)
    except Exception as exc:  # noqa: BLE001 - 索引失败不影响正文抓取
        print(f'llms.txt 抓取失败：{exc}', file=sys.stderr)

    fetched_at = datetime.now().astimezone().isoformat(timespec='seconds')
    md_missing = []
    failed = []
    done = 0

    def work(page):
        nonlocal done
        target = os.path.join(outdir, page['path'])
        if args.resume and os.path.exists(target):
            old = prev.get(page['url'])
            if old and old.get('status') == 200 and old.get('sha256') and old.get('file_sha256'):
                return {**old, 'cached': True}
            # 无旧 manifest 时从落盘文件恢复：front matter + 原样正文
            with open(target, 'rb') as f:
                stored = f.read()
            body = stored.split(b'---\n', 2)[2] if stored.startswith(b'---\n') else stored
            m = re.search(rb'^source_sha256: ([0-9a-f]{64})$', stored, re.M)
            return {**page, 'status': 200, 'bytes': len(body),
                    'sha256': m.group(1).decode() if m else None,
                    'file_sha256': sha256_bytes(stored),
                    'last_verified': args.date, 'cached': True}
        url = md_url(page['url'])
        try:
            st, ctype, data = fetch(url)
        except urllib.error.HTTPError as exc:
            st, ctype, data = exc.code, exc.headers.get('content-type', ''), b''
        except Exception as exc:  # noqa: BLE001 - 记录失败页，不中断整批
            with LOCK:
                failed.append(page['url'])
                done += 1
                print(f'[{done}/{len(pages)}] FAIL {url}: {exc}', file=sys.stderr)
            return {**page, 'md_url': url, 'status': 0, 'bytes': 0, 'sha256': None, 'error': str(exc)}
        if st == 404:
            with LOCK:
                md_missing.append(page['url'])
                done += 1
                print(f'[{done}/{len(pages)}] no-md {url}', file=sys.stderr)
            return {**page, 'md_url': url, 'status': 404, 'bytes': 0, 'sha256': None}
        if st != 200 or 'markdown' not in ctype:
            with LOCK:
                failed.append(page['url'])
                done += 1
                print(f'[{done}/{len(pages)}] HTTP {st} {ctype} {url}', file=sys.stderr)
            return {**page, 'md_url': url, 'status': st, 'bytes': 0, 'sha256': None}
        fm = (
            '---\n'
            f'url: {page["url"]}\n'
            f'snapshot_date: {args.date}\n'
            f'fetched_at: {fetched_at}\n'
            f'last_verified: {args.date}\n'
            f'source_sha256: {sha256_bytes(data)}\n'
            '---\n'
        ).encode('utf-8')
        stored = fm + data
        write_file(target, stored)
        with LOCK:
            done += 1
            if done % 50 == 0 or done == len(pages):
                print(f'[{done}/{len(pages)}] ok', file=sys.stderr)
        return {**page, 'md_url': url, 'status': st, 'bytes': len(data),
                'sha256': sha256_bytes(data), 'file_sha256': sha256_bytes(stored),
                'last_verified': args.date}

    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as ex:
        records = list(ex.map(work, pages))

    records.sort(key=lambda r: r['url'])
    locales = {}
    for r in records:
        s = locales.setdefault(r['locale'], {'pages': 0, 'ok': 0, 'md_missing': 0, 'failed': 0})
        s['pages'] += 1
        if r['status'] == 200:
            s['ok'] += 1
        elif r['status'] == 404:
            s['md_missing'] += 1
        else:
            s['failed'] += 1

    manifest = {
        'snapshot_date': args.date,
        'fetched_at': fetched_at,
        'origin': ORIGIN,
        'sitemap': {'url': SITEMAP_URL, 'sha256': sha256_bytes(sitemap_raw), 'urls': len(locs)},
        'llms': ({'url': LLMS_URL, 'sha256': sha256_bytes(llms_raw), 'bytes': len(llms_raw)}
                 if llms_raw else None),
        'page_count': len(records),
        'ok': sum(1 for r in records if r['status'] == 200),
        'md_missing': len(md_missing),
        'failed': len(failed),
        'locales': locales,
        'pages': records,
    }
    with open(os.path.join(outdir, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write('\n')

    summary = {k: manifest[k] for k in ('snapshot_date', 'page_count', 'ok', 'md_missing', 'failed', 'locales')}
    print(json.dumps(summary, ensure_ascii=False))
    if failed:
        return 1
    return 2 if md_missing else 0


if __name__ == '__main__':
    sys.exit(main())
