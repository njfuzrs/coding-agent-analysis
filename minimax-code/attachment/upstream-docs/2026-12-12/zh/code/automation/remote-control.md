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

# 远程控制

> 在手机上连接桌面端 Agent，查看进度、补充指令和处理权限确认。

Remote Control 让你在手机端连接正在运行的 MiniMax Code 桌面端。它适合离开电脑后继续跟进长任务。

![远程控制连接面板](https://mintcdn.com/agent-cn/BK6oKQ5dsiqXZ-jT/images/code/remote-control.png?fit=max\&auto=format\&n=BK6oKQ5dsiqXZ-jT\&q=85\&s=967a333f1e7d2b22675c3f284d1ef733)

## 可以做什么

* 查看桌面端任务进度
* 发送补充指令
* 处理权限确认
* 查看任务产物和部分文件内容

## 使用方式

在桌面端打开 Remote Control 入口，根据页面提示完成手机端绑定。绑定完成后，手机端可以和桌面端会话保持连接。

> [!NOTE]
>
> Remote Control 是桌面端能力，使用前请确认 MiniMax Code 已登录并保持运行。
