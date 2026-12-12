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

# 什么是 Mini App？

> [!NOTE]
>
> **界面名称说明**：MiniMax Code v3.1.20 起，Mini App 在桌面端中文界面中改称\*\*「轻应用」\*\*（英文界面仍显示为 **Mini App**）。包字段 `mcode.miniApp`、页面接口 `window.miniapp`、创建命令 `/miniapp-creator` 及本文档中的技术名称保持 **Mini App** 不变。

我们相信，Agent 正在演进为下一代操作系统（OS）。在这一范式转移下，插件不再只是简单的功能扩展，插件即软件，插件即 App（Mini App）。

与此同时，各行各业的真实生产力依然扎根于高度专业化的工作环境中。单纯的“Chat UI”无法替代专业工具的精准控制与复杂视图。未来的专业工作流，不应是让用户离开工作台去迁就 AI，而是让专业工作环境与 AI 深度共生——将 AI 内化为像水电、计算、存储一样可随时调用的底层原子能力。**通过构建生长在 Agent OS 之上的专业级 Mini Apps，我们致力于连接垂直领域的专业交互界面与底层的 AI 原生算力，重塑各行各业的工作方式。**

![Mini App 概览](https://mintcdn.com/agent-cn/6htbyLP0cb83zNT-/images/miniapp/overview-zh.svg?fit=max\&auto=format\&n=6htbyLP0cb83zNT-\&q=85\&s=0f58b09b858d21d6ac613734401e9f81)

你和 Agent 在同一个 Mini App 上协作，宿主负责运行环境和权限。

## Mini App 能做什么？

* 分析师可以把散落在知识星球、进门财经、腾讯文档里的股票信息集中到一个看板，Agent 看得到看板上的全部内容，随时接着往下做。
* 运营可以把 Notion 或 Jira 里的任务做成能增删改的列表，在页面里改完，同步回原系统。
* 一个 Bot 团队可以在 Mini App 里分工：主 bot 把耗时任务交给后台 Agent 会话，做完再统一验收和汇报，比如 MiniMax Bot。
* 自驾规划把高德地图算路、小红书检索和图片生成串成一个行程工作台。
* 你可以在聊天里描述需求，让 Agent 当场做一个番茄钟、记账本或监控页，用一段时间再让它按你的习惯改。

## 为什么 Mini App 很重要？

* **用户：**工作不再散落在一堆会话里。数据、操作和进展留在同一个工作台中；页面内容交给 Agent 时先进你的输入框，由你修改、确认后再发送，AI 不会替你按发送键。
* **开发者：**不用从零搭运行环境。进程、端口、鉴权、凭证和可回滚的发布都由宿主负责，你只写页面和业务逻辑，也可以一句话交给 Agent 来写。
* **Agent：**多了一个能长期保存状态、可以直接调用的工作台。Mini App 把业务能力作为 MCP 工具交给 Agent，也能把任务交给 Agent 在后台完成。

## 和 Agent 生成的 HTML 页面有什么不同？

让 Agent 生成一个 HTML 看板，也能把分散的信息聚到一起，但页面上只有生成那一刻的数据。要持续更新、继续推进任务、保存结果，还得你回到聊天里重新交代。Mini App 多了三样东西：

* **按需运行的后端：**Node 服务按需启动，在运行期间取数、保存结果；数据目录在重启、更新和升级后都保留。
* **和 Agent 双向调用：**Agent 可以调用 Mini App 的工具，Mini App 也可以请 Agent 在后台干活。
* **宿主把关的权限：**宿主保管账号凭证，按各项接口的声明和权限规则放行；服务端口只对页面和 Agent 开放。

## 在哪里运行

Mini App 运行在 MiniMax Code 桌面端（macOS / Windows）的本地会话里，云端、SSH 和 Remote Control 会话不会启动本机的 Mini App。你可以从插件市场安装、从开源社区下载，也可以让 Agent 当场创建一个。下载 MiniMax Code：[国内](https://code.minimax.cn/about) · [海外](https://code.minimax.io/about)。

## 开始构建

> [card] [用 Agent 构建](https://agent.minimaxi.com/docs/miniapp/authors/quickstart.md)
>
> 用 /miniapp-creator，一句话从需求走到可用的页面。

> [card] [包结构与清单](https://agent.minimaxi.com/docs/miniapp/authors/package.md)
>
> 插件清单、Mini App 声明和两份运行载荷。

> [card] [写 Node 后端](https://agent.minimaxi.com/docs/miniapp/authors/node-runtime.md)
>
> 导出 start(context)，宿主负责端口、启停和鉴权。

> [card] [和 Agent 协作](https://agent.minimaxi.com/docs/miniapp/authors/agent.md)
>
> 托管 MCP、交给输入框，以及从 Mini App 发起 Agent 会话。

## 深入了解

> [card] [架构概览](https://agent.minimaxi.com/docs/miniapp/learn/architecture.md)
>
> 参与方、分层和一次完整调用的全过程。

> [card] [Mini App 与会话](https://agent.minimaxi.com/docs/miniapp/sessions.md)
>
> 服务怎么共享、页面开在哪、Agent 在哪里能用到它。

> [card] [安全模型](https://agent.minimaxi.com/docs/miniapp/host/security.md)
>
> Mini App 的运行权限，以及宿主对端口、凭据和 Agent 接口的限制。

> [card] [功能一览](https://agent.minimaxi.com/docs/miniapp/features.md)
>
> 界面、数据、Agent 协作、会话和运行管理，一页看全。

## 社区

> [card] [开源社区](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps)
>
> 浏览社区 Mini App，或者通过 Pull Request 分享你的作品。

> [card] [上架与分享](https://agent.minimaxi.com/docs/miniapp/authors/share.md)
>
> 企业上架插件市场，个人投稿开源社区。
