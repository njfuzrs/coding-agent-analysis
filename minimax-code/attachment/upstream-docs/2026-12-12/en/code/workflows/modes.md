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

# Coding and Work Modes

> Understand when to use Coding mode or Work mode in MiniMax Code.

MiniMax Code provides two modes with the same underlying Agent capabilities but different interface focus.

![Coding and Work mode switch](https://mintcdn.com/agent-en/yEQNl2mVInzXN9Xt/images/code/modes-switch.png?fit=max\&auto=format\&n=yEQNl2mVInzXN9Xt\&q=85\&s=e93ccd3d5932b1c6b5f72cf5e650cab8)

## Coding Mode

Coding mode is designed for development tasks. It keeps project context, files, changes, terminal, and browser tools close at hand.

Use it for:

* Building features
* Fixing bugs
* Running tests and scripts
* Reviewing diffs
* Debugging web pages or generated HTML

## Work Mode

Work mode is designed for tasks where you care more about progress and deliverables than development details.

Use it for:

* Document work
* Research
* Spreadsheet processing
* Content creation
* Everyday automation

## Which Should I Choose?

| Scenario | Recommended mode |
| - | - |
| The Agent needs to read or edit a codebase | Coding |
| You need terminal, files, changes, or browser panels | Coding |
| You mainly care about the final result | Work |
| The task is complex but not code-heavy | Work |
