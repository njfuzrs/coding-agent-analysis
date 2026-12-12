#!/usr/bin/env python3
"""校验 minimax-code 成果目录与附件镜像的基线声明一致性。

本脚本位于 `minimax-code/attachment/scripts/`：成果在 `../..`（即 `minimax-code/`），镜像在本附件 `upstream-docs/`。

检查七项：
  1. `00-基线.md` 存在，且七个一级小节齐全
  2. 每个章文件（NN-章名.md）必须有基线声明行，格式统一
  3. 章文件声明的 sha 必须与主快照 sha 一致
  4. 章文件必须有覆盖声明（`> **覆盖**：`）
  5. 章号不重复、在 01–14 内
  6. 文档镜像：§二 登记的每个日期都必须有落盘目录，zh/en manifest 完整、页数与磁盘一致、无失败页，
     索引 sha256 出现在基线中；镜像日期不得早于代码快照日期
  7. 生态截面：§二 登记的日期必须有目录与 meta.json，meta.snapshot_date 与目录名一致；
     未登记却存在的日期目录同样报错

用法：
    python3 scripts/check-baseline.py            # 检查，有问题退出码 1
    python3 scripts/check-baseline.py --quiet    # 只输出问题
    python3 scripts/check-baseline.py --repo <dir>  # 额外核对 sha 在 repo 内存在

退出码：0 = 全部通过；1 = 发现违规。
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys

APPENDIX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(APPENDIX)           # minimax-code/
BASELINE_FILE = os.path.join(ROOT, '00-基线.md')
DOCS_DIR = os.path.join(APPENDIX, 'upstream-docs')
METRICS_DIR = os.path.join(APPENDIX, 'github-metrics')

BASELINE_RE = re.compile(
    r'^> \*\*基线\*\*：`([0-9a-f]{7,40})`（(\d{4}-\d{2}-\d{2})），见 \[[^\]]+\]\([^)]+\)\s*$'
)
MAIN_SHA_RE = re.compile(r'^\|\s*\*\*提交\*\*\s*\|\s*\*\*`([0-9a-f]{40})`\*\*', re.M)
SNAPSHOT_DATE_RE = re.compile(r'^\|\s*快照日期\s*\|\s*(\d{4}-\d{2}-\d{2})', re.M)
DOCS_REG_RE = re.compile(r'文档镜像 \*\*(\d{4}-\d{2}-\d{2})\*\*')
DOCS_REG_ALT_RE = re.compile(r'upstream-docs/(\d{4}-\d{2}-\d{2})/')
INDEX_SHA_RE = re.compile(r'`([0-9a-f]{64})`')
ECO_REG_RE = re.compile(r'生态截面 \*\*(\d{4}-\d{2}-\d{2})\*\*')
REQUIRED_SECTIONS = [
    '## 一、主快照',
    '## 二、各章材料截面',
    '## 三、换代与失效规则',
    '## 四、章节状态索引',
    '## 五、不可得项登记',
    '## 六、复现入口',
    '## 七、证据等级',
]


def read(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def same_sha(a, b):
    n = min(len(a), len(b))
    return n >= 7 and a[:n] == b[:n]


class Checker:
    def __init__(self, quiet=False):
        self.quiet = quiet
        self.problems = []
        self.passes = 0

    def ok(self, msg):
        self.passes += 1
        if not self.quiet:
            print(f'  ok   {msg}')

    def fail(self, msg):
        self.problems.append(msg)
        print(f'  FAIL {msg}')

    def check(self, cond, msg):
        (self.ok if cond else self.fail)(msg)


def check_chapters(c, baseline_text, main_sha, snapshot_date):
    files = [p for p in sorted(glob.glob(os.path.join(ROOT, '[0-9][0-9]-*.md')))
             if not os.path.basename(p).startswith('00-')]
    if not files:
        c.ok('尚无章文件（未开始）')
        return
    seen = {}
    for path in files:
        name = os.path.basename(path)
        num = int(name[:2])
        if num < 1 or num > 14:
            c.fail(f'{name}: 章号超出 01–14')
        if num in seen:
            c.fail(f'{name}: 章号与 {seen[num]} 重复')
        seen[num] = name

        text = read(path)
        lines = text.splitlines()
        head = next((ln for ln in lines[:12] if ln.startswith('> **基线**：')), None)
        if head is None:
            c.fail(f'{name}: 前 12 行缺少基线声明行')
            continue
        m = BASELINE_RE.match(head)
        if not m:
            c.fail(f'{name}: 基线声明格式不统一（应形如 > **基线**：`sha`（YYYY-MM-DD），见 [...]）')
            continue
        sha, date = m.group(1), m.group(2)
        c.check(same_sha(sha, main_sha), f'{name}: 基线 sha {sha} 与主快照一致')
        c.check(date == snapshot_date, f'{name}: 基线日期 {date} 等于快照日期 {snapshot_date}')

        if not any(ln.startswith('> **覆盖**：') for ln in lines[:20]):
            c.fail(f'{name}: 前 20 行缺少覆盖声明（> **覆盖**：）')
        else:
            c.ok(f'{name}: 覆盖声明存在')


def check_docs(c, baseline_text, snapshot_date):
    dates = set(DOCS_REG_RE.findall(baseline_text)) | set(DOCS_REG_ALT_RE.findall(baseline_text))
    if not dates:
        c.fail('§二 未登记任何文档镜像日期')
        return
    c.ok(f'§二 登记文档镜像日期：{", ".join(sorted(dates))}')

    index_shas = INDEX_SHA_RE.findall(baseline_text)
    for date in sorted(dates):
        if date < snapshot_date:
            c.fail(f'文档镜像 {date} 早于代码快照 {snapshot_date}')
        d = os.path.join(DOCS_DIR, date)
        if not os.path.isdir(d):
            c.fail(f'文档镜像 {date}: 目录不存在 {d}')
            continue
        top = os.path.join(d, 'manifest.json')
        if not os.path.isfile(top):
            c.fail(f'文档镜像 {date}: 缺少顶层 manifest.json')
        else:
            tm = json.loads(read(top))
            c.check(tm.get('snapshot_date') == date, f'文档镜像 {date}: 顶层 manifest 日期一致')
            c.check(tm.get('failed') == 0, f'文档镜像 {date}: 顶层 failed 为 0')
        for lang in ('zh', 'en'):
            lang_dir = os.path.join(d, lang)
            mf = os.path.join(lang_dir, 'manifest.json')
            if not os.path.isfile(mf):
                c.fail(f'文档镜像 {date}/{lang}: 缺少 manifest.json')
                continue
            man = json.loads(read(mf))
            c.check(man.get('snapshot_date') == date, f'文档镜像 {date}/{lang}: manifest 日期一致')
            c.check(man.get('failed') == 0, f'文档镜像 {date}/{lang}: 无失败页')
            c.check(man.get('index_sha256') in index_shas,
                    f'文档镜像 {date}/{lang}: 索引 sha256 已在基线登记')
            pages = man.get('pages') or []
            c.check(len(pages) == man.get('entry_count'), f'文档镜像 {date}/{lang}: 页数等于索引条目数')
            bad = [p for p in pages if p.get('status') != 200 or not p.get('sha256')]
            c.check(not bad, f'文档镜像 {date}/{lang}: 每页 status=200 且有 sha256')
            disk = glob.glob(os.path.join(lang_dir, '**', '*.md'), recursive=True)
            c.check(len(disk) == len(pages), f'文档镜像 {date}/{lang}: 磁盘 {len(disk)} 页 = manifest {len(pages)} 页')


def check_metrics(c, baseline_text):
    dates = set(ECO_REG_RE.findall(baseline_text))
    if not os.path.isdir(METRICS_DIR):
        c.check(not dates, '未登记生态截面时不存在 github-metrics/')
        return
    on_disk = {d for d in os.listdir(METRICS_DIR)
               if re.fullmatch(r'\d{4}-\d{2}-\d{2}', d) and os.path.isdir(os.path.join(METRICS_DIR, d))}
    c.check(on_disk <= dates, f'生态截面目录均已登记（未登记：{sorted(on_disk - dates)}）')
    for date in sorted(dates):
        meta_path = os.path.join(METRICS_DIR, date, 'meta.json')
        if not os.path.isfile(meta_path):
            c.fail(f'生态截面 {date}: 缺少 meta.json')
            continue
        meta = json.loads(read(meta_path))
        c.check(meta.get('snapshot_date') == date, f'生态截面 {date}: meta.snapshot_date 一致')


def main():
    ap = argparse.ArgumentParser(description='校验基线声明的一致性')
    ap.add_argument('--quiet', action='store_true', help='只输出问题')
    ap.add_argument('--repo', default=None, help='研究对象仓库目录（可选，用于核对 sha）')
    args = ap.parse_args()
    c = Checker(quiet=args.quiet)

    if not os.path.isfile(BASELINE_FILE):
        print(f'FAIL 缺少 {BASELINE_FILE}')
        return 1
    text = read(BASELINE_FILE)
    if not args.quiet:
        print('基线文件')

    for sec in REQUIRED_SECTIONS:
        c.check(sec in text, f'00-基线.md 含「{sec}」')

    m = MAIN_SHA_RE.search(text)
    if not m:
        print('FAIL 00-基线.md 缺少主快照行（| **提交** | **`<sha>`** |）')
        return 1
    main_sha = m.group(1)
    c.ok(f'主快照 sha = {main_sha[:12]}…')

    dm = SNAPSHOT_DATE_RE.search(text)
    if not dm:
        print('FAIL 00-基线.md 缺少快照日期行')
        return 1
    snapshot_date = dm.group(1)
    c.ok(f'快照日期 = {snapshot_date}')

    if args.repo:
        try:
            out = subprocess.check_output(
                ['git', '-C', args.repo, 'rev-parse', 'HEAD'], text=True).strip()
            c.check(same_sha(out, main_sha), f'--repo HEAD ({out[:12]}…) 等于主快照')
        except (subprocess.CalledProcessError, FileNotFoundError) as exc:
            c.fail(f'--repo 校验失败：{exc}')

    if not args.quiet:
        print('章文件')
    check_chapters(c, text, main_sha, snapshot_date)

    if not args.quiet:
        print('文档镜像')
    check_docs(c, text, snapshot_date)

    if not args.quiet:
        print('生态截面')
    check_metrics(c, text)

    if c.problems:
        print(f'\n{c.passes} 项通过，{len(c.problems)} 项失败')
        return 1
    if not args.quiet:
        print(f'\n全部通过（{c.passes} 项）')
    return 0


if __name__ == '__main__':
    sys.exit(main())
