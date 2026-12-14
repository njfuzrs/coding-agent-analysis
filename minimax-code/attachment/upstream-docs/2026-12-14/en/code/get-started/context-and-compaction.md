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

# Context & Compaction

> How MiniMax Code's two-stage loss-aware compaction works, why the 400K window saves 60%–75% quota over 1M, and when to switch to 1M.

A 1M-token context window sounds tempting for coding: turn it all the way up and chat from morning till night without ever worrying about running out of space.

In real multi-step Agent workflows, however, leaving 1M on all day usually hits two walls at once: **the model gradually loses sharpness and forgets early constraints, while your subscription quota drains multiples faster.**

This guide breaks down three things clearly: how MiniMax Code compacts context behind the scenes without losing critical details, why **400K** is recommended by default—and how much quota it saves compared to **1M**—plus the exact scenarios where switching to **1M** is worth it.

> [!NOTE]
>
> In the desktop model selector, **M4** and **DeepSeek-Flash** default to the **400K** context window (**M3.1-Flash** defaults to **512K**), and selecting **1M** on any of these models displays a **Higher usage** hint. Manual Compact, Side Chat, and Compact model settings apply to local sessions in the desktop app.

## 1. Break the Intuition: Why Bigger Context Isn't Always Better

The most accurate mental model for context management is simple: **the context window is the model's active workbench, while local files are the warehouse.**

![Figure 1: Why Not Leave 1M On All Day? Two Hidden Costs of Unbounded Context](https://mintcdn.com/agent-en/r7QopfbhDljo1zxX/images/code/context-and-compaction/fig1-intuition.png?fit=max\&auto=format\&n=r7QopfbhDljo1zxX\&q=85\&s=903a6e20502fb30cbc66d3b1e8c8d982)

Two fundamental mechanics explain why stuffing everything onto one giant workbench backfires:

1. **Attention Dilutes with Length (Context Rot)**
   On every step, the model relates every token on the desk to every other token. Once the desk piles past 300K–400K tokens—mixing irrelevant files inspected dozens of turns ago, long-fixed errors, and rejected approaches—attention thins out. The model starts missing architectural guardrails set at the beginning or looping on already-settled bugs. Cleaning the workbench before the **300K–400K** slope means handing off state while the model is still at peak clarity.
2. **An Agent Carries Its Entire Workbench on Every Single Step**
   Standard chat is one prompt, one reply. Coding with an Agent is a 30- to 90-step loop: read files, search callers, edit code, run tests, inspect errors, and refine. Every single step re-sends everything currently on the workbench back to the model. Letting history swell to 700K–800K means even renaming one variable on step 80 forces the model to re-read an 800K mountain.

## 2. How MiniMax Code Compacts: Two-Stage Cleanup + Four Host Backstops

Many developers shy away from smaller windows out of fear that compaction will "wipe the model's memory" and drop exact file paths or error messages.

To eliminate the blind spots of one-shot summarization, MiniMax Code uses a **two-stage, loss-aware pipeline**: archive bulky tool outputs first, write a structured handoff second, and keep raw snapshots on disk. Compaction only streamlines the model's background workbench—your visible chat history in the UI remains completely intact.

![Figure 2: MiniMax Code's Two-Stage Loss-Aware Compaction](https://mintcdn.com/agent-en/r7QopfbhDljo1zxX/images/code/context-and-compaction/fig2-architecture.png?fit=max\&auto=format\&n=r7QopfbhDljo1zxX\&q=85\&s=c3b6522269d3d260612a38dd6c5a7f18)

### Stage 1: Silent Tool-Output Archiving (Runs Before Hitting the Window Limit)

In coding sessions, what bloats context fastest isn't your conversation—it's large file reads, search hits, and build logs.

MiniMax Code doesn't wait until the window is full to clean those up. Whenever cumulative tool-result text exceeds **256 KiB**—and older bulky outputs can free more than **256 KiB** while fully protecting **the latest 5 complete tool rounds, every error result, and control states**—the runtime writes those older tool outputs to local files and leaves a one-line path receipt in place.

That gives you two wins at once: **zero summarization loss (no LLM call needed), and instant recoverability whenever the model needs to re-read an exact line from that file.**

### Stage 2: Watermark-Triggered 8-Section Checkpoint + Four Host Backstops

As a session continues and crosses the window watermark, MiniMax Code runs a deep handoff. Rather than waiting until 99% and risking an overflow error, it **reserves single-turn output room first (capped at 1/4 of the window) and triggers compaction at 95% of the remaining capacity**:

![Figure 3: Exact Auto-Compaction Watermarks: 400K vs. 1M Window](https://mintcdn.com/agent-en/r7QopfbhDljo1zxX/images/code/context-and-compaction/fig3-thresholds.png?fit=max\&auto=format\&n=r7QopfbhDljo1zxX\&q=85\&s=3dc7b34668bdb1c5720b656b226474f5)

* **400K window** (128K max output, reserve capped at 1/4 of the window = 100K): triggers smoothly at 95% of the remaining 300K—**285K (71.25%)**, with a hard safety cap at **380K**.
* **1M window** (128K max output, within 1/4 of the window so the full 128K is reserved): accumulates all the way to 95% of the remaining 872K—**828.4K (82.84%)** before compacting, with a hard safety cap at **950K**.

When generating a checkpoint, MiniMax Code prevents amnesia with two safeguards:

1. **Fixed 8-Section Handoff Protocol (Latest Decisions Win)**
   Instead of free-form prose, the checkpoint strictly populates eight sections: **Goal, Constraints & Preferences, Completed Work, Current State, Blockers, Key Decisions, Pending User Asks, and Critical Context & Relevant Files**. Failed approaches are logged so they aren't retried, and withdrawn asks move out of pending items. When compatible, the summary request reuses your active prefix cache; you can also set **Compact model** to a **Flash model** (such as **DeepSeek-Flash** or **M3.1-Flash**) under **Settings → General** to reduce summary cost when the cache has expired.
2. **Four Deterministic Host Backstops (Never Left to Recall Alone)**
   Right after the summary, the desktop host appends four verified records verbatim: **active Todo & Plan state**, **running or completed subagent and background task states**, **your latest typed user requests word-for-word**, and **local file paths to pre-compaction JSONL transcripts and archived tool outputs** so the model can look up any omitted detail on demand.

## 3. Quota Math: How Much Does 400K Save Over 1M?

In the model selector, **M4** recommends **400K** by default and marks **1M** with **Higher usage**. Going from 400K to 1M looks like a 2.5× change on paper, but across a multi-step coding run, the quota gap compounds across **three separate bills**.

Take a realistic **90-step feature refactor and test loop** (20K initial system prompt and tool schemas, +10K net context growth per step, resetting to 30K after each checkpoint, with every compaction request's own input read fully counted):

![Figure 4: Running the Same 90-Step Coding Task: How Much Does 400K Save Over 1M?](https://mintcdn.com/agent-en/r7QopfbhDljo1zxX/images/code/context-and-compaction/fig4-cost-comparison.png?fit=max\&auto=format\&n=r7QopfbhDljo1zxX\&q=85\&s=9247a4015bc2c64791eab04fa7e98552)

### Bill 1: 61% Smaller Cumulative Read Area Across Steps

* **On the 1M window**: Steps 1 through 81 climb uninterrupted from 20K to **830K** before triggering one large compaction on step 82. On average, the model carries **\~420K** of history per step, reading **35.48M tokens (\~35.5M)** in total across the 90 steps.
* **On the 400K window**: Every time history reaches **285K**, it compacts cleanly back to 30K—three lightweight handoffs across the entire run. Including the tokens read by all three compaction calls themselves, average step load stays at **\~155K**, totaling just **13.86M tokens (\~13.9M)**.

Even under an ideal 100% prefix-cache hit rate, keeping the workbench inside 400K cuts cumulative context reads by **61%**—less than two-fifths of the 1M run.

### Bill 2: Avoiding Long-Context Rate Multipliers Saves 60%–75% Overall Quota

Very long contexts require substantially more KV-cache memory and attention compute, so requests past standard thresholds carry higher usage weights—hence the **Higher usage** badge on 1M (long-context tiers across providers typically bill at **2×** standard rates).

In the 90-step run above, **74% of all tokens in the 1M session (\~26.4M)** execute inside the **400K–830K** high-usage zone, whereas the 400K session stays 100% inside the standard zone. Combining the 61% smaller read area with staying out of the high-usage tier, **400K typically saves 60%–75% of overall quota compared to letting 1M fill up**—stretching the same 5-hour or weekly M Plan quota **2.5× to 3.5× further** while keeping first-token latency noticeably snappier.

### Bill 3: Cache-Miss Recompute Blast Radius Shrinks by Roughly Two-Thirds

Prompt cache binds to your active **model + reasoning level** and expires after idle breaks. Returning from a meeting or switching models/effort forces the next step to recompute the entire active workbench as uncached input: getting caught at **700K+** on a 1M window takes a massive bite out of your 5-hour quota, whereas getting caught around the **\~155K** median of a 400K window cuts that single recompute hit by **63%–80%**.

## 4. When Should You Switch to 1M? A Practical Decision Guide

Use one simple test to decide whether **1M** is warranted: **Does this step genuinely require more than 285K of uncondensed raw material on the desk in the exact same reasoning pass?**

![Figure 5: Default to 400K Daily — Switch to 1M for Four Heavy Scenarios](https://mintcdn.com/agent-en/92ZiKqOyRnWuJDuS/images/code/context-and-compaction/fig5-decision-guide.png?fit=max\&auto=format\&n=92ZiKqOyRnWuJDuS\&q=85\&s=94fee3ac6793b99adf79dd65cdf7a5d4)

### Four Heavy Scenarios Worth Switching to 1M

1. **Holistic Architecture Audits Across Dozens of Core Modules**: Tracing cross-layer state machines, lock ordering, or subtle coupling across dozens of large source files side by side in a single pass.
2. **Cross-Correlating Massive Raw Crash Logs or Traces**: Inspecting 300K+ tokens of raw production logs or packet dumps when the root cause hides in subtle timing interleavings that summaries would filter out.
3. **Full-Scale Contract & Schema Consistency Checks**: Comparing tens of thousands of lines of IDL specs, SQL schemas, and migrations field by field where any summarization risks missing an edge case.
4. **Crossing the Finish Line at \~280K**: When implementation is done and only two or three final verification steps remain, switching to 1M avoids a last-minute compaction and cache rewrite right before wrap-up.

> [!TIP]
>
> **Use 1M for the heavy pass, then switch back:** For the first three scenarios, open a dedicated session set to `M4 · 1M`, let it digest the raw material and produce the root cause or design plan, and then **immediately start a fresh default 400K session (or hand off to a Flash model) with those conclusions** instead of dragging 800K of raw logs through dozens of implementation steps.

### Three Everyday Cases Better Solved on 400K

| Situation | Why 1M Isn't Needed | Faster, Quota-Friendly Desktop Workflow |
| :- | :- | :- |
| **Finding callers, tests, or references across many files** | Intermediate file dumps from scouting don't belong permanently on the main workbench | Delegate scouting to a **Flash subagent** (at `low` reasoning level) so only concise findings and file lines return |
| **Long single-topic thread reaching a clean milestone** | Proactive cleanup beats waiting for the window to fill with dead-end debugging | Type `/` and select **Compact** with a note like *"Keep the new auth API progress; drop earlier test logs"* |
| **Finishing one feature and starting the next (or reviewing)** | Carrying 300K+ from a finished task into new work adds noise and per-step cost | Have the model summarize **Goal / Settled Plan / Scope / Acceptance Checks** and paste into a **fresh session** (or use `/` → **Code Review** in a clean chat) |

## Related guides

> [card] [Model Pairing](https://agent.minimax.io/docs/code/get-started/model-pairing.md)
>
> Let M4 think and review while Flash scouts and builds across five visual cards.

> [card] [Advisor](https://agent.minimax.io/docs/code/agents/advisor.md)
>
> Keep a fast main model moving while consulting M4 at key architectural checkpoints.

> [card] [Tips](https://agent.minimax.io/docs/code/get-started/tips.md)
>
> Learn Plan, Rewind, Side Chat, Compact, Fork session, and other 10-second desktop workflows.

> [card] [M Plan and Credits](https://agent.minimax.io/docs/code/account/usage.md)
>
> Check your subscription tier, supported models, credit balance, and remaining usage quota.
