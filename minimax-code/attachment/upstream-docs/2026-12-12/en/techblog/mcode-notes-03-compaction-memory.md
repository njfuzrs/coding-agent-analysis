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

# MCode Engineering Notes 03 | Why Long Sessions Make Agents Dumber: Compaction vs. Memory

> What to do as sessions get longer: what compaction and memory are each responsible for, where each one breaks, and how they fit together.

My last two posts — one on subagents, one on keeping context under control as your tool count grows — were really answering the same question: how do you keep useless stuff out of context?

> [!NOTE]
>
> This time I want to look at context along the time axis: what happens as a session gets longer and longer.

![Keeping agents sharp in long sessions](https://mintcdn.com/agent-en/TWKglgmnpPA6JhxR/images/techblog/mcode-notes-03-compaction-memory/cover.png?fit=max\&auto=format\&n=TWKglgmnpPA6JhxR\&q=85\&s=d1013a37b6ed7158130ef974be69257a)

A 1M context window isn't unusual anymore, and it's common for a session to run from morning to night across hundreds of turns. Bigger windows are great, but a lot of people have had the same experience: late in a session, the agent forgets conventions you agreed on at the start, picks back up an approach you already rejected, or keeps circling a bug that was fixed long ago. The window isn't full, but the agent seems to have gotten dumber.

There are two common responses. One is compaction: replace old conversation with a summary to free up room and keep going. The other is memory: write the important stuff to a file and read it back next session. In this post I want to lay out what each one is responsible for, where each one breaks, and how they fit together — along with some lessons from building MiniMax Code (MCode for short).

## Why agents get dumber as sessions get longer

![Figure 1: Context rot is a slope that gradually steepens; at the end of every turn you get to choose what to do with the context](https://mintcdn.com/agent-en/TWKglgmnpPA6JhxR/images/techblog/mcode-notes-03-compaction-memory/fig1.png?fit=max\&auto=format\&n=TWKglgmnpPA6JhxR\&q=85\&s=242431ef6c1cdab33198ad9dc025c192)

In [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic calls this context rot: the more tokens in context, the worse the model gets at accurately recalling information from it. The reason is that the model's attention has a budget. Every token relates to every other token — n tokens means n² relationships — so the longer the context, the thinner attention gets spread. The post stresses that this is a slope, not a cliff: the model doesn't suddenly fail at some length, it just gets more likely to miss things the further you go.

So where does the slope get steep? Thariq from Anthropic wrote a [long post on X about session management and 1M context](https://x.com/trq212/status/2044548257058328723) with a rule of thumb: on a 1M model, you start seeing some context rot around 300k–400k tokens. He's also clear that it depends heavily on the task and isn't a hard rule.

The more useful idea in that post is this: **the end of every turn is a fork in the road.** You can continue. You can rewind to an earlier turn and rephrase. You can clear and start over, compact, or hand the next chunk of work to a subagent. Most people only ever hit "continue," ride it until the window fills, and get compacted passively — missing a lot of better options along the way. For example, if the agent heads down the wrong path, rather than piling correction on correction, rewind to the fork and give new instructions. That way the failed attempt never stays in context at all.

## What compaction is, and how everyone does it

Put simply, compaction means that when context is nearly full, you have the model summarize the conversation so far, replace the history with that summary, and keep going. It's lossy: no matter how good the summary is, it can't keep every detail of the original.

The public implementations are broadly similar; the differences are in the details:

* **Claude Code**: auto-compacts when nearly full, or you can run `/compact` manually with instructions, e.g. `/compact focus on the auth refactor, drop the test debugging`. According to Anthropic, compaction keeps architectural decisions, unresolved bugs, and implementation details, drops redundant tool output, and then continues with the summary plus the 5 most recently accessed files. Lydia Hallie from the Claude Code team [added on X](https://x.com/lydiahallie/status/2108624109538291901) that on 1M models, auto-compaction by default doesn't trigger until around 967K — meaning every message before that is huge. You can use `/autocompact 400k` to make it compact earlier. She also described [idle compaction](https://x.com/lydiahallie/status/2110484840256819380): when a session sits idle and the prompt cache is about to expire (around 1 hour), it compacts first, so when the user comes back only the summary needs to be reprocessed.
* **Claude API**: [server-side compaction](https://platform.claude.com/docs/en/build-with-claude/compaction) can trigger on demand, automatically at a token threshold, or be swapped out for your own summarization logic. You can keep the last few turns verbatim and customize the summarization prompt — in the docs' words, for "when the default summary misses something a later turn needs." There's also the lighter-weight [context editing](https://www.anthropic.com/news/context-management): no summarization, just rule-based clearing of old tool calls and results. Anthropic calls clearing tool results the safest, lightest form of compaction.
* **OpenAI**: [compaction](https://developers.openai.com/api/docs/guides/compaction) in the Responses API can trigger automatically at a threshold, and there's a standalone compact endpoint. One notable difference: the compacted output is encrypted and opaque — "not intended to be human-readable" — and carries prior state and reasoning. The compacted window keeps all user messages, followed by a compaction item.
* **Cursor**: [Dynamic context discovery](https://cursor.com/blog/dynamic-context-discovery) describes two ideas. First, write long tool outputs straight to files and let the agent read them when needed, so you're forced to summarize less often. Second, when summarizing, leave the agent a reference to the full chat history file, so it can go back and search for details the summary dropped.

Put them side by side and the trend is clear:

* **Don't summarize if you can avoid it** (clear tool results first, write long outputs to files)
* **When you must summarize, make it controllable** (instructions, custom prompts, keep recent turns verbatim)
* **When the summary drops something, make it recoverable** (keep the raw history on disk)

## Where compaction goes wrong

Use compaction enough and the failure modes become clear. Roughly four kinds:

**1. Lost decisions and constraints.** "Don't touch the public API" or "tests must use a real database," said at the start of the session, may be down to one line in a summary dozens of turns later — or gone entirely. Claude Code's [docs](https://code.claude.com/docs/en/memory) put it plainly: instructions given only in conversation may be lost after compaction; rules written in CLAUDE.md at the project root are re-read from disk and re-injected after compaction.

**2. Details get summarized away.** Thariq gives an example: after a long debugging session, auto-compaction kicks in and summarizes the debugging. Then you say "now go fix that warning in bar.ts" — and that warning is exactly what the summary left out. The root cause is that the model can't guess what you'll want next when it compacts. He also points out something easy to miss: because of context rot, **the moment the model compacts is exactly when it's in its worst shape.**

> [!NOTE]
>
> His advice: with a 1M window, don't wait for auto-compaction. Compact proactively, and say what you're going to do next.

**3. Drift from repeated compaction.** Compact a long task a dozen or twenty times — a summary of a summary of a summary — and you drift further and further from the original intent. Each compaction looks reasonable on its own, but together they go off course. At that point, going back to check the summary doesn't help, because the summary itself is already wrong.

> [!NOTE]
>
> One line from an internal discussion of ours stuck with me: "Memory is a summary too." In other words, trying to fix one summary by writing a better summary often doesn't work.

**4. Compaction itself can fail, and it isn't free.** Compaction is a model call: it reads in nearly the entire context and needs room to write the summary. So the trigger point can't sit right at the edge of the window; you need headroom for output and the summary. When you've run out of quota, or switched to a model with a smaller window, compaction may not run at all. Then there's caching: if the compaction request shares a prefix with earlier requests, most tokens hit the cache; otherwise a single compaction is expensive. On the flip side, compacting too often hurts too — every compaction changes the prefix for subsequent requests, invalidating the cache. Compact early or compact late is a trade-off in itself, and there's no one-size-fits-all early-compaction algorithm yet.

Two smaller engineering gotchas: **when clearing tool results, only touch the results themselves — tool calls and results must stay paired, or many model APIs will just throw an error.**

> [!NOTE]
>
> And the context the model sees is not the same thing as the conversation history the user sees in the UI. Compaction should only change the former; it shouldn't make the user's history vanish.

## Compact what to compact, drop what to drop, write down what to write down

![Figure 2: Sorting what's in context into three buckets by "would missing this cause trouble?"](https://mintcdn.com/agent-en/TWKglgmnpPA6JhxR/images/techblog/mcode-notes-03-compaction-memory/fig2.png?fit=max\&auto=format\&n=TWKglgmnpPA6JhxR\&q=85\&s=4a689c40786f23f2580cb3f6861e9ffe)

Since compaction is always lossy, the key isn't "how do I write the perfect summary" — it's **don't let important things live only in context.**

Dex Horthy from HumanLayer [put it more bluntly on X](https://x.com/dexhorthy/status/2107211004132368843): write all context and decisions into artifact docs (design docs, research notes), so recovery and handoff are easy — "the things that matter should never only live in the context window."

Following that idea, you can roughly sort what's in context into three buckets:

* **Drop it**: things you won't need, or can fetch again anytime. Big files already read, test logs, search results, abandoned attempts. Clear these first — context editing or clearing tool results is enough, no need to bother the summarizer. Thariq's test for whether to hand work to a subagent applies here too: will I need to look at this tool output again, or do I just need the conclusion?
* **Summarize it**: the backstory that only matters within this session. Where you are, what's next, open bugs and leads, which files you've been editing. This is exactly what compaction is good at.
* **Write it to a file**: things that cause trouble if lost, or that you'll need in another session. Design decisions and the reasoning behind them, progress, to-dos, acceptance criteria, long-term rules.

Anthropic's [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) has a very concrete example. They found compaction alone wasn't enough — the summary "doesn't always pass perfectly clear instructions to the next agent" — so they had the first agent set up the environment: an init script, a progress file, a JSON feature list (all initially marked failing), and an initial git commit. After that, every session follows a fixed routine: check the working directory, read the progress file and git log, read the feature list, run the basic tests, then work on one feature at a time, committing and updating progress as each is done. The feature list is JSON rather than Markdown because models are less likely to casually rewrite JSON.

The core of this approach: **progress and decisions live in files and git; context is just the workbench.** If the workbench gets cleared, no big deal — you restore from the files.

## When to start a new session instead of compacting

Compaction fits "same task, just too much history." In these cases, a fresh session is often better:

* **You've switched tasks.** Thariq's rule of thumb is "new task, new session." The debugging and tool output from the last task is mostly noise for the next one. There's a gray zone — say you just finished a feature and want to write its docs — where keeping the context might be easier.
* **You've compacted several times and it's starting to drift.** Rather than keep stacking on a drifting summary, have the agent write a handoff doc first: goals, decisions made, current progress, next steps, pitfalls to watch for. Then clear, and start a new session with that doc. Thariq calls this writing your own brief: a bit more effort than compacting, but what carries over is exactly what you think matters.
* **You're heading the wrong way.** That's when to rewind, not compact. Compaction would fold the failed attempt into the summary.

As for "how long is too long," there's no standard answer. Dex has said he [tries to wrap up between 200k and 300k on a 1M model](https://x.com/dexhorthy/status/2104267063846195209), and admits it's pure gut feel. A more reliable signal than any number: when the agent starts re-asking questions you've already answered, or breaking conventions set earlier, it's time to think about a new session.

## How compaction and memory split the work

![Figure 3: From working context to global memory — the lower the layer, the more stable, shorter, and more in need of human sign-off](https://mintcdn.com/agent-en/TWKglgmnpPA6JhxR/images/techblog/mcode-notes-03-compaction-memory/fig3.png?fit=max\&auto=format\&n=TWKglgmnpPA6JhxR\&q=85\&s=66b2741aecb87d94d021ac88ab0d9e4d)

Think of the two as working memory and long-term memory: compaction handles whether the current session still fits; memory handles whether the next session still remembers. Concretely, there are four layers:

1. **Working context**: the conversation, tool results, and reasoning in the current request. Compaction and context editing only act on this layer.
2. **Session artifacts**: progress files, todos, design docs, research notes, git commits. They follow the task and can be archived when it's done; they're the main vehicle for handoffs.
3. **Project memory**: files like `AGENTS.md` / `CLAUDE.md` — build commands, code conventions, known pitfalls. Loaded at the start of every session and re-injected after compaction. Claude Code recommends keeping this file under 200 lines, and only adding to it when, say, the same mistake has happened twice.
4. **Personal / global memory**: preferences and habits across projects. Claude Code's auto memory is one approach: `MEMORY.md` is just an index, only the first 200 lines or 25KB load at session start, and the actual content lives in topic files read on demand. Anything that can be inferred from the code doesn't get recorded.

A few rules across these layers are worth remembering — some learned from public material, some from mistakes we made ourselves:

**Memory should be an index — don't cram it into context.** Memory files keep growing, and injecting them in full will blow the budget sooner or later. Better to keep a short index resident and read the details on demand.

**Put the most important rules somewhere that never gets truncated.** We got feedback like this: a memory file grew too long, went over the injection budget, and truncation happened to cut off the important rules written at the very top — and neither the model nor the user noticed. Three lessons: first, "hot rules" should be separated from other memory with their own budget; second, truncation should be loud, so both model and human know what's missing; third, don't expect users to read the docs to learn how to organize their memory.

**Scope your memory.** A consensus reached in one session isn't necessarily project-wide; a project's consensus doesn't necessarily apply to all projects. If every project and every window shares one memory, progress and to-dos from one window leak into a completely unrelated one, and the agent opens by tackling "leftover issues" from somewhere else. Transient state like progress, to-dos, or a particular incident belongs in session artifacts, not long-term memory; project-specific stuff goes in that project's own `AGENTS.md`.

**Memory is a summary too, and it can be wrong — so it has to be viewable, editable, and disable-able.** Claude Code's docs have a reminder: CLAUDE.md is context, not enforcement; rules that must be enforced belong in hooks. Same with memory: it's a hint to the model, not the truth, and ideally a plain-text file a human can open directly.

When Anthropic [launched context editing and the memory tool](https://www.anthropic.com/news/context-management), they shared some of their own internal eval numbers: on an agentic search eval, memory plus context editing improved on the baseline by 39%, context editing alone by 29%; on a 100-turn web search eval, token consumption dropped 84%. The exact numbers are highly scenario-dependent, but the direction is clear: **the two together beat either one alone.**

## What we do in MCode, and where we got burned

A few of our own takeaways, mostly at the level of principles:

* **Let users decide when to compact.** The default auto-compaction trigger leaves headroom for model output and the summary, but many users want to compact earlier so each request is smaller and faster. So we added a setting, `contextManagement.compactionTriggerAt` ([PR #493](https://github.com/MiniMax-AI/minimax-code/pull/493)), which you can set as a fraction of the window or an absolute token count. It can only move compaction earlier, never later, so requests don't exceed the model's input limit.
* **Compaction is an internal harness action and shouldn't eat into the user's budget.** For example, when there's a max-steps limit, compaction shouldn't count as a step. Compaction changes the context the model sees, not the conversation history the user sees.
* **Tell the model compaction exists.** We've seen agents halfway through a long task say "context is almost full, I'll continue next turn," as if they had no idea the system would compact for them. The harness should spell it out in the prompt: context is managed automatically, write progress to files, and keep going.
* **What users actually want is often a handoff, not compaction.** Plenty of users have the habit of asking the agent to write a handoff doc and then starting a new session. That tells you a controllable, readable handoff inspires more confidence than an invisible summary.

## All the techniques side by side

| Technique | What it solves | Cost / risk | Best for |
| - | - | - | - |
| Clearing tool results / context editing | Old tool output taking up space | Dropped results must be fetched again; calls and results must stay paired | Long, tool-heavy tasks — use this first |
| Compaction (auto / manual) | Too much history on the same task | Lossy; can drop constraints and details; repeated compaction drifts; costs a model call itself | Lots of back-and-forth, but still the same task |
| Session artifacts (progress, design docs, todos, git) | Keeping decisions and progress across compactions and sessions | Takes discipline; the agent has to keep them updated | Long tasks with milestones, or that need handoffs |
| Project memory (AGENTS.md / CLAUDE.md) | Long-term rules present every time | Too long dilutes attention; it's a hint, not enforcement | Build commands, conventions, recurring mistakes |
| Personal / global memory | Preferences across projects | Goes stale, leaks across projects, gets truncated | Indexes and stable preferences only |
| New session + handoff doc | Task switches, drift, wrong direction | Takes some effort to write the brief | A new task, or after several compactions |

## Self-check list

* [ ] Are old tool results cleared first, rather than summarizing everything right away?
* [ ] Are the key decisions and constraints from the session written to files, rather than living only in the conversation?
* [ ] When compacting manually, do you tell the model what's next and what to keep?
* [ ] Does the auto-compaction trigger leave enough headroom for output and the summary? If compaction fails, can the session continue?
* [ ] Do compaction requests hit the cache? Does compaction frequency keep invalidating it?
* [ ] Do you start a new session when switching tasks? After several compactions, do you switch to a handoff doc?
* [ ] Are AGENTS.md / CLAUDE.md short enough, holding only long-term, stable rules?
* [ ] Is memory scoped? Are transient progress and to-dos kept out of long-term memory?
* [ ] When memory exceeds its budget, is truncation obvious, and are the most important rules guaranteed to load?

## Closing thoughts

Looking back, the first two posts were about saving context in space; this one is about managing context over time. The principle is the same:

> [!TIP]
>
> The context window is a workbench, not a warehouse. However big the workbench, it gets messy if you pile things on long enough — and the fuller it gets, the harder it is for the model to find what it needs.
>
> Compaction solves "it doesn't fit right now"; memory solves "will it remember next time." Neither is perfect: summaries lose things, memories go stale. The safer approach is to get the important stuff into files a human can read and edit as early as possible, and treat compaction as tidying the workbench, not your only safety net.

Give [MiniMax Code](https://github.com/MiniMax-AI/minimax-code) a try, and come talk to us on GitHub about how you handle long sessions, compaction, and memory. We'd love to hear how other teams are doing it.

***

## References

* Anthropic, [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
* Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
* Anthropic, [Managing context on the Claude Developer Platform](https://www.anthropic.com/news/context-management)
* Claude API docs, [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)
* Claude Code docs, [How Claude remembers your project](https://code.claude.com/docs/en/memory)
* OpenAI docs, [Compaction](https://developers.openai.com/api/docs/guides/compaction)
* Cursor, [Dynamic context discovery](https://cursor.com/blog/dynamic-context-discovery)
* Thariq (@trq212), [Using Claude Code: Session Management & 1M Context](https://x.com/trq212/status/2044548257058328723)
* Lydia Hallie (@lydiahallie), [The auto-compact trigger and /autocompact](https://x.com/lydiahallie/status/2108624109538291901), [idle compaction](https://x.com/lydiahallie/status/2110484840256819380)
* Dex Horthy (@dexhorthy), [Put all context into artifact docs](https://x.com/dexhorthy/status/2107211004132368843), [Where to wrap up a long session](https://x.com/dexhorthy/status/2104267063846195209)
* MiniMax Code, [PR #493: contextManagement.compactionTriggerAt](https://github.com/MiniMax-AI/minimax-code/pull/493)
