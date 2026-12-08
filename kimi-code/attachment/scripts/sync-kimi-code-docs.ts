#!/usr/bin/env bun
/**
 * 同步 Kimi Code 官方文档（https://www.kimi.com/code/docs/）到本地，按产品分区落盘。
 *
 *   bun run scripts/sync-kimi-code-docs.ts            # 增量同步（只写内容有变化的页）
 *   bun run scripts/sync-kimi-code-docs.ts --dry      # 只报告会发生什么，不写盘
 *   bun run scripts/sync-kimi-code-docs.ts --force    # 跳过「页数骤降」保护
 *   bun run scripts/sync-kimi-code-docs.ts --lang=zh  # 只同步一个语言（zh / en，默认两个都同步）
 *
 * 在 `attachment/`（`kimi-code/attachment/`）目录下运行，产物落到同级的 `upstream-docs/`，增量状态存 `upstream-docs/.sync-state.json`。
 *
 * ## 数据来源（2026-12-08 实测）
 *
 * 1. **站点是 VitePress v2.0.0-alpha.17**，没有 Claude Code 那种 `.md` 端点：
 *    `llms.txt` / `llms-full.txt` / `sitemap.xml` / `<page>.md` 全部 404，
 *    根域 sitemap（https://www.kimi.com/sitemap.xml）也不含 `/code/docs/` 的页面。
 *    所以只能抓 HTML，再把正文 HTML 转回 Markdown（本文件带一个零依赖的转换器）。
 * 2. **页面清单来自首页内嵌的侧边栏**：VitePress SSR 把整棵侧边栏静态渲染进 HTML，
 *    中文首页（`/code/docs/`）含 5 个产品分区的全部页面链接，英文首页（`/code/docs/en/`）同理。
 *    正则捞 `href="/code/docs/..."` 即可，无需无头浏览器。
 * 3. **中文没有语言前缀**：`/code/docs/kimi-code-cli/...` 是中文，英文是 `/code/docs/en/...`。
 *    本地落盘补一层 `zh/` 目录，让两种语言目录结构对称。
 * 4. **正文容器**：`<main class="main">` → `<div class="vp-doc ...">` → 一个 `<div>` 包住全部内容。
 *    代码块是 shiki 高亮后的 `<pre><code><span class="line">`，提示块是 `<div class="tip custom-block">`。
 *
 * ## 坑
 *
 * - 不带 UA 容易被 CDN 拦，统一带浏览器 UA。
 * - 侧边栏里的 `third-party-tools/claude-code`（无 `.html`）和 `claude-code.html` 是同一页，
 *   规范化时统一按 `.html` 处理。
 * - 站点改版导致侧边栏解析失败时，绝不能把本地文档当成「已删除」处理 ——
 *   页数比上次少 20% 以上直接中止（静默清空比报错难发现得多）。
 * - 上游删除的页移到 `_removed/`，不直接删。
 * - 正文里的站内链接会上游改写成 `.html` 绝对路径，本地要改回相对 `.md` 路径。
 */
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync, rmSync, readdirSync } from "node:fs";
import { dirname, join, relative } from "node:path";
import { createHash } from "node:crypto";

const ORIGIN = "https://www.kimi.com";
const DOCS_ROOT = "/code/docs";
const ALL_LANGS = ["zh", "en"] as const;
type Lang = (typeof ALL_LANGS)[number];

const UA =
  "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36";
const CONCURRENCY = 6;
const DRY = process.argv.includes("--dry");
const FORCE = process.argv.includes("--force");
const TODAY = new Date().toLocaleDateString("sv-SE"); // YYYY-MM-DD，本地时区

const langArg = process.argv.find((a) => a.startsWith("--lang="));
const LANGS: Lang[] = langArg
  ? (langArg.slice("--lang=".length).split(",").filter((x): x is Lang => (ALL_LANGS as readonly string[]).includes(x)))
  : [...ALL_LANGS];

const OUT = join(import.meta.dir, "..", "upstream-docs");
const STATE_FILE = join(OUT, ".sync-state.json");

type Page = {
  lang: Lang;
  slug: string;
  title: string;
  menu: string[];
  path: string;
  unlisted?: boolean;
};
type State = { pages: Record<string, { path: string; hash: string; title: string }> };

// ---------- 分区与子目录的中英文名 ----------

const SECTIONS: Record<Lang, Record<string, string>> = {
  zh: {
    "kimi-code": "Kimi Code",
    "kimi-code-desktop": "Kimi Code Desktop",
    "kimi-code-cli": "Kimi Code CLI",
    "kimi-code-for-vscode": "Kimi Code for VS Code",
    "third-party-tools": "在更多第三方工具中使用",
  },
  en: {
    "kimi-code": "Kimi Code",
    "kimi-code-desktop": "Kimi Code Desktop",
    "kimi-code-cli": "Kimi Code CLI",
    "kimi-code-for-vscode": "Kimi Code for VS Code",
    "third-party-tools": "Third-Party Tools",
  },
};

const SUBDIRS: Record<Lang, Record<string, string>> = {
  zh: {
    guides: "指南",
    configuration: "配置",
    customization: "定制化与集成",
    reference: "参考手册",
  },
  en: {
    guides: "Guides",
    configuration: "Configuration",
    customization: "Customization and Integrations",
    reference: "Reference",
  },
};

// ---------- 网络 ----------

async function get(url: string, tries = 3): Promise<{ status: number; text: string; type: string }> {
  let lastErr: unknown;
  for (let i = 0; i < tries; i++) {
    try {
      const r = await fetch(url, {
        headers: { "User-Agent": UA, Accept: "text/html,application/xhtml+xml" },
        redirect: "follow",
        signal: AbortSignal.timeout(60_000),
      });
      const text = await r.text();
      if (r.status >= 500 || r.status === 429) throw new Error(`HTTP ${r.status}`);
      return { status: r.status, text, type: r.headers.get("content-type") ?? "" };
    } catch (e) {
      lastErr = e;
      await Bun.sleep(1000 * 2 ** i);
    }
  }
  throw new Error(`${url}: ${lastErr}`);
}

async function pool<T, R>(items: T[], n: number, fn: (x: T) => Promise<R>): Promise<R[]> {
  const out: R[] = new Array(items.length);
  let next = 0;
  await Promise.all(
    Array.from({ length: n }, async () => {
      while (next < items.length) {
        const i = next++;
        out[i] = await fn(items[i]);
      }
    }),
  );
  return out;
}

// ---------- 极简 HTML 解析（只覆盖 VitePress 的输出形态） ----------

type El = { tag: string; attrs: Record<string, string>; children: Node[] };
type Node = El | string;

const VOID_TAGS = new Set([
  "area", "base", "br", "col", "embed", "hr", "img", "input",
  "link", "meta", "param", "source", "track", "wbr",
]);

const ENTITIES: Record<string, string> = {
  amp: "&", lt: "<", gt: ">", quot: '"', apos: "'", nbsp: " ",
  hellip: "…", mdash: "—", ndash: "–", middot: "·", times: "×",
  rarr: "→", larr: "←", ldquo: "“", rdquo: "”", lsquo: "‘", rsquo: "’",
};

function decodeEntities(s: string): string {
  return s.replace(/&(#[xX]?[0-9a-fA-F]+|[a-zA-Z]+);/g, (all, e: string) => {
    if (e.startsWith("#x") || e.startsWith("#X")) return String.fromCodePoint(parseInt(e.slice(2), 16));
    if (e.startsWith("#")) return String.fromCodePoint(parseInt(e.slice(1), 10));
    return ENTITIES[e] ?? all;
  });
}

function findTagEnd(html: string, from: number): number {
  let quote: string | null = null;
  for (let i = from; i < html.length; i++) {
    const c = html[i];
    if (quote) {
      if (c === quote) quote = null;
    } else if (c === '"' || c === "'") {
      quote = c;
    } else if (c === ">") {
      return i;
    }
  }
  return -1;
}

function parseAttrs(raw: string): Record<string, string> {
  const attrs: Record<string, string> = {};
  const re = /([^\s=/>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>]+)))?/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(raw))) {
    attrs[m[1].toLowerCase()] = decodeEntities(m[2] ?? m[3] ?? m[4] ?? "");
  }
  return attrs;
}

function parseHtml(html: string): Node[] {
  const root: El = { tag: "#root", attrs: {}, children: [] };
  const stack: El[] = [root];
  let i = 0;
  while (i < html.length) {
    const lt = html.indexOf("<", i);
    if (lt < 0) {
      if (i < html.length) stack[stack.length - 1].children.push(html.slice(i));
      break;
    }
    if (lt > i) stack[stack.length - 1].children.push(html.slice(i, lt));
    if (html.startsWith("<!--", lt)) {
      const end = html.indexOf("-->", lt);
      i = end < 0 ? html.length : end + 3;
      continue;
    }
    if (html.startsWith("<!", lt) || html.startsWith("<?", lt)) {
      const end = findTagEnd(html, lt);
      i = end < 0 ? html.length : end + 1;
      continue;
    }
    const gt = findTagEnd(html, lt);
    if (gt < 0) {
      stack[stack.length - 1].children.push(html.slice(lt));
      break;
    }
    const raw = html.slice(lt + 1, gt);
    i = gt + 1;
    if (raw.startsWith("/")) {
      const name = raw.slice(1).trim().toLowerCase();
      for (let k = stack.length - 1; k > 0; k--) {
        if (stack[k].tag === name) {
          stack.length = k;
          break;
        }
      }
      continue;
    }
    const selfClose = raw.endsWith("/");
    const body = selfClose ? raw.slice(0, -1) : raw;
    const nameMatch = body.match(/^([a-zA-Z][^\s/>]*)/);
    if (!nameMatch) continue;
    const tag = nameMatch[1].toLowerCase();
    const el: El = { tag, attrs: parseAttrs(body.slice(nameMatch[0].length)), children: [] };
    stack[stack.length - 1].children.push(el);
    if (!selfClose && !VOID_TAGS.has(tag)) stack.push(el);
  }
  return root.children;
}

function findEl(nodes: Node[], pred: (e: El) => boolean): El | null {
  for (const n of nodes) {
    if (typeof n === "string") continue;
    if (pred(n)) return n;
    const hit = findEl(n.children, pred);
    if (hit) return hit;
  }
  return null;
}

function collectEls(nodes: Node[], pred: (e: El) => boolean, out: El[] = []): El[] {
  for (const n of nodes) {
    if (typeof n === "string") continue;
    if (pred(n)) out.push(n);
    collectEls(n.children, pred, out);
  }
  return out;
}

function textOf(node: Node): string {
  if (typeof node === "string") return decodeEntities(node);
  if (node.tag === "br") return "\n";
  return node.children.map(textOf).join("");
}

/** 折叠空白：连续空白变单空格（代码块单独处理，不走这里） */
const collapse = (s: string) => s.replace(/[ \t\r\n\f]+/g, " ");

// ---------- 正文抽取 ----------

function extractDoc(html: string): { title: string; body: El } {
  const tree = parseHtml(html);
  const main = findEl(tree, (e) => e.tag === "main" && hasClass(e, "main"));
  if (!main) throw new Error("找不到 <main class=\"main\"> —— 站点结构可能变了");
  const doc = findEl(main.children, (e) => hasClass(e, "vp-doc"));
  if (!doc) throw new Error("找不到 <div class=\"vp-doc\"> —— 站点结构可能变了");
  const body = doc.children.find((c): c is El => typeof c !== "string" && c.tag === "div") ?? doc;
  const h1 = findEl(body.children, (e) => e.tag === "h1");
  const title = h1 ? collapse(textOf(h1)).replace(/\u200b/g, "").trim() : "Untitled";
  return { title, body };
}

const hasClass = (e: El, cls: string) => (e.attrs.class ?? "").split(/\s+/).includes(cls);

// ---------- HTML → Markdown ----------

type Ctx = { page: Page; bySlug: Map<string, Page> };

const SKIP_CLASSES = new Set(["header-anchor", "copy", "lang", "visually-hidden", "vp-code-copy"]);
const SKIP_TAGS = new Set(["script", "style", "button", "input", "svg", "template"]);

function shouldSkip(el: El): boolean {
  if (SKIP_TAGS.has(el.tag)) return true;
  const cls = (el.attrs.class ?? "").split(/\s+/);
  return cls.some((c) => SKIP_CLASSES.has(c));
}

const absUrl = (src: string) => (src.startsWith("/") ? ORIGIN + src : src);

/** 站内链接 → 本地相对路径；不在镜像里的保留绝对 URL */
function rewriteHref(href: string, ctx: Ctx): string {
  if (/^(https?:|mailto:|tel:|#)/.test(href)) return href;
  const m = href.match(/^\/code\/docs\/(en\/)?([^#?]*?)(\.html)?(#.*)?$/);
  if (!m) return absUrl(href);
  const linkLang: Lang = m[1] ? "en" : "zh";
  let slug = (m[2] ?? "").replace(/\/+$/, "");
  if (!slug) slug = "index";
  const hash = m[4] ?? "";
  const target = ctx.bySlug.get(`${ctx.page.lang}/${slug}`) ?? ctx.bySlug.get(`${linkLang}/${slug}`);
  if (!target) return absUrl(href);
  const rel = relative(dirname(ctx.page.path), target.path) || target.path.split("/").pop()!;
  return rel.replace(/ /g, "%20") + hash;
}

function codeLang(el: El): string {
  const cls = el.attrs.class ?? "";
  const m = cls.match(/\blanguage-([\w+#.-]*)/);
  return m?.[1] ?? "";
}

function codeText(el: El): string {
  const pre = findEl(el.children, (e) => e.tag === "pre") ?? el;
  const lines = collectEls(pre.children, (e) => hasClass(e, "line"));
  if (lines.length) return lines.map((l) => textOf(l).replace(/\n$/, "")).join("\n");
  const code = findEl(pre.children, (e) => e.tag === "code");
  return textOf(code ?? pre).replace(/^\n+|\n+$/g, "");
}

function renderCodeBlock(el: El): string {
  const lang = codeLang(el) || codeLang(findEl(el.children, (e) => e.tag === "pre") ?? el);
  const code = codeText(el).replace(/\n+$/, "");
  return "```" + lang + "\n" + code + "\n```";
}

function renderCodeGroup(el: El): string {
  const labels = collectEls(el.children, (e) => e.tag === "label").map((l) =>
    collapse(textOf(l)).trim(),
  );
  const blocks = collectEls(el.children, (e) => e.tag === "div" && Boolean(codeLang(e)));
  if (!blocks.length) return "";
  if (blocks.length === 1) return renderCodeBlock(blocks[0]);
  return blocks
    .map((b, i) => `**${labels[i] ?? `第 ${i + 1} 种方式`}**\n\n${renderCodeBlock(b)}`)
    .join("\n\n");
}

const CALLOUTS: Record<string, string> = {
  tip: "TIP",
  info: "NOTE",
  note: "NOTE",
  warning: "WARNING",
  danger: "CAUTION",
  details: "NOTE",
};

function renderCustomBlock(el: El, ctx: Ctx): string {
  const kind = Object.keys(CALLOUTS).find((k) => hasClass(el, k)) ?? "note";
  const titleEl = findEl(el.children, (e) => hasClass(e, "custom-block-title"));
  const title = titleEl ? collapse(textOf(titleEl)).replace(/\u200b/g, "").trim() : "";
  const rest = el.children.filter((c) => c !== titleEl);
  const inner = renderBlocks(rest, ctx).trim();
  const head = `> [!${CALLOUTS[kind]}]${title ? " " + title : ""}`;
  const body = inner
    ? "\n" +
      inner
        .split("\n")
        .map((l) => (l ? `> ${l}` : ">"))
        .join("\n")
    : "";
  return head + body;
}

function renderTable(el: El, ctx: Ctx): string {
  const rows = collectEls(el.children, (e) => e.tag === "tr");
  if (!rows.length) return "";
  const cells = (tr: El) =>
    tr.children
      .filter((c): c is El => typeof c !== "string" && (c.tag === "th" || c.tag === "td"))
      .map((c) => renderInline(c.children, ctx).replace(/\|/g, "\\|").replace(/\n/g, " ").trim());
  const head = cells(rows[0]);
  const width = Math.max(1, head.length, ...rows.map((r) => cells(r).length));
  const pad = (xs: string[]) => [...xs, ...Array(Math.max(0, width - xs.length)).fill("")];
  const lines = [
    `| ${pad(head).join(" | ")} |`,
    `| ${Array(width).fill("---").join(" | ")} |`,
    ...rows.slice(1).map((r) => `| ${pad(cells(r)).join(" | ")} |`),
  ];
  return lines.join("\n");
}

function renderQuote(el: El, ctx: Ctx): string {
  const inner = renderBlocks(el.children, ctx).trim();
  return inner
    .split("\n")
    .map((l) => (l ? `> ${l}` : ">"))
    .join("\n");
}

function renderList(el: El, ctx: Ctx, depth: number): string {
  const ordered = el.tag === "ol";
  const items = el.children.filter((c): c is El => typeof c !== "string" && c.tag === "li");
  return items
    .map((li, idx) => {
      const marker = ordered ? `${idx + 1}. ` : "- ";
      const content = renderListItem(li, ctx, depth);
      const indented = content.split("\n").join(`\n${"  ".repeat(depth + 1)}`);
      return `${"  ".repeat(depth)}${marker}${indented}`;
    })
    .join("\n");
}

function renderListItem(li: El, ctx: Ctx, depth: number): string {
  const parts: string[] = [];
  let inline = "";
  const flush = () => {
    const t = inline.trim();
    if (t) parts.push(t);
    inline = "";
  };
  for (const child of li.children) {
    if (typeof child === "string") {
      inline += collapse(decodeEntities(child));
      continue;
    }
    if (child.tag === "ul" || child.tag === "ol") {
      flush();
      parts.push("\n" + renderList(child, ctx, depth + 1));
      continue;
    }
    if (child.tag === "div" && hasClass(child, "custom-block")) {
      flush();
      parts.push("\n" + renderCustomBlock(child, ctx));
      continue;
    }
    if (child.tag === "p") {
      flush();
      const t = renderInline(child.children, ctx).trim();
      if (t) parts.push(t);
      continue;
    }
    if (child.tag === "pre" || (child.tag === "div" && codeLang(child))) {
      flush();
      parts.push("\n" + renderCodeBlock(child));
      continue;
    }
    inline += renderInlineNode(child, ctx);
  }
  flush();
  return parts.join("\n\n").replace(/\n{3,}/g, "\n\n").trim();
}

function renderBlocks(nodes: Node[], ctx: Ctx): string {
  const out: string[] = [];
  for (const n of nodes) {
    if (typeof n === "string") {
      const t = collapse(decodeEntities(n)).trim();
      if (t) out.push(t);
      continue;
    }
    const s = renderBlockNode(n, ctx);
    if (s && s.trim()) out.push(s.replace(/\n{3,}/g, "\n\n").trim());
  }
  return out.join("\n\n");
}

function renderBlockNode(el: El, ctx: Ctx): string {
  if (shouldSkip(el)) return "";
  const h = el.tag.match(/^h([1-6])$/);
  if (h) {
    const text = renderInline(el.children, ctx).replace(/\u200b/g, "").trim();
    return `${"#".repeat(Number(h[1]))} ${text}`;
  }
  switch (el.tag) {
    case "p":
      return renderInline(el.children, ctx).trim();
    case "ul":
    case "ol":
      return renderList(el, ctx, 0);
    case "pre":
      return renderCodeBlock(el);
    case "table":
      return renderTable(el, ctx);
    case "blockquote":
      return renderQuote(el, ctx);
    case "hr":
      return "---";
    case "div": {
      if (hasClass(el, "vp-code-group")) return renderCodeGroup(el);
      if (hasClass(el, "custom-block")) return renderCustomBlock(el, ctx);
      if (codeLang(el)) return renderCodeBlock(el);
      return renderBlocks(el.children, ctx);
    }
    default:
      return renderInlineNode(el, ctx).trim();
  }
}

function renderInline(nodes: Node[], ctx: Ctx): string {
  return nodes.map((n) => renderInlineNode(n, ctx)).join("");
}

function renderInlineNode(n: Node, ctx: Ctx): string {
  if (typeof n === "string") return collapse(decodeEntities(n));
  if (shouldSkip(n)) return "";
  switch (n.tag) {
    case "br":
      return "\n";
    case "strong":
    case "b": {
      const t = renderInline(n.children, ctx).trim();
      return t ? `**${t}**` : "";
    }
    case "em":
    case "i": {
      const t = renderInline(n.children, ctx).trim();
      return t ? `*${t}*` : "";
    }
    case "del":
    case "s": {
      const t = renderInline(n.children, ctx).trim();
      return t ? `~~${t}~~` : "";
    }
    case "code": {
      const t = textOf(n).trim();
      return t ? (t.includes("`") ? "`` " + t + " ``" : "`" + t + "`") : "";
    }
    case "a": {
      const href = n.attrs.href ?? "";
      const text = renderInline(n.children, ctx).trim();
      if (!href) return text;
      if (href.startsWith("#")) return text || href;
      const label = text || href;
      return `[${label}](${rewriteHref(href, ctx)})`;
    }
    case "img": {
      const src = n.attrs.src ?? "";
      const alt = n.attrs.alt ?? "";
      return src ? `![${alt}](${absUrl(src)})` : "";
    }
    default:
      return renderInline(n.children, ctx);
  }
}

// ---------- frontmatter ----------

const yamlStr = (s: string) => JSON.stringify(s); // JSON 字符串是合法的 YAML 双引号字符串

function frontmatter(page: Page): string {
  return [
    "---",
    "status: mirror",
    "era: timeless",
    `last_verified: ${TODAY}`,
    `title: ${yamlStr(page.title)}`,
    `lang: ${page.lang}`,
    `menu: ${yamlStr(page.menu.join(" / "))}`,
    `source: ${pageUrl(page)}`,
    "---",
    "",
  ].join("\n");
}

const sha = (s: string) => createHash("sha256").update(s).digest("hex").slice(0, 16);

// ---------- 页面清单 ----------

const SECTION_ORDER = ["kimi-code", "kimi-code-desktop", "kimi-code-cli", "kimi-code-for-vscode", "third-party-tools", "_unlisted"];
const UNLISTED_LABEL: Record<Lang, string> = { zh: "菜单外的页", en: "Unlisted" };

function pageUrl(page: Pick<Page, "lang" | "slug">): string {
  const base = page.lang === "en" ? `${DOCS_ROOT}/en` : DOCS_ROOT;
  return `${ORIGIN}${base}/${page.slug === "index" ? "" : `${page.slug}.html`}`;
}

/** `/code/docs/...` 或 `/code/docs/en/...` → 语言内 slug；不是本文档站的链接返回 null */
function toSlug(href: string, lang: Lang): string | null {
  let p = href.split("#")[0].split("?")[0];
  if (lang === "en") {
    if (!p.startsWith(`${DOCS_ROOT}/en/`)) return null;
    p = p.slice(`${DOCS_ROOT}/en/`.length);
  } else {
    if (p.startsWith(`${DOCS_ROOT}/en/`)) return null;
    if (!p.startsWith(`${DOCS_ROOT}/`)) return null;
    p = p.slice(`${DOCS_ROOT}/`.length);
  }
  p = p.replace(/\.html$/, "").replace(/\/+$/, "");
  return p || "index";
}

function discoverLinks(html: string, lang: Lang): string[] {
  const seen = new Set<string>();
  for (const m of html.matchAll(/href="(\/code\/docs\/[^"]*)"/g)) {
    const href = m[1];
    if (href.startsWith(`${DOCS_ROOT}/assets/`) || href.includes("vp-icons")) continue;
    const slug = toSlug(href, lang);
    if (slug) seen.add(slug);
  }
  return [...seen];
}

function menuOf(slug: string, lang: Lang): string[] {
  if (slug === "index") return [SECTIONS[lang]["kimi-code"], lang === "zh" ? "产品概览" : "Product Overview"];
  const parts = slug.split("/");
  const menu = [SECTIONS[lang][parts[0]] ?? parts[0]];
  for (let i = 1; i < parts.length - 1; i++) menu.push(SUBDIRS[lang][parts[i]] ?? parts[i]);
  return menu;
}

const outPath = (lang: Lang, slug: string) => `${lang}/${slug}.md`;

// ---------- 落盘 ----------

function write(path: string, content: string) {
  if (DRY) return;
  mkdirSync(dirname(path), { recursive: true });
  writeFileSync(path, content);
}

function pruneEmptyDirs(dir: string) {
  if (!existsSync(dir)) return;
  for (const e of readdirSync(dir, { withFileTypes: true })) {
    if (e.isDirectory()) pruneEmptyDirs(join(dir, e.name));
  }
  if (dir !== OUT && readdirSync(dir).length === 0) rmSync(dir, { recursive: true });
}

// ---------- 主流程 ----------

async function main() {
  const t0 = Date.now();
  const prev: State = existsSync(STATE_FILE) ? JSON.parse(readFileSync(STATE_FILE, "utf8")) : { pages: {} };

  console.log(`① 发现页面清单（${LANGS.join(" + ")}）...`);
  const pages: Page[] = [];
  for (const lang of LANGS) {
    const entry = pageUrl({ lang, slug: "index" });
    const { status, text } = await get(entry);
    if (status !== 200) throw new Error(`抓入口页 ${entry} 失败：HTTP ${status}`);
    const slugs = discoverLinks(text, lang);
    if (!slugs.length) throw new Error(`入口页 ${entry} 里没解析出任何站内链接 —— 站点结构可能变了`);
    for (const slug of slugs) {
      pages.push({ lang, slug, title: "", menu: menuOf(slug, lang), path: outPath(lang, slug) });
    }
    console.log(`   ${lang}: ${slugs.length} 页`);
  }

  const prevCount = Object.keys(prev.pages).length;
  if (!FORCE && prevCount > 0 && pages.length < prevCount * 0.8) {
    console.error(`✗ 本次只拿到 ${pages.length} 页，上次 ${prevCount} 页 —— 站点结构可能变了，已中止（确认无误用 --force）`);
    process.exit(1);
  }

  const bySlug = new Map(pages.map((p) => [`${p.lang}/${p.slug}`, p]));

  console.log(`② 下载正文并转 Markdown（并发 ${CONCURRENCY}）...`);
  const failed: string[] = [];
  const added: string[] = [];
  const updated: string[] = [];
  const moved: string[] = [];
  const discovered = new Set<string>();
  let unchanged = 0;
  const next: State = { pages: {} };

  const syncPage = async (page: Page) => {
    const key = `${page.lang}/${page.slug}`;
    let r: Awaited<ReturnType<typeof get>>;
    try {
      r = await get(pageUrl(page));
    } catch (e) {
      failed.push(`${key}: ${e}`);
      return;
    }
    if (r.status !== 200) {
      failed.push(`${key}: HTTP ${r.status}`);
      return;
    }
    let doc: ReturnType<typeof extractDoc>;
    try {
      doc = extractDoc(r.text);
    } catch (e) {
      failed.push(`${key}: ${(e as Error).message}`);
      return;
    }
    page.title = doc.title;
    for (const a of collectEls(doc.body.children, (e) => e.tag === "a")) {
      const slug = toSlug(a.attrs.href ?? "", page.lang);
      if (slug) discovered.add(`${page.lang}/${slug}`);
    }
    const body = renderBlocks(doc.body.children, { page, bySlug }).trimEnd() + "\n";
    const hash = sha(body);
    const old = prev.pages[key];
    const abs = join(OUT, page.path);
    next.pages[key] = { path: page.path, hash, title: page.title };

    if (old && old.hash === hash && old.path === page.path && existsSync(abs)) {
      unchanged++;
      // 正文未变，但本次抓取已与线上比对过：刷新 last_verified，让镜像整体截面日期一致
      const cur = readFileSync(abs, "utf8");
      const relabeled = cur.replace(/^last_verified: .*$/m, `last_verified: ${TODAY}`);
      if (relabeled !== cur) write(abs, relabeled);
      return;
    }
    if (old && old.path !== page.path && existsSync(join(OUT, old.path)) && !DRY) rmSync(join(OUT, old.path));
    (old ? (old.path !== page.path ? moved : updated) : added).push(page.path);
    write(abs, frontmatter(page) + "\n" + body);
  };

  await pool(pages, CONCURRENCY, syncPage);

  // 正文里发现、但没挂进侧边栏的页（参考脚本的 _unlisted 逻辑）
  const extras: Page[] = [...discovered]
    .filter((k) => !bySlug.has(k))
    .map((k) => {
      const slash = k.indexOf("/");
      const lang = k.slice(0, slash) as Lang;
      const slug = k.slice(slash + 1);
      return {
        lang,
        slug,
        title: "",
        menu: [UNLISTED_LABEL[lang]],
        path: `${lang}/_unlisted/${slug}.md`,
        unlisted: true,
      };
    });
  if (extras.length) {
    console.log(`   正文里另有 ${extras.length} 页未挂侧边栏，补抓 ...`);
    for (const p of extras) bySlug.set(`${p.lang}/${p.slug}`, p);
    await pool(extras, CONCURRENCY, syncPage);
  }

  // 下载失败的页保留上次的记录，不当作删除
  for (const f of failed) {
    const key = f.split(":")[0];
    if (prev.pages[key]) next.pages[key] = prev.pages[key];
  }

  // 上游已移除的页 → _removed/
  const removed: string[] = [];
  for (const [key, old] of Object.entries(prev.pages)) {
    if (next.pages[key]) continue;
    removed.push(old.path);
    const src = join(OUT, old.path);
    if (!DRY && existsSync(src)) {
      const dst = join(OUT, "_removed", old.path);
      mkdirSync(dirname(dst), { recursive: true });
      renameSync(src, dst);
    }
  }

  const all = [...pages, ...extras].filter((p) => next.pages[`${p.lang}/${p.slug}`]);
  write(join(OUT, "README.md"), renderIndex(all));
  write(STATE_FILE, JSON.stringify(next, null, 1) + "\n");
  if (!DRY) pruneEmptyDirs(OUT);

  const sec = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(
    `\n${DRY ? "[dry] " : ""}完成（${sec}s）：新增 ${added.length} · 更新 ${updated.length} · 移动 ${moved.length} · 移除 ${removed.length} · 未变 ${unchanged} · 失败 ${failed.length}`,
  );
  const show = (label: string, xs: string[]) =>
    xs.length && console.log(`\n${label}:\n` + xs.sort().map((x) => `  ${x}`).join("\n"));
  const firstRun = prevCount === 0;
  if (!firstRun) {
    show("新增", added);
    show("更新", updated);
    show("移动", moved);
  }
  show("移除（已移到 _removed/）", removed);
  show("失败", failed);
  if (failed.length) process.exit(2);
}

function renderIndex(pages: Page[]): string {
  const order = (p: Page) => {
    const first = p.slug.split("/")[0];
    const idx = SECTION_ORDER.indexOf(first);
    return (idx < 0 ? SECTION_ORDER.length : idx) * 10_000 + (p.slug === "index" ? 0 : 1);
  };
  const lines = [
    "---",
    "status: mirror",
    "era: timeless",
    `last_verified: ${TODAY}`,
    "---",
    "",
    "# Kimi Code 官方文档（镜像）",
    "",
    `> 来源 ${ORIGIN}${DOCS_ROOT}/ ，由 \`bun run scripts/sync-kimi-code-docs.ts\` 生成，**不要手改**（下次同步会覆盖）。`,
    `> 共 ${pages.length} 页，最后同步 ${TODAY}。脚本：\`../scripts/sync-kimi-code-docs.ts\`。`,
    "",
  ];
  for (const lang of LANGS) {
    const group = pages.filter((p) => p.lang === lang).sort((a, b) => order(a) - order(b) || a.path.localeCompare(b.path));
    if (!group.length) continue;
    lines.push("", `## ${lang === "zh" ? "简体中文" : "English"}`, "");
    let last: string[] = [];
    for (const p of group) {
      let k = 0;
      while (k < p.menu.length && p.menu[k] === last[k]) k++;
      for (let d = k; d < p.menu.length; d++) {
        lines.push("", `${"#".repeat(Math.min(d + 3, 6))} ${p.menu[d]}`, "");
      }
      last = p.menu;
      lines.push(`- [${p.title || p.slug}](${p.path.replace(/ /g, "%20")})`);
    }
  }
  return lines.join("\n").replace(/\n{3,}/g, "\n\n") + "\n";
}

main().catch((e) => {
  console.error("✗", e?.message ?? e);
  process.exit(1);
});
