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

# Files / Changes / Terminal Panels

> Use MiniMax Code panels to inspect files, code changes, and command output.

In Coding mode, MiniMax Code provides right-side developer panels so you can follow what the Agent is doing.

![Files, Changes, and Terminal panels](https://mintcdn.com/agent-en/yEQNl2mVInzXN9Xt/images/code/developer-panels.png?fit=max\&auto=format\&n=yEQNl2mVInzXN9Xt\&q=85\&s=e86521a8f43dd1db6f44a7d2cd07fa72)

## Files

Browse task-related files and deliverables, then open or preview generated outputs.

On Windows desktop, Files can also preview DOCX, XLSX, and PPTX files directly, so you can review conversation attachments and local files without leaving the app.

Supported file previews also switch to source faster, and common formats like markdown, SVG, and LaTeX are easier to inspect.

## Changes

Review code edits by file and inspect diffs before continuing.

## Change Graph

Open the Change Graph from the workspace panel to review repository history and branch relationships commit by commit.

* Shows the commit message, time, and author, and distinguishes the checked-out ref, local branches, remote branches, and tags
* Merged branches can be collapsed or expanded, which helps when the history is long
* Copy a full SHA, or add a commit to the context of the current task (a task must be open first)
* Refresh and load more commits on demand

## Terminal

Follow commands, tests, builds, and local server output.

> [!WARNING]
>
> Work mode hides some developer panels to reduce technical detail. Switch to Coding mode when you need the full development toolset.
