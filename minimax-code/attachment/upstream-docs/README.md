# 官方文档镜像

线上 MiniMax Code 文档站的按日截面。**截面不可变**：只读、不手改；由 `../scripts/sync-minimax-code-docs.py` 生成，每次完整抓取，旧截面保留。

## 截面

| 日期 | 语言 | 页数 | 索引 | 落盘 |
|---|---|---|---|---|
| `2026-12-14` | zh | 108 | `https://agent.minimaxi.com/docs/llms.txt` | [`2026-12-14/zh/`](2026-12-14/zh/) |
| `2026-12-14` | en | 108 | `https://agent.minimax.io/docs/llms.txt` | [`2026-12-14/en/`](2026-12-14/en/) |
| `2026-12-12` | zh | 108 | `https://agent.minimaxi.com/docs/llms.txt` | [`2026-12-12/zh/`](2026-12-12/zh/) |
| `2026-12-12` | en | 108 | `https://agent.minimax.io/docs/llms.txt` | [`2026-12-12/en/`](2026-12-12/en/) |

中英路径集合一致；各截面索引 sha256 与页数登记在 [`00-基线.md`](../../00-基线.md) §二。

`2026-12-12` → `2026-12-14`：0 增 0 删，页数与路径集合不变；每语 6 页正文变化（模型命名加入 DeepSeek V4.1 Flash、上下文窗口备注、changelog 版本号、图床命名空间轮换），明细与影响登记在 [`00-基线.md`](../../00-基线.md) §二「镜像漂移登记」。

## 结构

```
upstream-docs/<YYYY-MM-DD>/
├── manifest.json          # 两套语言的合计（页数、失败数、索引）
├── zh/
│   ├── llms.txt           # 索引原文
│   ├── manifest.json      # 逐页 title/url/path/status/bytes/sha256
│   └── <path>.md          # 页面正文，path 为 URL 中 /docs/ 之后的部分
└── en/
```

页面路径与站点一致，例如 `https://agent.minimaxi.com/docs/cli/security.md` → `2026-12-12/zh/cli/security.md`。

## 语料构成（2026-12-12 / 2026-12-14 相同，单语计数）

| 前缀 | 页数 | 内容 |
|---|---|---|
| `code/` | 42 | 桌面端产品：模式、工作区、权限、内置浏览器、Agent Team、Bunny 入口、Skills 等 |
| `miniapp/` | 21 | Mini App 规范、宿主生命周期、API 参考 |
| `techblog/` | 13 | 工程笔记与技术文章（自述材料，不是行为证据） |
| `cli/` | 12 | CLI 安装、工作流、配置、Headless、SDK、ACP、安全 |
| `extension/` | 9 | 扩展开发、Hook、API、诊断码 |
| `bunny/` | 6 | AI 管家产品说明 |
| 其它 | 5 | `community/` 2 + `changelog` / `question` / `techblog` 单页 |

## 再生

```bash
cd attachment
python3 scripts/sync-minimax-code-docs.py --date 2026-12-15          # 新截面
python3 scripts/sync-minimax-code-docs.py --date 2026-12-14 --resume # 补缺页
```

规则：

- **换日期不覆盖**：同日目录已存在时默认拒绝；`--resume` 只补缺页，`--force` 才重写。
- 抓取后必须更新 [`00-基线.md`](../../00-基线.md) §二的索引 sha、页数与落盘路径，并跑 `python3 scripts/check-baseline.py`。
- 引用一律写显式日期与语言（`upstream-docs/2026-12-12/zh/...`），不建 `latest` 指针。

## 已知特征

- 每页正文前有一段站点注入的 YAML（`agent.instructions` 指向站点搜索 API）。这是页面原文的一部分，**未删改**，引用时按「站点元数据」对待。
- 只镜像 Markdown 正文；图片、视频等资产仍指向远端（`mintcdn.com`），不落盘。
- 页面正文会随站点更新而变化；跨日比较必须用两个日期目录，不能重抓同一目录。
- 文档站是**产品文档**（Desktop 为主），只有 `cli/` 分区与仓内代码同源；桌面端与 Mini App 的宿主实现不在仓内，见基线 §一「对象边界」。
