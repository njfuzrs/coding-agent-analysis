#!/usr/bin/env python3
"""校验 kimi-code 成果目录与本附件镜像的基线声明一致性。

本脚本位于 `kimi-code/attachment/scripts/`：成果在 `../`（即 `kimi-code/`），镜像在本附件 `upstream-docs/`。

检查六项：
  1. 每个章文件（NN-章名.md）必须有基线声明行
  2. 基线声明的格式必须统一为：> **基线**：`<sha>`（<YYYY-MM-DD>），见 [...]
  3. 基线 sha 必须在 00-基线.md 的允许集合内（主快照 或 §二 已登记的快照）
  4. 非主快照的章，必须在 00-基线.md §二 的快照登记表里出现
  5. 文档镜像不得落后于代码截面：upstream-docs/ 下每页的 last_verified 不得早于 §一 的「快照日期」
  6. 生态截面（issue / PR / review）：§二 登记的日期必须有落盘目录与 meta.json，
     meta.snapshot_date 必须与目录名一致，登记该截面的章正文必须出现同一日期

用法：
    python3 scripts/check-baseline.py            # 检查，有问题退出码 1
    python3 scripts/check-baseline.py --quiet    # 只输出问题

退出码：0 = 全部通过；1 = 发现违规。
"""
import argparse
import glob
import json
import os
import re
import sys

APPENDIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(APPENDIX)           # kimi-code/
BASELINE_FILE = os.path.join(ROOT, '00-基线.md')

# 统一格式：> **基线**：`<sha>`（<YYYY-MM-DD>），见 [<链接>](<链接>)
BASELINE_RE = re.compile(
    r'^> \*\*基线\*\*：`([0-9a-f]{7,40})`（(\d{4}-\d{2}-\d{2})），见 \[[^\]]+\]\([^)]+\)\s*$'
)
# 主快照行：| **提交** | **`<sha>`** |
MAIN_SHA_RE = re.compile(r'\*\*提交\*\*\s*\|\s*\*\*`([0-9a-f]{40})`\*\*')
# §二 登记表里的快照（表格行里的反引号 sha）
TABLE_SHA_RE = re.compile(r'^\|\s*(\d{2})[^|]*\|[^|]*`([0-9a-f]{7,40})`', re.M)


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def same_sha(a, b):
    """比较两个 sha，允许短 sha 与完整 sha 前缀匹配。"""
    n = min(len(a), len(b))
    return n >= 7 and a[:n] == b[:n]


def main():
    ap = argparse.ArgumentParser(description='校验基线声明的一致性')
    ap.add_argument('--quiet', action='store_true', help='只输出问题')
    quiet = ap.parse_args().quiet
    problems = []
    warnings = []

    if not os.path.exists(BASELINE_FILE):
        print(f'致命：找不到 {BASELINE_FILE}（成果目录应为 kimi-code/）')
        return 1

    text = read(BASELINE_FILE)

    m = MAIN_SHA_RE.search(text)
    if not m:
        print('致命：00-基线.md 里找不到主快照（`| **提交** | **`<sha>`** |` 这一行）')
        return 1
    main_sha = m.group(1)

    # §二 登记表中出现过的快照 → 视为已登记
    registered = {sha for _, sha in TABLE_SHA_RE.findall(text)}
    allowed = registered | {main_sha}

    if not quiet:
        print(f'主快照：{main_sha[:10]}')
        print(f'已登记的其他快照：{sorted(s for s in registered if s != main_sha) or "（无）"}')
        print()

    # 需要基线声明的目标：章文件（NN-章名.md）
    chapter_files = sorted(
        fp for fp in glob.glob(os.path.join(ROOT, '[0-9][0-9]-*.md'))
        if os.path.isfile(fp) and re.match(r'^(?!00-)\d{2}-', os.path.basename(fp))
    )
    if not chapter_files:
        print('未找到需要基线声明的文件（NN-章名.md）')
        return 1

    checked = 0
    for fp in chapter_files:
            chapter = os.path.splitext(os.path.basename(fp))[0]
            rel = os.path.relpath(fp, ROOT)
            checked += 1
            content = read(fp)
            lines = content.splitlines()

            found = []
            for ln in lines:
                if ln.startswith('> **基线**'):
                    found.append(ln)

            if not found:
                problems.append(f'{rel}：缺少 `> **基线**：...` 声明行')
                continue
            if len(found) > 1:
                problems.append(f'{rel}：有 {len(found)} 行基线声明，应只有 1 行')
                continue

            mm = BASELINE_RE.match(found[0])
            if not mm:
                problems.append(
                    f'{rel}：基线行格式不合规\n      实际：{found[0][:100]}\n'
                    f'      应为：> **基线**：`<sha>`（YYYY-MM-DD），见 [`00-基线.md`](00-基线.md)'
                )
                continue

            sha, date = mm.group(1), mm.group(2)
            if not any(same_sha(sha, a) for a in allowed):
                problems.append(
                    f'{rel}：快照 {sha} 不在允许集合内（既非主快照，也未在 00-基线.md §二 登记）'
                )
                continue

            if not same_sha(sha, main_sha):
                # 已登记的非主快照：确认该章在 §二 表里出现过
                chapter_no = chapter[:2]
                if re.match(r'^\d{2}', chapter) and not re.search(rf'^\|\s*{chapter_no}\b[^|]*\|[^|]*`{sha}`', text, re.M):
                    problems.append(
                        f'{rel}：用了非主快照 {sha}，但 00-基线.md §二 里没有第 {chapter_no} 章的这一条登记'
                    )
                elif not quiet:
                    warnings.append(f'{rel}：非主快照 {sha}（已在 §二 登记，符合规则）')

    if not quiet:
        for w in warnings:
            print(f'⚠  {w}')
        if warnings:
            print()

    # 5. 文档镜像不得落后于代码截面（换代必须同时重抓镜像）
    mirror_root = os.path.join(APPENDIX, 'upstream-docs')
    dates = sorted(
        d for d in (os.listdir(mirror_root) if os.path.isdir(mirror_root) else [])
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}', d) and os.path.isdir(os.path.join(mirror_root, d))
    )
    mirror_dir = os.path.join(mirror_root, dates[-1]) if dates else mirror_root
    mirror_pages = 0
    if os.path.isdir(mirror_dir):
        date_m = re.search(r'\|\s*快照日期\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|', text)
        if not date_m:
            problems.append('00-基线.md 里找不到「快照日期」行，无法校验文档镜像截面')
        else:
            main_date = date_m.group(1)
            stale = []
            for fp in glob.glob(os.path.join(mirror_dir, '**', '*.md'), recursive=True):
                mirror_pages += 1
                lm = re.search(r'^last_verified:\s*(\d{4}-\d{2}-\d{2})\s*$', read(fp), re.M)
                if lm and lm.group(1) < main_date:
                    stale.append((os.path.relpath(fp, ROOT), lm.group(1)))
            if stale:
                detail = '\n'.join(f'      {p}（{d}）' for p, d in sorted(stale)[:5])
                more = f'\n      …另有 {len(stale) - 5} 页' if len(stale) > 5 else ''
                problems.append(
                    f'文档镜像落后于代码截面：{len(stale)}/{mirror_pages} 页的 last_verified 早于主快照日期 {main_date}\n'
                    f'      须重抓镜像（`python3 scripts/sync-kimi-code-docs.py`）并重校 01 章行号引用\n'
                    f'{detail}{more}'
                )

    # 6. 生态截面：登记日期 ↔ 落盘目录 ↔ meta ↔ 章内日期
    eco_dates = set(re.findall(r'生态截面\s*(\d{4}-\d{2}-\d{2})', text))
    for date in sorted(eco_dates):
        dirp = os.path.join(APPENDIX, 'github-metrics', date)
        meta_fp = os.path.join(dirp, 'meta.json')
        if not os.path.isdir(dirp):
            problems.append(f'生态截面 {date}：缺少落盘目录 {os.path.relpath(dirp, ROOT)}')
            continue
        missing = [f for f in ('meta.json', 'issues.jsonl', 'pulls.jsonl', 'metrics.json')
                   if not os.path.exists(os.path.join(dirp, f))]
        if missing:
            problems.append(f'生态截面 {date}：落盘目录缺文件 {missing}')
            continue
        try:
            meta = json.loads(read(meta_fp))
        except (json.JSONDecodeError, OSError) as e:
            problems.append(f'生态截面 {date}：meta.json 不可读（{e}）')
            continue
        if meta.get('snapshot_date') != date:
            problems.append(
                f'生态截面 {date}：meta.snapshot_date = {meta.get("snapshot_date")}，与登记日期不一致'
            )
        if not os.path.exists(os.path.join(dirp, 'metrics.json')):
            problems.append(f'生态截面 {date}：缺 metrics.json')

    # 登记了生态截面的章，正文必须出现同一日期（否则跨章引用会对着不同截面说话）
    for m in re.finditer(r'^\|\s*(\d{2})[^|]*\|[^|]*\|([^|]*)\|', text, re.M):
        ch, cell = m.group(1), m.group(2)
        if '生态' not in cell:
            continue
        dm = re.search(r'(\d{4}-\d{2}-\d{2})', cell)
        if not dm:
            problems.append(f'00-基线.md §二 第 {ch} 章生态截面登记缺日期')
            continue
        chapter_path = glob.glob(os.path.join(ROOT, f'{ch}-*.md'))
        if not chapter_path:
            continue
        if dm.group(1) not in read(chapter_path[0]):
            problems.append(
                f'{os.path.basename(chapter_path[0])}：§二 登记生态截面 {dm.group(1)}，'
                f'但正文未出现该日期'
            )

    print(f'检查 {len(chapter_files)} 个章文件 / {checked} 个文件'
          + (f' / 镜像 {mirror_pages} 页' if mirror_pages else '')
          + (f' / 生态截面 {len(eco_dates)} 个' if eco_dates else ''))

    if problems:
        print(f'\n发现 {len(problems)} 个问题：\n')
        for p in problems:
            print(f'✗ {p}\n')
        return 1

    print('✓ 全部通过')
    return 0


if __name__ == '__main__':
    sys.exit(main())
