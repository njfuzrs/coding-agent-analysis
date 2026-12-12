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

# Custom Agents

> Create dedicated Agents with their own role, instructions, skills, workspace, and channels.

Create custom Agents for recurring roles such as coding assistant, research assistant, documentation assistant, or project helper.

![Agent creation or settings panel](https://mintcdn.com/agent-en/yEQNl2mVInzXN9Xt/images/code/custom-agent-settings.png?fit=max\&auto=format\&n=yEQNl2mVInzXN9Xt\&q=85\&s=49fdba5ecc2d99259426543b11bab96c)

Each Subagent can have its own conversation entry. Start a dedicated chat from the Agent configuration page, and the selected Agent will work from the instructions you set for that role.

## What You Can Configure

* Display name and avatar
* Description
* Instructions
* Default model
* Default workspace
* Messaging channel bindings

## How to Use

Create Agents from the Agent Team area in the sidebar. After creation, open that Agent's dedicated conversation from the sidebar or Agent configuration page, and adjust profile, model, and channels in settings.

Dedicated conversations are useful when one role should repeatedly handle the same type of work, such as a documentation Agent for release notes, a research Agent for source gathering, or a review Agent for checking code changes.
