#!/usr/bin/env python3
"""同步 Kimi Code 官方文档（https://www.kimi.com/code/docs/）到本地，按抓取日分目录落盘。

用法：
    python3 scripts/sync-kimi-code-docs.py            # 抓今天，落 upstream-docs/<今天>/
    python3 scripts/sync-kimi-code-docs.py --date 2026-12-11
    python3 scripts/sync-kimi-code-docs.py --dry      # 只报告会发生什么，不写盘
    python3 scripts/sync-kimi-code-docs.py --force    # 覆盖同日目录 + 跳过「页数骤降」保护
    python3 scripts/sync-kimi-code-docs.py --lang=zh  # 只同步一个语言（zh / en，默认两个都同步）

在 `attachment/`（`kimi-code/attachment/`）目录下运行，产物落到同级的
`upstream-docs/<YYYY-MM-DD>/`（`zh/`、`en/`、`README.md`、`.sync-state.json`、`meta.json`）。
**截面目录不可变**：已存在的日期默认拒绝覆盖，换 `--date` 或确认后加 `--force`；
旧截面永远不删。目录里只存日期截面，不建 `latest` / `zh` / `en` 之类的指针或兼容链接；
引用文档时写显式日期路径，例如 `upstream-docs/2026-12-11/zh/...`。
根目录 `README.md` 是截面索引，不是某一版文档的镜像。

## 数据来源（2026-12-08 实测）

1. **站点是 VitePress v2.0.0-alpha.17**，没有 Claude Code 那种 `.md` 端点：
   `llms.txt` / `llms-full.txt` / `sitemap.xml` / `<page>.md` 全部 404，
   根域 sitemap（https://www.kimi.com/sitemap.xml）也不含 `/code/docs/` 的页面。
   所以只能抓 HTML，再把正文 HTML 转回 Markdown（本文件带一个零依赖的转换器）。
2. **页面清单来自首页内嵌的侧边栏**：VitePress SSR 把整棵侧边栏静态渲染进 HTML，
   中文首页（`/code/docs/`）含 5 个产品分区的全部页面链接，英文首页（`/code/docs/en/`）同理。
   正则捞 `href="/code/docs/..."` 即可，无需无头浏览器。
3. **中文没有语言前缀**：`/code/docs/kimi-code-cli/...` 是中文，英文是 `/code/docs/en/...`。
   本地落盘补一层 `zh/` 目录，让两种语言目录结构对称。
4. **正文容器**：`<main class="main">` → `<div class="vp-doc ...">` → 一个 `<div>` 包住全部内容。
   代码块是 shiki 高亮后的 `<pre><code><span class="line">`，提示块是 `<div class="tip custom-block">`。

## 坑

- 不带 UA 容易被 CDN 拦，统一带浏览器 UA。
- 侧边栏里的 `third-party-tools/claude-code`（无 `.html`）和 `claude-code.html` 是同一页，
  规范化时统一按 `.html` 处理。
- 站点改版导致侧边栏解析失败时，绝不能把本地文档当成「已删除」处理 ——
  页数比上次少 20% 以上直接中止（静默清空比报错难发现得多）。
- 上游删除的页移到 `_removed/`，不直接删。
- 正文里的站内链接会上游改写成 `.html` 绝对路径，本地要改回相对 `.md` 路径。

退出码：0 = 成功；1 = 致命错误；2 = 有页面下载/解析失败。
"""
import argparse
import hashlib
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

ORIGIN = 'https://www.kimi.com'
DOCS_ROOT = '/code/docs'
ALL_LANGS = ('zh', 'en')

UA = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36')
CONCURRENCY = 6

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_ROOT = os.path.normpath(os.path.join(HERE, '..', 'upstream-docs'))
TODAY = time.strftime('%Y-%m-%d')
OUT = os.path.join(OUT_ROOT, TODAY)
STATE_FILE = os.path.join(OUT, '.sync-state.json')
DATE_RE = re.compile(r'^\d{4}-\d{2}-\d{2}$')

DRY = False
FORCE = False
TODAY = time.strftime('%Y-%m-%d')
LANGS = list(ALL_LANGS)

# ---------- 分区与子目录的中英文名 ----------

SECTIONS = {
    'zh': {
        'kimi-code': 'Kimi Code',
        'kimi-code-desktop': 'Kimi Code Desktop',
        'kimi-code-cli': 'Kimi Code CLI',
        'kimi-code-for-vscode': 'Kimi Code for VS Code',
        'third-party-tools': '在更多第三方工具中使用',
    },
    'en': {
        'kimi-code': 'Kimi Code',
        'kimi-code-desktop': 'Kimi Code Desktop',
        'kimi-code-cli': 'Kimi Code CLI',
        'kimi-code-for-vscode': 'Kimi Code for VS Code',
        'third-party-tools': 'Third-Party Tools',
    },
}

SUBDIRS = {
    'zh': {
        'guides': '指南',
        'configuration': '配置',
        'customization': '定制化与集成',
        'reference': '参考手册',
    },
    'en': {
        'guides': 'Guides',
        'configuration': 'Configuration',
        'customization': 'Customization and Integrations',
        'reference': 'Reference',
    },
}

# ---------- 网络 ----------

def get(url, tries=3):
    """返回 (status, text, content_type)；5xx / 429 与网络错误重试，4xx 原样返回。"""
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={
                'User-Agent': UA,
                'Accept': 'text/html,application/xhtml+xml',
            })
            with urllib.request.urlopen(req, timeout=60) as r:
                body = r.read().decode('utf-8', 'replace')
                status = r.status
                ctype = r.headers.get('content-type', '')
            if status >= 500 or status == 429:
                raise RuntimeError(f'HTTP {status}')
            return status, body, ctype
        except urllib.error.HTTPError as e:
            if e.code >= 500 or e.code == 429:
                last = e
                time.sleep(2 ** i)
                continue
            try:
                body = e.read().decode('utf-8', 'replace')
            except Exception:
                body = ''
            return e.code, body, (e.headers.get('content-type', '') if e.headers else '')
        except Exception as e:  # 网络错误、超时
            last = e
            time.sleep(2 ** i)
    raise RuntimeError(f'{url}: {last}')


def pool(items, n, fn):
    with ThreadPoolExecutor(max_workers=n) as ex:
        list(ex.map(fn, items))


# ---------- 截面目录 ----------

def snapshot_dates():
    """已落盘的截面日期，升序。"""
    if not os.path.isdir(OUT_ROOT):
        return []
    return sorted(
        d for d in os.listdir(OUT_ROOT)
        if DATE_RE.match(d) and os.path.isdir(os.path.join(OUT_ROOT, d))
    )


def load_state(path):
    if not os.path.exists(path):
        return {'pages': {}}
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def state_count(state, langs):
    wanted = set(langs)
    return sum(1 for k in state.get('pages', {}) if k.split('/', 1)[0] in wanted)


def previous_state(langs):
    """最近一个非本日截面的状态，只用于「页数骤降」保护。"""
    for date in reversed(snapshot_dates()):
        if date == TODAY:
            continue
        fp = os.path.join(OUT_ROOT, date, '.sync-state.json')
        if os.path.exists(fp):
            return date, load_state(fp)
    legacy = os.path.join(OUT_ROOT, '.sync-state.json')
    if os.path.exists(legacy):
        return None, load_state(legacy)
    return None, {'pages': {}}


def render_snapshot_index():
    dates = snapshot_dates()
    lines = [
        '---',
        'status: mirror',
        'era: timeless',
        f'last_verified: {TODAY}',
        '---',
        '',
        '# Kimi Code 官方文档（镜像截面）',
        '',
        f'> 来源 {ORIGIN}{DOCS_ROOT}/ ，由 `scripts/sync-kimi-code-docs.py` 生成，**不要手改**。',
        '> 每个日期目录是一次完整抓取，抓完不再改写；旧截面保留。',
        '> 引用文档时写显式日期路径，例如 `upstream-docs/2026-12-11/zh/...`。',
        '',
        '| 截面 | 页数 | 说明 |',
        '| --- | --- | --- |',
    ]
    for date in reversed(dates):
        meta_fp = os.path.join(OUT_ROOT, date, 'meta.json')
        count = '?'
        note = ''
        if os.path.exists(meta_fp):
            with open(meta_fp, encoding='utf-8') as f:
                meta = json.load(f)
            count = str(meta.get('pages', {}).get('total', '?'))
            note = ', '.join(meta.get('languages', []))
            failed = meta.get('collection', {}).get('failed', 0)
            if failed:
                note += f'; {failed} 页失败'
        lines.append(f'| [{date}]({date}/README.md) | {count} | {note} |')
    return '\n'.join(lines) + '\n'


# ---------- 极简 HTML 解析（只覆盖 VitePress 的输出形态） ----------

class El:
    __slots__ = ('tag', 'attrs', 'children')

    def __init__(self, tag, attrs, children):
        self.tag = tag
        self.attrs = attrs
        self.children = children


VOID_TAGS = {
    'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
    'link', 'meta', 'param', 'source', 'track', 'wbr',
}

ENTITIES = {
    'amp': '&', 'lt': '<', 'gt': '>', 'quot': '"', 'apos': "'", 'nbsp': ' ',
    'hellip': '…', 'mdash': '—', 'ndash': '–', 'middot': '·', 'times': '×',
    'rarr': '→', 'larr': '←', 'ldquo': '“', 'rdquo': '”', 'lsquo': '‘', 'rsquo': '’',
}

ENTITY_RE = re.compile(r'&(#[xX]?[0-9a-fA-F]+|[a-zA-Z]+);')
ATTR_RE = re.compile(r'([^\s=/>]+)(?:\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+)))?')
TAG_NAME_RE = re.compile(r'[a-zA-Z][^\s/>]*')


def decode_entities(s):
    def repl(m):
        e = m.group(1)
        if e.startswith('#x') or e.startswith('#X'):
            return chr(int(e[2:], 16))
        if e.startswith('#'):
            return chr(int(e[1:], 10))
        return ENTITIES.get(e, m.group(0))
    return ENTITY_RE.sub(repl, s)


def find_tag_end(html, start):
    quote = None
    for i in range(start, len(html)):
        c = html[i]
        if quote:
            if c == quote:
                quote = None
        elif c == '"' or c == "'":
            quote = c
        elif c == '>':
            return i
    return -1


def parse_attrs(raw):
    attrs = {}
    for m in ATTR_RE.finditer(raw):
        v = m.group(2)
        if v is None:
            v = m.group(3)
        if v is None:
            v = m.group(4)
        if v is None:
            v = ''
        attrs[m.group(1).lower()] = decode_entities(v)
    return attrs


def parse_html(html):
    root = El('#root', {}, [])
    stack = [root]
    i = 0
    n = len(html)
    while i < n:
        lt = html.find('<', i)
        if lt < 0:
            if i < n:
                stack[-1].children.append(html[i:])
            break
        if lt > i:
            stack[-1].children.append(html[i:lt])
        if html.startswith('<!--', lt):
            end = html.find('-->', lt)
            i = n if end < 0 else end + 3
            continue
        if html.startswith('<!', lt) or html.startswith('<?', lt):
            end = find_tag_end(html, lt)
            i = n if end < 0 else end + 1
            continue
        gt = find_tag_end(html, lt)
        if gt < 0:
            stack[-1].children.append(html[lt:])
            break
        raw = html[lt + 1:gt]
        i = gt + 1
        if raw.startswith('/'):
            name = raw[1:].strip().lower()
            for k in range(len(stack) - 1, 0, -1):
                if stack[k].tag == name:
                    del stack[k:]
                    break
            continue
        self_close = raw.endswith('/')
        body = raw[:-1] if self_close else raw
        nm = TAG_NAME_RE.match(body)
        if not nm:
            continue
        tag = nm.group(0).lower()
        el = El(tag, parse_attrs(body[nm.end():]), [])
        stack[-1].children.append(el)
        if not self_close and tag not in VOID_TAGS:
            stack.append(el)
    return root.children


def find_el(nodes, pred):
    for n in nodes:
        if isinstance(n, str):
            continue
        if pred(n):
            return n
        hit = find_el(n.children, pred)
        if hit:
            return hit
    return None


def collect_els(nodes, pred, out=None):
    if out is None:
        out = []
    for n in nodes:
        if isinstance(n, str):
            continue
        if pred(n):
            out.append(n)
        collect_els(n.children, pred, out)
    return out


def text_of(node):
    if isinstance(node, str):
        return decode_entities(node)
    if node.tag == 'br':
        return '\n'
    return ''.join(text_of(c) for c in node.children)


def collapse(s):
    """折叠空白：连续空白变单空格（代码块单独处理，不走这里）。"""
    return re.sub(r'[ \t\r\n\f]+', ' ', s)


# ---------- 正文抽取 ----------

def has_class(e, cls):
    return cls in e.attrs.get('class', '').split()


def extract_doc(html):
    tree = parse_html(html)
    main = find_el(tree, lambda e: e.tag == 'main' and has_class(e, 'main'))
    if main is None:
        raise RuntimeError('找不到 <main class="main"> —— 站点结构可能变了')
    doc = find_el(main.children, lambda e: has_class(e, 'vp-doc'))
    if doc is None:
        raise RuntimeError('找不到 <div class="vp-doc"> —— 站点结构可能变了')
    body = next((c for c in doc.children if isinstance(c, El) and c.tag == 'div'), doc)
    h1 = find_el(body.children, lambda e: e.tag == 'h1')
    title = collapse(text_of(h1)).replace('\u200b', '').strip() if h1 else 'Untitled'
    return title, body


# ---------- HTML → Markdown ----------

SKIP_CLASSES = {'header-anchor', 'copy', 'lang', 'visually-hidden', 'vp-code-copy'}
SKIP_TAGS = {'script', 'style', 'button', 'input', 'svg', 'template'}


def should_skip(el):
    if el.tag in SKIP_TAGS:
        return True
    return any(c in SKIP_CLASSES for c in el.attrs.get('class', '').split())


def abs_url(src):
    return ORIGIN + src if src.startswith('/') else src


def rewrite_href(href, ctx):
    """站内链接 → 本地相对路径；不在镜像里的保留绝对 URL。"""
    if re.match(r'^(https?:|mailto:|tel:|#)', href):
        return href
    m = re.match(r'^/code/docs/(en/)?([^#?]*?)(\.html)?(#.*)?$', href)
    if not m:
        return abs_url(href)
    link_lang = 'en' if m.group(1) else 'zh'
    slug = re.sub(r'/+$', '', m.group(2) or '')
    if not slug:
        slug = 'index'
    frag = m.group(4) or ''
    page = ctx['page']
    target = ctx['by_slug'].get(f'{page["lang"]}/{slug}') or ctx['by_slug'].get(f'{link_lang}/{slug}')
    if not target:
        return abs_url(href)
    rel = os.path.relpath(target['path'], os.path.dirname(page['path']))
    if rel == '.':
        rel = target['path'].split('/')[-1]
    return rel.replace(' ', '%20') + frag


def code_lang(el):
    m = re.search(r'\blanguage-([\w+#.-]*)', el.attrs.get('class', ''))
    return m.group(1) if m else ''


def code_text(el):
    pre = find_el(el.children, lambda e: e.tag == 'pre') or el
    lines = collect_els(pre.children, lambda e: has_class(e, 'line'))
    if lines:
        out = []
        for l in lines:
            t = text_of(l)
            if t.endswith('\n'):
                t = t[:-1]
            out.append(t)
        return '\n'.join(out)
    code = find_el(pre.children, lambda e: e.tag == 'code')
    return re.sub(r'^\n+|\n+$', '', text_of(code if code else pre))


def render_code_block(el):
    lang = code_lang(el) or code_lang(find_el(el.children, lambda e: e.tag == 'pre') or el)
    code = re.sub(r'\n+$', '', code_text(el))
    return '```' + lang + '\n' + code + '\n```'


def render_code_group(el):
    labels = [collapse(text_of(l)).strip()
              for l in collect_els(el.children, lambda e: e.tag == 'label')]
    blocks = collect_els(el.children, lambda e: e.tag == 'div' and bool(code_lang(e)))
    if not blocks:
        return ''
    if len(blocks) == 1:
        return render_code_block(blocks[0])
    return '\n\n'.join(
        f'**{labels[i] if i < len(labels) else f"第 {i + 1} 种方式"}**\n\n{render_code_block(b)}'
        for i, b in enumerate(blocks))


CALLOUTS = {
    'tip': 'TIP',
    'info': 'NOTE',
    'note': 'NOTE',
    'warning': 'WARNING',
    'danger': 'CAUTION',
    'details': 'NOTE',
}


def render_custom_block(el, ctx):
    kind = next((k for k in CALLOUTS if has_class(el, k)), 'note')
    title_el = find_el(el.children, lambda e: has_class(e, 'custom-block-title'))
    title = (collapse(text_of(title_el)).replace('\u200b', '').strip()) if title_el else ''
    rest = [c for c in el.children if c is not title_el]
    inner = render_blocks(rest, ctx).strip()
    head = f'> [!{CALLOUTS[kind]}]' + (' ' + title if title else '')
    body = ''
    if inner:
        body = '\n' + '\n'.join((f'> {l}' if l else '>') for l in inner.split('\n'))
    return head + body


def render_table(el, ctx):
    rows = collect_els(el.children, lambda e: e.tag == 'tr')
    if not rows:
        return ''

    def cells(tr):
        return [render_inline(c.children, ctx).replace('|', '\\|').replace('\n', ' ').strip()
                for c in tr.children if isinstance(c, El) and c.tag in ('th', 'td')]

    head = cells(rows[0])
    width = max([1, len(head)] + [len(cells(r)) for r in rows])

    def pad(xs):
        return list(xs) + [''] * max(0, width - len(xs))

    lines = [
        '| ' + ' | '.join(pad(head)) + ' |',
        '| ' + ' | '.join(['---'] * width) + ' |',
    ]
    for r in rows[1:]:
        lines.append('| ' + ' | '.join(pad(cells(r))) + ' |')
    return '\n'.join(lines)


def render_quote(el, ctx):
    inner = render_blocks(el.children, ctx).strip()
    return '\n'.join((f'> {l}' if l else '>') for l in inner.split('\n'))


def render_list(el, ctx, depth):
    ordered = el.tag == 'ol'
    items = [c for c in el.children if isinstance(c, El) and c.tag == 'li']
    out = []
    for idx, li in enumerate(items):
        marker = f'{idx + 1}. ' if ordered else '- '
        content = render_list_item(li, ctx, depth)
        indented = content.replace('\n', '\n' + '  ' * (depth + 1))
        out.append('  ' * depth + marker + indented)
    return '\n'.join(out)


def render_list_item(li, ctx, depth):
    parts = []
    inline = []

    def flush():
        nonlocal inline
        t = ''.join(inline).strip()
        if t:
            parts.append(t)
        inline = []

    for child in li.children:
        if isinstance(child, str):
            inline.append(collapse(decode_entities(child)))
            continue
        if child.tag in ('ul', 'ol'):
            flush()
            parts.append('\n' + render_list(child, ctx, depth + 1))
            continue
        if child.tag == 'div' and has_class(child, 'custom-block'):
            flush()
            parts.append('\n' + render_custom_block(child, ctx))
            continue
        if child.tag == 'p':
            flush()
            t = render_inline(child.children, ctx).strip()
            if t:
                parts.append(t)
            continue
        if child.tag == 'pre' or (child.tag == 'div' and code_lang(child)):
            flush()
            parts.append('\n' + render_code_block(child))
            continue
        inline.append(render_inline_node(child, ctx))
    flush()
    return re.sub(r'\n{3,}', '\n\n', '\n\n'.join(parts)).strip()


def render_blocks(nodes, ctx):
    out = []
    for n in nodes:
        if isinstance(n, str):
            t = collapse(decode_entities(n)).strip()
            if t:
                out.append(t)
            continue
        s = render_block_node(n, ctx)
        if s and s.strip():
            out.append(re.sub(r'\n{3,}', '\n\n', s).strip())
    return '\n\n'.join(out)


def render_block_node(el, ctx):
    if should_skip(el):
        return ''
    h = re.match(r'h([1-6])$', el.tag)
    if h:
        text = render_inline(el.children, ctx).replace('\u200b', '').strip()
        return '#' * int(h.group(1)) + ' ' + text
    if el.tag == 'p':
        return render_inline(el.children, ctx).strip()
    if el.tag in ('ul', 'ol'):
        return render_list(el, ctx, 0)
    if el.tag == 'pre':
        return render_code_block(el)
    if el.tag == 'table':
        return render_table(el, ctx)
    if el.tag == 'blockquote':
        return render_quote(el, ctx)
    if el.tag == 'hr':
        return '---'
    if el.tag == 'div':
        if has_class(el, 'vp-code-group'):
            return render_code_group(el)
        if has_class(el, 'custom-block'):
            return render_custom_block(el, ctx)
        if code_lang(el):
            return render_code_block(el)
        return render_blocks(el.children, ctx)
    return render_inline_node(el, ctx).strip()


def render_inline(nodes, ctx):
    return ''.join(render_inline_node(n, ctx) for n in nodes)


def render_inline_node(n, ctx):
    if isinstance(n, str):
        return collapse(decode_entities(n))
    if should_skip(n):
        return ''
    if n.tag == 'br':
        return '\n'
    if n.tag in ('strong', 'b'):
        t = render_inline(n.children, ctx).strip()
        return f'**{t}**' if t else ''
    if n.tag in ('em', 'i'):
        t = render_inline(n.children, ctx).strip()
        return f'*{t}*' if t else ''
    if n.tag in ('del', 's'):
        t = render_inline(n.children, ctx).strip()
        return f'~~{t}~~' if t else ''
    if n.tag == 'code':
        t = text_of(n).strip()
        if not t:
            return ''
        return '`` ' + t + ' ``' if '`' in t else '`' + t + '`'
    if n.tag == 'a':
        href = n.attrs.get('href', '')
        text = render_inline(n.children, ctx).strip()
        if not href:
            return text
        if href.startswith('#'):
            return text or href
        return f'[{text or href}]({rewrite_href(href, ctx)})'
    if n.tag == 'img':
        src = n.attrs.get('src', '')
        alt = n.attrs.get('alt', '')
        return f'![{alt}]({abs_url(src)})' if src else ''
    return render_inline(n.children, ctx)


# ---------- frontmatter ----------

def yaml_str(s):
    # JSON 字符串是合法的 YAML 双引号字符串（不转义非 ASCII）
    return json.dumps(s, ensure_ascii=False)


def frontmatter(page):
    return '\n'.join([
        '---',
        'status: mirror',
        'era: timeless',
        f'last_verified: {TODAY}',
        f'title: {yaml_str(page["title"])}',
        f'lang: {page["lang"]}',
        f'menu: {yaml_str(" / ".join(page["menu"]))}',
        f'source: {page_url(page)}',
        '---',
        '',
    ])


def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()[:16]


# ---------- 页面清单 ----------

SECTION_ORDER = ['kimi-code', 'kimi-code-desktop', 'kimi-code-cli',
                 'kimi-code-for-vscode', 'third-party-tools', '_unlisted']
UNLISTED_LABEL = {'zh': '菜单外的页', 'en': 'Unlisted'}


def page_url(page):
    base = DOCS_ROOT + ('/en' if page['lang'] == 'en' else '')
    slug = page['slug']
    return ORIGIN + base + '/' + ('' if slug == 'index' else slug + '.html')


def to_slug(href, lang):
    """`/code/docs/...` 或 `/code/docs/en/...` → 语言内 slug；不是本文档站的链接返回 None。"""
    p = href.split('#')[0].split('?')[0]
    if lang == 'en':
        prefix = DOCS_ROOT + '/en/'
        if not p.startswith(prefix):
            return None
        p = p[len(prefix):]
    else:
        if p.startswith(DOCS_ROOT + '/en/'):
            return None
        prefix = DOCS_ROOT + '/'
        if not p.startswith(prefix):
            return None
        p = p[len(prefix):]
    p = re.sub(r'\.html$', '', p)
    p = re.sub(r'/+$', '', p)
    return p or 'index'


def discover_links(html, lang):
    seen = set()
    for href in re.findall(r'href="(/code/docs/[^"]*)"', html):
        if href.startswith(DOCS_ROOT + '/assets/') or 'vp-icons' in href:
            continue
        slug = to_slug(href, lang)
        if slug:
            seen.add(slug)
    return list(seen)


def menu_of(slug, lang):
    if slug == 'index':
        return [SECTIONS[lang]['kimi-code'], '产品概览' if lang == 'zh' else 'Product Overview']
    parts = slug.split('/')
    menu = [SECTIONS[lang].get(parts[0], parts[0])]
    for part in parts[1:-1]:
        menu.append(SUBDIRS[lang].get(part, part))
    return menu


def out_path(lang, slug):
    return f'{lang}/{slug}.md'


# ---------- 落盘 ----------

def write(path, content):
    if DRY:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(content)


def prune_empty_dirs(d):
    if not os.path.exists(d):
        return
    for e in os.scandir(d):
        if e.is_dir():
            prune_empty_dirs(e.path)
    if os.path.normpath(d) != os.path.normpath(OUT) and not os.listdir(d):
        os.rmdir(d)


# ---------- 主流程 ----------

def main():
    global DRY, FORCE, TODAY, LANGS, OUT, STATE_FILE
    ap = argparse.ArgumentParser(description='同步 Kimi Code 官方文档到 upstream-docs/<date>/')
    ap.add_argument('--dry', action='store_true', help='只报告会发生什么，不写盘')
    ap.add_argument('--force', action='store_true', help='覆盖同日截面 + 跳过「页数骤降」保护')
    ap.add_argument('--lang', default='', help='只同步指定语言，逗号分隔（zh / en）')
    ap.add_argument('--date', default='', help='截面目录名 YYYY-MM-DD（默认今天）')
    args = ap.parse_args()
    DRY, FORCE = args.dry, args.force
    TODAY = args.date or time.strftime('%Y-%m-%d')
    if not DATE_RE.match(TODAY):
        print(f'✗ --date 必须是 YYYY-MM-DD，收到 {TODAY!r}', file=sys.stderr)
        return 1
    if args.lang:
        LANGS = [x for x in args.lang.split(',') if x in ALL_LANGS]
    OUT = os.path.join(OUT_ROOT, TODAY)
    STATE_FILE = os.path.join(OUT, '.sync-state.json')

    existing = os.path.isdir(OUT) and bool(os.listdir(OUT))
    if existing and not FORCE and not DRY:
        print(f'✗ {os.path.relpath(OUT, os.path.dirname(HERE))} 已存在。截面不可覆盖——'
              '换 --date，或确认要重抓时加 --force', file=sys.stderr)
        return 1

    t0 = time.time()
    ref_date = None
    ref_count = 0
    if existing:
        prev = load_state(STATE_FILE)
    else:
        ref_date, ref_state = previous_state(LANGS)
        ref_count = state_count(ref_state, LANGS)
        # 新截面完整重写，不复用上一截面的文件；上一截面只用于页数骤降保护。
        prev = {'pages': {}}
    prev_pages = prev.get('pages', {})

    print(f'① 发现页面清单（{" + ".join(LANGS)}）...')
    pages = []
    for lang in LANGS:
        entry = page_url({'lang': lang, 'slug': 'index'})
        status, text, _ = get(entry)
        if status != 200:
            raise RuntimeError(f'抓入口页 {entry} 失败：HTTP {status}')
        slugs = discover_links(text, lang)
        if not slugs:
            raise RuntimeError(f'入口页 {entry} 里没解析出任何站内链接 —— 站点结构可能变了')
        for slug in slugs:
            pages.append({'lang': lang, 'slug': slug, 'title': '',
                          'menu': menu_of(slug, lang), 'path': out_path(lang, slug)})
        print(f'   {lang}: {len(slugs)} 页')

    prev_count = state_count(prev, LANGS) if existing else ref_count
    if ref_date:
        print(f'   参照截面：{ref_date}（{prev_count} 页）')
    if not FORCE and prev_count > 0 and len(pages) < prev_count * 0.8:
        print(f'✗ 本次只拿到 {len(pages)} 页，上次 {prev_count} 页 —— 站点结构可能变了，'
              '已中止（确认无误用 --force）', file=sys.stderr)
        return 1

    by_slug = {f'{p["lang"]}/{p["slug"]}': p for p in pages}

    print(f'② 下载正文并转 Markdown（并发 {CONCURRENCY}）...')
    failed, added, updated, moved, removed = [], [], [], [], []
    discovered = set()
    changed = {'unchanged': 0}
    next_pages = {}
    lock = threading.Lock()

    def sync_page(page):
        key = f'{page["lang"]}/{page["slug"]}'
        try:
            status, text, _ = get(page_url(page))
        except Exception as e:
            with lock:
                failed.append(f'{key}: {e}')
            return
        if status != 200:
            with lock:
                failed.append(f'{key}: HTTP {status}')
            return
        try:
            title, body_el = extract_doc(text)
        except Exception as e:
            with lock:
                failed.append(f'{key}: {e}')
            return
        page['title'] = title
        for a in collect_els(body_el.children, lambda e: e.tag == 'a'):
            slug = to_slug(a.attrs.get('href', ''), page['lang'])
            if slug:
                discovered.add(f'{page["lang"]}/{slug}')
        body = render_blocks(body_el.children, {'page': page, 'by_slug': by_slug}).rstrip() + '\n'
        digest = sha(body)
        old = prev_pages.get(key)
        abs_path = os.path.join(OUT, page['path'])
        with lock:
            next_pages[key] = {'path': page['path'], 'hash': digest, 'title': page['title']}

        if old and old['hash'] == digest and old['path'] == page['path'] and os.path.exists(abs_path):
            with lock:
                changed['unchanged'] += 1
            # 正文未变，但本次抓取已与线上比对过：刷新 last_verified，让镜像整体截面日期一致
            with open(abs_path, encoding='utf-8') as f:
                cur = f.read()
            relabeled = re.sub(r'^last_verified: .*$', lambda m: f'last_verified: {TODAY}',
                               cur, count=1, flags=re.M)
            if relabeled != cur:
                write(abs_path, relabeled)
            return

        if old and old['path'] != page['path'] and os.path.exists(os.path.join(OUT, old['path'])) and not DRY:
            os.remove(os.path.join(OUT, old['path']))
        with lock:
            (moved if old and old['path'] != page['path'] else updated if old else added).append(page['path'])
        write(abs_path, frontmatter(page) + '\n' + body)

    pool(pages, CONCURRENCY, sync_page)

    # 正文里发现、但没挂进侧边栏的页（参考脚本的 _unlisted 逻辑）
    extras = []
    for k in discovered:
        if k in by_slug:
            continue
        lang, slug = k.split('/', 1)
        extras.append({'lang': lang, 'slug': slug, 'title': '',
                       'menu': [UNLISTED_LABEL[lang]], 'path': f'{lang}/_unlisted/{slug}.md',
                       'unlisted': True})
    if extras:
        print(f'   正文里另有 {len(extras)} 页未挂侧边栏，补抓 ...')
        for p in extras:
            by_slug[f'{p["lang"]}/{p["slug"]}'] = p
        pool(extras, CONCURRENCY, sync_page)

    # 下载失败的页保留上次的记录，不当作删除
    for f in failed:
        key = f.split(':')[0]
        if key in prev_pages:
            next_pages[key] = prev_pages[key]

    # 上游已移除的页 → _removed/
    for key, old in prev_pages.items():
        if key in next_pages:
            continue
        removed.append(old['path'])
        src = os.path.join(OUT, old['path'])
        if not DRY and os.path.exists(src):
            dst = os.path.join(OUT, '_removed', old['path'])
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            os.replace(src, dst)

    all_pages = [p for p in pages + extras if f'{p["lang"]}/{p["slug"]}' in next_pages]
    write(os.path.join(OUT, 'README.md'), render_index(all_pages))
    write(STATE_FILE, json.dumps({'pages': next_pages}, ensure_ascii=False, indent=1) + '\n')
    lang_counts = {lang: sum(1 for k in next_pages if k.startswith(lang + '/')) for lang in LANGS}
    write(os.path.join(OUT, 'meta.json'), json.dumps({
        'snapshot_date': TODAY,
        'fetched_at': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'source': ORIGIN + DOCS_ROOT + '/',
        'script': 'scripts/sync-kimi-code-docs.py',
        'languages': LANGS,
        'pages': {'total': len(next_pages), **lang_counts},
        'collection': {
            'reference_date': ref_date,
            'added': len(added),
            'updated': len(updated),
            'moved': len(moved),
            'removed': len(removed),
            'unchanged': changed['unchanged'],
            'failed': len(failed),
        },
    }, ensure_ascii=False, indent=1) + '\n')
    write(os.path.join(OUT_ROOT, 'README.md'), render_snapshot_index())
    if not DRY:
        prune_empty_dirs(OUT)

    sec = f'{time.time() - t0:.1f}'
    print(f'\n{"[dry] " if DRY else ""}完成（{sec}s）：新增 {len(added)} · 更新 {len(updated)} · '
          f'移动 {len(moved)} · 移除 {len(removed)} · 未变 {changed["unchanged"]} · 失败 {len(failed)}')

    def show(label, xs):
        if xs:
            print(f'\n{label}:\n' + '\n'.join('  ' + x for x in sorted(xs)))

    first_run = prev_count == 0
    if not first_run:
        show('新增', added)
        show('更新', updated)
        show('移动', moved)
    show('移除（已移到 _removed/）', removed)
    show('失败', failed)
    return 2 if failed else 0


def render_index(pages):
    def order(p):
        first = p['slug'].split('/')[0]
        idx = SECTION_ORDER.index(first) if first in SECTION_ORDER else len(SECTION_ORDER)
        return idx * 10_000 + (0 if p['slug'] == 'index' else 1)

    lines = [
        '---',
        'status: mirror',
        'era: timeless',
        f'last_verified: {TODAY}',
        '---',
        '',
        '# Kimi Code 官方文档（镜像）',
        '',
        f'> 来源 {ORIGIN}{DOCS_ROOT}/ ，由 `python3 scripts/sync-kimi-code-docs.py --date {TODAY}` 生成，**不要手改**。',
        f'> 共 {len(pages)} 页，截面日期 {TODAY}。脚本：`../../scripts/sync-kimi-code-docs.py`。',
        '',
    ]
    for lang in LANGS:
        group = sorted((p for p in pages if p['lang'] == lang), key=lambda p: (order(p), p['path']))
        if not group:
            continue
        lines.extend(['', f'## {"简体中文" if lang == "zh" else "English"}', ''])
        last = []
        for p in group:
            k = 0
            while k < len(p['menu']) and k < len(last) and p['menu'][k] == last[k]:
                k += 1
            for d in range(k, len(p['menu'])):
                lines.extend(['', '#' * min(d + 3, 6) + ' ' + p['menu'][d], ''])
            last = p['menu']
            lines.append(f'- [{p["title"] or p["slug"]}]({p["path"].replace(" ", "%20")})')
    return re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)) + '\n'


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:
        print('✗', e, file=sys.stderr)
        sys.exit(1)
