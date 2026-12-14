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

# Thinking & Reasoning Levels

> Calibrate M4 Reasoning Levels (medium/high daily, max for 3D and games), nudge single turns with per-message prompts, and protect your prefix cache.

**M4** excels at multi-file engineering, 3D scenes, playable games, and deep debugging because of its extended reasoning capabilities. Running every routine task at unconstrained depth, however, can swing to the other extreme: on a straightforward feature or minor UI tweak, the model may spend minutes spinning inside its thinking block—drafting hundreds of lines of speculative code before reading a file, then repeating *"Wait, let me reconsider…"* three or four times. That **runaway over-thinking** adds multi-minute waits and burns through weekly M Plan quota with no gain in final code quality.

In the MiniMax Code desktop app, steering M4 takes **two complementary knobs**—one session-level dial and one single-turn nudge—plus **one caching rule**:

> [!TIP]
>
> **Three Core Principles**
>
> 1. **Match the level to task complexity**: Use `medium` or `high` for everyday coding (quality matches `max` on simple and standard tasks at far lower latency and spend); **step straight up to `max` for 3D, games, and heavy creative or architectural challenges**.
> 2. **Nudge single turns with one trailing line**: When one step in an active thread only needs a quick edit—or needs extra care—append a short steering line to that user message without affecting the rest of the session.
> 3. **One session, one level to protect prefix cache**: Prefix cache binds to **Model + Reasoning Level**. Switching levels mid-thread forces a full-price recompute of your entire history; steer locally via per-message nudges, Advisor, or Side Chat, and start a fresh session when changing levels between stages.

## 1. Under the Hood: How M4 Thinks—and What Causes Runaway Thinking

M4 uses **adaptive, interleaved thinking**. Rather than spending a fixed budget on every turn, it typically front-loads planning on the first step of a new request, then interleaves concise checks between file reads, searches, and test runs—skipping lengthy deliberation altogether on obvious actions.

![Figure 1: Runaway Thinking vs. Focused Adaptive Thinking](https://mintcdn.com/agent-en/wyOWbbZlumTXUxxV/images/code/thinking-and-effort/fig1-thunder-thinking.png?fit=max\&auto=format\&n=wyOWbbZlumTXUxxV\&q=85\&s=1767944cf225ba190ee3409907da1e1a)

Multi-minute runaway thinking on routine work happens when reasoning depth outstrips step complexity, pulling the model into three classic traps:

1. **Blind Pre-Drafting Before Inspecting Files**: Writing hundreds of lines of implementation code, coordinate tables, or styles inside the thinking block before calling a single read or search tool—only to discard all of it once real file paths and interfaces turn out to differ.
2. **Multi-Pass Second-Guessing Loops**: Reaching a clean, valid plan and then second-guessing it (*"Wait, let me reconsider from scratch…"*), re-deriving the exact same design three to five times and burning tens of thousands of output tokens in a single turn.
3. **Overkill on Routine Edits**: Auditing theoretical concurrency edge cases or future architecture migrations just to change a button label, adjust spacing, or run a standard check.

Letting those loops run carries two hidden costs:

* **Collapsed UI pills still bill full output**: MiniMax Code neatly collapses reasoning into a compact *"Thought"* pill, but **every raw reasoning token generated behind the scenes counts toward output usage**—often 5× to 8× larger than the visible code reply on an over-thought turn.
* **Shared single-turn output ceiling**: M4 has a **128K** single-turn max output cap shared across *thinking + visible reply + tool calls*. Excessive thinking slows time-to-first-action and, in extreme cases, exhausts the single-turn output cap and forces retries.

## 2. Knob 1: Calibrate the Reasoning Level—medium / high Daily, max for 3D & Games

In the model selector at the bottom left of the composer, **Reasoning Level** exposes five explicit tiers from lightest to deepest—`low`, `medium`, `high`, `xhigh`, and `max` (alongside `Default`).

Order of operations matters: **always pick the right Reasoning Level first, and use per-message phrasing second.** Reasoning Level is a calibrated model control that sets thinking posture across the whole session, making it far more reliable than leaving the dial mismatched and pleading in prose on every turn.

![Figure 2: M4 Reasoning Levels: medium / high Daily, max for 3D & Games](https://mintcdn.com/agent-en/wyOWbbZlumTXUxxV/images/code/thinking-and-effort/fig2-effort-ladder.png?fit=max\&auto=format\&n=wyOWbbZlumTXUxxV\&q=85\&s=9da9d21fb6576655e058aee8ffbd54a4)

### The Benchmark Divide: Where high Matches max—and Where max Pulls Ahead

Benchmarking across real MiniMax Code tasks shows a clear divide:

* **Simple & everyday engineering (`medium` / `high`)**: On well-scoped features, API wiring, standard bug fixes, and code reviews, **`high` delivers virtually the same result quality as `max`** while responding faster and stretching weekly quota much further.
* **3D, playable games, and complex spatial/system builds (`max`)**: On tasks demanding deep spatial geometry, physics/game loops, intricate visual motion, or gnarly multi-system coupling, `high` still trails `max` noticeably. **Select `max` directly from turn 1 for 3D, game development, and your hardest engineering challenges** to unlock M4's full ceiling.

Pick your level before sending the first message of a session:

| Reasoning Level | Thinking Posture | Best-Fit Workloads | Latency & Quota Feel |
| :- | :- | :- | :- |
| **`low`** | Minimizes or skips deliberation; jumps straight to action | Code-scouting subagents, formatting, comments, copy & minor style tweaks | Fastest response, lowest spend (★☆☆☆☆) |
| **`medium`** | **Daily flow**: acts directly on clear steps, reasons concisely on multi-step logic | Well-scoped features, implementing settled specs, unit tests, routine refactors | Sweet spot of speed and quality (★★☆☆☆) |
| **`high`** | **Daily mainstay**: reasons thoroughly where needed; matches `max` on standard tasks | Module design, bug root-cause analysis, standard full-stack web apps, code review | Best ROI for everyday engineering (★★★☆☆) |
| **`xhigh`** | Explores alternatives more readily to maintain coherence across long chains | 30+ minute cross-module refactors, complex state machines, backend migrations | Step-up tier for long multi-file runs (★★★★☆) |
| **`max`** | **Full ceiling**: unconstrained depth; noticeably stronger on spatial & complex systems | **3D scenes & modeling, playable game dev**, rich motion artifacts, hardest race conditions | Top pick for spatial & game builds (★★★★★) |

## 3. Knob 2: Per-Message Steering—One Trailing Line, 100% Cache Safe

Real coding sessions mix heavy and trivial steps: one turn unpacks coupled state transitions, while the very next turn just tweaks button copy, adjusts spacing, or executes an already-agreed plan.

For those **single-turn shifts**, you don't need to touch the bottom-left Reasoning Level (which would break your prefix cache). Append one short steering sentence to **just that user message** to speed up or deepen the current turn alone:

![Figure 3: Per-Message Steering: One Line at the End, 100% Cache Safe](https://mintcdn.com/agent-en/wyOWbbZlumTXUxxV/images/code/thinking-and-effort/fig3-per-message-steering.png?fit=max\&auto=format\&n=wyOWbbZlumTXUxxV\&q=85\&s=06aeafcf92cdd2f6385656e94c4495ad)

| Single-Turn Situation | One-Line Nudge to Append | What It Does |
| :- | :- | :- |
| **Plan is settled; time to edit files** | `Apply the agreed plan directly without re-evaluating alternatives.` | Skips re-planning from scratch and moves straight into file edits |
| **Copy, spacing, or minor field tweak** | `Make this change directly without deliberating.` | Encourages skipping extended thinking on trivial edits |
| **Quick factual check or verdict** | `Give me the direct verdict and key reason without extended analysis.` | Keeps both thinking and visible prose tight |
| **One thorny step inside a `medium` / `high` session** | `This step touches coupled state and concurrency—think carefully through call chains and regression risks before editing.` | Temporarily deepens reasoning for one turn without breaking your session cache |
| **Subtle bug needing verification before edits** | `Think through candidate failure paths and verify with tools first before changing code.` | Guides interleaved tool verification before committing to a fix |

> [!WARNING]
>
> **Don't force "do not think" prompts onto genuinely hard tasks.**
>
> On 3D scenes, game physics loops, subtle race conditions, or 15-file refactors, start the session at `max` or `high` and let M4 reason thoroughly. Forcing *"Answer directly without deliberating"* onto a hard problem pushes the model into single-pass guesses that usually take more turns to fix. Reserve cooling nudges for steps where **the plan is already settled** or **the edit is truly trivial**.

## 4. Cache & Quota Math: Why Flipping Levels Mid-Session Costs More

Once you combine session Reasoning Levels with per-message nudges, avoid one counterintuitive trap: **flipping the Reasoning Level halfway through a 200K-token thread and watching your weekly quota drop faster on the very next turn.**

![Figure 4: Why Switching Reasoning Levels Mid-Session Drains Quota Faster](https://mintcdn.com/agent-en/92ZiKqOyRnWuJDuS/images/code/thinking-and-effort/fig4-cache-and-quota.png?fit=max\&auto=format\&n=92ZiKqOyRnWuJDuS\&q=85\&s=39452b15e0c33362ec1383a8a93456ee)

### Why It Happens: Prefix Cache Binds to Model + Reasoning Level

An Agent coding loop re-sends the entire active workbench—conversation history, inspected files, tool outputs, and preserved thinking blocks—on every step:

* **When Model + Reasoning Level stay constant**: All 150K–250K tokens of prior context hit the **prefix cache**, so each step mostly pays for the small incremental delta.
* **When you flip Reasoning Level mid-session**: Because the active reasoning configuration is part of the cached prefix, changing it at 200K tokens—even downward from `max` to `medium`, or flipping back and forth—**invalidates the prefix cache**. The very next request has to recompute all 200K tokens at uncached input weight, dwarfing whatever output tokens you hoped to save on a single turn.

### Three Habits That Stretch Your M Plan Weekly Quota

M4 is included across every paid M Plan tier with **no 5-hour cap (consuming weekly quota only)**. Combine these three habits to get two to three times more mileage out of your weekly allowance:

1. **Pick your level at turn 1 and hold it steady**: Glance at the bottom-left selector before starting—`medium` for clear specs, `high` for standard modules and bugs, `max` for 3D and games—and avoid toggling it back and forth once context builds up.
2. **Use Per-Message Nudges, Advisor, and Side Chat for mid-run shifts**:
   * Nudge single turns faster or deeper with a one-line prompt suffix while keeping your session level and prefix cache 100% intact;
   * When driving execution on `medium` (or a **Flash model** such as **DeepSeek-Flash** or **M3.1-Flash**), enable **Advisor** with M4 for high-stakes checkpoints or type `/` → **Side Chat** for quick detours—neither touches your main thread's cache.
3. **Hand off in a fresh session when changing stages**: After using `M4 · max` to nail a core 3D engine loop or system architecture, don't flip levels inside a bloated 250K transcript for routine polish and unit tests. Ask M4 for a concise **Goal / Settled Plan / Scope / Acceptance Checks** summary, open a **new session** set to `M4 · medium` (or a **Flash model**), and build cleanly on the default **400K** window.

## Quick Checklist

* **Match level to complexity**: `low` for scouting, `medium` for clear specs, `high` for daily engineering, and **`max` for 3D, games, and your hardest builds**.
* **Nudge per message**: Append *"Make this change directly without deliberating"* on trivial steps or *"Think carefully through edge cases"* on tricky ones—only affects one turn and preserves 100% of your cache.
* **Never flip back and forth mid-thread**: Prefix cache binds to `Model + Reasoning Level`; hold your level steady once history grows, and use **Advisor** or **Side Chat** for backup.
* **Hand off across stages**: Summarize **Goal / Settled Plan / Scope / Acceptance Checks** and open a fresh session whenever you step down to routine implementation.

## Related guides

> [card] [Model Pairing](https://agent.minimax.io/docs/code/get-started/model-pairing.md)
>
> Let M4 think and review while Flash scouts and builds across five visual cards.

> [card] [Context & Compaction](https://agent.minimax.io/docs/code/get-started/context-and-compaction.md)
>
> See how two-stage loss-aware compaction works and why 400K saves 60%–75% quota over 1M.

> [card] [Advisor](https://agent.minimax.io/docs/code/agents/advisor.md)
>
> Keep a fast main model moving while consulting M4 at key architectural checkpoints.

> [card] [Tips](https://agent.minimax.io/docs/code/get-started/tips.md)
>
> Learn Plan, Rewind, Side Chat, Compact, Fork session, and other 10-second desktop workflows.
