---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://agent.minimax.io/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://agent.minimax.io/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Messaging Integrations

> Collaborate with Agents through Telegram, WeChat, Lark, or Feishu depending on the locale.

MiniMax Code can connect Agents to messaging platforms. After binding a channel, you can send messages to the Agent from your phone or messaging client.

![Messaging connection page](https://mintcdn.com/agent-en/yEQNl2mVInzXN9Xt/images/code/im-connect.png?fit=max\&auto=format\&n=yEQNl2mVInzXN9Xt\&q=85\&s=6fb643da065de4b737ea10108679f7a2)

## Supported Channels

MiniMax Code desktop shows different messaging channels by locale:

| Locale / region | Supported channels |
| - | - |
| Chinese / Mainland China | WeChat, Feishu |
| English / global | Telegram, WeChat, Lark |

## Binding Methods

* WeChat: bind by scanning a QR code.
* Feishu / Lark: follow the authorization flow shown in the app.
* Telegram: connect with a Telegram Bot Token.

## Recommendations

* Use messaging channels for progress checks, follow-ups, and lightweight instructions.
* Review sensitive local file or command actions through permission prompts.
* Be careful with group chats and access control.
