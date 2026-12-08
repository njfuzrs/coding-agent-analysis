---
status: mirror
era: timeless
last_verified: 2026-12-08
title: "Input and Context"
lang: en
menu: "Kimi Code Desktop"
source: https://www.kimi.com/code/docs/en/kimi-code-desktop/input-and-context.html
---

# Input and Context

Use the Composer to describe tasks, provide relevant materials, reference existing content, or invoke commands. While a task is running, you can also send follow-up requirements, adjust direction, or compact the context.

## Provide context

When describing a task, state the goal first, then add relevant information—this usually helps the Agent understand the task faster.

| Entry | How to trigger | What it does |
| --- | --- | --- |
| Add attachments | Paste, drag, or click **+** | Upload screenshots, documents, images, videos, or other materials as context for the current task |
| Insert `@` mentions | Type `@` | Reference workspace files or folders, including files ignored by `.gitignore`, so the Agent can locate the relevant code or material. With experimental [Session mentions](settings-and-extensions.md#lab) enabled, open Sessions to search for and reference other sessions |
| Insert `/` commands | Type `/` | Invoke built-in commands or saved extension commands to reuse fixed workflows; type `/` after a space or newline mid-draft to insert a [skill tag](settings-and-extensions.md#skills) directly |
| Screenshot | Click **+** and choose Screenshot, or use the shortcut macOS: `Shift + Cmd + S` Windows: `Shift + Ctrl + S` | Select a screen region and add comments, or inspect magnified pixels and coordinates under the cursor and copy HEX or RGBA color values; grant the permission as prompted on first use |
| Comment and add to conversation | Select content, then choose **Comment** or **Add to conversation** | Quote text, code, or tool results from the conversation into the current task, making it easier to follow up or adjust direction |

Long pasted text automatically folds into a snippet in the Composer; click it to view or edit the full text before sending it in full. To automatically mention pasted images, enable this option under **Settings → Agent & Sessions → Composer**.

You can also provide error logs, reproduction steps, expected behavior, verification commands, and the directories, files, or behavior that must not be changed.

Screenshots capture any region of the screen. To annotate a specific element or region on a web page and send it to the Agent, use the built-in browser's [annotation feature](built-in-browser.md#annotate-and-send-feedback) instead.

## Follow up and adjust direction

While a task is running, you can send follow-up input to adjust the direction, such as narrowing the scope, adding constraints, asking for an explanation first, stopping the current action, or having the Agent continue with new requirements.

Messages sent while a turn is running steer into that turn immediately by default. To queue them instead, set **Send while running** to **Queue** under **Settings → Agent & Sessions → Composer**. You can also press `Command + S` on macOS or `Ctrl + S` on Windows to steer the current input immediately.

Steered messages show unread, read, and insertion states so you can confirm whether your follow-up has entered the active turn.

Asking the Agent to stop the current action via a message counts as follow-up input. Pausing, resuming, and cancelling Goal mode, and stopping background tasks, are handled in their respective task controls—see [Task Execution and Review](task-execution-and-review.md).

## Common commands

Type `/` to invoke built-in commands or saved extension commands and reuse fixed workflows. Common commands include:

| Command | Purpose | Details |
| --- | --- | --- |
| `/compact` | Compact the current context; view the compaction info in the right panel afterward. Sent while the Agent is running, it waits in the queue and executes when its turn comes | [Right panel](./interface-and-sessions.html#right-panel) |
| `/new` | Start a new session | [Project and Session Management](./project-and-session-management.html) |
| `/fork` | Fork the current session, deriving an independent copy with the full conversation history |  |
| `/export` | Export the session |  |
| `/reload` | Reload the session to immediately apply external AGENTS.md, skill, or config changes; unavailable while the session is generating |  |
| `/plan` | Enter plan mode: the Agent proposes an execution plan first and only makes changes once confirmed | [Task modes](./task-execution-and-review.html#task-modes) |
| `/goal` | Start goal mode and set an ongoing objective |  |
| `/swarm` | Use multiple subagents to work on a task in parallel |  |
| `/undo` | Undo the most recent message without reverting code changes; opens the selector without an argument | — |
| `/status` | View the current session status | — |
