# Kimi Code 源码解析

> 本项目是「[Coding Agent 源码解析研究大纲](../_outline/README.md)」的落地对象之一。本目录只放 Kimi Code 的具体研究成果；研究框架与形态的**分类框架**不在本目录（见 [`../_outline/形态/`](../_outline/形态/) 与顶层 [README](../README.md)）。
>
> **先读 [`00-基线.md`](00-基线.md)**——全部章节的基线、规则、闸门进度与不可得项都登记在那里。跨章引用数字前必须核对其中的截面表。
>
> **当前代码基线：`173c0c05`（2026-12-08，本地 tag `research/2026-12-08`）**。01 / 02 / 03 三章及文档镜像均已于该日统一换代并重测 / 重抓。
>
> **生态截面另计：2026-12-09**（issue / PR / review / 评论），落盘在 `attachment/github-metrics/2026-12-09/`。它与代码 sha 不绑定，引用时各自标注日期。

---

## 目录约定

本目录采用**一章一文件、章内节块**的结构：

```
kimi-code/
├── 00-基线.md                # 基线、闸门判定、不可得项（全目录共用的唯一登记处）
├── README.md                 # 本文件：章节规模、目录与索引
├── NN-章名.md                # 一章一个文件，章号与大纲一级标题对齐；导言 + 覆盖声明 + 结论摘要 + 闸门聚合 + 各节正文
└── attachment/               # 附件：脚本、官方文档镜像、GitHub 生态截面（不是结论）
```

工具与原始材料收在 [`attachment/`](attachment/)：只服务本项目，不混入正文成果。

四条硬规则：

1. **编号即大纲锚点**。章号、节号一律取大纲的序号；章内节标题用大纲标题原文。大纲调整节序时，本目录同步重排节号并更新章文件的覆盖声明。
2. **缺号即未研究**。章内节号出现空缺（如只写第 2、6 节），表示该节尚未研究，不写空节——见章文件的覆盖声明。
3. **章文件必须写覆盖声明**：对应大纲章、已覆盖与未覆盖的节、节号 ↔ 二级标题的映射（01–03 均为章首单行声明）。缺这一块视为该章未交付。
4. **成果与支承资产分离**：成果（`NN-*.md`）可改写、有结论；原始材料（`attachment/upstream-docs/`）只读、带同步日期；工具（`attachment/scripts/`）只做复现，不含结论。三者不混放。

---

## 章节规模

大纲共 **14 章 / 108 节 / 750 条待研究 / 113 个闸门**。各章规模：

| 章 | 节 | 待研究 |
|---|---|---|
| 01 整体概况 | 6 | 28 |
| 02 代码仓库分析 | 6 | 47 |
| 03 代码规模分析 | 7 | 36 |
| 04 本地开发与运行 | 7 | 39 |
| 05 启动与引导 | 9 | 58 |
| 06 多模型适配 | 10 | 61 |
| 07 智能体循环和状态机 | 3 | 33 |
| 08 上下文工程 | 5 | 89 |
| 09 工具 | 5 | 63 |
| 10 持久化与恢复 | 10 | 59 |
| 11 记忆 | 13 | 76 |
| 12 多代理协作 | 9 | 47 |
| 13 权限 | 8 | 56 |
| 14 可观测性 | 10 | 58 |

> 各章交付状态、闸门逐条判定、不成立条目与合计进度见 [`00-基线.md`](00-基线.md) §四；本表只列大纲规模，不重复登记进度。

---

## 章节目录

- **[01-整体概况.md](01-整体概况.md)** —— 六节全覆盖：公开范围与证据边界、三个分发形态与四个使用面、接入面与凭证共享、自研/外部边界、单代快速演进、文档同源与偏差抽样
- **[02-代码仓库分析.md](02-代码仓库分析.md)** —— 六节全覆盖：来源与基线、完整性与产物对应、仓库结构与分层声明、技术栈约束、分支与发布、历史与治理；含 issue / PR / review 的量化（2026-12-09 生态截面）
- **[03-代码规模分析.md](03-代码规模分析.md)** —— 七节全覆盖：三层统计口径、总体规模、模块与形态分布、测试投入、复杂度排名、跨项目可比口径、局限

---

## 与大纲的章节差异

大纲的一级标题与本目录的章号是**一一对应**的，不存在自建章节。若发现某类内容在大纲里没有位置，先判断它属于以下哪一种，再决定落点：

- **框架层缺失** → 补大纲（在 `../_outline/章节/` 新增章并在 README 索引登记），不在此另开章
- **形态特有机制** → 写进最相关的章；跨项目对照时用 `../_outline/形态/` 的类别作为提问框架，形态的盘点与计数仍留在对应章
- **跨章专题** → 章节文档只留本域机制结论，综合结论写进本项目 `topics/<topic>.md`，按 `../_outline/专题/` 的分工表引用章节，不复制章节问题
- **本项目独有的事实** → 写进最相关的那一节，并在该节标注「大纲无对应条目」

---

## 工具链

均在 `attachment/scripts/` 下，供复现、校验与同步使用：

- `sync-kimi-code-docs.py` —— 把官方文档站同步到 `upstream-docs/`，按产品分区落盘（增量）
- `loc-stats.py` —— 代码规模统计，L1 / L2 / 全仓三层口径，跨样本同一把尺子
- `module-complexity.py` —— 模块复杂度分析（近似圈复杂度、单函数规模、坑点注释、测试比）
- `reproduce-all.py` —— 一键复现 03 章的全部数字
- `sync-github-metrics.py` —— 抓取 issue / PR / review / 关联 / 评论并落盘为生态截面；`--from-dump` 可离线重算指标
- `check-baseline.py` —— 校验基线行、sha、文档镜像截面日期与生态截面落盘（**新增章节后必须跑通再提交**）

调用约定（全部脚本为 Python 3、仅用标准库，统一 `#!/usr/bin/env python3` 且均已设可执行位；一律显式用解释器调用）：

```bash
python3 attachment/scripts/loc-stats.py <repo> ts apps packages
python3 attachment/scripts/module-complexity.py <repo> --top 25
python3 attachment/scripts/reproduce-all.py <repo>
python3 attachment/scripts/check-baseline.py
(cd attachment && python3 scripts/sync-kimi-code-docs.py)
(cd attachment && python3 scripts/sync-github-metrics.py --from-dump github-metrics/2026-12-09)
```

这些脚本无第三方依赖：全部只用 Python 标准库，不需要 `package.json` 或 `node_modules`，也不需要 bun / node。

---

## 外部材料

`attachment/upstream-docs/` 是官方文档站的镜像，共 112 页（中英两套），2026-12-08 同步。**只读，不手改**——由 `attachment/scripts/sync-kimi-code-docs.py` 生成，下次同步会覆盖。镜像的分区结构与来源见 [`attachment/upstream-docs/README.md`](attachment/upstream-docs/README.md)。

`attachment/github-metrics/` 是 GitHub 生态数据的落盘截面，按查询日分目录（当前 `2026-12-09/`），含 `meta.json`、`issues.jsonl`、`pulls.jsonl`、`bodies.jsonl.gz`、`comments.jsonl.gz`、`reviews.jsonl.gz`、`metrics.json`。**只读，不手改**——由 `sync-github-metrics.py` 生成；数字一律从 `metrics.json` 取，口径见 [`02-代码仓库分析.md`](02-代码仓库分析.md) 的「统计口径：生态截面」。
