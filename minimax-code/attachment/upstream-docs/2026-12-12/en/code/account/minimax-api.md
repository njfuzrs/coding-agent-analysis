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

# MiniMax API Key

> Configure your own MiniMax API key in MiniMax Code.

If you want to use your own MiniMax API key, configure it in model settings. After saving, MiniMax Code can use the corresponding model capability.

## Setup

**1. Open settings**

Go to usage and model settings.

**2. Choose MiniMax API**

Enter your API key and save it.

**3. Test the connection**

Run a connection test to confirm the key works.

> [!WARNING]
>
> Do not paste API keys into chat, code repositories, or public docs. Use the secure settings entry only.
