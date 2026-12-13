# 线上文档镜像

线上 OpenCode 文档站（`https://opencode.ai/docs/`）的按日截面。**截面不可变**：只读、不手改；由 [`../scripts/sync-open-code-docs.py`](../scripts/sync-open-code-docs.py) 生成，每次完整抓取，旧截面保留。

## 截面

| 日期 | 语言 | URL 数 | `.md` 页数 | 索引 | 落盘 |
|---|---|---|---|---|---|
| `2026-12-14` | `en` + 17 | 1,148 | 1,147 | `sitemap.xml` + `llms.txt` | [`2026-12-14/`](2026-12-14/) |

- 英文 77 个 URL：76 个有 `.md` 孪生，1 个是站点生成页 `build/api`（无 mdx，`.md` 返回 404）。
- 其余 17 个语言前缀各 63 个 URL，均有 `.md`。
- 逐页 URL、locale、HTTP 状态、字节数、sha256 见 [`2026-12-14/manifest.json`](2026-12-14/manifest.json)。

## 结构

```text
upstream-docs/<YYYY-MM-DD>/
├── sitemap.xml          # 页面清单原文
├── llms.txt             # 英文目录索引原文
├── manifest.json        # URL、locale、HTTP 状态、字节数、sha256、抓取时间
├── docs.md              # 英文首页 /docs/
├── docs/**/*.md         # 英文页
└── <lang>/docs/**/*.md  # 其它语言：zh zht ko de es fr it da ja pl ru uk ar no br th tr
```

URL → 文件：去掉 `https://opencode.ai/` 与末尾 `/`，追加 `.md`。例如 `https://opencode.ai/docs/agents/` → `docs/agents.md`，`https://opencode.ai/zh/docs/config/` → `zh/docs/config.md`。

每个 `.md` 前置 front matter：

```yaml
---
url: https://opencode.ai/docs/agents/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:44:12+08:00
last_verified: 2026-12-14
source_sha256: 51512ce6c27cf3afd6d17e58d9f69e736a7ff78d89b41e4a806e7c76878b54f6
---
```

正文是站点 `.md` 孪生的原样字节。`source_sha256` 与 manifest 的 `sha256` 可用于离线校验正文未被改写；`last_verified` 不得早于代码快照日期。

## 语料构成（2026-12-14，英文 77 URL）

| 分区 | 页数 | 内容 |
|---|---|---|
| `console/` | 27 | 托管 Console：推理、预算、成员、SCIM、SSO、harnesses、API |
| `build/` | 15 | 插件、SDK、client、effect、server API（含生成页 `build/api`） |
| `cli/` | 10 | CLI 入口、TUI、settings、web、providers、commands、ACP、theme、plugins、keybinds |
| 顶层单页 | 24 | config、agents、models、providers、permissions、policies、tools、MCP、skills 等 |
| 首页 | 1 | `/docs/` |

17 个语言前缀各 63 页；英文比它们多出的 14 页：`console/api` 5 页、`console/` 3 页、`build/` 2 页（含生成页 `build/api`）、`policies`/`skills`/`troubleshooting` 3 页、首页 1 页。

## 再生

```bash
cd attachment
python3 scripts/sync-open-code-docs.py --date 2026-12-14               # 新截面
python3 scripts/sync-open-code-docs.py --date 2026-12-14 --resume      # 补缺页，不重抓已有页
python3 scripts/sync-open-code-docs.py --date 2026-12-14 --lang en     # 只抓英文
```

规则：

- **换日期不覆盖**：同日目录已存在时默认拒绝；`--resume` 只补缺页，`--force` 才重写。
- 抓取后必须更新 [`00-基线.md`](../../00-基线.md) §二 的落盘日期、页数与索引 sha，并跑 `python3 scripts/check-baseline.py`。
- 引用一律写显式日期路径（`upstream-docs/2026-12-14/docs/...`），不建 `latest` 指针或语言别名。
- 页面数骤降（sitemap < 500 条）或正文不是 `text/markdown` 时中止；并发抓取遇 SSL/5xx 已落盘页可用 `--resume` 补齐。

## 已知特征

- 站点是渲染产物：`.md` 孪生与仓内 mdx 的差异为 frontmatter 渲染成 H1 与末尾换行，正文一致（2026-12-14 对 `agents`、`cli` 复核）。
- `claude-agent` 页 frontmatter `noindex: true`，不进 sitemap，因此不在镜像内；`build/api` 是站点生成的 API reference，没有 `.md`。
- 线上仍比代码快照少 3 页 `console/api/{images,videos,responses-websocket}`（2026-12-14 复核，`.md` 均 404）。
- 只镜像 Markdown 正文；图片、视频等资产仍指向远端，不落盘。
- sitemap 不含各语言首页；首页只镜像英文 `/docs/` 一份（`docs.md`）。
- 页面正文随站点更新而变化；跨日比较必须用两个日期目录，不能重抓同一目录。
