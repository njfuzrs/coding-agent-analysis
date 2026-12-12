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

# Security & FAQ

> Learn how Bunny handles authorization modes and mandatory safety approvals, and troubleshoot common queueing, thinking, or notification issues.

When you push work forward in Bunny, actions with external impact or that cannot be undone ask for your approval by default, and account credentials stay in your own hands. Your conversations, item materials, and preferences are stored locally, and the checklist below helps you get unstuck when a task queues or a report does not arrive.

## Authorization Modes & Safety Guardrails

Use the mode selector at the bottom left of the main chat composer to switch among four authorization modes (**Follow global mode**, **Ask first**, **Smart authorization**, and **Always authorize**), which apply across both the main chat and dispatched tasks. The mode controls how routine tool calls such as file reads and writes or terminal commands are confirmed. With **Always authorize** selected, routine tool calls skip the permission prompt.

While working, Bunny reads the relevant item materials and context as it needs them. Three categories of high-impact actions are handled differently. The first two ask for your confirmation before they run, and the third involves account credentials and payments, so you do it yourself:

1. **Code merges & external publishing**: Merging code, pushing branches, sending external messages, or deploying publicly.
2. **Deletions & out-of-project edits**: Deleting files or data, or modifying paths outside the current project directory.
3. **Accounts & sensitive information**: Signing in to accounts, or entering verification codes, passwords, keys, and payments always has to be done by you personally.

## Local Storage & Data Management

Your conversations, item materials, and personal preferences are stored on this machine. You can manage storage space and data preferences at any time under **Settings** in the desktop app. For the exact rules on how data is handled and retained, see the [MiniMax Code Privacy Policy](https://code.minimax.io/doc/en/privacy-policy.html).

## Frequently Asked Questions

| Symptom | Common Cause | Resolution |
| - | - | - |
| Stuck in queue or no response | Bunny is reviewing the previous round's results, or 20 concurrent tasks are already running | Open **My items** on the right to stop non-urgent tasks, or ask Bunny to pause in the main chat. If there is no response after 2 minutes, check your network connection and resend. |
| Thinking for a long time | Reasoning effort is set high, or a single task covers too broad a scope | Open the task conversation to inspect progress. If it is not moving forward, stop it and lower the reasoning effort, or split the request into smaller tasks. |
| Task hasn't reported back in the main chat | It is waiting on a confirmation step, or you sent follow-up instructions directly inside the task conversation | Check the task status bar above the composer for pending prompts. To request a summary, name the task in the main chat. |
| Missing results or attachments in WeChat or Feishu | The task was started on desktop, the computer went to sleep, or the deliverables are numerous or large | Confirm the task was started from your one-on-one chat and that your computer stays awake. For numerous or large files, open the item's **Materials** tab on desktop. |

## Submit Feedback

If the issue persists, click the **?** icon in the bottom-right corner of the Bunny page to submit feedback.

![The feedback entry in the bottom-right corner of the Bunny page and the feedback dialog](https://mintcdn.com/agent-en/sgbON9UW80wzPXnC/images/bunny/fig7-feedback-entry.png?fit=max\&auto=format\&n=sgbON9UW80wzPXnC\&q=85\&s=5eb7b44201dd109d30f7c8444bd5de1d)

The feedback entry in the bottom-right corner of the Bunny page and the feedback dialog
