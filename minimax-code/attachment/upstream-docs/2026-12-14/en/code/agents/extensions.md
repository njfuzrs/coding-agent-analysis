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

# Plugin Extensions

> Have the Agent build an extension that adds a status band above the message box or a panel beside the conversation.

An extension is a small program inside a plugin that adds your own interface to MiniMax Code. You don't need to write code. Describe what you want to the Agent, and it writes the extension and loads it in the current conversation.

An extension can show in three places:

* **Status band**: the strip above the message box, inside its border. All plugins share one band, and each draws a line or two in it to show status or a few buttons.
* **Panel**: a tab in the conversation's side panel on the right, next to tabs such as Files and Browser. It suits content that needs more room.
* **Backdrop** Coming soon: the backdrop behind the conversation, a layer under all the panels. When an extension sets a theme for the conversation, the backdrop shows a picture the plugin draws.

> [!NOTE]
>
> "Extension" here means a plugin extension. It is not the same feature as model access extensions in the usage settings, or the browser extension that connects Chrome.

## What an extension can do

* **Show status and quick actions**: show context usage, a few to-dos, or task progress in the status band, along with a few buttons.
* **Open its own panel**: put a board, a log, or a form in a panel when the content needs more room.
* **Change how the conversation looks** Coming soon: the plugin's backdrop replaces your wallpaper and the plugin's colors replace your color settings. Your font, density, and contrast settings still apply. When the extension clears its theme, or is withdrawn, disabled, or uninstalled, the look goes back to how it was.
* **Add slash commands** Coming soon: add commands to the `/` menu in the message box. A command runs right away when you pick it from the `/` menu, or when you type `/command arguments` and press Enter. For a command with an argument hint, picking it first fills `/command ` into the message box so you can finish the arguments. The result shows as a notice and isn't sent to the Agent.
* **Call the plugin's tools**: call an MCP tool that ships with the plugin when you press a button, for example to sync data or check a status.
* **Remember data**: save data that stays after the conversation ends.
* **Draft messages for you**: fill text into the message box, or offer a grey suggestion. You decide whether to send it.
* **Follow the conversation**: update itself when the Agent finishes a reply or calls a tool.

For the release status of each capability, see [Capabilities and progress](https://agent.minimax.io/docs/extension/progress.md).

## Extension or Mini App

An extension is lightweight. It draws with MiniMax Code's own interface components, so it looks like the rest of MiniMax Code, and it doesn't need its own frontend or backend. A Mini App is more flexible. It has a full frontend and backend: you design the interface yourself, and the backend can fetch data and save results.

| | Extension | [Mini App](https://agent.minimax.io/docs/code/agents/mini-apps.md) |
| - | - | - |
| Interface | MiniMax Code's native components, shown in the status band, panels, and backdrop | A full page you design yourself |
| Data and logic | Fetched and processed through the plugin's MCP tools | Its own backend service, which runs on demand |
| Good for | Status, quick actions, lightweight panels | Full workspaces and complex interactions |

## Have the Agent build one

**1. Describe what you want**

Start your message with `/extension-creator` and describe what you need, for example: `/extension-creator Show my to-dos for today above the message box and let me check them off with one click. Also add a side panel where I can add and delete to-dos.`

**2. The Agent writes the extension**

The Agent writes the code in a development folder for this conversation and tests it first. Reading and writing these files asks for confirmation according to your permission settings.

**3. Allow the preview**

When the Agent is ready to load the extension, a permission card appears. Choose "Only this chat" and later previews in this conversation won't ask again. Choose "Always allow" and no conversation will ask again.

**4. Try it and keep adjusting**

The extension appears as soon as you allow it. If something isn't right, tell the Agent. Changes reload automatically when the turn ends, without asking again.

> [!TIP]
>
> To stop using an extension you're previewing, ask the Agent to "withdraw this extension preview". Its status band, panels, and the services it started go away at once. The files stay, so you can preview it again later.

## Example: a to-do panel

Here's what a to-do extension can look like:

* The status band gets a to-do button that shows how many to-dos are open and how many are due.
* Pressing the button opens a to-do tab in the side panel. To-dos are grouped into Today, Upcoming, Anytime, Someday, and Logbook, and each can have start and due dates, repeats, tags, subtasks, and notes.
* You can hand a to-do to a background Agent and follow its progress in the Subagents list. The Agent in the conversation can also add and update to-dos.
* One list is shared across all working folders.

To build one like it, you can send this request to the Agent:

```text theme={null}
/extension-creator Make a to-do extension: above the message box, show how many of today's to-dos are still open and an "Open" button. The button opens a to-do list in the side panel where I can add, check off, and delete to-dos. Save the data.
```

## Install it for every conversation

A previewed extension works only in the current conversation. Once the extension works, the Agent asks you once whether to install it for every conversation, and installs it only if you agree. Before installing, the Agent tells you what interface the extension adds, which tools it calls, and which local processes it starts.

After installation, the extension appears in plugin management with the source "Personal". To remove it, disable or uninstall it there, like any other plugin.

## Get one from the plugin marketplace

Official plugins can also contain extensions. When you install such a plugin, its extension works in every local conversation. Disabling or uninstalling the plugin turns the extension off too.

## Security and permissions

> [!WARNING]
>
> An extension runs as you. Only install and preview extensions you trust.

Once an extension loads:

* **It can see the conversation**: the messages you send, and the input and output of the Agent's tool calls.
* **It asks before calling an MCP tool**, unless you already have an allow rule for that tool. The card's allow option, "Only this chat", allows only that one call, and the next call asks again.
* **Some actions don't ask**: calling a model (which uses your account's quota) and starting a background sub-agent. The sub-agent's own tool calls still ask according to your permission settings.
* **Its MCP servers run on your computer**: MCP servers in the extension's plugin start as local processes.

## When something goes wrong

If one part of an extension fails or times out 3 times in a row, that part is paused in the current conversation, and other conversations aren't affected. If the whole plugin hangs, crashes, or fails to load, the extension is paused in every conversation that uses the same version.

When the paused part draws the status band or a panel, that place shows "Paused · this session", the last error, and a "Retry" button. Press "Retry" to run it again. If other plugins still draw normally in the same place, the notice doesn't appear. When the backdrop is paused, your own wallpaper comes back, with no notice.

If it keeps pausing, tell the Agent the error and ask it to fix the extension.

## Where you can use extensions

Extensions run in the main window of local conversations in the MiniMax Code desktop app.

## Write your own

To learn how an extension is structured, how hooks and the API work, or to write one yourself, see [Extension Development](https://agent.minimax.io/docs/extension/overview.md).
