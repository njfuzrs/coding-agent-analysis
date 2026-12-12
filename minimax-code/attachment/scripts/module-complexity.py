#!/usr/bin/env python3
"""模块复杂度分析（近似圈复杂度 / 单函数规模 / 坑点注释 / 测试比）

用法：
    python3 module-complexity.py [<repo_dir>] [--min-lines 1500] [--top 25]

模块发现：
  apps/ 与 packages/ 下**任意层级**的 `src` 目录都会注册为模块，因此
  `apps/<pkg>/src`、`apps/<pkg>/<sub>/src`（如 apps/vscode/webview-ui/src、
  apps/vis/web/src）、`packages/<pkg>/src` 都在覆盖范围内。
  `src` 的顶层 .ts/.tsx 文件单独成模块（top_only），`src/X` 各子目录各成模块，
  `src/X` 超过 400 KB 时再向下切一层。体量小于 --min-lines 的模块不进入模块榜，
  但其文件仍参与单文件/单函数榜。

维度说明（与《最复杂模块排名》一致）：
  体量        src 行数、文件数（排除 *.test.ts / *.spec.ts）
              top_lines 为模块**直接子文件**的行数（不含子目录），用于 §3.5 的
              「其余为顶层文件」这类拆分（如 tui 的 8,186 行）
  分支数      \b(if|for|while|case|catch)\b + && + || + ?? + 三元 ? 的正则近似（非真 McCabe）
  单函数规模  括号匹配得到的函数体行数 + 该区间内分支数
  坑点注释    TODO/FIXME/HACK/XXX/BUG/WARNING 及中文「坑/陷阱/注意/必须/否则/不要/小心/危险/workaround」
  测试比      测试行数 ÷ src 行数。测试归属取四种来源的并集：
              ① 目录镜像 test/<sub>/、tests/<sub>、e2e/<sub>/
              ② import 归属：测试文件的 import 路径解析后落在该模块目录内；
                 包名导入按各 package.json 的 name 映射（如 @moonshot-ai/kimi-code-sdk
                 → packages/node-sdk，@moonshot-ai/vis-web → apps/vis/web），
                 同时支持包根导入与子路径导入
              ③ 文件名 stem 匹配（归一化后，兼容 kebab-case / -store 后缀）
              ④ 模块内联 *.test.ts
  测试索引只覆盖各包内的 test/tests/e2e 目录；仓库顶层 tests/（e2e、scenarios）
  是跨模块系统测试，不计入任何模块的测试比。

口径：
  行数        严格 wc -l 语义——只数换行符，末尾无换行的最后一行不计
  （与 loc-stats.py 的 `wc -l` 完全一致）
  分支         先清空注释、字符串、正则字面量，再计数；?? 与 ? 各计 1 次

局限：
  - 模板字符串 ${} 内的表达式会被当作字符串清空，其中的分支漏计
  - 测试比有双向偏差：
      上界——一个测试文件 import 多个模块时会被多个模块各自计入；
      低估——只经 helper 间接 import 被测模块的测试（如 tree-sitter-bash 的
            differential.test.ts）、以及顶层 tests/ 的系统测试不计入
  - 类方法识别依赖「签名行以 ) { 结尾」这一形态，跨多行的签名会漏
"""
import argparse
import os
import re
import json
import bisect

# ---------- 词法清理 ----------

REGEX_PREV = set('=([{,!&|?:;')


def clean_source(text):
    """注释、字符串、正则字面量的内容替换为空格。

    保留换行与长度（行号定位不受影响），并保留注释定界符 `//` `/*` `*/`
    与字符串定界符，便于 extract_comments 区分「真注释」与「字符串里的 //」。
    """
    out = list(text)
    n = len(text)
    i = 0
    while i < n:
        c = text[i]
        if c == '/' and i + 1 < n and text[i + 1] == '/':
            j = text.find('\n', i)
            j = n if j == -1 else j
            for k in range(i + 2, j):
                if out[k] != '\n':
                    out[k] = ' '
            i = j
        elif c == '/' and i + 1 < n and text[i + 1] == '*':
            j = text.find('*/', i + 2)
            j = n if j == -1 else j + 2
            for k in range(i + 2, max(i + 2, j - 2)):
                if out[k] != '\n':
                    out[k] = ' '
            i = j
        elif c == '/':
            # 正则字面量：仅当前一个非空白字符是运算符/分隔符时按正则处理，
            # 避免把除号 `a / b` 误判为正则开头。必须连换行一起跳过——
            # `candidate =\n  /re/.exec(x)` 这种跨行写法很常见。
            k = i - 1
            while k >= 0 and text[k] in ' \t\r\n':
                k -= 1
            if k < 0 or text[k] not in REGEX_PREV:
                i += 1
                continue
            j = i + 1
            in_class = False
            closed = False
            while j < n:
                if text[j] == '\\':
                    j += 2
                    continue
                if text[j] == '[':
                    in_class = True
                elif text[j] == ']':
                    in_class = False
                elif text[j] == '/' and not in_class:
                    j += 1
                    closed = True
                    break
                elif text[j] == '\n':
                    break
                j += 1
            if not closed:
                i += 1
                continue
            for k in range(i + 1, max(i + 1, j - 1)):
                if out[k] != '\n':
                    out[k] = ' '
            i = j
        elif c in ('"', "'", '`'):
            q = c
            j = i + 1
            while j < n:
                if text[j] == '\\':
                    j += 2
                    continue
                if text[j] == q:
                    j += 1
                    break
                j += 1
            for k in range(i + 1, max(i + 1, j - 1)):
                if out[k] != '\n':
                    out[k] = ' '
            i = j
        else:
            i += 1
    return ''.join(out)


def extract_comments(text, cleaned):
    """抽取真注释（排除字符串/正则里的 `//`、`/*`）"""
    chunks = []
    for m in re.finditer(r'//[^\n]*|/\*.*?\*/', text, re.S):
        # clean_source 会把字符串与正则内容替换为空格，只保留真注释的定界符
        if m.start() < len(cleaned) and cleaned[m.start()] == '/':
            chunks.append(m.group(0))
    return chunks


def count_lines(text):
    """严格 wc -l 语义：只数换行符，末尾无换行的最后一行不计。

    这与 loc-stats.py 的 `wc -l` 完全同口径；此前「末尾补 1」的写法会让
    无尾换行文件比 loc-stats.py 多 1 行（本仓有 1 个这样的文件）。
    """
    return text.count('\n')


# ---------- 结构分析 ----------

BRANCH_RE = re.compile(
    r'\b(?:if|for|while|case|catch)\b|&&|\|\||\?\?=|\?\?|\?(?![?.:])')
FUNC_DECL = re.compile(r'\bfunction\b[^(]*\(')
ARROW = re.compile(r'=>\s*\{')
METHOD = re.compile(
    r'^[ \t]*(?:(?:public|private|protected|static|async|override|readonly|abstract|get|set)\s+)*'
    r'([A-Za-z_$][\w$]*)\s*(?:<[^>{}]*>)?\s*\([^;{}]*\)\s*(?::[^{;]+)?\{[ \t]*$',
    re.M)
CONTROL = {'if', 'for', 'while', 'switch', 'catch', 'do', 'else', 'try', 'with', 'return'}
BAD_NAMES = {'undefined', 'null', 'true', 'false', 'void', 'this', 'super', 'new',
             'return', 'await', 'typeof', 'instanceof', 'default'}


def guess_name(cleaned, st):
    """从函数起点猜名字：优先 function X / X(，其次回看 const X = ... =>"""
    post = cleaned[st:st + 160].lstrip()
    m = re.match(r'function\s+([A-Za-z_$][\w$]*)', post)
    if m:
        return m.group(1)
    m = re.match(r'(?:async\s+)?([A-Za-z_$][\w$]*)\s*(?:<[^>]*>)?\s*\(', post)
    if m and m.group(1) not in CONTROL and m.group(1) not in BAD_NAMES:
        return m.group(1)
    pre = cleaned[max(0, st - 400):st]
    cands = re.findall(r'(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*(?::[^=]+)?=', pre)
    if cands and cands[-1] not in BAD_NAMES:
        return cands[-1]
    return 'anonymous'


def build_brace_map(cleaned):
    """返回 { 位置 -> } 位置的映射"""
    stack = []
    bmap = {}
    i = 0
    n = len(cleaned)
    while i < n:
        a = cleaned.find('{', i)
        b = cleaned.find('}', i)
        if a == -1 and b == -1:
            break
        if b == -1 or (a != -1 and a < b):
            stack.append(a)
            i = a + 1
        else:
            if stack:
                bmap[stack.pop()] = b
            i = b + 1
    return bmap


def analyze_file(path):
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
    except Exception:
        return None
    cleaned = clean_source(text)
    if not cleaned.strip():
        return {'lines': 0, 'branches': 0, 'pitfalls': 0, 'funcs': []}

    nl_pos = [i for i, ch in enumerate(cleaned) if ch == '\n']
    def line_of(pos):
        return bisect.bisect_right(nl_pos, pos) + 1

    total_lines = count_lines(text)
    branches = len(BRANCH_RE.findall(cleaned))

    pitfall_re = re.compile(
        r'TODO|FIXME|HACK|XXX|\bBUG\b|WARNING|CAUTION|注意|坑|陷阱|必须|否则|不要|小心|危险|workaround',
        re.I)
    pitfalls = 0
    for cm in extract_comments(text, cleaned):
        pitfalls += len(pitfall_re.findall(cm))

    bmap = build_brace_map(cleaned)
    starts = {}  # 起点位置 -> 已知函数名（METHOD 能直接捕获到，无需再猜）
    for m in FUNC_DECL.finditer(cleaned):
        starts.setdefault(m.start(), None)
    for m in ARROW.finditer(cleaned):
        starts.setdefault(m.start(), None)
    for m in METHOD.finditer(cleaned):
        if m.group(1) not in CONTROL and m.group(1) not in BAD_NAMES:
            starts[m.start()] = m.group(1)

    comment_lines = 0
    for ln in text.split('\n'):
        s = ln.strip()
        if s.startswith('//') or s.startswith('/*') or s.startswith('*'):
            comment_lines += 1

    funcs = []
    for st, preset in starts.items():
        brace = cleaned.find('{', st)
        if brace == -1 or brace not in bmap:
            continue
        end = bmap[brace]
        sl, el = line_of(st), line_of(end)
        body = cleaned[st:end + 1]
        funcs.append({
            'file': path,
            'line': sl,
            'lines': el - sl + 1,
            'branches': len(BRANCH_RE.findall(body)),
            'name': preset or guess_name(cleaned, st),
        })
    # 同一函数可能被多个 pattern 命中（起点不同但同一行），按行去重保留最大者
    dedup = {}
    for f in funcs:
        key = f['line']
        if key not in dedup or f['lines'] > dedup[key]['lines']:
            dedup[key] = f
    return {'lines': total_lines, 'branches': branches, 'pitfalls': pitfalls,
            'comments': comment_lines, 'funcs': list(dedup.values())}


def walk_ts(root):
    # 排除列表与 loc-stats.py 的 SRC_SKIP_DIRS 一致（本仓 src 下无 build/dist，
    # 保留排除是为了不把未来可能出现的构建产物算进源码）
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d not in ('node_modules', '.git', 'build', 'dist', 'vendor')]
        for fn in filenames:
            if fn.endswith('.ts') or fn.endswith('.tsx'):
                yield os.path.join(dirpath, fn)


def is_test(fn):
    return bool(re.search(r'\.(test|spec)\.tsx?$', fn))


def walk_module(mod, top_only=False):
    """top_only=True 时只取目录直接子文件（用于 P/src 顶层文件模块）"""
    if top_only:
        for fn in sorted(os.listdir(mod)):
            p = os.path.join(mod, fn)
            if os.path.isfile(p) and (fn.endswith('.ts') or fn.endswith('.tsx')):
                yield p
        return
    yield from walk_ts(mod)


IMPORT_RE = re.compile(
    r'''(?:from\s*|import\s*\(\s*|require\s*\(\s*)['"]([^'"]+)['"]''')

_NAME2DIR = None


def pkg_name_map():
    """npm 包名 -> 包根目录（读各 package.json 的 name）。

    目录名不等于包名：@moonshot-ai/kimi-code-sdk 在 packages/node-sdk、
    @moonshot-ai/vis-web 在 apps/vis/web、kimi-code 在 apps/vscode。
    按目录名猜会大量解析失败（本仓包根导入有上千次）。
    """
    global _NAME2DIR
    if _NAME2DIR is not None:
        return _NAME2DIR
    mapping = {}
    for base in ('apps', 'packages'):
        if not os.path.isdir(base):
            continue
        for dp, dns, fns in os.walk(base):
            dns[:] = [d for d in dns
                      if d not in ('node_modules', '.git', 'build', 'dist', 'vendor')]
            if 'package.json' not in fns:
                continue
            try:
                with open(os.path.join(dp, 'package.json'),
                          'r', encoding='utf-8', errors='ignore') as f:
                    name = json.load(f).get('name')
            except Exception:
                continue
            if name:
                mapping[name] = os.path.normpath(dp)
    _NAME2DIR = mapping
    return mapping


def pkg_root_of(path):
    """从测试/源文件路径推出包根：test|tests|e2e 之前，或 src 之前。

    对 apps/vscode/webview-ui/test/x.test.ts 返回 apps/vscode/webview-ui；
    对仓库顶层 tests/e2e/x.spec.ts 返回 None（不属于任何包）。
    """
    parts = path.split(os.sep)
    for i, p in enumerate(parts):
        if p in ('test', 'tests', 'e2e'):
            return os.sep.join(parts[:i]) or None
    if 'src' in parts:
        return os.sep.join(parts[:parts.index('src')]) or None
    return None


def resolve_spec(spec, test_path):
    """把 import 说明符解析为仓库内路径（无法解析时返回 None）"""
    if spec.startswith('.'):
        return os.path.normpath(os.path.join(os.path.dirname(test_path), spec))
    if spec.startswith('#/'):
        pkg = pkg_root_of(test_path)
        if not pkg:
            return None
        return os.path.normpath(os.path.join(pkg, 'src', spec[2:]))
    # 包名导入：包根 @scope/name 或裸包名，可带子路径
    m = re.match(r'(@[^/]+/[^/]+|[^@./][^/]*)(?:/(.+))?$', spec)
    if not m:
        return None
    root = pkg_name_map().get(m.group(1))
    if not root:
        return None
    sub = m.group(2) or ''
    return os.path.normpath(os.path.join(root, 'src', sub)) if sub \
        else os.path.normpath(os.path.join(root, 'src'))


def norm_stem(s):
    return re.sub(r'[-_]', '', s).lower()


def build_test_index(pkg_roots):
    """预扫描所有包内 test/tests/e2e 目录，记录测试文件行数与 import 解析结果。

    只覆盖包内测试；仓库顶层 tests/（e2e、scenarios）是跨模块系统测试，
    计入模块测试比会产生假阳性（其 import 主要是 @moonshot-ai/testkit 等辅助库），
    因此不纳入索引。
    """
    records = []
    for pkg in sorted(pkg_roots):
        for d in ('test', 'tests', 'e2e'):
            td = os.path.join(pkg, d)
            if not os.path.isdir(td):
                continue
            for path in walk_ts(td):
                if not is_test(path):
                    continue
                try:
                    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                except Exception:
                    continue
                specs = set(IMPORT_RE.findall(content))
                resolved = [r for r in (resolve_spec(s, path) for s in specs) if r]
                records.append((os.path.normpath(path), count_lines(content), resolved))
    return records


def discover_modules():
    """发现 apps/ 与 packages/ 下任意层级的 src 目录。

    返回 (modules, pkg_roots)：
      modules    path -> top_only（src 顶层文件单独成模块时为 True）
      pkg_roots  所有包根目录（用于扫描包内 test/tests/e2e）
    覆盖 apps/<pkg>/src、apps/<pkg>/<sub>/src（vscode/webview-ui、vis/web、vis/server）、
    packages/<pkg>/src；只认目录名恰为 src 的层级，不再向下找嵌套 src。
    """
    modules = {}
    pkg_roots = set()
    for base in ('apps', 'packages'):
        if not os.path.isdir(base):
            continue
        for dp, dns, fns in os.walk(base):
            dns[:] = [d for d in dns
                      if d not in ('node_modules', '.git', 'build', 'dist', 'vendor')]
            if os.path.basename(dp) != 'src':
                continue
            pkg_roots.add(os.path.dirname(dp))
            # src/ 顶层文件单独成模块（tree-sitter-bash、node-sdk 的主体都在这里，
            # 只认 src/X 会把它们整体漏掉）
            if any(f.endswith(('.ts', '.tsx'))
                   and os.path.isfile(os.path.join(dp, f)) for f in os.listdir(dp)):
                modules[dp] = True
            for sub in sorted(os.listdir(dp)):
                p = os.path.join(dp, sub)
                if os.path.isdir(p):
                    modules[p] = False
            dns[:] = []  # 不深入 src 内部再找嵌套 src
    return modules, pkg_roots


def tests_for(mod, top_only, stems, src_files, test_records):
    """测试归属，返回 (文件数, 行数, 口径)。

    主口径：目录镜像 test/<sub>/、tests/<sub>/、e2e/<sub>/（精确、保守）。
    当镜像缺失、或镜像文件数不足源文件数 10%（说明该包测试是平铺的，
    镜像目录只覆盖了一小部分）时，改用 import 归属 ∪ stem 匹配兜底，
    否则 app-client / app-core / kap-server 这类平铺结构会被严重低估。
    """
    out = {}
    dir_files = 0
    parts = mod.split(os.sep)
    # 包根 = src 之前的全部路径；sub = src 之后（支持 apps/<pkg>/<sub>/src 两级结构）
    i = parts.index('src') if 'src' in parts else len(parts)
    pkg = os.sep.join(parts[:i])
    sub = os.sep.join(parts[i + 1:]) if i < len(parts) - 1 else ''
    pkg_prefix = pkg + os.sep

    # ① 目录镜像
    if sub and not top_only:
        for d in ('test', 'tests', 'e2e'):
            td = os.path.join(pkg, d, sub)
            if not os.path.isdir(td):
                continue
            for path in walk_ts(td):
                if is_test(path):
                    out[os.path.normpath(path)] = None
                    dir_files += 1

    need_import = dir_files < max(1, src_files * 0.1)
    if need_import:
        # ② import 归属：测试 import 的路径落在模块目录内（只统计本包测试）
        mod_norm = os.path.normpath(mod)
        prefix = mod_norm + os.sep
        for path, lines, resolved in test_records:
            if path in out or not path.startswith(pkg_prefix):
                continue
            for r in resolved:
                if r == mod_norm or r.startswith(prefix):
                    out[path] = lines
                    break

        # ③ stem 匹配：归一化后兼容 kebab-case 与 -store 等后缀
        if not top_only:
            stems_norm = {norm_stem(s) for s in stems}
            for path, lines, _ in test_records:
                if path in out or not path.startswith(pkg_prefix):
                    continue
                tstem = re.sub(r'\.(test|spec)\.tsx?$', '', os.path.basename(path))
                tn = norm_stem(tstem)
                hit = tn in stems_norm
                if not hit:
                    for sn in stems_norm:
                        if len(sn) >= 6 and tn.startswith(sn) and tn[len(sn):] in (
                                'store', 'facade', 'view', 'composable', 'hooks', 'service'):
                            hit = True
                            break
                if hit:
                    out[path] = lines

    # ④ 模块内联测试
    for path in walk_module(mod, top_only):
        if is_test(path):
            out[os.path.normpath(path)] = None

    t_lines = 0
    for path, lines in out.items():
        if lines is None:
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = count_lines(f.read())
            except Exception:
                lines = 0
        t_lines += lines
    return len(out), t_lines, ('import' if need_import else 'dir')


def main():
    ap = argparse.ArgumentParser(
        description='模块复杂度分析（近似圈复杂度 / 单函数规模 / 坑点注释 / 测试比）')
    ap.add_argument('repo', nargs='?', default='.', help='待分析的仓库目录')
    ap.add_argument('--min-lines', type=int, default=1500, help='模块榜的体量门槛（行）')
    ap.add_argument('--top', type=int, default=25, help='函数榜 / 文件榜的条数')
    args = ap.parse_args()
    repo, min_lines, top = args.repo, args.min_lines, args.top
    repo = os.path.abspath(repo)
    os.chdir(repo)

    # 1. 模块发现：任意层级的 P/src（顶层文件）、P/src/X、P/src/X/Y
    modules, pkg_roots = discover_modules()
    # 二级：默认仅对明显很大的目录（features / tui / agent / app / webview-ui）切分；
    # --min-lines 0 时全量切分，便于核对 §3.5 里的小目录细分（如 human/provider-catalog）
    size_gate = 0 if min_lines == 0 else 400_000
    for m in [k for k in modules if not modules[k]]:
        sz = sum(os.path.getsize(os.path.join(dp, f))
                 for dp, _, fs in os.walk(m) for f in fs if f.endswith(('.ts', '.tsx')))
        if sz > size_gate:
            for sub in sorted(os.listdir(m)):
                p = os.path.join(m, sub)
                if os.path.isdir(p):
                    modules.setdefault(p, False)

    # 测试索引只构建一次，供所有模块按 import 归属查询
    test_records = build_test_index(pkg_roots)

    # 2. 逐模块统计
    results = []
    all_funcs = []
    file_stats = {}  # 父子模块会重复遍历同一文件，按路径去重后做文件级排名
    for mod in sorted(modules):
        top_only = modules[mod]
        src_lines = src_files = branches = pitfalls = comments = top_lines = 0
        stems = set()
        funcs = []
        mod_norm = os.path.normpath(mod)
        for path in walk_module(mod, top_only):
            if is_test(path):
                continue
            stems.add(re.sub(r'\.tsx?$', '', os.path.basename(path)))
            r = analyze_file(path)
            if not r:
                continue
            key = os.path.normpath(path).replace(os.sep, '/')
            file_stats[key] = {'file': key, 'lines': r['lines'],
                               'branches': r['branches'],
                               'funcs': len(r['funcs'])}
            src_lines += r['lines']
            if os.path.dirname(os.path.normpath(path)) == mod_norm:
                top_lines += r['lines']
            src_files += 1
            branches += r['branches']
            pitfalls += r['pitfalls']
            comments += r['comments']
            for f in r['funcs']:
                f['module'] = mod.replace(os.sep, '/')
            funcs.extend(r['funcs'])
        # 函数排名不受模块体量阈值影响：小模块里的巨型函数也要进 TOP
        all_funcs.extend(funcs)
        if src_lines < min_lines:
            continue

        t_files, t_lines, t_source = tests_for(
            mod, top_only, stems, src_files, test_records)

        biggest = max(funcs, key=lambda x: x['lines']) if funcs else None
        results.append({
            'module': mod.replace(os.sep, '/'),
            'lines': src_lines,
            'top_lines': top_lines,
            'files': src_files,
            'branches': branches,
            'density': round(branches / src_lines, 3) if src_lines else 0,
            'pitfalls': pitfalls,
            'comments': comments,
            'comment_ratio': round(comments / src_lines, 3) if src_lines else 0,
            'test_lines': t_lines,
            'test_ratio': round(t_lines / src_lines, 2) if src_lines else 0,
            'test_files': t_files,
            'test_file_ratio': round(t_files / src_files, 2) if src_files else 0,
            'test_source': t_source,
            'biggest': biggest,
        })

    results.sort(key=lambda x: -x['lines'])
    # 全局去重：父子模块会各自分析同一批文件
    uniq = {}
    for f in all_funcs:
        k = (f['file'], f['line'])
        if k not in uniq or f['lines'] > uniq[k]['lines']:
            uniq[k] = f
    print(json.dumps({
        'modules': results,
        'top_funcs': sorted(uniq.values(), key=lambda f: -f['lines'])[:top],
        'top_files': sorted(file_stats.values(), key=lambda f: -f['lines'])[:top],
    }, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
