# 02 代码仓库分析

> **对应大纲**：`../../outline/README.md` §2「代码仓库分析」（6 节 / 44 条待研究 / 19 个闸门）
> **本次覆盖**：6 节全覆盖
> **基线**：`173c0c05`（2026-12-08），见 [`../00-baseline.md`](../00-baseline.md)
>
> **大纲节 ↔ 本章文件**
>
> | 大纲节 | 本章文件 | 闸门判定 |
> |---|---|---|
> | 1 仓库来源、基线与完整性 | [`01-仓库来源基线与完整性.md`](01-仓库来源基线与完整性.md) | 5/5 成立 |
> | 2 仓库结构与组织原则 | [`02-仓库结构与组织原则.md`](02-仓库结构与组织原则.md) | 3/3 成立 |
> | 3 技术栈与工程约束 | [`03-技术栈与工程约束.md`](03-技术栈与工程约束.md) | 3/3 成立 |
> | 4 分支、版本与发布 | [`04-分支版本与发布.md`](04-分支版本与发布.md) | 3/3 成立 |
> | 5 历史与活跃度 | [`05-历史与活跃度.md`](05-历史与活跃度.md) | 1/1 成立 |
> | 6 协作与治理 | [`06-协作与治理.md`](06-协作与治理.md) | 3/4 成立（决策记录不成立） |

## 结论摘要

**这是一个「公开即完整、但历史只到 2026-05」的官方单仓 monorepo：4 个形态共用 23 个包，3 个人管着 PR 门禁，设计决策没有公开记录。**

- **来源是官方源，不是镜像也不是产物还原**，但首次提交（2026-05-22）就一次性带入 1,131 个文件 / 206,253 行——**2026-05 之前的开发历史不在仓库里**，这是本章最重要的一处完整性缺失
- **发布面很完整**：193 个 tag、两条独立发布线（CLI 与 Desktop）、npm 公开包、VS Code Marketplace、6 个桌面安装包；tag 命名把「包名 + 版本 + 时间戳 + 提交短 sha」绑在一起，产物到源码可直接锚定
- **基线可精确固定**，三章已统一到同一快照 `173c0c05`（见 `00-baseline.md` §二）
- **结构是「packages 按运行时职责 + apps 按产品形态」两级混合**，分层靠三处声明式检查脚本约束，不是靠文档；**2026-07-31 曾主动移除 L0–L7 领域分层**（640 文件 / −5,337 行），说明分层设计换过一代
- **技术栈是单语言单运行时**：TypeScript + Node ≥24.16 + pnpm 10.33，`strict` 且开了 `noUncheckedIndexedAccess`。原生代码只有 2,036 行，承担终端能力与 macOS 平台接口
- **分支模型：430 个远程分支（2026-12-08 实测），零合并提交**——全部 squash，分支拓扑不留痕。这决定了「按提交归因设计决策」在本仓不成立
- **两次大规模删注释**（2026-08-18 −22,908 行、2026-11-17 −20,404 行）+ `pnpm lint` 里的 `check-comments.mjs` 主动拒绝注释——低注释密度是**主动工程的产物，不是从来没写**
- **协作是「受限开放」**：外部只接受已批准的缺陷修复，新特性不接受；3 人 CODEOWNERS 覆盖全部关键路径；18 个 CI workflow，门禁很严
- **决策记录闸门不成立**：无 ADR / RFC 目录，设计动机只能从代码与提交反推

## 本章最重要的三个事实（后续各章都会引用）

1. **历史起点是 2026-05-22 的「一次性公开」**——所有「演进阶段」类判断必须扣掉 2026-05 之前的未知期，不能读成「5 月从零开始开发」。
2. **零合并提交 + 巨型提交**——单提交可含多个决策（最大一个 2,877 文件 / +380,211 行），按提交粒度做归因会失真。
3. **无公开决策记录**——凡本章与后续各章写「为什么这样设计」，除能从代码直接读出外，一律是推断，须按 [`../00-baseline.md`](../00-baseline.md) §七 标注。

## 闸门判定明细（19 条：18 成立 / 1 不成立）

> 大纲原文的闸门条目与退化路径见 [`../../outline/README.md`](../../outline/README.md)。此处只记**判定结果与证据**，不重述问题。判定结果三态：**成立** / **不成立** / **未判**。不成立时下游条目按大纲给出的退化路径处理，不逐条研究。
>
> 全目录 113 个闸门的总体进度见 [`../00-baseline.md`](../00-baseline.md) §四。

**§2.1 仓库来源、基线与完整性**

| # | 闸门 | 判定 | 证据 |
|---|---|---|---|
| 1 | 源码的可获取性 | 成立 | 公开仓库 `MoonshotAI/kimi-code`，2,540 个提交、完整工作树；`LICENSE` 为 MIT（根目录） |
| 2 | 发布产物的可得性 | 成立 | npm 公开包 `@moonshot-ai/kimi-code@2.9.1`（`apps/kimi-code/package.json`）；VS Code Marketplace 扩展 `moonshot-ai.kimi-code`；Desktop 6 个安装包（01 章 §1.2 已取证）；193 个远程 tag |
| 3 | 完整性是否可判定 | 成立 | 官方 GitHub 仓即上游本体，193 个 tag 与 46 个 `release-notes/` 目录可作对照物。注意：**代码完整、文档分区不完整**——线上文档四个分区的源文件不在本仓（01 章 §1.6 已证） |
| 4 | 基线能否固定到唯一标识 | 成立 | 提交 sha 可固定；tag 中 canary 版命名内嵌提交短 sha（如 `@moonshot-ai/kimi-code@2.10.0-canary.20261208020426-ea66aaf` → `ea66aaf`） |
| 5 | 产物与源码的对应 | 成立 | tag 命名把「包名 + 版本 + 时间戳 + 提交短 sha」绑定在同一标识里，产物到源码是直接锚定；`.changeset/` 175 个变更记录 + 各包 `CHANGELOG.md`（`apps/kimi-code/CHANGELOG.md` 550 KB） |

**§2.2 仓库结构与组织原则**

| # | 闸门 | 判定 | 证据 |
|---|---|---|---|
| 6 | 是否存在可辨识的分层或共享代码边界 | 成立 | `packages/` 23 个包按职责分离（引擎 `agent-core-v2`/`core`、服务 `kap-server`、客户端 `app-*`、SDK `node-sdk`/`klient`、工具 `pi-tui`/`tree-sitter-bash`），`apps/` 4 个形态壳；`app-*` 七包被 Desktop/Web 共用（03 章 §3.3 计 89,790 行） |
| 7 | 是否存在可观察的仓库边界形态 | 成立 | 单仓多包（`pnpm-workspace.yaml` 声明 `packages/*`、`apps/*` 等 7 类成员）；**无 git 子模块**（无 `.gitmodules`）；外部代码以 `patches/` 下的补丁形式携带 |
| 8 | 是否存在声明式的分层或结构约定 | 成立 | `AGENTS.md` 项目地图（逐包一句话职责）；`packages/agent-core-v2/scripts/check-import-boundaries.mjs`（模块级导入白名单）；`scripts/checks/app-boundaries.mjs`（Desktop 与 `app-*` 的边界规则 + baseline 冻结机制）；`scripts/checks/cli-dependencies.mjs`；`pnpm lint` 串起 17 个守卫脚本 |

**§2.3 技术栈与工程约束**

| # | 闸门 | 判定 | 证据 |
|---|---|---|---|
| 9 | 语言与运行时构成是否可判定 | 成立 | TypeScript 为唯一主语言（03 章 §3.2 计全仓 1,297,108 行）；Node `>=24.16.0`（根 `package.json` `engines` + `.nvmrc` = `24.16.0`）；pnpm `10.33.0`（`packageManager`）；原生代码 2,036 行 C/C++/ObjC/Swift；无 Rust、无 Go |
| 10 | 多包版本组合 | 成立 | 各包独立版本：`agent-core-v2` 0.7.1、`core` 0.3.1、`pi-tui` 0.88.0、CLI 2.9.1、Desktop 1.6.1；由 changesets 统一管理；根包 `@moonshot-ai/monorepo` 0.1.1 private |
| 11 | 依赖声明是否可得 | 成立 | `pnpm-lock.yaml` 792 KB；`pnpm-workspace.yaml` 含 `catalog`、`overrides`（8 条，含类型统一与安全修复）与 `patchedDependencies` |

**§2.4 分支、版本与发布**

| # | 闸门 | 判定 | 证据 |
|---|---|---|---|
| 12 | 是否存在可观察的分支线 | 成立 | 本地只有 `main` 一个分支（工作副本为 tag 检出的 detached HEAD），远程 **430 个分支**（`git ls-remote --heads origin`，2026-12-08 实测）。三类：短期特性分支（`fix/` 96、`feat/` 93、`test/` 16、`refactor/` 17…）、**按发布日切的发布分支 `release/<日期>` 23 个**（2026-10-13 ～ 2026-12-07）、changesets 自动分支 `changeset-release/*` 6 个（含 `changeset-release/main`）。**没有长期 LTS 分支** |
| 13 | 是否存在可观察的版本标识与发布记录 | 成立 | **193 个远程 tag，两条独立发布线**：`@moonshot-ai/kimi-code@*`（CLI，138 个，最新 2.10.0-canary）与 `kimi-code-desktop@*`（Desktop，63 个，最新 1.7.0-canary）；正式版与 canary 双通道 |
| 14 | 是否存在变更记录或发布说明 | 成立 | 四个并存的记录面：`release-notes/` 46 个版本目录、`.changeset/` 175 个待发布说明、两个包的 `CHANGELOG.md`（CLI 550 KB / Desktop 290 KB）、GitHub Releases（tag 驱动） |

**§2.5 历史与活跃度**

| # | 闸门 | 判定 | 证据 |
|---|---|---|---|
| 15 | 是否存在可考察的版本历史 | 成立 | 2,540 个连续提交，首次 `2026-05-22`，无快照式发布痕迹 |

**§2.6 协作与治理**

| # | 闸门 | 判定 | 证据 |
|---|---|---|---|
| 16 | 外部贡献是否被接受 | 成立（有条件） | `CONTRIBUTING.md`：「External PRs are accepted for approved bug fixes only」；须先开 issue 并等维护者 `/approve`；新特性外部 PR **不接受**；重构 >100 行须先讨论 |
| 17 | 评审过程是否可观察 | 成立 | `.github/pull_request_template.md`；`pr-title-checker.yml` + `pr-title-checker-config.json`（Conventional Commits 强制）；`.github/CODEOWNERS`（3 人）；**18 个** workflow 覆盖 CI / Desktop CI / E2E / 变异测试 / 分层 QA / Nix 构建 / 发布。**分支保护与审批人数在公开 API 层不可见**，须标为不可观察 |
| 18 | 是否存在可观察的需求载体 | 成立 | GitHub Issues + 4 个模板（中英各一版的 bug report 与 feature request） |
| 19 | 是否存在公开的设计提案或决策记录 | **不成立** | 无 `adr/`、`decisions/`、`rfcs/` 目录。`packages/agent-core-v2/docs/{zh,en}/{llm,event-name}.md` 是实现说明不是决策记录；`AGENTS.md` 是工程规范；`CONTRIBUTING.md` 的 `Engine Invariants` 段是**不变量声明**（「必须遵守什么」），不是决策记录（「为什么这样选、否决了什么」）→ 下游「裁决与拍板机制」条不适用，设计动机只能从代码与提交反推。**注意**：这不等同于「没有任何公开讨论」——提交带 PR 号，GitHub PR 页面是公开评审记录，本目录未抓取 |

## 与其他章的边界

- 规模数字（行数、文件数、复杂度）→ 第 03 章「代码规模分析」
- 构建、依赖安装、测试执行的具体过程 → 第 04 章「本地开发与运行」
- 各形态自身的结构事实 → [`../forms/`](../forms/README.md)
- 公开程度分档、自研与外部依赖的能力层划分 → 第 01 章「公开范围与证据边界」「自研与外部依赖的边界」（均未研究，本章只做落档与取证）
- 提交历史作为证据源的能力上限 → 本章第 5 节，后续各章引用时不再重判
