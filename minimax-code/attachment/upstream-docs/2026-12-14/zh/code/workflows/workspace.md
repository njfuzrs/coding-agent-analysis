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

# 工作区与项目上下文

> 为任务选择本地项目目录，让 Agent 理解文件结构、代码约定和运行环境。

工作区是 MiniMax Code 理解本地项目的入口。选择项目目录后，Agent 可以在该目录内读取文件、执行命令、生成产物并汇报变更。

![工作区选择器](https://mintcdn.com/agent-cn/BK6oKQ5dsiqXZ-jT/images/code/workspace-picker.png?fit=max\&auto=format\&n=BK6oKQ5dsiqXZ-jT\&q=85\&s=e309428d035e4a67db6c0daa9bb1889b)

## 什么时候需要工作区

* 让 Agent 修改已有代码项目
* 让 Agent 阅读仓库结构并解释实现
* 运行项目测试、构建或脚本
* 根据项目文件生成文档、报告或页面

## 使用方式

**1. 选择项目目录**

在新建任务或输入框下方选择工作区。

**2. 引用文件**

在输入框中使用 @ 引用具体文件，帮助 Agent 聚焦相关上下文。

**3. 审查结果**

任务执行后，通过文件、变更或终端面板查看产物和命令结果。

> [!WARNING]
>
> 只选择与任务相关的项目目录。工作区越准确，Agent 越容易定位代码和执行正确命令。
