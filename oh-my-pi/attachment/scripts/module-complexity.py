#!/usr/bin/env python3
"""模块复杂度分析（TS/TSX 与 Rust；近似分支数 / 单函数规模 / 单文件规模 / 测试比 / 变更频率）。

用法：
    python3 module-complexity.py <repo> [--lang ts|rs|both] [--min-lines 1500] [--top 25]
                                 [--commits] [--since 2026-09-12] [--json out.json]

模块发现（omp 专用，跨对象调用会得到错误结论）：
  TypeScript  packages/<pkg>/src 的每个一级子目录 = 一个模块；src 顶层文件单独成模块。
              packages/browser-relay 的源码在 extension/（无 src），按 extension 一级子目录
              同样处理。
  Rust        crates/<crate>/src 的每个一级子目录 = 一个模块；src 顶层文件单独成模块。
              crates/vendor/*、crates/builtins、crates/shell/src/bash 标记为内嵌第三方
              （行数照算，但在自研榜与总量归并时单列）。

口径（本章 §1 定义一次）：
  行数        wc -l 语义：只数换行符；与 loc-stats.py 一致。
  分支数      正则近似：if/for/while/case/catch/match/loop + && + || + ?? + 三元/`?`。
              Rust 的 `?`（try 运算符）与 match 计入；不是 McCabe。
  单函数规模  括号匹配；TS 支持 function / 箭头函数 / 单行签名方法，Rust 支持 fn。
              跨行签名的方法会漏，故单函数榜是**下限**。
  测试比      TS：包内 test/tests/e2e 目录按①目录镜像②import 归属③文件名 stem 匹配
              三路取并集，再并上模块内联 *.test.ts(x)。测试辅助文件（fixtures/helpers）
              不计入行数。
              Rust：集成测试在 crates/<crate>/tests，无法按模块稳定归属，只给 crate 级；
              内联 #[cfg(test)] 按「首个标记→文件末尾」估算，是**上界**。
  变更频率    git log --since <since> --until <快照提交日期>，按模块路径前缀归并；
              提交粒度差异会让小模块被系统性低估（一个提交改 20 个包也只各计 1 次）。

局限：
  - 分支数是正则近似；字符串/注释已清空，但模板字符串 ${} 与宏体可能漏计。
  - TS 单函数识别漏跨行签名；Rust 宏生成的函数不计。
  - 测试归属三路并集有双向偏差：一个测试 import 多个模块会被各计一次；只经 helper
    间接 import 的测试会漏。
  - 变更频率受 squash / 批量提交影响，只用于「热/冷」分档，不用于精确排名。

退出码：0 成功；1 参数/路径错误。
"""
import argparse
import bisect
import collections
import json
import os
import re
import subprocess
import sys

SKIP_DIRS = {'node_modules', '.git', 'build', 'dist', 'target', '.cache'}
EXT = {'ts': ('.ts', '.tsx'), 'rs': ('.rs',)}

# ---------- 词法清理 ----------

REGEX_PREV = set('=([{,!&|?:;')


def clean_ts(text):
    """注释、字符串、正则字面量的内容替换为空格（保留换行与定界符）。"""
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


def clean_rs(text):
    """Rust：去注释与字符串（含 raw string），保留换行与定界符。"""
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
            depth = 1
            j = i + 2
            while j < n and depth:
                if text.startswith('/*', j):
                    depth += 1
                    j += 2
                elif text.startswith('*/', j):
                    depth -= 1
                    j += 2
                else:
                    j += 1
            for k in range(i + 2, max(i + 2, j - 2)):
                if out[k] != '\n':
                    out[k] = ' '
            i = j
        elif c == 'r' and i + 1 < n and (text[i + 1] in '"#'):
            # raw string r"..." / r#"..."# （可能带 b 前缀，前一个字符已处理）
            j = i + 1
            hashes = 0
            while j < n and text[j] == '#':
                hashes += 1
                j += 1
            if j < n and text[j] == '"':
                endtok = '"' + '#' * hashes
                k = text.find(endtok, j + 1)
                k = n if k == -1 else k + len(endtok)
                for m in range(i + 1, max(i + 1, k - 1)):
                    if out[m] != '\n':
                        out[m] = ' '
                i = k
            else:
                i += 1
        elif c == 'b' and i + 1 < n and text[i + 1] in ('"', 'r'):
            i += 1
        elif c == '"':
            j = i + 1
            while j < n:
                if text[j] == '\\':
                    j += 2
                    continue
                if text[j] == '"':
                    j += 1
                    break
                j += 1
            for k in range(i + 1, max(i + 1, j - 1)):
                if out[k] != '\n':
                    out[k] = ' '
            i = j
        elif c == "'":
            # 字符字面量 vs 生命周期：只有 'x' 或 '\n' 这种形态才当字符串
            if i + 2 < n and (text[i + 2] == "'" or (text[i + 1] == '\\' and text.find("'", i + 2, i + 5) != -1)):
                j = i + 1
                while j < n:
                    if text[j] == '\\':
                        j += 2
                        continue
                    if text[j] == "'":
                        j += 1
                        break
                    j += 1
                for k in range(i + 1, max(i + 1, j - 1)):
                    if out[k] != '\n':
                        out[k] = ' '
                i = j
            else:
                i += 1
        else:
            i += 1
    return ''.join(out)


def count_lines(text):
    return text.count('\n')


def extract_comments(text, cleaned, lang):
    if lang == 'ts':
        pat = r'//[^\n]*|/\*.*?\*/'
    else:
        pat = r'//[^\n]*|/\*.*?\*/'
    chunks = []
    for m in re.finditer(pat, text, re.S):
        if m.start() < len(cleaned) and cleaned[m.start()] == '/':
            chunks.append(m.group(0))
    return chunks


# ---------- 结构分析 ----------

TS_BRANCH = re.compile(r'\b(?:if|for|while|case|catch)\b|&&|\|\||\?\?=|\?\?|\?(?![?.:])')
RS_BRANCH = re.compile(r'\b(?:if|for|while|match|loop)\b|&&|\|\||\?(?![?.:])')
TS_FUNC = re.compile(r'\bfunction\b[^(]*\(')
ARROW = re.compile(r'=>\s*\{')
METHOD = re.compile(
    r'^[ \t]*(?:(?:public|private|protected|static|async|override|readonly|abstract|get|set)\s+)*'
    r'([A-Za-z_$][\w$]*)\s*(?:<[^>{}]*>)?\s*\([^;{}]*\)\s*(?::[^{;]+)?\{[ \t]*$',
    re.M)
RS_FUNC = re.compile(
    r'^[ \t]*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?(?:unsafe\s+)?(?:const\s+)?(?:extern\s+"[^"]*"\s+)?'
    r'fn\s+([A-Za-z_]\w*)', re.M)
CONTROL = {'if', 'for', 'while', 'switch', 'catch', 'do', 'else', 'try', 'with', 'return'}
BAD_NAMES = {'undefined', 'null', 'true', 'false', 'void', 'this', 'super', 'new',
             'return', 'await', 'typeof', 'instanceof', 'default'}
PITFALL = re.compile(
    r'TODO|FIXME|HACK|XXX|\bBUG\b|WARNING|CAUTION|注意|坑|陷阱|必须|否则|不要|小心|危险|workaround',
    re.I)


def build_brace_map(cleaned):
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


def guess_ts_name(cleaned, st):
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


def analyze_file(path, lang):
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
    except OSError:
        return None
    cleaned = clean_ts(text) if lang == 'ts' else clean_rs(text)
    if not cleaned.strip():
        return {'lines': 0, 'branches': 0, 'pitfalls': 0, 'funcs': [], 'comments': 0}

    nl_pos = [i for i, ch in enumerate(cleaned) if ch == '\n']

    def line_of(pos):
        return bisect.bisect_right(nl_pos, pos) + 1

    branch_re = TS_BRANCH if lang == 'ts' else RS_BRANCH
    branches = len(branch_re.findall(cleaned))
    total_lines = count_lines(text)
    pitfalls = sum(len(PITFALL.findall(c)) for c in extract_comments(text, cleaned, lang))
    comment_lines = 0
    for ln in text.split('\n'):
        s = ln.strip()
        if s.startswith(('//', '/*', '*', '///', '//!')):
            comment_lines += 1

    bmap = build_brace_map(cleaned)
    starts = {}
    if lang == 'ts':
        for m in TS_FUNC.finditer(cleaned):
            starts.setdefault(m.start(), None)
        for m in ARROW.finditer(cleaned):
            starts.setdefault(m.start(), None)
        for m in METHOD.finditer(cleaned):
            if m.group(1) not in CONTROL and m.group(1) not in BAD_NAMES:
                starts[m.start()] = m.group(1)
    else:
        for m in RS_FUNC.finditer(cleaned):
            starts[m.start()] = m.group(1)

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
            'branches': len(branch_re.findall(body)),
            'name': preset or guess_ts_name(cleaned, st),
            'end': end,
        })
    # 先按起点排序，丢掉落在已接受函数体内部的起点（嵌套闭包、IIFE）。
    # 单函数榜的单元是「最外层具名/赋值函数」，否则一个巨型函数里的每个
    # 回调都会被重复算成一个巨型函数。
    funcs.sort(key=lambda f: f['line'])
    kept = []
    cur_end = -1
    for f in funcs:
        if f['line'] <= cur_end:
            continue
        kept.append(f)
        cur_end = max(cur_end, f['line'] + f['lines'] - 1)
    # 同一函数可能被多个模式命中（起点不同、闭括号相同），按闭括号去重。
    dedup = {}
    for f in kept:
        key = (f['file'], f['end'])
        if key not in dedup or f['line'] < dedup[key]['line']:
            dedup[key] = f
    return {'lines': total_lines, 'branches': branches, 'pitfalls': pitfalls,
            'comments': comment_lines, 'funcs': list(dedup.values())}


# ---------- 模块发现 ----------

def is_test_name(p):
    b = os.path.basename(p)
    return b.endswith(('.test.ts', '.test.tsx', '.spec.ts', '.spec.tsx'))


def is_generated_file(p):
    """生成代码：文件名含 .generated. 或文件头 256 字节内有 @generated。"""
    if '.generated.' in os.path.basename(p):
        return True
    try:
        with open(p, 'rb') as f:
            return b'@generated' in f.read(256)
    except OSError:
        return False


def iter_files(root, exts):
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            if fn.endswith(exts) and not os.path.islink(os.path.join(dp, fn)):
                yield os.path.join(dp, fn)


def discover_ts_modules():
    modules = {}  # path -> {'lang','top_only','tier','pkg'}
    for pkg in sorted(os.listdir('packages')):
        base = os.path.join('packages', pkg)
        if not os.path.isdir(base):
            continue
        srcdir = os.path.join(base, 'src')
        if not os.path.isdir(srcdir):
            # browser-relay：源码在 extension/
            alt = os.path.join(base, 'extension')
            if os.path.isdir(alt) and any(f.endswith(('.ts', '.tsx')) for f in os.listdir(alt)):
                modules[alt] = {'lang': 'ts', 'top_only': False, 'tier': 'first', 'pkg': base}
            continue
        if any(f.endswith(('.ts', '.tsx')) for f in os.listdir(srcdir)):
            modules[os.path.join(srcdir, '*')] = {'lang': 'ts', 'top_only': True, 'tier': 'first', 'pkg': base}
        for sub in sorted(os.listdir(srcdir)):
            p = os.path.join(srcdir, sub)
            if os.path.isdir(p):
                modules[p] = {'lang': 'ts', 'top_only': False, 'tier': 'first', 'pkg': base}
    return modules


def discover_rs_modules():
    modules = {}
    for crate in sorted(os.listdir('crates')):
        base = os.path.join('crates', crate)
        if crate == 'vendor':
            for sub in sorted(os.listdir(base)):
                vdir = os.path.join(base, sub, 'src')
                if os.path.isdir(vdir):
                    modules[vdir] = {'lang': 'rs', 'top_only': False, 'tier': 'vendored', 'pkg': os.path.join(base, sub)}
            continue
        srcdir = os.path.join(base, 'src')
        if not os.path.isdir(srcdir):
            continue
        tier = 'first'
        if crate == 'vendor':
            tier = 'vendored'
        elif crate == 'builtins':
            tier = 'embedded'
        if any(f.endswith('.rs') for f in os.listdir(srcdir)):
            modules[os.path.join(srcdir, '*')] = {'lang': 'rs', 'top_only': True, 'tier': tier, 'pkg': base}
        for sub in sorted(os.listdir(srcdir)):
            p = os.path.join(srcdir, sub)
            if not os.path.isdir(p):
                continue
            t = tier
            if crate == 'shell' and sub == 'bash':
                t = 'embedded'
            modules[p] = {'lang': 'rs', 'top_only': False, 'tier': t, 'pkg': base}
    return modules


def module_files(mod, top_only, lang):
    exts = EXT[lang]
    if top_only:
        parent = os.path.dirname(mod)
        for fn in sorted(os.listdir(parent)):
            p = os.path.join(parent, fn)
            if os.path.isfile(p) and fn.endswith(exts):
                yield p
        return
    yield from iter_files(mod, exts)


# ---------- 测试归属（TS） ----------

IMPORT_RE = re.compile(r'''(?:from\s*|import\s*\(\s*|require\s*\(\s*)['"]([^'"]+)['"]''')
_NAME2DIR = None


def pkg_name_map():
    global _NAME2DIR
    if _NAME2DIR is not None:
        return _NAME2DIR
    mapping = {}
    for base in ('packages',):
        for dp, dns, fns in os.walk(base):
            dns[:] = [d for d in dns if d not in SKIP_DIRS]
            if 'package.json' not in fns:
                continue
            try:
                with open(os.path.join(dp, 'package.json'), encoding='utf-8', errors='ignore') as f:
                    name = json.load(f).get('name')
            except Exception:
                continue
            if name:
                mapping[name] = os.path.normpath(dp)
    _NAME2DIR = mapping
    return mapping


def pkg_root_of(path):
    parts = path.split(os.sep)
    for i, p in enumerate(parts):
        if p in ('test', 'tests', 'e2e'):
            return os.sep.join(parts[:i]) or None
    if 'src' in parts:
        return os.sep.join(parts[:parts.index('src')]) or None
    if 'extension' in parts:
        return os.sep.join(parts[:parts.index('extension')]) or None
    return None


def resolve_spec(spec, test_path):
    if spec.startswith('.'):
        return os.path.normpath(os.path.join(os.path.dirname(test_path), spec))
    if spec.startswith('#/'):
        pkg = pkg_root_of(test_path)
        return os.path.normpath(os.path.join(pkg, 'src', spec[2:])) if pkg else None
    m = re.match(r'(@[^/]+/[^/]+|[^@./][^/]*)(?:/(.+))?$', spec)
    if not m:
        return None
    root = pkg_name_map().get(m.group(1))
    if not root:
        return None
    sub = m.group(2) or ''
    return os.path.normpath(os.path.join(root, 'src', sub)) if sub else os.path.normpath(os.path.join(root, 'src'))


def norm_stem(s):
    return re.sub(r'[-_]', '', s).lower()


def build_ts_test_index(pkg_roots):
    records = []
    for pkg in sorted(pkg_roots):
        for d in ('test', 'tests', 'e2e'):
            td = os.path.join(pkg, d)
            if not os.path.isdir(td):
                continue
            for path in iter_files(td, ('.ts', '.tsx')):
                if not is_test_name(path):
                    continue
                try:
                    with open(path, encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                except OSError:
                    continue
                specs = set(IMPORT_RE.findall(content))
                resolved = [r for r in (resolve_spec(s, path) for s in specs) if r]
                records.append((os.path.normpath(path), count_lines(content), resolved))
    return records


def _module_of_path(path, mods):
    """返回包含 path 的模块（最长前缀），无则 None。"""
    best = None
    for m in mods:
        base = m['dir']
        if path == base or path.startswith(base + os.sep):
            if best is None or len(base) > len(best['dir']):
                best = m
    return best


def assign_ts_tests(pkg, mods, test_records):
    """把包内测试文件唯一归到一个模块，避免一个测试被多个模块重复计入。

    归属优先级：
      ① 目录镜像：test/<sub>/ 或 tests/<sub>/ → src/<sub> 模块（最长前缀）；
      ② 文件名 stem：测试名与模块内源文件名完全一致或前缀一致，且只命中一个模块；
      ③ import 归属：测试 import 解析后只落在唯一模块内。
    未归属的测试（跨模块系统测试、纯 helper）单独返回，不进任何模块的测试比。
    """
    assigned = collections.defaultdict(lambda: [0, 0])  # mod_key -> [files, lines]
    unassigned_lines = 0
    unassigned_files = 0
    pkg_prefix = pkg + os.sep
    # 预先为每个模块建 stem -> mod 索引
    stem_index = collections.defaultdict(list)
    for m in mods:
        for s in m['stems']:
            stem_index[s].append(m)
    for path, lines, resolved in test_records:
        if not path.startswith(pkg_prefix):
            continue
        hit = None
        # ① 目录镜像
        for d in ('test', 'tests', 'e2e'):
            base = os.path.join(pkg, d)
            if path.startswith(base + os.sep):
                rel = os.path.dirname(os.path.relpath(path, base))
                if rel not in ('', '.'):
                    cand = [m for m in mods if m['rel'] == rel]
                    if len(cand) == 1:
                        hit = cand[0]
                break
        # ② 文件名 stem
        if hit is None:
            tn = norm_stem(re.sub(r'\.(test|spec)\.tsx?$', '', os.path.basename(path)))
            exact = {m['key']: m for m in stem_index.get(tn, [])}
            if len(exact) == 1:
                hit = next(iter(exact.values()))
            # 前缀匹配会系统性高估：test/sdk-*.test.ts 会全部落到 src/sdk.ts。
            # 只认完全同名，宁可让平铺测试留在「未归属」，也不虚增模块测试比。
        # ③ import 归属
        if hit is None and resolved:
            touched = set()
            for r in resolved:
                m = _module_of_path(r, mods)
                if m and not m['top_only']:
                    touched.add(m['key'])
            if len(touched) == 1:
                only = next(iter(touched))
                hit = next(m for m in mods if m['key'] == only)
        if hit is None:
            unassigned_files += 1
            unassigned_lines += lines
        else:
            assigned[hit['key']][0] += 1
            assigned[hit['key']][1] += lines
    return assigned, unassigned_files, unassigned_lines


# ---------- Rust 测试（crate 级） ----------

def rs_test_stats(crate_dir):
    integ = 0
    inline_upper = 0
    for d in ('tests', 'benches'):
        td = os.path.join(crate_dir, d)
        if os.path.isdir(td):
            for p in iter_files(td, ('.rs',)):
                try:
                    with open(p, encoding='utf-8', errors='ignore') as f:
                        integ += count_lines(f.read())
                except OSError:
                    pass
    src = os.path.join(crate_dir, 'src')
    if os.path.isdir(src):
        for p in iter_files(src, ('.rs',)):
            try:
                with open(p, encoding='utf-8', errors='ignore') as f:
                    lines = f.read().splitlines()
            except OSError:
                continue
            for i, line in enumerate(lines):
                if '#[cfg(test)]' in line:
                    inline_upper += len(lines) - i
                    break
    return integ, inline_upper


# ---------- 变更频率 ----------

def commit_counts(modules, since, until):
    """每个模块的**提交数**（不是文件变更行数）。

    一个提交改了同一模块的 20 个文件也只计 1 次；top_only 模块只算直接位于
    src/ 下的文件，不把子目录的提交算进来（否则顶层文件模块会吞掉整个包）。
    """
    try:
        out = subprocess.run(
            ['git', 'log', f'--since={since}', f'--until={until}', '--format=C %H', '--name-only'],
            capture_output=True, text=True, check=True).stdout
    except Exception as e:
        print(f'变更频率跳过：git log 失败（{e}）', file=sys.stderr)
        return {}, 0
    # 模块匹配表：长前缀优先
    def norm(path):
        # Rust crate 在窗口内从 pi-* 重命名为无前缀（crates/pi-ast → crates/ast）；
        # 不归一化会把旧路径的提交漏掉（natives 会从 1,432 掉到 339）。
        parts = path.split('/')
        if len(parts) > 1 and parts[0] == 'crates' and parts[1].startswith('pi-'):
            parts[1] = parts[1][3:]
        return '/'.join(parts)

    prefixes = []
    for mod, info in modules.items():
        base = os.path.dirname(mod) if info['top_only'] else mod
        prefixes.append((base, info['top_only'], mod))
    prefixes.sort(key=lambda t: -len(t[0]))
    by_mod = collections.Counter()
    touched = set()
    n_commits = 0

    def flush():
        for m in touched:
            by_mod[m] += 1
        touched.clear()

    for line in out.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith('C '):
            flush()
            n_commits += 1
            continue
        norm_line = norm(line)
        for base, top_only, mod in prefixes:
            if top_only:
                if os.path.dirname(norm_line) == base:
                    touched.add(mod)
                    break
            elif norm_line.startswith(base + os.sep):
                touched.add(mod)
                break
    flush()
    return by_mod, n_commits


# ---------- 主流程 ----------

def main():
    ap = argparse.ArgumentParser(description='模块复杂度分析（omp：TS/TSX + Rust）')
    ap.add_argument('repo', nargs='?', default='.')
    ap.add_argument('--min-lines', type=int, default=1500)
    ap.add_argument('--top', type=int, default=25)
    ap.add_argument('--commits', action='store_true', help='统计变更频率（需 git）')
    ap.add_argument('--since', default='2026-09-12')
    ap.add_argument('--until', default='2026-12-12')
    ap.add_argument('--json')
    args = ap.parse_args()
    os.chdir(os.path.abspath(args.repo))

    modules = {}
    modules.update(discover_ts_modules())
    modules.update(discover_rs_modules())

    pkg_roots = {info['pkg'] for info in modules.values() if info['lang'] == 'ts'}
    test_records = build_ts_test_index(pkg_roots)

    results = []
    all_funcs = []
    all_files = []
    ts_mods_by_pkg = collections.defaultdict(list)
    for mod, info in sorted(modules.items()):
        lang = info['lang']
        files = list(module_files(mod, info['top_only'], lang))
        src_files = [p for p in files if not is_test_name(p)]
        lines = gen_lines = branches = pitfalls = comments = 0
        max_file = {'path': '', 'lines': 0, 'branches': 0}
        max_func = {'file': '', 'line': 0, 'lines': 0, 'branches': 0, 'name': ''}
        stems = set()
        for p in src_files:
            base = os.path.basename(p)
            stems.add(norm_stem(os.path.splitext(base)[0]))
            if is_generated_file(p):
                r = analyze_file(p, lang)
                gen_lines += r['lines'] if r else 0
                continue
            r = analyze_file(p, lang)
            if not r:
                continue
            lines += r['lines']
            branches += r['branches']
            pitfalls += r['pitfalls']
            comments += r['comments']
            all_funcs.extend(r['funcs'])
            all_files.append({'path': p, 'lines': r['lines'], 'branches': r['branches']})
            if r['lines'] > max_file['lines']:
                max_file = {'path': p, 'lines': r['lines'], 'branches': r['branches']}
            for f in r['funcs']:
                if f['lines'] > max_func['lines']:
                    max_func = f
        disp = mod[:-2] if mod.endswith(os.sep + '*') else mod
        rec = {
            'module': disp, 'lang': lang, 'tier': info['tier'], 'pkg': info['pkg'],
            'lines': lines, 'gen_lines': gen_lines, 'l1': lines + gen_lines,
            'files': len(src_files), 'branches': branches,
            'max_file': max_file, 'max_func': max_func,
            'pitfalls': pitfalls, 'comments': comments,
            'test_lines': 0, 'test_files': 0, 'test_method': '-',
        }
        if lang == 'ts':
            rel = '' if info['top_only'] else os.path.relpath(mod, info['pkg'])
            if rel.startswith('src' + os.sep):
                rel = rel[4:]
            elif rel == 'src':
                rel = ''
            desc = {'key': mod, 'dir': os.path.dirname(mod) if info['top_only'] else mod,
                    'rel': rel, 'stems': stems, 'top_only': info['top_only']}
            ts_mods_by_pkg[info['pkg']].append(desc)
        else:
            integ, inline = rs_test_stats(info['pkg'])
            rec.update(rs_integration=integ, rs_inline_upper=inline)
        results.append(rec)

    # 测试归属按包一次性完成：一个测试文件只归一个模块，未归属的单独报
    for pkg, mods in ts_mods_by_pkg.items():
        assigned, un_files, un_lines = assign_ts_tests(pkg, mods, test_records)
        by_key = {r['module'] + (os.sep + '*' if modules.get(r['module'] + os.sep + '*', {}).get('top_only') else ''): r for r in results if r['lang'] == 'ts'}
        # 用模块键直接匹配
        disp_to_rec = {r['module']: r for r in results if r['lang'] == 'ts'}
        for key, (tf, tl) in assigned.items():
            d = key[:-2] if key.endswith(os.sep + '*') else key
            rec = disp_to_rec.get(d)
            if rec is not None:
                rec.update(test_files=tf, test_lines=tl, test_method='dir/stem/import')
        pkg_rec = disp_to_rec.get(pkg + os.sep + 'src') or disp_to_rec.get(pkg)
        # 记录包级未归属，供 §4 报告
        if pkg_rec is not None:
            pkg_rec['unassigned_test_files'] = un_files
            pkg_rec['unassigned_test_lines'] = un_lines

    if args.commits:
        cc, ncommits = commit_counts(modules, args.since, args.until)
        disp_to_rec = {r['module']: r for r in results}
        for key, n in cc.items():
            d = key[:-2] if key.endswith(os.sep + '*') else key
            if d in disp_to_rec:
                disp_to_rec[d]['commits'] = n
        print(f'提交窗口 {args.since}..{args.until}：{ncommits:,} 个提交（含合并；模块计数按有文件变更计）', file=sys.stderr)
    else:
        ncommits = 0

    results.sort(key=lambda r: -r['lines'])
    all_funcs.sort(key=lambda f: -f['lines'])
    all_files.sort(key=lambda f: -f['lines'])

    print(f'=== 模块复杂度（{len(results)} 个模块；行数 >={args.min_lines} 进入模块榜）===')
    print(f'{"module":62} {"lang":4} {"lines":>9} {"files":>5} {"br":>7} {"test%":>6} {"commits":>7} tier')
    for r in results:
        if r['lines'] < args.min_lines:
            continue
        ratio = f'{r["test_lines"]*100/r["lines"]:.0f}%' if r['lines'] else '-'
        if r.get('unassigned_test_lines'):
            ratio += f'+{r["unassigned_test_lines"]}u'
        print(f'{r["module"]:62} {r["lang"]:4} {r["lines"]:9,} {r["files"]:5} {r["branches"]:7,} {ratio:>6} {r.get("commits",0):7} {r["tier"]}')
    print()
    print(f'=== 单文件 TOP {args.top}（全部源文件，含 <{args.min_lines} 行的模块）===')
    for f in all_files[:args.top]:
        print(f'{f["lines"]:7,} br={f["branches"]:6,}  {f["path"]}')
    print()
    print(f'=== 单函数 TOP {args.top}（下限：跨行签名/宏可能漏）===')
    for f in all_funcs[:args.top]:
        print(f'{f["lines"]:6,} br={f["branches"]:5,}  {f["file"]}:{f["line"]}  {f["name"]}')
    print()

    if args.json:
        with open(args.json, 'w', encoding='utf-8') as f:
            json.dump({'modules': results, 'top_files': all_files[:200],
                       'top_funcs': all_funcs[:200],
                       'window': {'since': args.since, 'until': args.until, 'commits': ncommits}},
                      f, ensure_ascii=False, indent=1)
        print(f'JSON 写入 {args.json}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
