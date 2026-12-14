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

# 权限与安全确认

> 了解 Agent 执行文件、命令和外部操作时的权限确认机制。

MiniMax Code 会在关键操作前进行权限确认，帮助你控制 Agent 对本地文件、命令和外部工具的访问。

## 常见需要确认的操作

* 读取工作区外的文件
* 修改或删除文件
* 执行命令
* 使用可能产生外部影响的工具
* 处理远程控制或 IM 入口发来的操作
* 在会话中预览 Agent 编写的[扩展](https://agent.minimaxi.com/docs/code/agents/extensions.md)
* 扩展调用 MCP 工具（允许只对当次调用有效）

## 使用建议

* 第一次使用某个项目时，保持较保守的授权设置。
* 对熟悉的低风险重复操作，可以降低确认频率。
* 对删除、覆盖、上传、发送消息等动作，保留人工确认。

> [!NOTE]
>
> 权限确认不是阻止 Agent 工作，而是让你决定哪些操作可以自动执行，哪些操作必须先经过你确认。
