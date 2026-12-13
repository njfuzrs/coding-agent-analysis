#!/usr/bin/env python3
"""把 omp.sh 线上文档按抓取日同步为不可变截面。

站点提供 Markdown 原文，入口是 llms.txt 列出的 59 个 `.md` 路径：
  https://omp.sh/llms.txt
  https://omp.sh/docs/<slug>.md

落盘结构（每次完整快照，旧截面不覆盖）：
  upstream-docs/<YYYY-MM-DD>/llms.txt      # 索引原文，用于复算页面清单
  upstream-docs/<YYYY-MM-DD>/<slug>.md     # front matter + 站点返回的 Markdown 原文
  upstream-docs/<YYYY-MM-DD>/meta.json     # 逐页 url/status/bytes/sha256

front matter 的 sha256 是站点返回正文（不含 front matter）的字节哈希；
meta.json 里记录同一哈希与字节数，可用 sha256sum 离线复算。

用法：
    python3 scripts/sync-oh-my-pi-docs.py --date 2026-12-14
    python3 scripts/sync-oh-my-pi-docs.py --date 2026-12-14 --resume  # 补齐缺页
    python3 scripts/sync-oh-my-pi-docs.py --date 2026-12-14 --force   # 覆盖同日截面

约束：
  - 只读远端，不改写旧截面；同日目录已存在且非空时默认拒绝，除非 --force/--resume。
  - 纯标准库，无第三方依赖；串行抓取，带重试与退避。
  - 页面正文不做任何改写，只加 front matter；引用 Markdown 原文而不引用渲染后的 HTML。

退出码：0 = 全部成功；1 = 存在抓取失败或参数错误。
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

INDEX_URL = 'https://omp.sh/llms.txt'
SITE = 'https://omp.sh'
UA = 'oh-my-pi-research/1.0 (+offline docs mirror)'
ENTRY_RE = re.compile(r'^- \[(.+?)\]\((https?://[^)\s]+\.md)\)(?::\s*(.*))?$')
RETRIES = 3


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def fetch(url, timeout=30):
    last = None
    for attempt in range(1, RETRIES + 1):
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.status, resp.read()
        except urllib.error.HTTPError as e:
            last = e
            if e.code not in (429, 500, 502, 503, 504):
                raise
        except (urllib.error.URLError, TimeoutError) as e:
            last = e
        time.sleep(0.5 * 2 ** (attempt - 1))
    raise last  # type: ignore[misc]


def parse_index(text):
    entries = []
    seen = set()
    for line in text.splitlines():
        m = ENTRY_RE.match(line.strip())
        if not m:
            continue
        title, url, desc = m.group(1), m.group(2), (m.group(3) or '').strip()
        rel = url.split('/docs/', 1)[1]
        if not rel.endswith('.md') or rel in seen:
            continue
        seen.add(rel)
        entries.append({'title': title, 'url': url, 'path': rel, 'description': desc})
    return entries


def page_url(rel):
    slug = rel[:-3]  # 去掉 .md
    return SITE + '/docs' + ('' if slug == 'index' else '/' + slug)


def frontmatter(entry, raw, date, fetched_at, status):
    return (
        '---\n'
        f'last_verified: {date}\n'
        f'url: {entry["url"]}\n'
        f'page_url: {page_url(entry["path"])}\n'
        f'fetched_at: {fetched_at}\n'
        f'http_status: {status}\n'
        f'sha256: {sha256_bytes(raw)}\n'
        '---\n\n'
    ).encode('utf-8')


def write_bytes(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + '.tmp'
    with open(tmp, 'wb') as f:
        f.write(data)
    os.replace(tmp, path)


def cached_body(path):
    """取已有页面的正文；front matter 缺失或哈希不符时返回 None，让调用方重抓。"""
    data = open(path, 'rb').read()
    fm, sep, body = data.partition(b'---\n\n')
    if not sep:
        return None
    m = re.search(rb'^sha256: ([0-9a-f]{64})$', fm, re.M)
    if not m or m.group(1).decode('ascii') != sha256_bytes(body):
        return None
    return body


def sync(outdir, date, fetched_at, resume, force):
    if os.path.isdir(outdir) and os.listdir(outdir):
        if not (resume or force):
            raise SystemExit(
                f'{outdir} 已存在且非空；快照不覆盖，改用 --resume 补齐或 --force 重抓'
            )

    status, index_raw = fetch(INDEX_URL)
    if status != 200:
        raise SystemExit(f'index {INDEX_URL} -> HTTP {status}')
    index_text = index_raw.decode('utf-8')
    entries = parse_index(index_text)
    if not entries:
        raise SystemExit(f'index {INDEX_URL} parsed 0 pages')

    os.makedirs(outdir, exist_ok=True)
    write_bytes(os.path.join(outdir, 'llms.txt'), index_raw)

    pages = []
    failed = 0
    for i, e in enumerate(entries, 1):
        target = os.path.join(outdir, e['path'])
        if resume and os.path.exists(target) and os.path.getsize(target) > 0:
            body = cached_body(target)
            if body is not None:
                pages.append({**e, 'status': 200, 'bytes': len(body),
                              'sha256': sha256_bytes(body), 'cached': True})
                continue
        try:
            st, raw = fetch(e['url'])
        except Exception as exc:  # noqa: BLE001 - 记录失败页，不中断整批
            failed += 1
            pages.append({**e, 'status': 0, 'bytes': 0, 'sha256': None, 'error': str(exc)})
            print(f'[{i}/{len(entries)}] FAIL {e["url"]}: {exc}', file=sys.stderr)
            continue
        if st != 200:
            failed += 1
            pages.append({**e, 'status': st, 'bytes': len(raw),
                          'sha256': sha256_bytes(raw), 'error': f'HTTP {st}'})
            print(f'[{i}/{len(entries)}] HTTP {st} {e["url"]}', file=sys.stderr)
            continue
        write_bytes(target, frontmatter(e, raw, date, fetched_at, st) + raw)
        pages.append({**e, 'status': st, 'bytes': len(raw), 'sha256': sha256_bytes(raw)})
        print(f'[{i}/{len(entries)}] {e["path"]} {len(raw)}B')

    meta = {
        'snapshot_date': date,
        'source': SITE + '/docs',
        'index': {
            'url': INDEX_URL,
            'status': status,
            'bytes': len(index_raw),
            'sha256': sha256_bytes(index_raw),
            'pages': len(entries),
        },
        'fetched_at': fetched_at,
        'failed': failed,
        'pages': pages,
    }
    write_bytes(os.path.join(outdir, 'meta.json'),
                (json.dumps(meta, ensure_ascii=False, indent=2) + '\n').encode('utf-8'))
    return entries, failed


def main():
    ap = argparse.ArgumentParser(description='同步 omp.sh 线上文档为按日期截面')
    ap.add_argument('--date', default=datetime.datetime.now().astimezone()
                    .strftime('%Y-%m-%d'), help='快照日期（默认本地今天）')
    ap.add_argument('--root', default=os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'upstream-docs'),
        help='镜像根目录（默认 attachment/upstream-docs）')
    ap.add_argument('--resume', action='store_true', help='保留同日已有非空页，只补齐缺页')
    ap.add_argument('--force', action='store_true', help='覆盖同日截面')
    args = ap.parse_args()

    if args.resume and args.force:
        raise SystemExit('--resume 与 --force 不能同时使用')
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', args.date):
        raise SystemExit(f'--date 必须是 YYYY-MM-DD：{args.date}')
    try:
        datetime.date.fromisoformat(args.date)
    except ValueError:
        raise SystemExit(f'--date 不是有效日期：{args.date}')

    outdir = os.path.join(args.root, args.date)
    fetched_at = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    meta_fp = os.path.join(outdir, 'meta.json')
    if args.resume and os.path.exists(meta_fp):
        try:
            fetched_at = json.load(open(meta_fp, encoding='utf-8'))['fetched_at']
        except (OSError, ValueError, KeyError):
            pass
    entries, failed = sync(outdir, args.date, fetched_at, args.resume, args.force)
    print(f'快照 {outdir}：{len(entries)} 页，失败 {failed}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
