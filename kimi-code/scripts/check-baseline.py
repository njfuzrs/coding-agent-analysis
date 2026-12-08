#!/usr/bin/env python3
"""校验全目录的基线声明一致性。

检查四项：
  1. 每个章节目录的 README.md 与节文件（NN-*.md）必须有基线声明行
  2. 基线声明的格式必须统一为：> **基线**：`<sha>`（<YYYY-MM-DD>），见 [...]
  3. 基线 sha 必须在 00-baseline.md 的允许集合内（主快照 或 §二 已登记的快照）
  4. 非主快照的章，必须在 00-baseline.md §二 的快照登记表里出现

用法：
    python3 scripts/check-baseline.py            # 检查，有问题退出码 1
    python3 scripts/check-baseline.py --quiet    # 只输出问题

退出码：0 = 全部通过；1 = 发现违规。
"""
import os
import re
import sys
import glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASELINE_FILE = os.path.join(ROOT, '00-baseline.md')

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
    quiet = '--quiet' in sys.argv
    problems = []
    warnings = []

    if not os.path.exists(BASELINE_FILE):
        print(f'致命：找不到 {BASELINE_FILE}')
        return 1

    text = read(BASELINE_FILE)

    m = MAIN_SHA_RE.search(text)
    if not m:
        print('致命：00-baseline.md 里找不到主快照（`| **提交** | **`<sha>`** |` 这一行）')
        return 1
    main_sha = m.group(1)

    # §二 登记表中出现过的快照 → 视为已登记
    registered = {sha for _, sha in TABLE_SHA_RE.findall(text)}
    allowed = registered | {main_sha}

    if not quiet:
        print(f'主快照：{main_sha[:10]}')
        print(f'已登记的其他快照：{sorted(s for s in registered if s != main_sha) or "（无）"}')
        print()

    # 章节目录：NN-章名/
    chapter_dirs = sorted(
        d for d in glob.glob(os.path.join(ROOT, '[0-9][0-9]-*'))
        if os.path.isdir(d)
    )
    if not chapter_dirs:
        print('未找到章节目录（NN-章名/）')
        return 1

    checked = 0
    for cdir in chapter_dirs:
        chapter = os.path.basename(cdir)
        md_files = sorted(glob.glob(os.path.join(cdir, '*.md')))
        if not md_files:
            problems.append(f'{chapter}/：目录下没有任何 .md')
            continue
        for fp in md_files:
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
                    f'      应为：> **基线**：`<sha>`（YYYY-MM-DD），见 [`../00-baseline.md`](../00-baseline.md)'
                )
                continue

            sha, date = mm.group(1), mm.group(2)
            if not any(same_sha(sha, a) for a in allowed):
                problems.append(
                    f'{rel}：快照 {sha} 不在允许集合内（既非主快照，也未在 00-baseline.md §二 登记）'
                )
                continue

            if not same_sha(sha, main_sha):
                # 已登记的非主快照：确认该章在 §二 表里出现过
                chapter_no = chapter[:2]
                if not re.search(rf'^\|\s*{chapter_no}\b[^|]*\|[^|]*`{sha}`', text, re.M):
                    problems.append(
                        f'{rel}：用了非主快照 {sha}，但 00-baseline.md §二 里没有第 {chapter_no} 章的这一条登记'
                    )
                elif not quiet:
                    warnings.append(f'{rel}：非主快照 {sha}（已在 §二 登记，符合规则）')

    if not quiet:
        for w in warnings:
            print(f'⚠  {w}')
        if warnings:
            print()

    print(f'检查 {len(chapter_dirs)} 章 / {checked} 个文件')

    if problems:
        print(f'\n发现 {len(problems)} 个问题：\n')
        for p in problems:
            print(f'✗ {p}\n')
        return 1

    print('✓ 全部通过')
    return 0


if __name__ == '__main__':
    sys.exit(main())
