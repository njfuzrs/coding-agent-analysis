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

# Multi-Item Workflows & Long Conversations

> Handle pending task prompts, adjust running tasks mid-flight, organize work with items, and keep working in a single continuous main chat.

When driving several projects at once, you can handle pending decisions from the main chat, steer or replace tasks at any point, and stay in the same continuous conversation over time.

## Track Progress & Adjust Tasks Mid-Flight

Whenever a task needs your decision, the **task status bar** appears above the composer. Click it to handle "Waiting for your approval", "Waiting for your answer", or interruption alerts directly. To browse all running and completed tasks, open **My items** on the right, and switch to an item's **Materials** tab anytime to retrieve its files.

When you need to adjust a task while it is running, choose the action that matches your goal:

| Goal | Action | Outcome |
| - | - | - |
| Follow-up edits | Quote the original task card or name the task with your changes | Keeps iterating on the existing task first |
| Pause temporarily | Ask Bunny to pause in the main chat, or open the task chat and click Stop | Preserves progress so you can resume anytime |
| Cancel the task | Open the task menu on the right and click **Cancel task** | Cancels the task and stops it |
| Hand off to a fresh task | Tell Bunny to continue with a new task | Closes the original task, and the new one carries on under the same item |

## Organize Work with Items

In Bunny, work is organized around **items**. An item holds the goal, progress, context, and delivered files for one piece of work. When the work needs to read or write local code or files, an item can be linked to a **project** you already have in MiniMax Code, which is a local folder. Everyday tasks can run on items alone. Several items can run in parallel under the same project, and their progress and files stay separate. Work that spans repositories can link several projects to the same item.

There are two ways to manage items. By default Bunny takes care of them, and you step in when you need precise control over scope and constraints. You can always create an item, link a project, or edit the name, goal, and brief under **My items** on the right. Manual changes take priority, and later tasks follow the latest settings.

* **Let Bunny group work automatically**: Whether it is a small task you mention in passing or a long-running effort that spans weeks, just say it. Bunny files the work under an existing item or creates one, so you do not have to set up the structure first.
* **Set things up yourself when scope or rules need to be fixed**: Create or edit an item on the right when you want to bind a specific local project (and inherit its conventions, such as AGENTS.md), draw clear context boundaries, or write the output format, terminology, and constraints into the item brief. Once written, later tasks follow it without you repeating it.

![An expanded item and its delivered files under Materials](https://mintcdn.com/agent-en/sgbON9UW80wzPXnC/images/bunny/fig3-items-materials.png?fit=max\&auto=format\&n=sgbON9UW80wzPXnC\&q=85\&s=4d2853b1a65e3896915b21bb686d4d52)

An expanded item and its delivered files under Materials

## Stay in One Long-Lived Main Chat

You can keep starting new work in the same main chat indefinitely. Every dispatched task runs in its own context, so items stay independent and a long main chat does not repeatedly pull in unrelated history. As the conversation grows, the system compacts older chat history without losing item progress, your preferences, or generated files. Come back days later, mention an item name, and pick up right where you left off.

In rare cases where you hit a context issue and want a clean slate, type **`/new-bunny`**. This only clears the current chat history; all items, past tasks, and files remain intact.

## Next Steps

* Schedule recurring tasks or follow up from your phone: see [Scheduled Tasks & Remote Collaboration](https://agent.minimax.io/docs/bunny/schedules-and-remote.md).
* Tune your default model combination: see [Model Pairing & Quota](https://agent.minimax.io/docs/bunny/models-and-quota.md).
