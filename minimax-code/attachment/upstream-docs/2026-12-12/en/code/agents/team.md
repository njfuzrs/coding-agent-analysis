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

# Agent Team

> Use Agent Team for complex tasks that benefit from decomposition, collaboration, and verification.

Agent Team brings in specialized Agents for complex work. You describe the goal once, and MiniMax Code coordinates decomposition, execution, progress tracking, and final synthesis.

![Agent Team progress](https://mintcdn.com/agent-en/yEQNl2mVInzXN9Xt/images/code/agent-team-progress.png?fit=max\&auto=format\&n=yEQNl2mVInzXN9Xt\&q=85\&s=51b34eaafa4750250d3db21975c2ea35)

## Best For

* Tasks involving code, design, docs, and testing
* Long-running tasks that need follow-up
* Work that needs both execution and review
* Parallel exploration across several directions

## Tip

Provide a clear goal, acceptance criteria, and constraints. You can add information while the task is running.
