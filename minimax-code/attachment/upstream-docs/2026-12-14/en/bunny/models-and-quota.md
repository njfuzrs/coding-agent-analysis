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

# Model Pairing & Quota

> Understand how the Bunny assistant model and task model split your quota, choose a model preset, and stretch your quota.

Bunny gets the work done with two models working together: a **Bunny assistant model** and a **Task model**. Picking the right preset keeps output quality high while keeping quota usage predictable.

## How to Pair the Main Chat and Task Models

In a parallel-task evaluation covering more than a hundred engineering and knowledge-work scenarios, we compared the usage split and delivery quality of different "Bunny assistant model × Task model" combinations.

The results show that when several tasks run at once, about 90% of usage lands on the **Task model** that researches, reads and writes files, and produces deliverables, while the **Bunny assistant model** in the main chat takes roughly 10%. In everyday use, depending on how much of the conversation is discussion versus execution, the task model usually carries 70% to 90% of usage. The main chat assistant draws on a smaller share of your quota, yet it sets the ceiling on how well your requirements are understood, how tasks are broken down, and how the final result is checked.

We therefore recommend giving the strongest **MiniMax M4** to the **Bunny assistant model**, and a fast, economical **Flash model** (such as **DeepSeek V4.1 Flash** or **MiniMax M3.1 Flash**) to the **Task model**. This pairing holds delivery quality steady while cutting parallel usage substantially.

For everyday multi-item work, stick with the recommended **Balanced** mode. Switch to the all-MiniMax-M4 **Ultimate** mode when you hit highly coupled engineering work or a task with a very high single-run ceiling.

![Figure 3: Model pairing for the main chat and tasks](https://mintcdn.com/agent-en/92ZiKqOyRnWuJDuS/images/bunny/fig5-model-pairing.png?fit=max\&auto=format\&n=92ZiKqOyRnWuJDuS\&q=85\&s=ccd4dc7a186e4dffcb847f65d476050f)

Figure 3: Model pairing for the main chat and tasks

## Choose a Model Preset

Go to **Bunny Settings → General → Models** to switch presets, or select **Custom** to pick individual models, reasoning effort levels, and any third-party models you connect yourself. For everyday multi-item work, use the **Balanced** mode.

| Mode | Model Combination (Assistant / Task) | Best For | Quota Usage |
| - | - | - | - |
| **Fast** | MiniMax M3.1 Flash (Medium) / MiniMax M3.1 Flash (Medium) | Lightweight tasks and routine note organization | Low |
| **Balanced** | MiniMax M4 (Medium) / MiniMax M3.1 Flash (High) | Everyday parallel multi-item workflows | Medium |
| **Ultimate** | MiniMax M4 (High) / MiniMax M4 (High) | Complex architecture refactors and deep analysis | High |
| **Custom** | Free choice of models and reasoning effort | Switching the task model to DeepSeek V4.1 Flash, third-party models, or specific preferences | Varies |

In the recommended **Balanced** mode, the Bunny assistant runs at Medium reasoning effort to stay responsive, while the task model runs at High effort to protect deliverable quality. This suits everyday multi-item work. For visual page design, complex code refactors, or tasks with a very high single-run ceiling, switch to **Ultimate**, or pick **DeepSeek V4.1 Flash** or another stronger task model under **Custom**.

Changes to the model or reasoning effort apply to newly dispatched tasks; tasks already running keep their original configuration. To share quota with your own API or third-party models, specify them separately under **Custom**.

![Bunny Settings → General → Models: the default Balanced mode and four presets](https://mintcdn.com/agent-en/sgbON9UW80wzPXnC/images/bunny/fig6-model-presets.png?fit=max\&auto=format\&n=sgbON9UW80wzPXnC\&q=85\&s=47b2730e9b43f5588a2701c9e7739dd2)

Bunny Settings → General → Models: the default Balanced mode and four presets

## Tips to Stretch Your Quota

* **Match the preset to task difficulty**: Use **Balanced** for daily multi-item work, drop to **Fast** for lightweight organization, and reserve **Ultimate** for deep analytical tasks.
* **Lower task reasoning effort on simple jobs**: Under **Custom**, stepping down the task model's reasoning effort on straightforward jobs both speeds up turnaround and reduces usage.
* **Iterate instead of restarting from scratch**: State your goal and output format clearly up front. When refining deliverables, quote the existing task to keep editing instead of dispatching a brand-new run.

## Next Steps

* Review security guardrails and common troubleshooting steps in [Security & FAQ](https://agent.minimax.io/docs/bunny/security-and-faq.md).
