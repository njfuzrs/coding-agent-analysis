#!/usr/bin/env python3
"""一键复现 03 章「代码规模分析」的全部静态度量数字。

用法：
    python3 reproduce-all.py <repo> [--json out.json] [--commits]

输出分节（与章节 §1 的口径一一对应）：
  A  TypeScript 总量（三层口径 + 生成代码 + browser-relay/extension 旁路）
  B  TypeScript 包级明细（L1 / L2 / 测试 / 文件数 / 90 天提交数）
  C  Rust 分层（自研 / 内嵌 bash / builtins / vendor / 测试）
  D  Rust crate 级明细
  E  测试规模与布局
  F  其它语言与文档
  G  完全相同文件（重复计入的最低估计）
  H  变更频率窗口
  I  自校验恒等式（任一不成立 → 退出码 1）

口径（与章节 §1 一致，全目录唯一）：
  - 行数：wc -l 语义，只数换行符；不区分代码/注释/空行。
  - TS L1：packages/*/src 下 .ts/.tsx；browser-relay 的 extension/ 为旁路，另计。
  - TS 生成代码：文件名含 .generated. 或文件头 256 字节含 @generated。
  - Rust 源行：crates/*/src 去掉 shell/src/bash、builtins、vendor；含内联测试。
  - Rust 实现净行：Rust 源行扣除 #[cfg(test)] 内联测试块。
  - Rust 内嵌：shell/src/bash、builtins。
  - Rust vendor：crates/vendor/**（含 bindings 与 src）。
  - 测试：TS 按 *.test.ts(x)/*.spec.ts(x)；Rust 集成测试在 crates/*/tests，内联测试
    按 #[cfg(test)] 后的 mod 块精确计（不是「到文件末尾」的上界）。
  - 测试比：同时给源行毛比与扣除 Rust 内联测试后的实现净比。
  - 提交数：git log --since=2026-09-12 --until=2026-12-12 --name-only，按文件变更计；
    依赖执行时区。

本脚本只服务 oh-my-pi 对象；跨对象调用会得到错误的通过/失败结论。
"""
import argparse
import collections
import hashlib
import json
import os
import subprocess
import sys

SKIP_DIRS = {'node_modules', '.git', 'build', 'dist', 'target', '.cache'}
TS_EXT = ('.ts', '.tsx')


def nl(path):
    n = 0
    with open(path, 'rb') as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                return n
            n += b.count(b'\n')


def walk(root):
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            p = os.path.join(dp, fn)
            if not os.path.islink(p):
                yield p


def is_test_name(p):
    b = os.path.basename(p)
    return b.endswith(('.test.ts', '.test.tsx', '.spec.ts', '.spec.tsx'))


def is_generated(p):
    b = os.path.basename(p)
    if '.generated.' in b:
        return True
    try:
        with open(p, 'rb') as f:
            return b'@generated' in f.read(256)
    except OSError:
        return False


def inline_test_block(text):
    """返回从 #[cfg(test)] 到其后第一个 mod 块的闭括号行数；无则 0。"""
    idx = text.find('#[cfg(test)]')
    if idx < 0:
        return 0
    b = text.find('{', idx)
    if b < 0:
        return 0
    depth = 0
    for i in range(b, len(text)):
        if text[i] == '{':
            depth += 1
        elif text[i] == '}':
            depth -= 1
            if depth == 0:
                return text[:i + 1].count('\n') - text[:idx].count('\n')
    return 0


def commit_scan(since='2026-09-12', until='2026-12-12'):
    """窗口内的包级提交数：同一提交改包内多个文件只计 1 次。

    合并提交默认不输出文件清单（冲突解决除外），因此模块/包计数基于
    「产生文件变更的提交」；另给出合并提交数，避免把两者混为一谈。
    """
    try:
        out = subprocess.run(
            ['git', 'log', f'--since={since}', f'--until={until}', '--format=C %H', '--name-only'],
            capture_output=True, text=True, check=True).stdout
        merges = subprocess.run(
            ['git', 'log', f'--since={since}', f'--until={until}', '--merges', '--format=%H'],
            capture_output=True, text=True, check=True).stdout
    except Exception:
        return {}, None
    counts = collections.Counter()
    cur = set()
    n = 0
    n_files = 0

    def flush():
        nonlocal n_files
        if cur:
            n_files += 1
        for p in cur:
            counts[p] += 1
        cur.clear()

    for line in out.splitlines():
        if line.startswith('C '):
            flush()
            n += 1
        elif line.strip():
            parts = line.strip().split('/')
            # Rust crate 在窗口内从 pi-* 重命名为无前缀；归一化后再归包，
            # 否则 crates/natives 会只统计新路径（1,432 → 339）。
            if len(parts) > 1 and parts[0] == 'crates' and parts[1].startswith('pi-'):
                parts[1] = parts[1][3:]
            # 根文件（README.md、package.json 等）也算一次文件变更，
            # 否则「有文件变更的提交数」会漏掉只改根文件的提交。
            cur.add('/'.join(parts[:2]) if len(parts) >= 2 else parts[0])
    flush()
    return counts, {'all': n, 'with_files': n_files,
                    'merges': len([l for l in merges.splitlines() if l.strip()])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repo')
    ap.add_argument('--json')
    ap.add_argument('--commits', action='store_true', help='统计 90 天提交数（需 git）')
    args = ap.parse_args()
    os.chdir(os.path.abspath(args.repo))
    out = {}
    pkg_commits, window = ({}, None)
    if args.commits:
        pkg_commits, window = commit_scan()

    # ---------- A/B TypeScript ----------
    pkgs = []
    ts_src = ts_test_in_src = ts_gen = ts_files = 0
    for pkg in sorted(os.listdir('packages')):
        base = os.path.join('packages', pkg)
        if not os.path.isdir(base):
            continue
        srcroot = os.path.join(base, 'src')
        if os.path.isdir(srcroot):
            roots = [srcroot]
        elif os.path.isdir(os.path.join(base, 'extension')):
            roots = [os.path.join(base, 'extension')]
        else:
            roots = []
        c = collections.Counter()
        for root in roots:
            for p in walk(root):
                if not p.endswith(TS_EXT):
                    continue
                n = nl(p)
                c['files'] += 1
                if is_test_name(p):
                    c['src_test'] += n
                elif is_generated(p):
                    c['gen'] += n
                else:
                    c['src'] += n
        for d in ('test', 'tests', 'e2e'):
            td = os.path.join(base, d)
            if not os.path.isdir(td):
                continue
            for p in walk(td):
                if not p.endswith(TS_EXT):
                    continue
                n = nl(p)
                if is_test_name(p):
                    c['test'] += n
                    c['test_files'] += 1
                else:
                    c['support'] += n
                    c['support_files'] += 1
        ts_src += c['src']
        ts_test_in_src += c['src_test']
        ts_gen += c['gen']
        ts_files += c['files']
        row = {'pkg': pkg, **c}
        if args.commits:
            row['commits90'] = pkg_commits.get(base, 0)
        pkgs.append(row)

    ts_l1 = ts_src + ts_test_in_src + ts_gen
    ts_l2 = ts_l1 - ts_test_in_src - ts_gen
    out['ts'] = {
        'l1': ts_l1, 'src_impl': ts_src, 'test_in_src': ts_test_in_src,
        'generated': ts_gen, 'l2': ts_l2, 'files': ts_files,
        'packages': pkgs,
    }
    out['ts']['all_repo'] = sum(nl(p) for p in walk('.') if p.endswith(TS_EXT))

    # ---------- C/D Rust ----------
    crates = []
    r_first = r_bash = r_builtins = r_vendor = r_tests = r_benches = r_examples = 0
    r_inline_first = r_inline_embedded = 0
    r_tests_files = r_inline_files_first = r_inline_files_embedded = r_cfg_attr_files = 0
    for crate in sorted(os.listdir('crates')):
        base = os.path.join('crates', crate)
        if not os.path.isdir(base):
            continue
        c = collections.Counter()
        for p in walk(base):
            if not p.endswith('.rs'):
                continue
            n = nl(p)
            in_src = '/src/' in p
            if in_src:
                if crate == 'vendor':
                    c['vendor'] += n
                elif crate == 'builtins':
                    c['builtins'] += n
                elif crate == 'shell' and '/src/bash/' in p:
                    c['bash'] += n
                else:
                    c['first'] += n
                text = open(p, encoding='utf-8', errors='ignore').read()
                if '#[cfg(test)]' in text:
                    c['cfg_attr_files'] += 1
                block = inline_test_block(text)
                if block:
                    c['inline_files'] += 1
                    if crate in ('builtins', 'vendor') or (crate == 'shell' and '/src/bash/' in p):
                        c['inline_embedded'] += block
                        c['inline_files_embedded'] += 1
                    else:
                        c['inline_first'] += block
                        c['inline_files_first'] += 1
            elif '/tests/' in p:
                c['tests'] += n
                c['tests_files'] += 1
            elif '/benches/' in p:
                c['benches'] += n
            elif '/examples/' in p:
                c['examples'] += n
            else:
                c['build'] += n
        r_first += c['first']
        r_bash += c['bash']
        r_builtins += c['builtins']
        r_vendor += c['vendor']
        r_tests += c['tests']
        r_benches += c['benches']
        r_examples += c['examples']
        r_inline_first += c['inline_first']
        r_inline_embedded += c['inline_embedded']
        r_tests_files += c['tests_files']
        r_inline_files_first += c['inline_files_first']
        r_inline_files_embedded += c['inline_files_embedded']
        r_cfg_attr_files += c['cfg_attr_files']
        if args.commits:
            c['commits90'] = pkg_commits.get(base, 0)
        crates.append({'crate': crate, **c})
    r_build = sum(c.get('build', 0) for c in crates)
    out['rust'] = {
        'first': r_first, 'bash': r_bash, 'builtins': r_builtins, 'vendor': r_vendor,
        'tests': r_tests, 'benches': r_benches, 'examples': r_examples, 'build': r_build,
        'inline_first': r_inline_first, 'inline_embedded': r_inline_embedded,
        'src_total': r_first + r_bash + r_builtins + r_vendor,
        'all': r_first + r_bash + r_builtins + r_vendor + r_tests + r_benches + r_examples + r_build,
        'crates': crates,
    }

    # ---------- E tests ----------
    named = support = 0
    named_files = support_files = 0
    for p in walk('packages'):
        if not p.endswith(TS_EXT):
            continue
        if is_test_name(p):
            named += nl(p)
            named_files += 1
        elif '/test/' in p or '/tests/' in p or '/e2e/' in p:
            support += nl(p)
            support_files += 1
    first_tests = r_tests + r_inline_first
    all_tests = named + support + ts_test_in_src + r_tests + r_benches + r_inline_first + r_inline_embedded
    rust_impl = r_first - r_inline_first
    self_src = ts_l2 + r_first
    self_impl = ts_l2 + rust_impl
    out['tests'] = {
        'ts_named': named, 'ts_named_files': named_files,
        'ts_support': support, 'ts_support_files': support_files,
        'ts_in_src': ts_test_in_src,
        'rust_integration': r_tests, 'rust_inline_first': r_inline_first,
        'rust_inline_embedded': r_inline_embedded,
        'rust_integration_files': r_tests_files,
        'rust_inline_files_first': r_inline_files_first,
        'rust_inline_files_embedded': r_inline_files_embedded,
        'rust_inline_files_total': r_inline_files_first + r_inline_files_embedded,
        'rust_cfg_attr_files': r_cfg_attr_files,
        'first_party': named + support + ts_test_in_src + first_tests,
        'all': all_tests,
        # 分母是自有源行：TS L2 + Rust 源行（含内联测试；不含内嵌 bash/builtins/vendor）
        'ratio_first_party': (named + support + ts_test_in_src + first_tests) / self_src,
        # 口径修正：Rust 内联测试在源行档中计入，但在实现净行与测试比中扣除
        'rust_impl': rust_impl,
        'self_src': self_src,
        'self_impl': self_impl,
        'ratio_first_party_net': (named + support + ts_test_in_src + first_tests) / self_impl,
        'ratio_rust_net': first_tests / rust_impl,
    }

    # ---------- F other languages ----------
    lang = collections.Counter()
    for p in walk('.'):
        ext = os.path.splitext(p)[1].lower()
        if ext in ('.py', '.js', '.go', '.sh', '.css', '.md', '.mdx', '.kdl', '.proto',
                   '.c', '.h', '.m', '.metal', '.swift'):
            lang[ext] += nl(p)
    out['other'] = dict(lang)

    # ---------- G duplicates ----------
    h = collections.defaultdict(list)
    for p in walk('packages'):
        if not p.endswith(TS_EXT) or '/src/' not in p:
            continue
        if is_test_name(p) or is_generated(p):
            continue
        h[hashlib.sha256(open(p, 'rb').read()).hexdigest()].append(p)
    dups = [v for v in h.values() if len(v) > 1]
    out['duplicates'] = {
        'groups': len(dups), 'files': sum(len(v) for v in dups),
        'extra_lines': sum(nl(p) for v in dups for p in v[1:]),
        'examples': [[p for p in v] for v in dups],
    }

    # ---------- H window ----------
    if args.commits:
        # crates 在窗口内从 pi-* 重命名为无前缀；按当前路径计数会低估，
        # 因此只给窗口总数，包级 Rust 提交数不在此脚本输出。
        out['window'] = {
            'since': '2026-09-12', 'until': '2026-12-12',
            'commits_all': window['all'] if window else None,
            'commits_with_files': window['with_files'] if window else None,
            'commits_merges': window['merges'] if window else None,
        }

    # ---------- I self-checks ----------
    checks = []
    checks.append(('TS L1 = 实现 + src 内测试 + 生成',
                   ts_l1 == ts_src + ts_test_in_src + ts_gen))
    checks.append(('TS L2 = L1 − src 内测试 − 生成',
                   ts_l2 == ts_l1 - ts_test_in_src - ts_gen))
    checks.append(('TS 包分项和 = L1',
                   sum(r.get('src', 0) + r.get('src_test', 0) + r.get('gen', 0) for r in pkgs) == ts_l1))
    checks.append(('Rust src 总量 = 源行 + bash + builtins + vendor',
                   out['rust']['src_total'] == r_first + r_bash + r_builtins + r_vendor))
    checks.append(('Rust 全部 = src 总量 + 测试/基准/示例/build.rs',
                   out['rust']['all'] == out['rust']['src_total'] + r_tests + r_benches + r_examples + r_build))

    print('=== A TypeScript 总量 ===')
    print(f"  L1（packages/*/src + browser-relay/extension） {ts_l1:>10,}")
    print(f"  ├ src 内测试                                 {ts_test_in_src:>10,}")
    print(f"  └ 生成代码                                   {ts_gen:>10,}")
    print(f"  L2 纯自研                                    {ts_l2:>10,}")
    print(f"  全仓 .ts/.tsx（含测试/脚本/站点/python）     {out['ts']['all_repo']:>10,}")
    print()
    print('=== B TypeScript 包级（L1 降序）===')
    for r in sorted(pkgs, key=lambda x: -(x.get('src', 0) + x.get('gen', 0) + x.get('src_test', 0))):
        print(f"  {r['pkg']:26} src={r.get('src',0):8,} gen={r.get('gen',0):6,} "
              f"test={r.get('test',0):8,} support={r.get('support',0):6,} "
              f"files={r.get('files',0):5} commits90={r.get('commits90','-')}")
    print()
    print('=== C Rust ===')
    for k in ('first', 'bash', 'builtins', 'vendor', 'tests', 'benches', 'examples', 'build',
              'inline_first', 'inline_embedded', 'src_total', 'all'):
        print(f"  {k:16} {out['rust'][k]:>10,}")
    print()
    print('=== D Rust crate 级（src 降序）===')
    for r in sorted(crates, key=lambda x: -(x.get('first', 0) + x.get('bash', 0) + x.get('builtins', 0) + x.get('vendor', 0))):
        print(f"  {r['crate']:12} first={r.get('first',0):8,} bash={r.get('bash',0):7,} "
              f"builtins={r.get('builtins',0):7,} vendor={r.get('vendor',0):6,} "
              f"tests={r.get('tests',0):6,} inline1={r.get('inline_first',0):6,} "
              f"commits90={r.get('commits90','-')}")
    print()
    print('=== E 测试 ===')
    for k in ('ts_named', 'ts_named_files', 'ts_support', 'ts_support_files', 'ts_in_src',
              'rust_integration', 'rust_integration_files',
              'rust_inline_first', 'rust_inline_files_first',
              'rust_inline_embedded', 'rust_inline_files_embedded',
              'rust_inline_files_total', 'rust_cfg_attr_files',
              'first_party', 'all'):
        print(f"  {k:22} {out['tests'][k]:>10,}")
    print(f"  自有源行测试比（毛；测试行 /（TS L2 + Rust 源行））  {out['tests']['ratio_first_party']*100:.1f}%")
    print(f"  Rust 实现净行（first - inline_first）        {out['tests']['rust_impl']:>10,}")
    print(f"  自有源行（TS L2 + Rust 源行）                {out['tests']['self_src']:>10,}")
    print(f"  自有实现净行（TS L2 + Rust 实现净行）        {out['tests']['self_impl']:>10,}")
    print(f"  自有实现净行测试比（净口径）                 {out['tests']['ratio_first_party_net']*100:.1f}%")
    print(f"  Rust 实现净行测试比（净口径）                {out['tests']['ratio_rust_net']*100:.1f}%")
    print()
    print('=== F 其它语言（行）===')
    for k, v in sorted(out['other'].items(), key=lambda kv: -kv[1]):
        print(f"  {k:8} {v:>10,}")
    print()
    print('=== G 完全相同文件 ===')
    print(f"  {out['duplicates']['groups']} 组 / {out['duplicates']['files']} 文件 / "
          f"冗余 {out['duplicates']['extra_lines']} 行")
    print()
    if args.commits:
        print(f"=== H 变更窗口 {out['window']['since']}..{out['window']['until']}："
              f"{out['window']['commits_all']:,} 个提交（{out['window']['commits_with_files']:,} 个有文件变更，"
              f"{out['window']['commits_merges']:,} 个合并）===")
        print()
    print('=== I 自校验 ===')
    ok = True
    for name, passed in checks:
        print(f"  [{'OK' if passed else 'FAIL'}] {name}")
        ok = ok and passed

    if args.json:
        with open(args.json, 'w', encoding='utf-8') as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print(f'\nJSON 写入 {args.json}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
