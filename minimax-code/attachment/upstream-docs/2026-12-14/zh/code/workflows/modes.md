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

# Coding 与 Work 模式

> 了解 MiniMax Code 的两种桌面端工作模式，以及何时使用 Coding 或 Work。

MiniMax Code 提供 Coding 和 Work 两种模式。它们使用同一套 Agent 能力，但界面和工具暴露程度不同。

![Coding 与 Work 模式切换](https://mintcdn.com/agent-cn/BK6oKQ5dsiqXZ-jT/images/code/modes-switch.png?fit=max\&auto=format\&n=BK6oKQ5dsiqXZ-jT\&q=85\&s=e9c8987a94c00d14b6bbc1d9206f214b)

## Coding 模式

Coding 模式面向开发任务。它会保留项目工作区、文件、代码变更、终端、浏览器等开发上下文，适合：

* 开发新功能
* 修复 bug
* 运行测试和命令
* 审查代码 diff
* 调试网页或 HTML 产物

## Work 模式

Work 模式适合不需要暴露大量开发细节的任务。它会简化技术工具入口，保留任务进度和结果交付，适合：

* 文档整理
* 资料研究
* 表格处理
* 内容创作
* 日常办公自动化

## 如何选择

| 场景 | 推荐模式 |
| - | - |
| 需要读取或修改代码仓库 | Coding |
| 需要打开终端、浏览器或文件面板 | Coding |
| 主要关注结果，不关心实现细节 | Work |
| 任务跨多个步骤但不涉及本地代码 | Work |
