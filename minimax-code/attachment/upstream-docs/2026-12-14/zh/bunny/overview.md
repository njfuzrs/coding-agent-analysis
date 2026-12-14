---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://agent.minimaxi.com/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://agent.minimaxi.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 认识 Bunny

> 认识 MiniMax Code 里的 AI 管家 Bunny：在同一个主对话里同时推进多项工作，先检查结果再汇报，关键操作等你拍板。

Bunny 是 MiniMax Code 里的 AI 管家。在同一个主对话里可同时安排多项工作，Bunny 会按事项归类、派发独立任务分别推进，检查没问题后再带着结论和文件回来汇报。

![Bunny 界面总览](https://mintcdn.com/agent-cn/tha_h8QvdIWa8uJ3/images/bunny/fig0-bunny-hero.png?fit=max\&auto=format\&n=tha_h8QvdIWa8uJ3\&q=85\&s=973357e61bab7a21f08642a776441955)

Bunny 界面总览

## Bunny 能做什么

* **同时推进多件事**：同时写方案、查资料、改代码时，想到新需求直接在主对话说，最多可以同时运行 20 项独立任务，不用在不同窗口之间来回切换。
* **先检查结果再汇报**：任务完成后，Bunny 会先对照目标要求检查结果，整理好生成的文件，并完成主要结论的汇报。
* **关键操作等你拍板**：常规步骤自动推进，遇到权限确认、合并代码或对外发送等操作时，会停下来等你决定。

## 核心对象与工作链路

![图 1：Bunny 核心对象与工作链路](https://mintcdn.com/agent-cn/tha_h8QvdIWa8uJ3/images/bunny/fig1-core-concepts-flow.png?fit=max\&auto=format\&n=tha_h8QvdIWa8uJ3\&q=85\&s=913aff4043f43478b731d812c8060a20)

图 1：Bunny 核心对象与工作链路

* **主对话**：与 Bunny 沟通的入口，用于交代需求、确认关键操作和接收汇报。
* **事项**：持续推进的一类工作主题（如「季度汇报」「接口重构」），事项卡片会展示该主题的目标、进展和交付文件等内容。
* **任务**：围绕某项需求派发的一次具体执行。任务完成后会自动归档，对应的事项继续保留，方便后续接着推进。派发的任务默认在独立的 MiniMax Code 会话中执行。
* **资料**：每个事项下集中保存生成文件的地方。

平时只需在主对话里说出目标，Bunny 会自动把工作归入对应事项并派发任务，不需要手动拆分。

## 如何进入

Bunny 运行在 MiniMax Code 桌面端，可读写本机项目与文件。打开应用后，在左侧导航栏点击 **Bunny** 即可进入。如需开启或隐藏入口，可在桌面端 **设置 → 功能与推荐** 中调整「启用 Bunny 协作」开关。

## 下一步

* 第一次使用 Bunny，查看[快速开始](https://agent.minimaxi.com/docs/bunny/quick-start.md)。
