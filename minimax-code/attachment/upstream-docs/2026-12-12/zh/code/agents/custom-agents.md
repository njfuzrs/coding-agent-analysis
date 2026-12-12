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

# 自定义 Agent

> 创建具有固定角色、指令、技能和工作区的专属 Agent。

你可以创建多个自定义 Agent，让它们分别承担代码助手、研究助手、文档助手或项目助理等角色。

![智能体创建或设置面板](https://mintcdn.com/agent-cn/BK6oKQ5dsiqXZ-jT/images/code/custom-agent-settings.png?fit=max\&auto=format\&n=BK6oKQ5dsiqXZ-jT\&q=85\&s=ff7f3147275f928c761ff9d22f414c8d)

每个 Subagent 都可以拥有独立的对话入口。你可以从 Agent 配置页直接发起对话，让选定的 Agent 按预先设定的工作指令处理任务。

## 可配置内容

* 显示名称和头像
* Agent 描述
* 行为指令
* 默认模型
* 默认工作目录
* 绑定的 IM 渠道

## 使用方式

在左侧 Agent Team 区域创建 Agent。创建后，你可以从侧边栏或 Agent 配置页进入该 Agent 的独立会话，也可以在设置里调整它的身份、模型和渠道。

独立对话适合让某个固定角色持续处理同一类任务，例如让文档 Agent 负责更新说明、让研究 Agent 持续整理资料，或让代码审查 Agent 专门检查改动。
