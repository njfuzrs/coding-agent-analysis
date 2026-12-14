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

# Tips

> 10 MiniMax Code desktop tips: @ mentions, Plan, Rewind, Steer, Side Chat, Goal, Compact, Fork session, memory, and schedules. Each takes about 10 seconds to learn.

These 10 tips come from the MiniMax Code desktop app, and each takes about 10 seconds to learn. How many have you already used?

> [!NOTE]
>
> These tips apply to local sessions in the desktop app. If you can't find an entry in the menu, update MiniMax Code to the latest version.

## Getting started

> [card] 01 · Just @ it, don't describe it
>
> Type `@` in the composer to pick a file, folder, session, plugin, or subagent. It becomes a tag MiniMax Code reads directly, so you don't have to type out paths.

> [card] 02 · Blueprint first, then build
>
> Type `/`, pick **Plan**, then describe your task. Complex tasks get structured first, and you review the plan before any work starts.

> [card] 03 · Regret it? Rewind it.
>
> Click **Rewind** on the message you want to go back to. The conversation and files rewind together. Before you click Confirm, each affected file is listed with its action (Restore, Delete, or Skip); files with conflicts are skipped instead of overwritten.

## Productivity

> [card] 04 · Steer it without braking
>
> While a task runs, send a message and choose **Steer** to put it into the current task. MiniMax Code adjusts course as it goes. Pick Queue or Steer as the default in Settings → Follow-up behavior.

> [card] 05 · Keep the main chat, open a side window
>
> Type `/` and pick **Side Chat**, or select text in a message and choose **Add to side chat**. Discuss on the side, then bring conclusions back to the main chat or turn it into a separate session.

> [card] [06 · Give it a finish line](https://agent.minimax.io/docs/code/desktop/goal.md)
>
> Type `/`, pick **Goal**, and say what “done” looks like. MiniMax Code keeps working until the goal is met or progress is blocked.

> [card] 07 · Repack the suitcase, free up space
>
> When the task is idle, type `/` and pick **Compact**. Earlier context is summarized so you can keep going in the same chat.

> [card] 08 · Save a parallel universe
>
> Type `/` and pick **Fork session**. Branch off with the current context to try another approach; the original session stays untouched.

## Hidden gems

> [card] [09 · A teammate who never forgets](https://agent.minimax.io/docs/code/agents/memory.md)
>
> Just say “Remember: use uv for every Python project.” With **Use memory** on, new chats remember it too. View, edit, or delete it in Settings → Memory summary.

> [card] [10 · Set an alarm for your AI](https://agent.minimax.io/docs/code/automation/schedules.md)
>
> Just say “Every day at 9 AM, …”, or create one under **Schedules** in the sidebar. It runs on time, either in a new chat each run or in one dedicated chat.
