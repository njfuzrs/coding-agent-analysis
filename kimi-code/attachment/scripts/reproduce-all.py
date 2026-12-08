#!/usr/bin/env python3
"""一键复现《03-代码规模分析.md》的全部数字。

用法：
    python3 reproduce-all.py <repo_dir> [--top 25] [--no-complexity]

输出为 JSON，分节对应章节：
    A_loc_stats              §3.1/§3.2 三层口径与各 src 明细
    B_file_counts            §3.2 文件数（L1 / 全仓 / 测试）
    C_test_distribution      §3.3 测试四类分布
    C2_top_tests_breakdown   §3.3 顶层 tests/ 的 e2e / scenarios 拆分
    C3_pkg_test_files        §3.3 各包测试文件数（降序前 8）
    D_scripts / D_native / D_python   §3.2/§3.4 脚本、原生、Python
    E_todo                   §3.6 TODO/FIXME/HACK 文件数
    F_comments               §3.6 行首/行尾注释
    G_commits                §3.6 近 6 个月提交数
    H_module_complexity      §3.6 模块榜 + 单函数/单文件 TOP-N
    H2_modules_all           §3.5 全量模块细分（--min-lines 0，含 top_lines）

A 节直接调用同目录的 loc-stats.py；H 节调用 module-complexity.py；
其余各节由本脚本统计，口径与正文一致：
    - 行数严格 wc -l（只数换行符）
    - 测试文件按 *.test.ts(x) / *.spec.ts(x) 命名识别
    - 嵌套层测试 = 不在包级 test/tests、不在仓库顶层 tests/、不在 src/ 内的测试
    - 「行尾注释」先清空字符串与正则字面量，避免把 URL 里的 // 误计
"""
import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP = {'node_modules', '.git', 'build', 'dist', 'vendor'}
TESTNAME = re.compile(r'\.(test|spec)\.tsx?$')


def load_module_complexity():
    spec = importlib.util.spec_from_file_location(
        'mc', os.path.join(HERE, 'module-complexity.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def walk(exts):
    for dp, dns, fns in os.walk('.'):
        dns[:] = [d for d in dns if d not in SKIP]
        for fn in fns:
            if any(fn.endswith(e) for e in exts):
                yield os.path.normpath(os.path.join(dp, fn))


def nlines(path):
    with open(path, 'rb') as f:
        return f.read().count(b'\n')


def in_src(p):
    return '/src/' in p


def classify_test(p):
    """测试命名文件的位置分类（四类互斥，与 §3.3 表格一致）"""
    if in_src(p):
        return 'src_inline'
    if p.startswith('tests' + os.sep):
        return 'top_tests'
    parts = p.split(os.sep)
    if len(parts) >= 3 and parts[0] in ('apps', 'packages') and parts[2] in ('test', 'tests'):
        return 'pkg_test'
    return 'nested'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repo')
    ap.add_argument('--top', type=int, default=25)
    ap.add_argument('--no-complexity', action='store_true')
    args = ap.parse_args()
    os.chdir(os.path.abspath(args.repo))

    out = {'repo': os.getcwd()}
    if os.path.isdir('.git'):
        out['head'] = subprocess.run(
            ['git', 'log', '-1', '--format=%h %ad %s', '--date=short'],
            capture_output=True, text=True).stdout.strip()

    # ---------- A. loc-stats.py 六项主数字 ----------
    sh = os.path.join(HERE, 'loc-stats.py')
    proc = subprocess.run([sys.executable, sh, '.', 'ts', 'apps', 'packages'],
                          capture_output=True, text=True)
    if proc.returncode != 0:
        sys.exit('loc-stats.py 执行失败:\n' + proc.stderr)
    a = {}
    for key, pat in (
            ('L1', r'L1 毛行数（src/ 全量）\s+(\d+)'),
            ('TEST_IN_SRC', r'src/ 内 test 文件\s+(\d+)'),
            ('GEN_IN_SRC', r'src/ 内生成代码\s+(\d+)'),
            ('L2', r'L2 纯自研\s+(\d+)'),
            ('ALL', r'全仓 ts 行数（排除 [^）]*）: (\d+)')):
        m = re.search(pat, proc.stdout)
        a[key] = int(m.group(1)) if m else None
    a['src_breakdown'] = {}
    for m in re.finditer(r'^\s*(\d+)\s+\./(\S+)$', proc.stdout, re.M):
        a['src_breakdown'][m.group(2)] = int(m.group(1))
    out['A_loc_stats'] = a

    # ---------- B. 文件数 ----------
    ts_rows = [(p, nlines(p)) for p in walk(('.ts', '.tsx'))]
    l1 = [(p, n) for p, n in ts_rows if in_src(p)]
    tests = [(p, n) for p, n in ts_rows if TESTNAME.search(p)]
    out['B_file_counts'] = {
        'L1': [sum(n for _, n in l1), len(l1)],
        'ALL': [sum(n for _, n in ts_rows), len(ts_rows)],
        'TEST': [sum(n for _, n in tests), len(tests)],
    }

    # ---------- C. 测试四类分布 ----------
    cats = defaultdict(lambda: [0, 0])
    for p, n in tests:
        c = classify_test(p)
        cats[c][0] += n
        cats[c][1] += 1
    out['C_test_distribution'] = {k: tuple(v) for k, v in sorted(cats.items())}

    # C2. 顶层 tests/ 的子目录分解（e2e / scenarios …）
    top_sub = defaultdict(lambda: [0, 0])
    for p, n in tests:
        if p.startswith('tests' + os.sep):
            parts = p.split(os.sep)
            k = parts[1] if len(parts) > 1 else '?'
            top_sub[k][0] += n
            top_sub[k][1] += 1
    out['C2_top_tests_breakdown'] = {k: tuple(v) for k, v in sorted(top_sub.items())}

    # C3. 各包测试文件数（降序前 8）
    pkg_tests = defaultdict(int)
    for p, _ in tests:
        parts = p.split(os.sep)
        if len(parts) >= 2 and parts[0] in ('apps', 'packages'):
            pkg_tests[parts[0] + '/' + parts[1]] += 1
    out['C3_pkg_test_files'] = dict(
        sorted(pkg_tests.items(), key=lambda kv: -kv[1])[:8])

    # ---------- D. 脚本 / 原生 / Python ----------
    scripts = defaultdict(int)
    for p in walk(('.ts', '.js', '.mjs', '.sh')):
        if TESTNAME.search(p):
            continue
        parts = p.split(os.sep)
        if 'scripts' in parts[:-1]:
            i = parts.index('scripts')
            scripts[os.sep.join(parts[:i + 1])] += nlines(p)
    out['D_scripts'] = {
        'total': sum(scripts.values()),
        'dirs': dict(sorted(scripts.items(), key=lambda kv: -kv[1])),
    }

    native = defaultdict(lambda: defaultdict(int))
    for p in walk(('.c', '.h', '.cc', '.cpp', '.cxx', '.m', '.mm', '.swift')):
        if p.startswith('packages/pi-tui/native'):
            d = 'pi-tui/native'
        elif p.startswith('packages/pi-tui/test'):
            d = 'pi-tui/test-fixtures'
        elif p.startswith('apps/desktop'):
            d = 'apps/desktop'
        else:
            d = 'other/' + '/'.join(p.split(os.sep)[:3])
        native[d][os.path.splitext(p)[1]] += nlines(p)
    out['D_native'] = {
        'by_dir': {d: dict(e) for d, e in native.items()},
        'total': sum(sum(e.values()) for e in native.values()),
    }

    py = [(p, nlines(p)) for p in walk(('.py',))]
    out['D_python'] = {
        'total': [sum(n for _, n in py), len(py)],
        'files': sorted(([n, p] for p, n in py), reverse=True)[:5],
    }

    # ---------- E. TODO / FIXME / HACK ----------
    todo = defaultdict(set)
    for p in walk(('.ts', '.tsx')):
        try:
            txt = open(p, encoding='utf-8', errors='ignore').read()
        except Exception:
            continue
        for m in re.finditer(r'TODO|FIXME|HACK', txt):
            todo[m.group(0)].add(p)
    out['E_todo'] = {k: len(v) for k, v in sorted(todo.items())}

    # ---------- F. 注释行（行首 / 行尾） ----------
    mc = load_module_complexity()
    fc = {}
    for d in ('apps/kimi-code/src/tui',
              'packages/agent-core-v2/src/agent',
              'packages/core/src/llm'):
        lead = trail = impl = 0
        for p in walk(('.ts', '.tsx')):
            if not p.startswith(d + os.sep) or TESTNAME.search(p):
                continue
            text = open(p, encoding='utf-8', errors='ignore').read()
            cleaned = mc.clean_source(text)
            for raw, cl in zip(text.split('\n'), cleaned.split('\n')):
                s = raw.strip()
                if not s:
                    continue
                impl += 1
                if s.startswith('//') or s.startswith('/*') or s.startswith('*'):
                    lead += 1
                elif '//' in cl or '/*' in cl:
                    trail += 1
        fc[d] = {'impl_nonblank': impl, 'lead': lead, 'trail': trail}
    out['F_comments'] = fc

    # ---------- G. 变更频率（近 6 个月提交数） ----------
    commits = {}
    for d in ('apps/kimi-code/src/tui',
              'packages/agent-core-v2/src/agent',
              'packages/agent-core-v2/src/app',
              'apps/desktop/src/main',
              'packages/kap-server/src/routes',
              'packages/core/src/loop'):
        r = subprocess.run(['git', 'log', '--since=6 months ago', '--oneline', '--', d],
                           capture_output=True, text=True)
        commits[d] = len([x for x in r.stdout.splitlines() if x])
    out['G_commits'] = commits

    # ---------- H. module-complexity.py ----------
    if not args.no_complexity:
        mc_path = os.path.join(HERE, 'module-complexity.py')
        r = subprocess.run(
            [sys.executable, mc_path, '.', '--top', str(args.top)],
            capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit('module-complexity.py 执行失败:\n' + r.stderr)
        out['H_module_complexity'] = json.loads(r.stdout)

        # H2. 不设体量门槛的完整模块列表（§3.5 的小目录细分用；函数/文件榜取 1 条即可）
        r2 = subprocess.run(
            [sys.executable, mc_path, '.', '--min-lines', '0', '--top', '1'],
            capture_output=True, text=True)
        if r2.returncode != 0:
            sys.exit('module-complexity.py --min-lines 0 执行失败:\n' + r2.stderr)
        out['H2_modules_all'] = json.loads(r2.stdout)['modules']

    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)
    print()


if __name__ == '__main__':
    main()
