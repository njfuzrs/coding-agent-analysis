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

# IM 连接

> 通过微信、飞书、Telegram 或 Lark 与 Agent 协作。

MiniMax Code 支持把 Agent 连接到即时通讯工具。绑定后，你可以在手机或 IM 客户端中给 Agent 发送消息。

![IM 连接页面](https://mintcdn.com/agent-cn/BK6oKQ5dsiqXZ-jT/images/code/im-connect.png?fit=max\&auto=format\&n=BK6oKQ5dsiqXZ-jT\&q=85\&s=b7aed181fc766ada155048b0d5755273)

## 支持的平台

MiniMax Code 桌面端的 IM 连接入口按当前语言/地区展示：

| 环境 | 支持的平台 |
| - | - |
| 中文 / 国内 | 微信、飞书 |
| 英文 / 海外 | Telegram、WeChat、Lark |

## 绑定方式

* 微信：通过二维码扫码绑定。
* 飞书 / Lark：按页面引导完成授权绑定。
* Telegram：输入 Telegram Bot Token 后连接。

## 使用建议

* 将 IM 入口用于进度跟进、补充说明和轻量指令。
* 涉及本地文件、命令或权限操作时，按桌面端提示确认。
* 群聊场景需要特别注意访问控制，避免无关成员触发 Agent。
