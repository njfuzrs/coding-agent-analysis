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

# 文件、变更与终端面板

> 使用 MiniMax Code 的文件、变更和终端面板查看任务执行过程。

Coding 模式下，MiniMax Code 会在任务右侧提供开发面板，帮助你查看 Agent 正在处理的文件、代码变更和命令输出。

![文件、变更与终端面板](https://mintcdn.com/agent-cn/BK6oKQ5dsiqXZ-jT/images/code/developer-panels.png?fit=max\&auto=format\&n=BK6oKQ5dsiqXZ-jT\&q=85\&s=a276f4708a8a6d46e24fd53cab002adf)

## 文件

查看任务相关文件和交付物，快速打开、预览或定位生成结果。

在 Windows 桌面端，文件面板还支持直接预览 DOCX、XLSX 和 PPTX 文件，方便你在应用内查看对话附件和本地文件。

对于支持的文件预览，还可以更快地在预览和源码之间切换，markdown、SVG、LaTeX 等常见文件也更容易查看和检查。

## 变更

查看 Agent 对代码的修改，按文件审查 diff，判断是否接受或继续修改。

## 变更图谱

在工作区面板中可以打开「变更图谱」，按提交查看仓库历史与分支关系。

* 展示提交说明、时间和作者，并区分当前检出、本地分支、远端分支和标签
* 合并进来的支线可以折叠或展开，便于在较长的历史中定位
* 可以复制完整 SHA，或把某个提交添加到当前任务的上下文（需要先打开一个任务）
* 支持刷新和加载更多提交

## 终端

查看命令执行过程和输出。开发任务中，Agent 可能会通过终端运行测试、构建或本地服务。

> [!WARNING]
>
> Work 模式会隐藏部分开发面板，减少技术细节干扰。如果需要完整开发工具，请切换到 Coding 模式。
