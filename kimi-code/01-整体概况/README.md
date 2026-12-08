# 01 整体概况

> **对应大纲**：`../../outline/README.md` §1「整体概况」（6 节 / 29 条待研究 / 5 个闸门）
> **本次覆盖**：第 2 节、第 6 节；缺第 1、3、4、5 节
> **基线**：`173c0c05`（2026-12-08），见 [`../00-baseline.md`](../00-baseline.md)
> **附加材料**：`upstream-docs/` 文档镜像（**2026-12-08** 站点抓取，与代码基线同日，见 `00-baseline.md` §二）
>
> **本章结构**（单文件；节号与大纲二级标题对齐）
>
> | 节 | 主题 | 覆盖 | 闸门 |
> |---|---|---|---|
> | 1 | 公开范围与证据边界 | 未研究 | 未判 |
> | 2 | 交付形态与使用场景 | 8 条中 2 已答 / 4 部分 / 2 未答 | 1/1 成立 |
> | 3 | 生态与集成面 | 未研究 | 未判 |
> | 4 | 自研与外部依赖的边界 | 未研究 | 未判 |
> | 5 | 演进阶段与成熟度 | 未研究 | 未判 |
> | 6 | 对外文档与信息面 | 5 条中 2 已答 / 2 部分 / 1 未答 | 1/1 成立 |

缺号即未研究，不写空节；补研究时按大纲节序号新增二级标题，不重新编号——编号是对齐大纲与跨项目对比的锚点。

## 结论摘要

**官方分发 3 个形态（Desktop / CLI / VS Code 扩展），加 CLI 内置的浏览器界面共 4 个使用面；没有自研 IDE。**

- 形态判定依据是「可独立分发 + 有独立交互面」：Desktop 与 CLI 各有独立安装包，VS Code 扩展经 Marketplace 独立安装；`kimi web` 不是独立安装包（未装 CLI 时不可用），所以只算使用面不算形态
- 远程控制不是形态，是功能——任务始终在运行客户端的那台机器上执行，手机只是浏览器窗口；Claude Code / OpenCode / Codex / Hermes 接 Kimi 模型是「别人的端 + Kimi 的模型」，不算 Kimi 的端
- IDE 侧只有 VS Code 官方插件；JetBrains / Zed / Paseo 靠已安装的 CLI 以 `kimi acp` 暴露 ACP server 被动接入，复用 CLI 鉴权
- 文档是**多产品聚合站**（5 个顶级分区、112 页：`en/` 56 + `zh/` 56，不含镜像 `README.md`），本仓 `docs/` 只是其中的 CLI 分区源；Desktop / VS Code / 总览 / 第三方工具四个分区的源文件**不在本仓**——这条同时是「文档与实现同源程度」的核心结论，也是本目录多个章节「只能以文档为据」的成因

## 闸门判定明细（5 条：2 成立 / 3 未判）

> 大纲原文的闸门条目与退化路径见 [`../../outline/README.md`](../../outline/README.md)。此处只做**判定聚合**，证据一律在下文各节；判定三态：**成立** / **不成立** / **未判**。不成立时下游条目按大纲给出的退化路径处理，不逐条研究。
>
> 全目录 113 个闸门的总体进度见 [`../00-baseline.md`](../00-baseline.md) §四。

| # | 节 | 闸门 | 判定 |
|---|---|---|---|
| 1 | 1 | 公开程度分档 | 未判 |
| 2 | 2 | 形态是否唯一 | 成立 |
| 3 | 3 | 是否存在对外接入面 | 未判 |
| 4 | 5 | 是否存在多代实现并存 | 未判 |
| 5 | 6 | 是否存在对外文档 | 成立 |

> 第 1、3、4、5 节未研究 → 其中 3 条闸门未判；补研究时先判闸门再写正文。

## 本章的路径约定

正文里有两类路径，混用会查不到：

- **本仓路径**（`upstream-docs/…`、`scripts/…`、`../outline/…`）：**以 `kimi-code/` 目录为基准**。例：`upstream-docs/zh/index.md:15` 指的是 `kimi-code/upstream-docs/zh/index.md` 第 15 行。
- **研究对象仓库内的路径**（`docs/…`、`apps/…`、`packages/…`、`.github/…`）：指 `~/Code/person/github/kimi-code` 里的文件，不是本仓路径。

两类都用反引号包裹，靠前缀区分：以 `upstream-docs/`、`scripts/` 开头的是第一类，其余是第二类。

## 与其他章的边界

按大纲的分工声明，以下内容**不在本章**：

- 文档站点的构建与部署 → 第 04 章「本地开发与运行」的构建与产物（本章第 6 节只在判定「同源程度」时引用其为证据）
- 入口自身的分流与计数 → 第 05 章「启动与引导」的启动过程与入口划分（本章第 2 节只取该盘点的结果判定哪些入口构成独立形态）
- 各形态自身的结构事实与形态特有研究问题 → [`../forms/`](../forms/README.md)
- 凭证在各形态间的共享 → 第 1 章第 3 节「生态与集成面」（未研究）
- 证据等级与时效标注的规则 → 第 1 章第 1 节「公开范围与证据边界」（未研究）与第 1 章第 5 节「演进阶段与成熟度」（未研究）

## 2 交付形态与使用场景

> **覆盖情况**（大纲本节 8 条）：
>
> | # | 大纲条目 | 状态 |
> |---|---|---|
> | 1 | 盘点与口径：什么算一种独立形态 | 已答 |
> | 2 | 盘点与口径：入口从哪一层起算作独立形态 | 部分——判定结论已给，上游入口清单属第 05 章「启动与引导」，未做 |
> | 3 | 形态是否唯一（**闸门**） | 已答：成立，不唯一 |
> | 4 | 多形态并存：共用与分化的边界 | 部分——配置/凭证/会话的共用已证；更新通道未查；共用与牵制的代价未权衡 |
> | 5 | 多形态并存：主次关系 | 未答 |
> | 6 | 多形态并存：数量增长的维护结构 | 未答 |
> | 7 | 与形态数量无关的约束：运行位置如何约束能力边界 | 部分——远程控制与 ACP 子进程两处已证，其余位置未盘点 |
> | 8 | 与形态数量无关的约束：交互场景与自动化场景的要求差异 | 部分——非交互通道已列，确认/中断/超时/失败终止未逐项对比 |

**结论：官方分发的端 3 个 —— Desktop、CLI、VS Code 扩展（扩展是 IDE 插件形态，但经 Marketplace 独立安装）；加上 CLI 内置的 Web 入口共 4 个使用面。没有自研独立 IDE，IDE 侧只有 VS Code 官方插件 + 通过 ACP 被动接入的 JetBrains / Zed / Paseo。**

> 证据来源：线上文档镜像（本仓 `upstream-docs/`，2026-12-08 从 `www.kimi.com/code/docs/` 同步 112 页），路径按镜像的聚合站结构标注，行号即镜像文件行号。这四个分区（Desktop / VS Code / 总览 / 第三方工具）的源文件不在 `MoonshotAI/kimi-code` 仓（见本章第 6 节），所以本节只能以文档为据，不能像 CLI 那样对照源码复核。

### 三个官方分发形态

官方口径出现在产品总览页：Kimi Code「通过桌面端、CLI、VS Code 扩展插件等产品形态」提供能力（`upstream-docs/zh/index.md:15`）；首页「开始使用 → 使用官方客户端」按这三端分别给安装方式（`upstream-docs/zh/index.md:51-94`）。

- **Kimi Code Desktop**（桌面客户端）
  - 安装包：macOS（Apple Silicon / Intel）、Windows x64、Linux（AppImage / deb / rpm）共 6 个下载包，覆盖 3 个平台（`upstream-docs/zh/index.md:57-67`）
  - 定位：在图形界面中打开本地项目，对话完成代码阅读、文件编辑、命令执行与结果验证（`upstream-docs/zh/index.md:55`）
  - 与 CLI 共享本机配置：账号凭证、会话与日志同放 `~/.kimi-code/`（`upstream-docs/zh/kimi-code-desktop/settings-and-extensions.md:117`、`:127`；会话共享见 `upstream-docs/zh/kimi-code-desktop/project-and-session-management.md:79`）
  - 发布沿革：正式发布时只支持 macOS（Apple Silicon / Intel）与 Windows（`upstream-docs/zh/kimi-code-desktop/changelog.md:460`），Linux 包是后补的（`:339` 记录「新增 Linux 版本，提供 AppImage、deb、RPM 安装包」）
- **Kimi Code CLI**（终端）
  - 安装：`install.sh`（macOS / Linux）/ `install.ps1`（Windows），或 npm（首页只列脚本安装，npm 方式见 `upstream-docs/zh/kimi-code-cli/guides/getting-started.md:50`）；启动命令 `kimi`，首次 `/login` 接入（`upstream-docs/zh/index.md:71-86`）
  - 已从 Python/uv 重写为 Node.js，旧版不再维护（`upstream-docs/zh/index.md:73-74`）
  - 除交互式 TUI 外还有非交互通道：`--prompt` + `--output-format text|stream-json`，可作为子进程被其他工具驱动（`upstream-docs/zh/kimi-code-cli/reference/kimi-command.md:31-32`）
- **Kimi Code for VS Code**（IDE 插件）
  - 扩展 ID `moonshot-ai.kimi-code`，通过 VS Code Marketplace 安装（`upstream-docs/zh/index.md:88-92`）
  - 形态：VS Code 内原生聊天面板 + `@` 引用文件/文件夹 + diff 视图与回退 + MCP 集成（`upstream-docs/zh/kimi-code-for-vscode/getting-started.md:13-17`）
  - 认证两种模式：Kimi 账号登录（浏览器授权回跳）或 API Key（`upstream-docs/zh/kimi-code-for-vscode/getting-started.md:29-39`）

### 第 4 个使用面：CLI 内置 Web

`kimi web`（会话内 `/web`）把 CLI 的图形界面开在浏览器里。它**不是独立安装包**——未装 CLI 时不可用（`upstream-docs/zh/kimi-code-cli/guides/web.md:13`、`:21-29`）。

- 与 CLI 共享同一份登录态、`config.toml` 和会话数据（`upstream-docs/zh/kimi-code-cli/guides/web.md:66-86`）
- 补了 CLI 没有的两项：跨会话 / 跨工作区全局搜索（需先设 `[database] global_search = true`）、移动端适配（`upstream-docs/zh/kimi-code-cli/guides/web.md:84-85`）
- `--host` 开放局域网后手机 / 平板用**浏览器**访问，没有移动 App（`upstream-docs/zh/kimi-code-cli/guides/web.md:51`、`:85`）

### IDE 侧：只有插件，没有独立 IDE

- 全量 112 页的五个顶级分区里不存在自研 IDE 的产品页或下载入口（分区清单见 `upstream-docs/README.md:14-101`）
- **VS Code** 是唯一官方 IDE 插件（见上）
- **JetBrains 系列**（IDEA / PyCharm / WebStorm 等）和 **Zed** 不是插件，而是由已安装的 CLI 以 `kimi acp` 子命令暴露 ACP server，IDE 以子进程方式拉起并在 stdin/stdout 上跑 JSON-RPC（`upstream-docs/zh/kimi-code-cli/guides/ides.md:13-19`）
  - Zed：`agent_servers` 里配 `command: "kimi", args: ["acp"]`（`ides.md:24-50`）
  - JetBrains：在 AI 聊天插件里「Configure ACP agents」，`command` 必须填绝对路径（`ides.md:52-73`）
  - Paseo（自托管编排器，桌面/网页/手机统一接管各类 agent CLI）同样走 ACP（`ides.md:74-94`）
  - 复用 CLI 鉴权，无需在 IDE 内重复登录；macOS 下 IDE 拉起的子进程不继承 shell `PATH`，所以要绝对路径（`ides.md:19-22`）

### 两种情况容易误算成「端」

- **远程控制不是端，是功能**：Desktop 在「设置 → 远程控制」生成二维码/链接（`upstream-docs/zh/kimi-code-desktop/remote-control.md:13`、`:27-36`），CLI 用 `kimi rc` / `kimi web --remote-control` / `/remote-control`（`upstream-docs/zh/kimi-code-cli/guides/remote-control.md:13`、`:29-33`）。任务始终在运行客户端的那台机器上执行，手机只是浏览器窗口。
- **第三方工具接入不算 Kimi 自己的端**：Claude Code、OpenCode、Codex、Hermes 通过 Base URL + API Key 使用 Kimi 的模型（首页正文只列前三家，见 `upstream-docs/zh/index.md:96-145`；Hermes 出现在侧边栏与 `upstream-docs/zh/third-party-tools/hermes.md`），是「别人的端 + Kimi 的模型」。

### 小结：端与入口的对应

- 官方分发形态：3 个（Desktop / CLI / VS Code 扩展）
- 使用面：4 个（上述 3 个 + `kimi web` 浏览器界面）
- IDE 覆盖：VS Code 有官方插件；JetBrains / Zed / Paseo 靠 CLI 的 ACP 被动接入；无自研 IDE、无 JetBrains 官方插件

### 关于「形态判定依据」的说明

本节采用的计数依据是「可独立分发 + 有独立交互面」。大纲还要求考虑另外两项依据：执行位置独立、可脱离主程序运行。按这两项复核，结论不变：

- `kimi web` 的执行位置与 CLI 相同（同一进程起 HTTP server），且不能脱离 CLI 运行 → 不算形态
- 远程控制的执行位置是发起端机器，但**没有独立交互面**（手机端只是浏览器窗口，无独立前端代码）→ 不算形态
- ACP 接入的 JetBrains / Zed 有独立交互面，但**由宿主 IDE 提供**，Kimi 侧只出协议 → 不算 Kimi 的形态

**未答的部分**：大纲「主次关系」与「数量增长的维护结构」两条本节未涉及。前者需要先有「共用边界」的完整结论（第 4 条目前只到配置/凭证/会话），后者需要量化构建产物、启动路径、确认方式、观测口径、兼容验证各自的形态维度增量——这些分散在第 04 章「本地开发与运行」与第 05 章「启动与引导」，需那两章交付后才能算。

## 6 对外文档与信息面

> **覆盖情况**（大纲本节 5 条）：
>
> | # | 大纲条目 | 状态 |
> |---|---|---|
> | 1 | 文档的存在与同源：是否存在对外文档、覆盖到什么程度（**闸门**） | 已答：成立，成体系且覆盖 5 个产品分区 |
> | 2 | 文档的存在与同源：文档与实现是否同源、同源程度如何判定 | 已答 |
> | 3 | 文档的存在与同源：是否存在文档与实现不一致、如何采样与标注 | 部分——已发现 3 处结构性漂移，但「有实现无文档 / 有承诺无实现」两类偏差未系统采样 |
> | 4 | 证据地位：文档作为证据能支持什么、不能支持什么 | 部分——给了「只能以文档为据」的定性判断，未按证据等级逐类分级 |
> | 5 | 证据地位：缺少文档时的替代证据链 | 未答 |
>
> **归属说明**：下文「文档发布流程」按大纲分工命令上属第 04 章「本地开发与运行」的构建与产物（大纲第 6 节主责明确「文档站点的构建与部署见『本地开发与运行』」）。此处保留它，是因为它构成「同源程度」与「文档可得性」的直接证据；第 04 章交付时以彼处为准，本节只引用结论。

### 线上站点（唯一对外入口）

地址：https://www.kimi.com/code/docs/

站点名「Kimi Code 文档」，默认简体中文，英文入口 `/code/docs/en/`。这是一个**多产品聚合站**，共 5 个顶级分区：

- **Kimi Code（产品总览）**：产品概览、模型配置、会员权益、最新动态、社区倡议、帮助与反馈（常见问题、错误参考、联系与反馈、关于反馈收集）
- **Kimi Code Desktop**：快速开始、界面导览、指南（项目与会话管理、输入与上下文、任务执行与检查、内置浏览器、远程控制、设置与扩展、常见问题与故障排除）、变更记录
- **Kimi Code CLI**：开始使用、从 kimi-cli 迁移、指南（常见使用案例、交互与输入、会话与上下文、Tower 多 Agent 协作、在网页中使用、在 IDE 中使用、在其他 Agent 中使用、远程控制、远程环境）、配置（配置文件、平台与模型、配置覆盖、环境变量、数据路径、组织受管策略）、定制化与集成（MCP、Agent Skills、Plugins、Agent 与 subagent、Hooks、自定义主题）、参考手册（kimi 命令、kimi acp 子命令、内置工具、斜杠命令、键盘快捷键）、变更记录
- **Kimi Code for VS Code**：快速开始、核心操作、配置、定制化
- **在更多第三方工具中使用**：Claude Code、OpenCode、Codex、Hermes Agent

首页形态：Desktop / CLI / VS Code 三选一的下载与安装说明、API 接入（Base URL、模型 ID、API Key）、平台对比表。页面统一 `.html` 后缀，符合 VitePress 产物特征。

另有旧版 Python 版文档站：https://moonshotai.github.io/kimi-cli/zh/ 。

### 本地仓库内的文档

`MoonshotAI/kimi-code` 仓的 `docs/` 是一个 VitePress 站，站点标题为「Kimi Code CLI 文档」/ `Kimi Code CLI Docs`（`docs/.vitepress/config.ts:24`、`:39`）。

- 只覆盖 **CLI** 一种形态，外加少量与桌面端/Web 交叉的内容
- 没有 Desktop、VS Code、产品总览、第三方工具四个分区的任何源文件
- `apps/desktop/` 下的文档类文件只有 `CHANGELOG.md`（同目录其余是 `src/`、`tests/`、`scripts/`、`e2e/` 等代码），没有桌面端用户手册

### 两边的对应关系（同源程度）

线上 `kimi-code-cli` 分区的正文与镜像 `upstream-docs/zh/` 是**同一内容源**——镜像由 `scripts/sync-kimi-code-docs.ts` 直接抓自 `www.kimi.com/code/docs/`，每页 frontmatter 的 `source` 字段记录原始 URL（如 `upstream-docs/zh/kimi-code-cli/guides/getting-started.md:8`）；本地 `docs/` 是同一站点的 CLI 分区可编辑源，与镜像正文同构（页面集合与路径的差异见下文「与线上源的结构差异」）。结构抽样：`guides/getting-started` 页的 h1「开始使用」、8 个 h2（Kimi Code CLI 是什么 / 安装 / 第一次启动 / 第一个对话 / 常用命令与快捷键速查 / 数据存放在哪里 / 升级与卸载 / 下一步）、2 个 h3（脚本安装（推荐）/ npm 安装），镜像对应位置为 `upstream-docs/zh/kimi-code-cli/guides/getting-started.md:11`、`:13`、`:25`、`:32`、`:50`、`:70`、`:107`、`:128`、`:154`、`:158`、`:178`。

但**站点不是同一套**：线上是聚合站，本地只是其中的 CLI 分区源，且二者路径尚未完全对齐（见下文「与线上源的结构差异」）。

**同源程度的判定结论**：代码仓只持有 CLI 分区的可编辑源，其余四个分区的源在仓库外。因此「文档是否随版本一同发布」这条只对 CLI 分区成立，对 Desktop / VS Code / 总览 / 第三方工具四个分区不成立——它们与代码的漂移不会被任何仓库内机制发现。

### 文档源码的位置与结构

- 全仓唯一的 VitePress 站：`docs/.vitepress/config.ts` + `docs/package.json`（包名 `kimi-code-docs`，脚本仅有 `dev` / `build` / `preview`）
- 语言目录：`docs/zh/` 与 `docs/en/`，路径与文件名互为镜像
- 静态资源：`docs/media/`、`docs/public/`；站点首页 `docs/index.md`（hero 为「Kimi Code CLI」，按 `navigator.language` 自动跳转 `/zh/` 或 `/en/`）
- 中文页面共 32 个：guides 10、customization 9、configuration 6、reference 5、release-notes 1、首页 1
- 写作规范：`docs/AGENTS.md`（中英必须同步、栏目结构、写作指南 `.agents/skills/gen-docs/references/writing-guide.md`）

#### 构建期行为（`config.ts`）

- `base` 由环境变量 `VITEPRESS_BASE` 注入（`:7-12`），本地默认 `/`
- `srcExclude: ['AGENTS.md', 'superpowers/**']`（`:32`）
- `buildEnd` 后处理（`:211-255`）：
  - 把 `skills/*/SKILL.md` 复制为产物里的 `skills/<name>.md`
  - 为 5 个 legacy `server-api*` 页面生成重定向页，指向 `<base><locale>/customization/other-agents.html`
  - 为 `guides/ides.html`、`guides/other-agents.html` 生成重定向页，指向 `customization/ides.html`、`customization/other-agents.html`
- 接入 `vitepress-plugin-mermaid`、`vitepress-plugin-llms`

### 与线上源的结构差异（不一致的采样结果）

- **页面位置搬过家**：本地把「在 IDE 中使用」「与其他 Agent 协作」放在 `customization/`，并在 `guides/` 下保留重定向（`config.ts:241-253`）；线上 CLI 侧边栏仍用 `guides/ides.html`、`guides/other-agents.html` 原路径。由此推断本地已完成目录迁移，线上仍是迁移前结构。
- **线上 CLI 分区缺两页**：本地存在的 `guides/worktrees.md`、`customization/datasource.md`，线上 CLI 导航中无对应条目（方向不明：可能线上落后，也可能刻意不收录）。原并列的 `configuration/managed-policy.md` 已于 2026-12-08 同步时出现在线上，候选从三个收敛为两个。
- **变更记录位置不同**：线上是 `kimi-code-cli/changelog.html` 单页；本地是 `release-notes/changelog.md`，按 `docs/AGENTS.md:23` 由英文版翻译、内容从 CLI 包 `CHANGELOG.md` 发布后同步。
- **线上其余四个分区的源码不在本仓库**：`kimi-code-desktop/`、`kimi-code-for-vscode/`、`kimi-code/`（总览）、`third-party-tools/` 在本仓找不到任何可编辑源文件。

**采样方法的局限（须标注）**：上述四处是「按分区导航逐项比对」得到的结构性漂移，属于**结构性不一致**，不是「有承诺无实现」的功能性偏差。后者需要按能力逐项核对文档承诺与代码行为，本节未做——这是覆盖情况里第 3 条标「部分」的原因。

### 文档发布流程

> 归属第 04 章「本地开发与运行」，此处作为同源判定的证据保留。

#### 本仓库的发布通道：GitHub Pages

工作流 `.github/workflows/docs-deploy.yml`：

- 触发方式：`workflow_call` 与 `workflow_dispatch`；另有发布流程主动触发——`release.yml:425` 执行 `gh workflow run docs-deploy.yml --ref main`
- 构建：`pnpm -C docs run build`，并注入 `VITEPRESS_BASE=/${{ github.event.repository.name }}/`（`:32-34`）
- 产物上传：`docs/.vitepress/dist` → `actions/upload-pages-artifact`（`:37-39`）
- 部署：`actions/deploy-pages`，仅 `refs/heads/main` 执行（`:42-51`）

即：本仓产出的是 GitHub Pages 上的「Kimi Code CLI 文档」，**不是** `www.kimi.com/code/docs`。

#### 线上站点的发布通道：仓库外

- 本仓没有任何把 `docs/` 发布到 `kimi.com` 的配置；`docs/` 之外引用线上文档 URL 的共 5 个文件：`packages/app-components/src/settings/PluginRow.vue:27`、`apps/vscode/README.md:39`、`apps/desktop/src/renderer/components/feedback/FeedbackGuideLink.vue:11`、`apps/kimi-code/src/tui/commands/plugins.ts:812`、`packages/agent-core-v2/src/features/skill/catalog/builtin/check-kimi-code-docs.md:15`（另有 `apps/kimi-code/src/cli/sub/web/remote-control.ts:52` 指向 `/code/docs/remote-control`，是远程控制入口而非文档页；测试文件三处未计入）
- 线上站包含本仓不存在的 Desktop / VS Code / 总览 / 第三方工具四个分区，反向印证其由独立仓库或官网侧构建流程维护
- 本地内容要进入线上，还需一次目录重组：加 `kimi-code-cli/` 路径前缀、把上述四个分区的页面补进同一套导航

#### 文档内容的同步机制（无自动化）

- 中英双语靠人工同步，`docs/AGENTS.md:24-26` 要求改一个语言版本时同改动更新镜像
- 变更记录是特例：以英文版为唯一依据，发布后手动运行技能从 CLI 包 `CHANGELOG.md` 同步（`docs/AGENTS.md:23`）
- 线上与本地之间的同步目前没有自动化手段，二者已出现路径与页面集合的漂移（见上文「与线上源的结构差异」）

### 文档作为证据能支持什么

按本节已取证的事实，分级如下（等级定义与标注规则应由 §1 第 1 节「公开范围与证据边界」定，该节未研究，此处按 [`../../outline/glossary.md`](../../outline/glossary.md) 的三级定义临时标注）：

| 文档内容 | 可支撑的等级 | 理由 |
|---|---|---|
| CLI 分区的配置项、命令、快捷键 | 直接证据（需源码复核） | 有本仓 `docs/` 可编辑源，能对照 `apps/kimi-code/src/` 与 `packages/agent-core-v2/src/` 复核 |
| Desktop / VS Code 分区的功能与配置 | 文档承诺 | 源码不在本仓，只能黑盒验证 |
| 产品总览区的形态、发布沿革 | 文档承诺 | 同上，且属对外表述 |
| 变更记录（changelog） | 直接证据（需 tag 对照） | 由 `CHANGELOG.md` 生成，可与 193 个远程 tag 对照 |

**不能支持的**：内部实现细节、真实调用关系、未文档化的行为、设计意图。线上四个分区的文档尤其如此——没有仓库内可编辑源，就无法判定是文档滞后还是实现超前。

## 待确认（全章）

| 节 | 待确认项 |
|---|---|
| 6 | 线上 `www.kimi.com/code/docs` 的实际源码仓库与构建/发布时间点（不在本仓，需另行查证） |
| 6 | 线上 CLI 分区缺 `worktrees`、`datasource` 两页的原因：是版本落后，还是这些内容不进外部文档 |
| 6 | 四个仓库外分区的文档与实现的漂移如何被发现（当前无任何仓库内机制） |
