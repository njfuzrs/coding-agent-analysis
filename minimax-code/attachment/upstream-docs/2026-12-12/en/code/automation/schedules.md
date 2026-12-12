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

# Scheduled Tasks

> Let Agents run recurring work on a schedule.

Scheduled tasks are useful for daily reports, weekly summaries, recurring checks, information collection, and other repeated work.

![Scheduled task list](https://mintcdn.com/agent-en/yEQNl2mVInzXN9Xt/images/code/schedules.png?fit=max\&auto=format\&n=yEQNl2mVInzXN9Xt\&q=85\&s=34291b0fe15e13a0c053b195bd2b0217)

## Create a Schedule

**1. Open Scheduled Tasks**

Use the Scheduled Tasks entry in the sidebar.

**2. Fill in task details**

Set the name, instruction, Agent, timing, and conversation mode.

**3. Save and enable**

The task runs on schedule. You can also trigger it immediately.

> [!WARNING]
>
> Scheduled tasks depend on the desktop runtime. If the computer is asleep or the app is not running, tasks may not run on time.
