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

# Scheduled Tasks & Remote Collaboration

> Automate recurring jobs with scheduled tasks, collaborate from your phone via WeChat or Feishu, and enable Computer Use on demand.

Beyond delegating work manually on desktop, you can hand recurring jobs to scheduled tasks, or assign and review work from your phone over WeChat or Feishu.

## Scheduled Tasks & Automation

Daily reports, topic briefs, and routine log checks can run automatically on a schedule:

1. Run the task manually once in the main chat to confirm the output format meets your expectations.
2. Once satisfied, tell Bunny the schedule frequency, data scope, and any actions requiring confirmation right in the main chat. Bunny creates the scheduled task automatically.
3. At the scheduled time, Bunny wakes the local main chat automatically. Keep your computer awake and the desktop app open when jobs are due.

For example, send directly in the main chat:

> Every morning at 8:30, summarize new error logs from the previous day, group the fixes to do by module, and post the list to the main chat.

All Bunny scheduled tasks are prefixed with `Bunny · ` and can be viewed, started, stopped, or deleted under **Bunny Settings → General → Scheduled tasks**. To change the run time, just tell Bunny in the main chat.

## Collaborate via WeChat or Feishu

Bind a messaging channel under **Bunny Settings → Remote** by following the on-screen setup flow. Keep your computer awake and the desktop app running, and you can send Bunny requests from your phone at any time. WeChat and Feishu are supported in Mainland China; Telegram and Lark are supported overseas.

* **Delegate from a direct chat**: Send tasks straight from your bound one-on-one chat.
* **Automatic result delivery**: For tasks started from WeChat or Feishu, conclusions and confirmation prompts are pushed back to that same chat.

**About the Feishu bot**

* **Bound separately from regular chats**: Bind the Bunny bot under **Bunny Settings → Remote**. Regular chats are bound under **Connect IM** in the desktop sidebar.
* **Messages stay separate**: Messages sent to the Bunny bot land in the Bunny main chat and can only be used by the person who created the bot. Messages sent to a regular chat bot land in that regular chat. The two never cross over.
* **Extra reminders for long tasks**: Turn on "Extra task reminder" in the Feishu connection settings to get one automatic thread notification whenever a task runs longer than 3 minutes.

![Scheduled tasks and WeChat / Feishu remote connections in Bunny Settings](https://mintcdn.com/agent-en/sgbON9UW80wzPXnC/images/bunny/fig4-schedules-remote.png?fit=max\&auto=format\&n=sgbON9UW80wzPXnC\&q=85\&s=aed07b31f8dfbb9a6ca08b076c600daa)

Scheduled tasks and WeChat / Feishu remote connections in Bunny Settings

## Enable Computer Use on Demand

Install the "Computer Use" plugin from the MiniMax Code plugin marketplace first. When a task needs to operate native desktop apps on your machine, type **`@`** in the desktop composer and select **Computer Use**, or include **`@computer-use`** in your WeChat or Feishu chat along with the target app and the actions you want.

## Next Steps

* Choose the right model combination: see [Model Pairing & Quota](https://agent.minimax.io/docs/bunny/models-and-quota.md).
* Review security guardrails and troubleshooting tips: see [Security & FAQ](https://agent.minimax.io/docs/bunny/security-and-faq.md).
