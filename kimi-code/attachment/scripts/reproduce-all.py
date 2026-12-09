#!/usr/bin/env python3
"""一键复现《03-代码规模分析.md》的全部数字。

用法：
    python3 reproduce-all.py <repo_dir> [--top 25] [--no-complexity]

输出为 JSON，分节对应章节：
    A_loc_stats              §1/§2 三层口径与各 src 明细（含分项和校验）
    B_file_counts            §1/§2 文件数（L1 / 全仓 / 测试）
    C_test_distribution      §4 测试四类分布
    C2_top_tests_breakdown   §4 顶层 tests/ 的 e2e / scenarios 拆分
    C3_pkg_test_files        §4 各包测试文件数（降序前 8）
    D_scripts / D_native / D_python   §2 脚本、原生、Python
    E_todo                   §5 TODO/FIXME/HACK 标记文件数与出现次数
    F_comments               §5 行首/行尾注释
    G_commits                §5 近 6 个月提交数（窗口按快照提交时间锚定）
    H_module_complexity      §5 模块榜 + 单函数/单文件 TOP-N
    H2_modules_all           §3/§4 全量模块细分（--min-lines 0，含 top_lines）
    I_duplicates             §1 src 内字节完全相同的文件组
    J_vue_sfc                §2 不在 TS 口径内的 Vue SFC 与 CSS

A 节直接调用同目录的 loc-stats.py；H 节调用 module-complexity.py；
其余各节由本脚本统计，口径与正文一致：
    - 行数严格 wc -l（只数换行符）
    - 测试文件按 *.test.ts(x) / *.spec.ts(x) 命名识别
    - 嵌套层测试 = 不在包级 test/tests、不在仓库顶层 tests/、不在 src/ 内的测试
    - 「行尾注释」先清空字符串与正则字面量，避免把 URL 里的 // 误计
"""
import argparse
import calendar
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from datetime import datetime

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
    a['SRC_BREAKDOWN_SUM'] = sum(a['src_breakdown'].values())
    if a['SRC_BREAKDOWN_SUM'] != a['L1']:
        sys.exit(f"分项和校验失败：src 明细合计 {a['SRC_BREAKDOWN_SUM']} != L1 {a['L1']}")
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

    # ---------- J. Vue SFC / CSS（不在 TS 口径内，单独报数） ----------
    def pkg_key(p):
        parts = p.split(os.sep)
        return os.sep.join(parts[:2]) if len(parts) >= 2 else p

    vue_all = [(p, nlines(p)) for p in walk(('.vue',))]
    vue_src = [(p, n) for p, n in vue_all if in_src(p)]
    css_src = [(p, nlines(p)) for p in walk(('.css',)) if in_src(p)]
    vue_by_pkg = defaultdict(lambda: [0, 0])
    for p, n in vue_src:
        vue_by_pkg[pkg_key(p)][0] += n
        vue_by_pkg[pkg_key(p)][1] += 1
    out['J_vue_sfc'] = {
        'repo': {'files': len(vue_all), 'lines': sum(n for _, n in vue_all)},
        'src': {'files': len(vue_src), 'lines': sum(n for _, n in vue_src)},
        'src_by_pkg': {
            k: {'lines': v[0], 'files': v[1]}
            for k, v in sorted(vue_by_pkg.items(), key=lambda kv: -kv[1][0])
        },
        'css_src': {'files': len(css_src), 'lines': sum(n for _, n in css_src)},
    }

    # ---------- E. TODO / FIXME / HACK ----------
    # 用词边界匹配；子串匹配会把 TODO_LIST_TOOL_NAME、NO_TODOS 等标识符误计为遗留标记。
    todo = defaultdict(lambda: {'files': set(), 'occurrences': 0})
    for p in walk(('.ts', '.tsx')):
        try:
            txt = open(p, encoding='utf-8', errors='ignore').read()
        except Exception:
            continue
        for m in re.finditer(r'\b(?:TODO|FIXME|HACK)\b', txt):
            todo[m.group(0)]['files'].add(p)
            todo[m.group(0)]['occurrences'] += 1
    out['E_todo'] = {
        k: {'files': len(v['files']), 'occurrences': v['occurrences']}
        for k, v in sorted(todo.items())
    }

    # ---------- I. src 内字节完全相同的文件 ----------
    by_hash = defaultdict(list)
    for p, n in l1:
        with open(p, 'rb') as f:
            by_hash[hashlib.sha256(f.read()).hexdigest()].append((p, n))
    groups = [v for v in by_hash.values() if len(v) > 1]
    out['I_duplicates'] = {
        'groups': len(groups),
        'files': sum(len(v) for v in groups),
        'extra_lines': sum(sum(n for _, n in v) - max(n for _, n in v) for v in groups),
        'detail': sorted(
            ([p, n] for v in groups for p, n in v),
            key=lambda x: x[0],
        ),
    }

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
    # 窗口锚定到快照提交时间，而不是执行日的「6 months ago」；否则同一快照
    # 在不同日期复现会得到不同的提交数（2026-12-09 实测 tui 为 362，旧正文为 366）。
    iso = subprocess.check_output(
        ['git', 'log', '-1', '--format=%cI'], text=True).strip()
    end = datetime.fromisoformat(iso)
    ym = end.year * 12 + (end.month - 1) - 6
    y, m = divmod(ym, 12)
    m += 1
    start = end.replace(year=y, month=m, day=min(end.day, calendar.monthrange(y, m)[1]))
    commits = {}
    for d in ('apps/kimi-code/src/tui',
              'packages/agent-core-v2/src/agent',
              'packages/agent-core-v2/src/app',
              'apps/desktop/src/main',
              'packages/kap-server/src/routes',
              'packages/core/src/loop'):
        r = subprocess.run(['git', 'log', f'--since={start.isoformat()}',
                            f'--until={end.isoformat()}', '--oneline', '--', d],
                           capture_output=True, text=True)
        commits[d] = len([x for x in r.stdout.splitlines() if x])
    out['G_commits'] = commits
    out['G_window'] = {'since': start.isoformat(), 'until': end.isoformat()}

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
