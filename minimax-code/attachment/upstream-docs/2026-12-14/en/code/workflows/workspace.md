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

# Workspace and Project Context

> Attach a local project so the Agent can understand your files, scripts, and conventions.

A workspace is the local project directory MiniMax Code uses for a task. Once attached, the Agent can read files, run commands, create artifacts, and report changes in that directory.

![Workspace picker](https://mintcdn.com/agent-en/yEQNl2mVInzXN9Xt/images/code/workspace-picker.png?fit=max\&auto=format\&n=yEQNl2mVInzXN9Xt\&q=85\&s=95ea5b7ce5e421bed205ea322dc1b231)

## When to Attach a Workspace

* Editing an existing codebase
* Understanding repository structure
* Running tests, builds, or scripts
* Generating docs or reports from project files

## How to Use It

**1. Select a project directory**

Choose a workspace from the new task flow or the composer.

**2. Mention specific files**

Use @ to point the Agent to the most relevant files.

**3. Review results**

Use Files, Changes, and Terminal panels to inspect outputs and execution details.
