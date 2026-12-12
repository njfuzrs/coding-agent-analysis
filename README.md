# coding-agent-analysis

Coding Agent 源码解析系列——聚焦 **Harness Engineering**：围绕 LLM 搭建的运行时基础设施，包括工具调用、权限控制、上下文管理、多 Agent 协作等工程系统。

全仓库的约定与工作流程见 [`AGENTS.md`](AGENTS.md)；本文件只做索引，不重复约定与对象内容。

## 仓库结构

| 目录 | 是什么 | 入口 |
|---|---|---|
| `_outline/` | 研究框架与术语基线，不含任何对象结论 | [`_outline/README.md`](_outline/README.md) |
| `kimi-code/` | 研究对象与成果：Kimi Code（公开仓库，持续演进） | [`kimi-code/README.md`](kimi-code/README.md) |
| `minimax-code/` | 研究对象与成果：MiniMax Code（公开仓库，源码投影） | [`minimax-code/README.md`](minimax-code/README.md) |
| `claude-code/` | 研究对象与成果：Claude Code（已定型的泄漏源码） | [`claude-code/README.md`](claude-code/README.md) |
| `oh-my-pi/` | 研究对象与成果：omp / oh-my-pi（公开仓库，持续演进） | [`oh-my-pi/README.md`](oh-my-pi/README.md) |
| `open-code/` | 研究对象与成果：OpenCode（公开仓库，持续演进） | [`open-code/README.md`](open-code/README.md) |

## 研究大纲

- [总纲](_outline/README.md) —— 三层结构（章节／形态／专题）、跨章判据归属与索引
- [术语基线](_outline/术语.md) —— 全系列公用的命名约定
- [章节](_outline/章节/) —— 14 章，一章一文件
- [形态](_outline/形态/) —— 终端、桌面应用、IDE 插件、派生的浏览器界面、被外部拉起的独立进程
- [专题](_outline/专题/) —— 成本管控、安全与隐私

## 已收录

| 对象 | 组织方式 | 规模 | 入口 |
|---|---|---|---|
| Kimi Code | 按大纲章节，一章一文件 | 14 / 14 章 | [索引](kimi-code/README.md)、[研究基线](kimi-code/00-基线.md) |
| MiniMax Code | 按大纲章节，一章一文件 | 4 / 14 章（01–04） | [索引](minimax-code/README.md)、[研究基线](minimax-code/00-基线.md) |
| Claude Code | 自建教程体，按实现模块分章 | 20 章 | [索引与全书大纲](claude-code/README.md) |
| omp（oh-my-pi） | 按大纲章节，一章一文件 | 01、03 已交付；02 §1 已交付 | [索引](oh-my-pi/README.md)、[研究基线](oh-my-pi/00-基线.md) |
| OpenCode | 按大纲章节，一章一文件 | 1 / 14 章 | [索引](open-code/README.md)、[研究基线](open-code/00-基线.md) |
