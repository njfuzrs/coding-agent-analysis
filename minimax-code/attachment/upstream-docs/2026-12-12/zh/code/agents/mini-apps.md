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

# Mini App

> 把信息、工具和操作集中到一个页面中，并通过对话持续调整。

> [!NOTE]
>
> **界面名称说明**：MiniMax Code v3.1.20 起，Mini App 在桌面端中文界面中改称\*\*「轻应用」\*\*（英文界面及开发文档中的技术名称仍为 **Mini App**）。

Mini App 可以把你需要的信息、工具和操作集中到一个页面中。向 Agent 描述你的需求，它会帮你搭建页面和所需功能。创建后，你可以直接操作页面，也可以继续通过对话添加模块、调整布局或接入数据，让工作台逐步贴合你的工作方式。

![Mini App](https://mintcdn.com/agent-cn/_r6fs7fSMYdhKKka/images/code/mini-apps.png?fit=max\&auto=format\&n=_r6fs7fSMYdhKKka\&q=85\&s=032356d6d6b4e2757d2adb01842da544)

## 适合什么场景

* **创建专属工作台**：说明希望展示的信息和需要的操作，让 Agent 搭建对应的页面与功能。
* **接入工具和数据**：按需连接已有工具、应用或数据服务，在页面中查看和处理相关信息。
* **直接在桌面端使用**：在 MiniMax Code 内打开 Mini App，查看内容、操作页面，并在旁边继续与 Agent 对话。
* **持续修改和完善**：创建后仍可通过自然语言提出修改要求，增加功能、调整页面和更新数据接入方式。

## 创建方式

**1. 描述工作台**

在对话中告诉 Agent 你想创建一个 Mini App，并说明它的用途、需要展示的信息和希望完成的操作。如果需要使用已有文件、工具或数据源，可以一并提供。

**2. 创建并查看**

Agent 根据需求搭建 Mini App。涉及第三方账号或数据服务时，按提示完成必要的连接与授权。创建完成后，在 MiniMax Code 右侧页面中查看和使用。

**3. 继续用自然语言调整**

在对话中说明需要修改的内容，Agent 会继续调整这个 Mini App。你可以查看修改后的页面，逐步完善功能和布局。

**4. 再次打开**

已创建的 Mini App 可以从「轻应用」入口（v3.1.20 前显示为「Mini App」）再次打开。选择需要使用的 Mini App 后，MiniMax Code 会启动它，并在当前会话中展示页面。

> [!TIP]
>
> Mini App 适合把常用任务沉淀成可重复使用的工作台；一次性生成内容时，也可以直接在普通对话里完成。

如果只需要轻量的状态条或侧边面板，用[插件扩展](https://agent.minimaxi.com/docs/code/agents/extensions.md)更合适，它直接使用 MiniMax Code 自带的界面组件；需要自己设计界面、拥有完整的前后端时，用 Mini App。

Mini App 的产品定位、运行与发布机制、架构分层、后续规划，以及股市、CadQuery Viewer 和[桌宠](https://agent.minimaxi.com/docs/miniapp/pet.md)等官方案例，见 [Mini App 开发文档](https://agent.minimaxi.com/docs/miniapp/overview.md)。
