#!/usr/bin/env python3
"""校验 OpenCode 成果目录与附件的基线声明一致性。

本脚本位于 `open-code/attachment/scripts/`：成果在 `../..`（即 `open-code/`），
镜像与生态截面在本附件目录下。只校验本对象，不跨对象调用。

检查八项：
  1. 00-基线.md 存在，且有主快照（`| **提交** | **`<sha>`** |`）与「快照日期」行
  2. 每个章文件（NN-章名.md）必须有且只有一行基线声明
  3. 基线声明格式统一为：> **基线**：`<sha>`（<YYYY-MM-DD>），见 [<链接>](<链接>)
  4. 基线 sha 必须在 00-基线.md 的允许集合内（主快照 或 §二 已登记的快照）
  5. 非主快照的章，必须在 00-基线.md §二 的快照登记表里出现
  6. 文档镜像（可选）：日期目录必须在 00-基线.md 登记；每页 last_verified 不得早于
     代码快照日期；不得出现 `latest` 指针（镜像按日期分目录、不覆盖）
  7. 生态截面（可选）：登记日期必须有落盘目录与 meta.json / metrics.json，
     meta.snapshot_date 必须与目录名一致，登记该截面的章正文必须出现同一日期
  8. 根 README（../README.md）必须登记本对象

用法：
    python3 scripts/check-baseline.py            # 检查，有问题退出码 1
    python3 scripts/check-baseline.py --quiet    # 只输出问题

退出码：0 = 全部通过（无章文件时也通过）；1 = 发现违规。
"""
import argparse
import glob
import json
import os
import re
import sys

APPENDIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # open-code/attachment
ROOT = os.path.dirname(APPENDIX)                                        # open-code/
BASELINE_FILE = os.path.join(ROOT, '00-基线.md')

# 统一格式：> **基线**：`<sha>`（<YYYY-MM-DD>），见 [<链接>](<链接>)
BASELINE_RE = re.compile(
    r'^> \*\*基线\*\*：`([0-9a-f]{7,40})`（(\d{4}-\d{2}-\d{2})），见 \[[^\]]+\]\([^)]+\)\s*$'
)
# 主快照行：| **提交** | **`<sha>`** |
MAIN_SHA_RE = re.compile(r'\*\*提交\*\*\s*\|\s*\*\*`([0-9a-f]{40})`\*\*')
# §二 登记表里的快照（表格行里的反引号 sha）
TABLE_SHA_RE = re.compile(r'^\|\s*(\d{2})[^|]*\|[^|]*`([0-9a-f]{7,40})`', re.M)
# 快照日期行：| **快照日期** | YYYY-MM-DD |
SNAPSHOT_DATE_RE = re.compile(r'\|\s*\*{0,2}快照日期\*{0,2}\s*\|\s*(\d{4}-\d{2}-\d{2})\s*\|')


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def same_sha(a, b):
    """比较两个 sha，允许短 sha 与完整 sha 前缀匹配。"""
    n = min(len(a), len(b))
    return n >= 7 and a[:n] == b[:n]


def main():
    ap = argparse.ArgumentParser(description='校验 OpenCode 基线声明的一致性')
    ap.add_argument('--quiet', action='store_true', help='只输出问题')
    quiet = ap.parse_args().quiet
    problems = []
    warnings = []

    if not os.path.exists(BASELINE_FILE):
        print(f'致命：找不到 {BASELINE_FILE}（成果目录应为 open-code/）')
        return 1

    text = read(BASELINE_FILE)

    m = MAIN_SHA_RE.search(text)
    if not m:
        print('致命：00-基线.md 里找不到主快照（`| **提交** | **`<sha>`** |` 这一行）')
        return 1
    main_sha = m.group(1)

    dm = SNAPSHOT_DATE_RE.search(text)
    if not dm:
        print('致命：00-基线.md 里找不到「快照日期」行（`| **快照日期** | YYYY-MM-DD |`）')
        return 1
    main_date = dm.group(1)

    # §二 登记表中出现过的快照 → 视为已登记
    registered = {sha for _, sha in TABLE_SHA_RE.findall(text)}
    allowed = registered | {main_sha}

    if not quiet:
        print(f'主快照：{main_sha[:10]}（{main_date}）')
        print(f'已登记的其他快照：{sorted(s for s in registered if not same_sha(s, main_sha)) or "（无）"}')

    # 1/2/3/4. 章文件基线声明
    chapter_files = sorted(
        fp for fp in glob.glob(os.path.join(ROOT, '[0-9][0-9]-*.md'))
        if os.path.isfile(fp) and re.match(r'^(?!00-)\d{2}-', os.path.basename(fp))
    )
    checked = 0
    for fp in chapter_files:
        chapter = os.path.splitext(os.path.basename(fp))[0]
        rel = os.path.relpath(fp, ROOT)
        checked += 1
        content = read(fp)
        found = [ln for ln in content.splitlines() if ln.startswith('> **基线**')]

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
            if not re.search(rf'^\|\s*{chapter_no}\b[^|]*\|[^|]*`{sha}`', text, re.M):
                problems.append(
                    f'{rel}：用了非主快照 {sha}，但 00-基线.md §二 里没有第 {chapter_no} 章的这一条登记'
                )
            elif not quiet:
                warnings.append(f'{rel}：非主快照 {sha}（已在 §二 登记，符合规则）')

    if not quiet:
        print(f'章文件：{len(chapter_files)} 个' + ('（尚未开章）' if not chapter_files else ''))

    # 5/6. 文档镜像（可选）：日期目录 ↔ 基线登记 ↔ last_verified
    mirror_root = os.path.join(APPENDIX, 'upstream-docs')
    dates = sorted(
        d for d in (os.listdir(mirror_root) if os.path.isdir(mirror_root) else [])
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}', d) and os.path.isdir(os.path.join(mirror_root, d))
    )
    mirror_pages = 0
    if os.path.isdir(mirror_root):
        if os.path.isdir(os.path.join(mirror_root, 'latest')):
            problems.append('attachment/upstream-docs/latest：文档镜像只允许日期目录，不得建 latest 指针')
        if dates:
            newest = dates[-1]
            if newest not in text:
                problems.append(
                    f'文档镜像截面 {newest}：落盘目录存在，但 00-基线.md 未登记该日期'
                )
            stale = []
            missing = []
            for fp in glob.glob(os.path.join(mirror_root, newest, '**', '*.md'), recursive=True):
                mirror_pages += 1
                lm = re.search(r'^last_verified:\s*(\d{4}-\d{2}-\d{2})\s*$', read(fp), re.M)
                if not lm:
                    missing.append(os.path.relpath(fp, ROOT))
                elif lm.group(1) < main_date:
                    stale.append((os.path.relpath(fp, ROOT), lm.group(1)))
            if stale:
                detail = '\n'.join(f'      {p}（{d}）' for p, d in sorted(stale)[:5])
                more = f'\n      …另有 {len(stale) - 5} 页' if len(stale) > 5 else ''
                problems.append(
                    f'文档镜像落后于代码截面：{len(stale)}/{mirror_pages} 页的 last_verified 早于主快照日期 {main_date}\n'
                    f'      须重抓镜像并在 00-基线.md 登记新日期\n{detail}{more}'
                )
            if missing:
                problems.append(
                    f'文档镜像 {len(missing)} 页缺 last_verified：' + '、'.join(missing[:5])
                    + (' …' if len(missing) > 5 else '')
                )

    # 7. 生态截面：登记日期 ↔ 落盘目录 ↔ meta ↔ 章内日期
    eco_dates = set(re.findall(r'生态截面\s*\*{0,2}\s*(\d{4}-\d{2}-\d{2})', text))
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

    # 登记了生态截面的章，正文必须出现同一日期（否则跨章引用会对着不同截面说话）
    for m in re.finditer(r'^\|\s*(\d{2})[^|]*\|[^|]*\|([^|]*)\|', text, re.M):
        ch, cell = m.group(1), m.group(2)
        if '生态' not in cell:
            continue
        if '待拉取' in cell or '尚未' in cell:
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
                f'{os.path.basename(chapter_path[0])}：§二 登记生态截面 {dm.group(1)}，但正文未出现该日期'
            )

    # 8. 根 README 必须登记本对象
    root_readme = os.path.join(ROOT, '..', 'README.md')
    if os.path.exists(root_readme):
        rt = read(root_readme)
        if 'open-code/README.md' not in rt or 'open-code/' not in rt:
            problems.append('根 README.md 未登记 open-code/ 对象（应有目录行与入口链接）')
    else:
        warnings.append('找不到根 README.md，跳过对象登记检查')

    if not quiet:
        for w in warnings:
            print(f'⚠  {w}')
        print()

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
