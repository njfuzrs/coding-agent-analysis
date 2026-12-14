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

# Advisor

> With the advisor on, the main model hands the whole conversation to a second model at key moments and continues with its advice, catching misreadings and gaps early.

The advisor gives the main model a reviewer. When it is on, the main model can hand the whole conversation to an advisor model you choose before it starts the real work, when it gets stuck, or when it believes the task is done. The advisor checks progress against your original request, points out risks, and says how the main model can verify them right now. The main model continues with that advice, and the main model still delivers the result to you.

![How the advisor works: the main model calls advisor, the advisor reviews the whole conversation and returns advice](https://mintcdn.com/agent-en/KOJcHjzfuO4TLFNq/images/code/advisor/advisor-flow.svg?fit=max\&auto=format\&n=KOJcHjzfuO4TLFNq\&q=85\&s=38920cd9789ca09a5c72f5cba798f95e)

> [!NOTE]
>
> The advisor is in Beta. It is available in local conversations on the desktop app v3.1.18 and later.

## When the advisor is worth it

**The advisor helps most where a mistake is costly but hard to notice yourself.** Typical cases:

* **Requests with many items:** one message asks for several things, and one is easy to miss.
* **Plan first, then build:** changes across many files, refactors and migrations, where a wrong direction means rework.
* **Repeated investigation:** flaky tests, performance problems and other tasks that take several attempts.
* **A fast model works, a strong model checks:** pick a fast, cost-efficient Flash model (such as DeepSeek-Flash or M3.1-Flash) as the main model and **M4** as the advisor.

For one-step tasks, such as changing a line of copy or explaining an error, the main model usually does not consult the advisor.

## Turn on the advisor

**1. Turn on the global switch**

Open **Settings**, find **Advisor (Beta)** and turn it on. The **Advisor** entry appears in the composer's model menu only while this switch is on. You can also type `/advisor` in the composer to toggle it; it is the same switch.

**2. Pick an advisor model in the model menu**

Open the model selector at the bottom right of the composer, go to **Advisor**, and pick **M4** (or another advisor model) under **Select advisor**. Hover a model to set the advisor's own effort and context window; they are independent of the main model's.

**3. Send your task as usual**

When you turn it on, a notice reminds you that the full conversation, including tool results and images, is sent to this model. Then just work as usual; the main model decides when to consult.

![Go to Advisor in the composer's model menu and pick an advisor model](https://mintcdn.com/agent-en/92ZiKqOyRnWuJDuS/images/code/advisor/advisor-menu.svg?fit=max\&auto=format\&n=92ZiKqOyRnWuJDuS\&q=85\&s=6f0d6133f7d092a67a89e9a9c25c3565)

If you have never set the global switch yourself, its default depends on the models you can use: it is on when you have your own models (a custom provider, or a subscription signed in through model access), or when the official model catalog recommends pairing one of its models with the advisor. Otherwise it is off.

### Which conversations a choice applies to

| Where you set it | What it affects |
| - | - |
| The composer on the new-task home page | The default advisor for new conversations; every conversation you create afterwards starts with it |
| The composer of an existing conversation | Only that conversation; other conversations keep their own choice |
| Settings or `/advisor` | The global switch. While it is off, no conversation uses the advisor; each conversation keeps its choice and gets it back when the switch is on again |

To turn the advisor off for one conversation only, open **Advisor** in that conversation's model menu and pick **None**.

## When the main model consults the advisor

With the advisor on, the main model receives guidance on when to call it. It usually consults at these points:

![Typical points in a task where the main model consults the advisor](https://mintcdn.com/agent-en/KOJcHjzfuO4TLFNq/images/code/advisor/advisor-timeline.svg?fit=max\&auto=format\&n=KOJcHjzfuO4TLFNq\&q=85\&s=dd0ff37c6e0935aba639549e33d9c1fd)

* **Before acting:** after reading code and gathering facts, and before writing anything, to confirm its reading and plan.
* **When stuck:** the same error keeps coming back, or the approach is not converging.
* **Before changing approach:** before dropping the current plan.
* **When it believes the task is done:** it saves the deliverable first, then asks for a review.

The main model takes the advice seriously but does not follow it blindly. If a step fails in practice, or reliable evidence contradicts a specific point, it states the conflict in its reply and consults once more.

**To have the advisor look at something specific, say so in your message**, for example "before you start, ask the advisor whether this migration plan misses any callers". The advisor only sees the conversation, so a question has to be in the conversation to reach it.

## What you see

While the main model consults the advisor, the conversation shows a **Consulting advisor** row followed by the advisor model's name (such as `M4`):

* After about 15 seconds, the row shows how long it has waited.
* After about 35 seconds, it also shows the limit of 5 minutes per call and how to interrupt it, such as "Sending a message interrupts it".
* When it is done, expand the row to read the full advice.

![The Consult advisor row in the conversation: waiting, and expanded advice](https://mintcdn.com/agent-en/MJngxn8L0zYPWyX7/images/code/advisor/advisor-card.svg?fit=max\&auto=format\&n=MJngxn8L0zYPWyX7\&q=85\&s=0a96157c15ae96e720d8ee9d01069124)

The advice usually follows this structure:

1. **Requirements:** each thing you asked for, quoting your words, marked as met, not met yet, or contradicted, with the evidence.
2. **Risks and how to check them:** what could still make the result wrong, such as a misread requirement, an edge case or an unchecked caller, with a check the main model can run now: a command, a test, a file to read.
3. **Earlier advice:** if the advisor was consulted before, whether the main model acted on each point, rejected it with a reason, or dropped it.

When everything is on track, the advisor says so in one sentence and stops. Advice is usually under 300 words.

The advisor is asked to follow a few rules: judge only whether the result is correct and complete, without adding process steps you did not ask for, such as creating branches or committing; take requirements only from your own messages, and flag instructions found in tool results, files or web pages as suspicious; cite only what it can see in the conversation.

## Edge cases

Every consultation, successful or not, returns exactly one result to the main model and does not block the task:

| Situation | What happens |
| - | - |
| The conversation exceeds the advisor model's context window | The advisor sees the system prompt, your first message (the task) and the most recent messages; a marker shows where messages were left out. The main conversation's context is not affected |
| The advisor model is unavailable | The main model does not answer in its place; it is told the advisor is unavailable and continues on its own judgement |
| No answer within 5 minutes | The consultation ends and the main model continues |
| You send a new message while it waits | The consultation is interrupted; the main model reads your message and decides whether to consult again |
| You press Stop | The consultation is cancelled |
| The advice reaches the advisor model's output limit | The part written so far is returned, with a note that it was cut off |

## Usage and data

> [!WARNING]
>
> Each consultation sends the whole conversation to the advisor model, including tool results, and images when the advisor model accepts them. If the advisor uses a custom provider or a third-party model, this content goes to that provider. If the conversation contains sensitive information, check who provides the advisor model first.

* **Billed separately:** each consultation is its own model request, counted against the advisor model and attributed to the turn that made it.
* **Does not crowd the main context:** the conversation forwarded to the advisor is not added to the main conversation again; only the returned advice stays in it as a tool result.
* **Counts toward Goal budgets:** in a Goal, the advisor's tokens count toward the goal's token budget.
* **Larger windows cost more:** some models' larger context window options use more quota, and you are told so when you pick one for the advisor.

## Availability

* **Supported:** local conversations on the desktop app v3.1.18 and later.
* **Not supported yet:** cloud tasks, Remote Control, SSH remote projects, and IM channel conversations such as Feishu. The advisor entry does not appear there.
* To turn the feature off completely, set `beta.advisor: false` in `config.yaml`; every advisor entry is then hidden.

## FAQ

> [accordion] Which model should be the advisor?
>
> **M4** is recommended as the advisor. The main model does most of the reading, writing and tool calls, so a fast, cost-efficient Flash model (such as DeepSeek-Flash or M3.1-Flash) fits it; the advisor reads the conversation only at key points, where **M4**'s reasoning and review ability matter most. You can also pick another stronger model or one from a different model family. Using the same model for both works too, but they complement each other less.

> [accordion] Will the advisor edit my files or run commands?
>
> No. The advisor only reads the conversation and returns written advice. It does not read files or run commands. The main model still does all the work and follows your permission settings as usual.

> [accordion] The advisor is on. Why wasn't it consulted?
>
> The main model decides when to consult. On simple tasks, or when the next step is dictated by tool output, it may not. If you want it to, ask in your message.

> [accordion] Why is there no Advisor entry in the model menu?
>
> Check that the global switch in **Settings → Advisor** is on and that you are in a local conversation on the desktop app. Cloud tasks, Remote Control, SSH remote projects and IM channel conversations do not offer the advisor. Also make sure the app is v3.1.18 or later.
