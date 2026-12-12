#!/usr/bin/env python3
"""把 MiniMax Code 官方文档按抓取日同步为不可变截面。

站点入口（中英各一套 llms.txt，109 个页面）：
  中文  https://agent.minimaxi.com/docs/llms.txt
  英文  https://agent.minimax.io/docs/llms.txt

落盘结构（每次完整快照，旧截面不覆盖）：
  upstream-docs/<YYYY-MM-DD>/<lang>/llms.txt
  upstream-docs/<YYYY-MM-DD>/<lang>/<path>.md      # path 为 /docs/ 之后的部分
  upstream-docs/<YYYY-MM-DD>/<lang>/manifest.json  # 逐页 url/status/bytes/sha256
  upstream-docs/<YYYY-MM-DD>/manifest.json         # 两套语言的合计

用法：
    python3 scripts/sync-minimax-code-docs.py --date 2026-12-12
    python3 scripts/sync-minimax-code-docs.py --date 2026-12-12 --lang zh
    python3 scripts/sync-minimax-code-docs.py --date 2026-12-12 --resume   # 补齐缺页
    python3 scripts/sync-minimax-code-docs.py --date 2026-12-12 --force    # 覆盖同日截面

约束：
  - 只读远端，不改写旧截面；同日目录已存在且非空时默认拒绝，除非 --force/--resume。
  - 纯标准库，无第三方依赖；串行抓取，带重试与退避。
  - 页面正文不做任何改写，只落盘原始 Markdown。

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

INDEX = {
    'zh': 'https://agent.minimaxi.com/docs/llms.txt',
    'en': 'https://agent.minimax.io/docs/llms.txt',
}
UA = 'minimax-code-research/1.0 (+offline docs mirror)'
ENTRY_RE = re.compile(r'^- \[(.+?)\]\((https?://[^)\s]+\.md)\)(?::\s*(.*))?$')
RETRIES = 3


def read_text(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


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
        if rel in seen:
            continue
        seen.add(rel)
        entries.append({'title': title, 'url': url, 'path': rel, 'description': desc})
    return entries


def sync_lang(outdir, lang, date, resume, force):
    index_url = INDEX[lang]
    status, raw = fetch(index_url)
    if status != 200:
        raise SystemExit(f'index {index_url} -> HTTP {status}')
    index_text = raw.decode('utf-8')
    lang_dir = os.path.join(outdir, lang)
    os.makedirs(lang_dir, exist_ok=True)
    with open(os.path.join(lang_dir, 'llms.txt'), 'wb') as f:
        f.write(raw)

    entries = parse_index(index_text)
    if not entries:
        raise SystemExit(f'index {index_url} parsed 0 pages')

    pages = []
    failed = 0
    for i, e in enumerate(entries, 1):
        target = os.path.join(lang_dir, e['path'])
        if os.path.exists(target) and os.path.getsize(target) > 0:
            data = open(target, 'rb').read()
            pages.append({**e, 'status': 200, 'bytes': len(data),
                          'sha256': sha256_bytes(data), 'cached': True})
            continue
        os.makedirs(os.path.dirname(target), exist_ok=True)
        try:
            st, data = fetch(e['url'])
        except Exception as exc:  # noqa: BLE001 - 记录失败页，不中断整批
            failed += 1
            pages.append({**e, 'status': 0, 'bytes': 0, 'sha256': None, 'error': str(exc)})
            print(f'[{lang} {i}/{len(entries)}] FAIL {e["url"]}: {exc}', file=sys.stderr)
            continue
        if st != 200:
            failed += 1
            pages.append({**e, 'status': st, 'bytes': 0, 'sha256': None})
            print(f'[{lang} {i}/{len(entries)}] HTTP {st} {e["url"]}', file=sys.stderr)
            continue
        with open(target, 'wb') as f:
            f.write(data)
        pages.append({**e, 'status': st, 'bytes': len(data), 'sha256': sha256_bytes(data)})
        if i % 20 == 0 or i == len(entries):
            print(f'[{lang} {i}/{len(entries)}] ok', file=sys.stderr)
        time.sleep(0.05)

    manifest = {
        'snapshot_date': date,
        'lang': lang,
        'index_url': index_url,
        'index_sha256': sha256_bytes(raw),
        'entry_count': len(entries),
        'failed': failed,
        'fetched_at': datetime.datetime.now().astimezone().isoformat(timespec='seconds'),
        'pages': pages,
    }
    with open(os.path.join(lang_dir, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write('\n')
    return manifest


def main():
    ap = argparse.ArgumentParser(description='同步 MiniMax Code 文档为按日截面')
    ap.add_argument('--date', default=datetime.date.today().isoformat(),
                    help='截面日期 YYYY-MM-DD（默认今天）')
    ap.add_argument('--lang', choices=['zh', 'en', 'both'], default='both')
    ap.add_argument('--out', default=None, help='输出根目录（默认 attachment/upstream-docs）')
    ap.add_argument('--resume', action='store_true', help='补齐缺少的页面，不重抓已有页')
    ap.add_argument('--force', action='store_true', help='允许写入已存在的同日截面')
    args = ap.parse_args()

    try:
        datetime.date.fromisoformat(args.date)
    except ValueError:
        ap.error('--date 必须是 YYYY-MM-DD')

    appendix = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    outroot = args.out or os.path.join(appendix, 'upstream-docs')
    outdir = os.path.join(outroot, args.date)
    os.makedirs(outdir, exist_ok=True)

    existing = [p for p in (os.path.join(outdir, l) for l in ('zh', 'en')) if os.path.isdir(p)]
    if existing and not (args.resume or args.force):
        raise SystemExit(f'{outdir} 已存在；换 --date、或显式 --resume/--force')

    langs = ['zh', 'en'] if args.lang == 'both' else [args.lang]
    manifests = [sync_lang(outdir, lang, args.date, args.resume, args.force) for lang in langs]

    summary = {
        'snapshot_date': args.date,
        'indexes': {m['lang']: {'url': m['index_url'], 'sha256': m['index_sha256']} for m in manifests},
        'pages': {m['lang']: m['entry_count'] for m in manifests},
        'failed': sum(m['failed'] for m in manifests),
    }
    with open(os.path.join(outdir, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
        f.write('\n')

    print(json.dumps(summary, ensure_ascii=False))
    return 1 if summary['failed'] else 0


if __name__ == '__main__':
    sys.exit(main())
