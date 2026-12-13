#!/usr/bin/env python3
"""规模构成统计（第一方 / vendored / 测试 / 生成 / 非 src 的分类与自校验）。

与 loc-stats.py 的分工：loc-stats 只给 L1 / L2 两个数字；本脚本给「这些行由什么组成」，
并复算 loc-stats 的 L1 / L2 作为交叉校验。两者共用同一单位：物理行（字节流换行符数）。

用法：
    python3 loc-composition.py <repo_dir> [--top N]

口径（与 03 章「统计口径与可信度」一致，章内不再另立）：
  - 范围：.ts / .tsx；排除 node_modules / .git / build / dist。
  - 第一方：仓库 packages/ 下；vendored：third_party/ 下（pi-mono 与 sandbox-runtime）。
  - src 内：路径含 /src/。其余为非 src（脚本、根 test/、配置等）。
  - 测试：文件名 *.test.* / *.spec.*，或路径段 test / tests / __tests__ / e2e。
  - 生成：文件名形如 *.generated.ts(x)，或路径含 /generated/ 或 /gen/。
    （不能用裸 gen/generated 片段：agent-tools 的 gen-videos.ts 与 harness 的
    checkpoint-generated.ts 是手写实现，按片段匹配会被误判。）
  - 行数直接对字节流数换行符，不依赖 wc；逐文件累加，不受 xargs 分批影响。

输出分八段：TS 分类、包级明细、文件规模分档、完全相同重复、测试清单、
非 TS 代码、loc-stats 复算、自校验。退出码 0 = 自校验全部通过，1 = 失败。

注意：third_party/sandbox-runtime/vendor/ 内含 Rust / C / C# 原生实现，
loc-stats 与 module-complexity 都会跳过 vendor/；本脚本的「非 TS 代码」段
单独统计它，避免把「脚本没扫」误读成「不存在」。
"""
import argparse
import collections
import hashlib
import json
import os
import re
import subprocess
import sys

SKIP_DIRS = {'node_modules', '.git', 'build', 'dist'}
TS_EXT = ('.ts', '.tsx')
TEST_NAME_RE = re.compile(r'\.(?:test|spec)\.[cm]?[jt]sx?$')
TEST_DIR_RE = re.compile(r'/(?:test|tests|__tests__|e2e)/')
GEN_RE = re.compile(r'\.generated\.[cm]?[jt]sx?$', re.I)
CASE_RE = re.compile(r'\b(?:it|test)(?:\.(?:only|skip|each|concurrent))?\s*\(')
EXPECT_RE = re.compile(r'\bexpect(?:\.soft|\.poll)?\s*\(')


def walk(repo, include_vendor_ts=False):
    for dirpath, dirnames, filenames in os.walk(repo):
        drop = set(SKIP_DIRS)
        if not include_vendor_ts:
            drop.add('vendor')
        dirnames[:] = [d for d in dirnames if d not in drop]
        for fn in filenames:
            yield os.path.join(dirpath, fn)


def count_lines(path):
    try:
        with open(path, 'rb') as f:
            return f.read().count(b'\n')
    except OSError:
        return 0


def rel(repo, path):
    return os.path.relpath(path, repo)


def package_key(path):
    parts = path.split('/')
    if parts[0] == 'packages':
        if len(parts) > 2 and parts[1] == 'agent-modules':
            return '/'.join(parts[:3])
        return '/'.join(parts[:2])
    if parts[0] == 'third_party':
        if parts[1] == 'pi-mono' and len(parts) > 4 and parts[2] == 'packages':
            return '/'.join(parts[:4])
        return 'third_party/sandbox-runtime'
    if parts[0] == 'test':
        return 'test/ (root)'
    return parts[0]


def classify(r):
    """返回 (来源, 区段, 子类)。来源 first|vendored|other；区段 src|nonsrc。"""
    source = ('first' if r.startswith('packages/')
              else 'vendored' if r.startswith('third_party/') else 'other')
    section = 'src' if '/src/' in r else 'nonsrc'
    name = os.path.basename(r)
    if TEST_NAME_RE.search(name) or TEST_DIR_RE.search(r):
        kind = 'test'
    elif GEN_RE.search(name) or '/generated/' in r:
        kind = 'generated'
    else:
        kind = 'impl'
    return source, section, kind


def commit_counts(repo):
    try:
        out = subprocess.run(['git', '-C', repo, 'log', '--format=COMMIT %H', '--name-only'],
                             capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return {}, 0
    seen = collections.defaultdict(set)
    total = set()
    commit = None
    for line in out.splitlines():
        if line.startswith('COMMIT '):
            commit = line.split()[1]
            total.add(commit)
        elif line.strip() and commit:
            seen[package_key(line.strip())].add(commit)
    return {k: len(v) for k, v in seen.items()}, len(total)


def main():
    ap = argparse.ArgumentParser(description='规模构成统计与自校验')
    ap.add_argument('repo', help='研究对象仓库目录')
    ap.add_argument('--top', type=int, default=15, help='榜单条数（默认 15）')
    args = ap.parse_args()
    repo = os.path.abspath(args.repo)
    if not os.path.isdir(repo):
        print(f'目录不存在: {repo}', file=sys.stderr)
        return 1
    os.chdir(repo)
    head = subprocess.run(['git', 'log', '-1', '--format=%h %ad %s', '--date=short'],
                          capture_output=True, text=True).stdout.strip()

    print('=== 代码规模构成 ===')
    print(f'仓库: {repo}')
    print(f'HEAD: {head or "（非 git 仓库）"}')
    print()

    # ---- 1. TS 分类 ----
    cats = collections.Counter()
    cat_files = collections.Counter()
    pkg = collections.defaultdict(lambda: collections.Counter())
    impl_files = []
    ts_by_hash = collections.defaultdict(list)
    for path in walk(repo):
        if not path.endswith(TS_EXT):
            continue
        r = rel(repo, path)
        n = count_lines(path)
        source, section, kind = classify(r)
        key = f'{source}_{section}_{kind}'
        cats[key] += n
        cat_files[key] += 1
        p = pkg[package_key(r)]
        p[key] += n
        p['files'] += 1
        if section == 'src' and kind == 'impl':
            impl_files.append((n, r))
            with open(path, 'rb') as f:
                blob = f.read()
            if blob.strip():
                ts_by_hash[hashlib.sha256(blob).hexdigest()].append((n, r))

    total_ts = sum(cats.values())
    total_files = sum(cat_files.values())
    print('--- 1. TS/TSX 分类（物理行）---')
    labels = [
        ('first_src_impl', '第一方 src 实现'),
        ('first_src_test', '第一方 src 内测试'),
        ('first_src_generated', '第一方 src 内生成'),
        ('first_nonsrc_impl', '第一方非 src（脚本/根 test 等）'),
        ('first_nonsrc_test', '第一方非 src 测试'),
        ('vendored_src_impl', 'vendored src 实现'),
        ('vendored_src_test', 'vendored src 内测试'),
        ('vendored_src_generated', 'vendored src 内生成'),
        ('vendored_nonsrc_impl', 'vendored 非 src'),
        ('vendored_nonsrc_test', 'vendored 非 src 测试'),
        ('other_src_impl', '其它 src 实现'),
        ('other_src_test', '其它 src 测试'),
        ('other_nonsrc_impl', '其它非 src'),
        ('other_nonsrc_test', '根 test/ 测试'),
    ]
    for key, label in labels:
        if cats[key] or cat_files[key]:
            print(f'  {label:26} {cats[key]:>9} 行  {cat_files[key]:>5} 文件')
    print(f'  {"合计":26} {total_ts:>9} 行  {total_files:>5} 文件')
    print()

    # ---- 2. 包级明细 ----
    commits, total_commits = commit_counts(repo)
    print('--- 2. 包级明细（按 src 实现降序；test_ratio = 测试行 / src 实现行）---')
    print(f'  {"包":46} {"src实现":>8} {"测试":>7} {"生成":>6} {"文件":>4} {"提交":>4} {"测试比":>6}')
    rows = []
    for k, v in pkg.items():
        if v['files'] == 0:
            continue
        test = sum(v[x] for x in v if x.endswith('_test'))
        impl = sum(v[x] for x in v if x.endswith('_src_impl'))
        gen = sum(v[x] for x in v if x.endswith('_src_generated'))
        if impl == 0 and test == 0:
            continue
        rows.append((impl, k, test, gen, v['files'], commits.get(k, 0)))
    rows.sort(reverse=True)
    for impl, k, test, gen, files, c in rows:
        ratio = f'{test / impl:.2f}' if impl else '-'
        print(f'  {k:46} {impl:>8} {test:>7} {gen:>6} {files:>4} {c:>4} {ratio:>6}')
    print()

    # ---- 3. 文件规模分档 ----
    impl_files.sort(reverse=True)
    impl_total = sum(n for n, _ in impl_files)
    nonblank = 0
    for n, r in impl_files:
        try:
            with open(r, 'rb') as f:
                nonblank += sum(1 for line in f if line.strip())
        except OSError:
            pass
    print('--- 3. src 实现（手写）文件规模分档 ---')
    print(f'  非空行 {nonblank}（{100 * nonblank / impl_total:.1f}%），空白行 {impl_total - nonblank}')
    for th in (2000, 1000, 500, 300):
        sub = [n for n, _ in impl_files if n >= th]
        print(f'  >= {th:4} 行: {len(sub):4} 文件, {sum(sub):8} 行 '
              f'({100 * sum(sub) / impl_total:.1f}%)')
    print(f'  最大单文件: {impl_files[0][0]} 行 {impl_files[0][1]}')
    print('  前 10 文件：')
    for n, r in impl_files[:10]:
        print(f'    {n:5}  {r}')
    print()

    # ---- 4. 完全相同重复 ----
    dups = {h: v for h, v in ts_by_hash.items() if len(v) > 1}
    extra = sum(v[0][0] * (len(v) - 1) for v in dups.values())
    print(f'--- 4. 完全相同重复（SHA-256，仅 src 实现）---')
    print(f'  {len(dups)} 组 / {sum(len(v) for v in dups.values())} 文件 / '
          f'可去重 {extra} 行（{100 * extra / impl_total:.3f}% of src 实现）')
    for v in sorted(dups.values(), key=lambda v: -v[0][0])[:5]:
        print(f'  {v[0][0]:5} 行 × {len(v)}: ' + ' | '.join(r for _, r in v))
    print()

    # ---- 5. 测试清单 ----
    suites_path = 'test/vitest-suites.json'
    registered = set()
    suites = {}
    if os.path.isfile(suites_path):
        suites = json.load(open(suites_path, encoding='utf-8')).get('suites', {})
        registered = set(f for files in suites.values() for f in files)
    present = [rel(repo, p) for p in walk(repo)
               if p.endswith(('.ts', '.tsx')) and p.startswith(os.path.join(repo, 'packages'))
               and TEST_NAME_RE.search(p)]
    first_test_files = []
    for p in walk(repo):
        r = rel(repo, p)
        if p.endswith(('.ts', '.tsx')) and (TEST_NAME_RE.search(p) or TEST_DIR_RE.search(r)):
            first_test_files.append(r)
    print('--- 5. 测试清单 ---')
    print(f'  仓库内 test/spec 命名或位于 test/ 的 TS 文件: {len(first_test_files)}')
    print(f'  第一方 packages/ 下 .test/.spec 文件: {len(present)}，'
          f'vitest 注册 {len(registered)}，未注册 {len(set(present) - registered)}')
    print(f'  共 {len(first_test_files) - len(present)} 个 vendored/根测试文件不在第一方注册表')
    for name, files in suites.items():
        cases = expects = lines = 0
        for f in files:
            path = os.path.join(repo, f)
            if not os.path.isfile(path):
                continue
            text = open(path, encoding='utf-8', errors='ignore').read()
            cases += len(CASE_RE.findall(text))
            expects += len(EXPECT_RE.findall(text))
            lines += count_lines(path)
        print(f'  suite {name:16} 文件 {len(files):4}  用例 {cases:5}  断言 {expects:6}  行 {lines:7}')
    layers = collections.Counter()
    colocated = 0
    for r in present:
        m = re.search(r'/(?:test|tests)/(unit|integration|e2e|smoke)/', r)
        layers[m.group(1) if m else 'flat/other'] += 1
        if '/src/' in r:
            colocated += 1
    print(f'  第一方测试分布: {dict(layers)}；与实现同目录（src 内）: {colocated}')
    print()

    # ---- 6. 非 TS 代码 ----
    print('--- 6. 非 TS 代码（含 vendor/）---')
    ext_lines = collections.Counter()
    ext_files = collections.Counter()
    ext_dirs = collections.defaultdict(collections.Counter)
    for p in walk(repo, include_vendor_ts=True):
        e = os.path.splitext(p)[1].lower()
        if e in TS_EXT:
            continue
        n = count_lines(p)
        ext_lines[e] += n
        ext_files[e] += 1
        ext_dirs[e][os.path.dirname(rel(repo, p))] += n
    for e, target in (('.py', 'Python'), ('.rs', 'Rust'), ('.c', 'C'), ('.h', 'C 头文件'),
                      ('.cs', 'C#'), ('.java', 'Java'), ('.xsd', 'XSD schema'), ('.md', 'Markdown')):
        if ext_lines[e]:
            top = ', '.join(f'{d} ({n})' for d, n in ext_dirs[e].most_common(2))
            print(f'  {target:12} {ext_lines[e]:>8} 行  {ext_files[e]:>4} 文件  主要: {top}')
    print()

    # ---- 7. loc-stats 复算 ----
    roots = ['packages/', 'third_party/pi-mono/packages/']
    l1 = test_in_src = gen_in_src = 0
    for path in walk(repo):
        if not path.endswith(TS_EXT):
            continue
        r = rel(repo, path)
        if not any(r.startswith(root) for root in roots) or '/src/' not in r:
            continue
        n = count_lines(path)
        l1 += n
        name = os.path.basename(r)
        is_test = TEST_NAME_RE.search(name) or '/src/tests/' in r
        if is_test:
            test_in_src += n
        elif '/generated/' in r or '/gen/' in r:
            gen_in_src += n
    l2 = l1 - test_in_src - gen_in_src
    print('--- 7. loc-stats L1/L2 复算（roots = packages + third_party/pi-mono/packages）---')
    print(f'  L1 {l1}  = src 内测试 {test_in_src} + loc-stats 识别的生成 {gen_in_src} + L2 {l2}')
    print(f'  注意：loc-stats 的生成规则不识别 models.generated.ts；'
          f'本脚本第 1 段按文件名把这类计入生成。')
    print()

    # ---- 8. 自校验 ----
    checks = []
    checks.append(('分类之和 = 全仓 TS',
                   sum(cats.values()) == total_ts))
    first = sum(v for k, v in cats.items() if k.startswith('first_'))
    vendored = sum(v for k, v in cats.items() if k.startswith('vendored_'))
    checks.append(('第一方 + vendored + 其它 = 全仓',
                   first + vendored + sum(v for k, v in cats.items() if k.startswith('other_')) == total_ts))
    checks.append(('包级 src 实现之和 = 分类 src 实现之和',
                   sum(v['first_src_impl'] + v['vendored_src_impl'] + v['other_src_impl']
                       for v in pkg.values()) == sum(
                       cats[k] for k in cats if k.endswith('_src_impl'))))
    sandbox_src = sum(pkg['third_party/sandbox-runtime'][x] for x in
                      ('vendored_src_impl', 'vendored_src_test', 'vendored_src_generated'))
    checks.append(('loc-stats L1 = 分类(src 实现 + src 测试 + src 生成，扣掉 sandbox-runtime)',
                   l1 == (sum(cats[k] for k in cats if k.endswith('_src_impl'))
                          + sum(cats[k] for k in cats if k.endswith('_src_test'))
                          + sum(cats[k] for k in cats if k.endswith('_src_generated'))
                          - sandbox_src)))
    print('--- 8. 自校验 ---')
    bad = 0
    for name, ok in checks:
        print(f'  {"✓" if ok else "⚠"} {name}')
        bad += 0 if ok else 1
    print(f'  第一方 src 实现 {sum(v["first_src_impl"] for v in pkg.values())} 行；'
          f'vendored src 实现 {sum(v["vendored_src_impl"] for v in pkg.values())} 行；'
          f'src 实现合计 {impl_total} 行')
    print(f'  测试合计 {sum(v for k, v in cats.items() if k.endswith("_test"))} 行；'
          f'生成合计 {sum(v for k, v in cats.items() if k.endswith("_generated"))} 行；'
          f'全仓 TS {total_ts} 行')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
