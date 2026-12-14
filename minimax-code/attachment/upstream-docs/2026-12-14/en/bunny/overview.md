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

# Meet Bunny

> Meet Bunny, your AI Chief in MiniMax Code: delegate parallel tasks from one main chat, review verified results, and approve sensitive actions.

Bunny is your AI Chief in MiniMax Code. In a single main chat you can arrange several pieces of work at once. Bunny groups them into items, dispatches independent tasks to push each one forward, checks the results, and comes back with key conclusions and files.

![The Bunny workspace](https://mintcdn.com/agent-en/sgbON9UW80wzPXnC/images/bunny/fig0-bunny-hero.png?fit=max\&auto=format\&n=sgbON9UW80wzPXnC\&q=85\&s=ca47c9ed3c8beb3400ebe9a06b275365)

The Bunny workspace

## What Bunny Can Do for You

* **Move multiple tasks forward in parallel**: Whenever a new request comes to mind while drafting specs, researching, or coding, just say it in the main chat. Run up to 20 independent tasks concurrently without switching back and forth across windows.
* **Check results before reporting back**: When a task finishes, Bunny checks the output against your requirements first, then organizes the generated files and reports the main conclusions.
* **Wait for your call on critical actions**: Routine steps proceed automatically, while permission approvals, code merges, and external messages or deployments pause for your decision.

## Core Objects and How Work Flows

![Figure 1: Bunny core objects and how work flows](https://mintcdn.com/agent-en/sgbON9UW80wzPXnC/images/bunny/fig1-core-concepts-flow.png?fit=max\&auto=format\&n=sgbON9UW80wzPXnC\&q=85\&s=f2cee22753b0089d80e5f077c0cbf50b)

Figure 1: Bunny core objects and how work flows

* **Main chat**: The place where you talk to Bunny, hand over requirements, confirm critical actions, and receive reports.
* **Item**: A work theme you keep pushing forward (such as "Quarterly Report" or "API Refactor"). The item card shows that theme's goal, progress, and delivered files.
* **Task**: One concrete execution dispatched for a requirement. It is archived automatically when it finishes, while the item stays so you can keep going later. Dispatched tasks run in their own MiniMax Code sessions by default.
* **Materials**: Where the files generated for an item are collected.

Normally you only state the goal in the main chat. Bunny files the work under the right item and dispatches the tasks on its own, so you do not have to break it down yourself.

## How to Open Bunny

Bunny runs in the MiniMax Code desktop app and can read and write local projects and files. Open the app and click **Bunny** in the left sidebar. To turn the entry on or hide it, use the "Enable Bunny collaboration" switch under **Settings → Features & recommendations** in the desktop app.

## Next Steps

* Using Bunny for the first time? Start with [Quick Start](https://agent.minimax.io/docs/bunny/quick-start.md).
