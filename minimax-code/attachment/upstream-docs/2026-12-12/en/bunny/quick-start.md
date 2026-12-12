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

# Quick Start

> Get familiar with the three core areas of the Bunny workspace and complete your first task in three steps.

Open Bunny and follow these three steps to get your first piece of work done.

## Tour the Workspace

The Bunny workspace is organized into three main areas:

* **Main chat (left)**: Delegate requests, confirm critical actions, and review reports in one place.
* **Task status bar (above the composer)**: Centralizes alerts whenever a task is waiting for your approval, waiting for an answer, or interrupted.
* **My items (right)**: Organizes progress and delivered files by item; click the gear icon in the top right to open Bunny Settings, where you manage scheduled tasks, model pairing, layout, remote connections, and plugins together.

![Figure 2: Core areas of the Bunny workspace](https://mintcdn.com/agent-en/sgbON9UW80wzPXnC/images/bunny/fig2-bunny-workspace.png?fit=max\&auto=format\&n=sgbON9UW80wzPXnC\&q=85\&s=a2870d0bb2e155ee59f14b2c5b9726d6)

Figure 2: Core areas of the Bunny workspace

## Delegate Your First Task

On your first visit, you can pick one of the starter cards above the composer (such as **Create** or **News brief**), edit the prompt as needed, and send it, or click "Connect Feishu / WeChat" to link your phone. You can also type the task you need directly in the composer, for example:

> Research the main updates to open-source AI frameworks this week, include official source links, and deliver a one-page brief.

## Keep Delegating & Review Results

Once sent, a matching task card appears in the main chat, and the item it belongs to shows up under **My items** on the right with its running status, so you can see the work has started. You do not need to wait on the page; hand over your next request right away in the main chat.

When a task finishes, Bunny checks the result first, then posts the main conclusions and the generated files back to the main chat and files them under the item's **Materials** tab. Click the card to preview them; to revise anything, just reply in the main chat.

## Next Steps

* Managing multiple code or document projects at once? See [Multi-Item Workflows & Long Conversations](https://agent.minimax.io/docs/bunny/multi-item-and-long-chats.md).
* Automating recurring runs or collaborating from mobile? See [Scheduled Tasks & Remote Collaboration](https://agent.minimax.io/docs/bunny/schedules-and-remote.md).
* Tuning your default model combination? See [Model Pairing & Quota](https://agent.minimax.io/docs/bunny/models-and-quota.md).
