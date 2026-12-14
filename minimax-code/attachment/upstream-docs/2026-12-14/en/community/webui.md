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

# WebUI

> Run MiniMax Code Web locally and use your browser to give instructions, follow progress, and approve permissions.

> [!NOTE]
>
> WebUI is a community project, developed and maintained by [Jia Xiaoyuan (贾晓源, @Fectivnfy112357)](https://github.com/Fectivnfy112357), and is now open source on GitHub: [mcode-webui/minimax-code](https://github.com/mcode-webui/minimax-code). First-party code defaults to the MIT license; third-party components keep their own licenses (see the repo's [license status](https://github.com/mcode-webui/minimax-code/blob/main/LICENSE-STATUS.md)). Thank you, Jia Xiaoyuan, for contributing to the MiniMax Code community!

> [!TIP]
>
> **0.1.8 is out**: more efficient turn rendering and much better UI-thread performance, plus a large batch of bug fixes and reorganized core modules, so it's lighter and faster.

MiniMax Code Web is the browser client for MiniMax Code. You open a local address in your browser and give instructions; the agent runs in a local process. Reading files, running commands, editing code, opening a browser, and permission approvals all happen on your own machine.

WebUI is a peer of the desktop app and the terminal client, not a web wrapper around either one. All three implement the same session protocol, so your account, session history, skills, plugins, memory, and scheduled tasks are the same wherever you open them.

> [!NOTE]
>
> WebUI is still evolving. Labels in the UI follow the version installed on your machine. For installation, configuration, and known limits, the [GitHub repo](https://github.com/mcode-webui/minimax-code) README is the source of truth; report bugs and requests in [WebUI Issues](https://github.com/mcode-webui/minimax-code/issues).

> [!NOTE]
>
> Screenshots on this page show the Chinese UI.

## What it's good for

| Scenario | Description |
| - | - |
| Remote development | Run WebUI on your laptop and give instructions, follow progress, and approve permissions from a browser |
| Watching long tasks | Let the agent run a long workflow and check changes, terminal output, and subtasks at any time |
| Reviewing changes | Read diffs in the workspace panel, review file by file, and undo or roll back a turn |
| Scheduled automation | Plan work in Scheduled Tasks; it runs on time and writes results back to the session |
| Working from your phone | After pairing the mobile app, add instructions, approve permissions, and check progress from your phone |
| One source for every client | Desktop, terminal, and browser share the same account, skills, plugins, memory, and scheduled tasks |

## Install and start

Install a supported Node.js version (22.19+ on 22.x, 24.2+ on 24.x, 25, or 26), then run:

```bash theme={null}
npm install --global @minimax-webui/minimax-code
mcode-webui
```

With npm 12 or later, explicitly allow the native dependency install scripts:

```bash theme={null}
npm install --global @minimax-webui/minimax-code --allow-scripts=better-sqlite3,bufferutil,node-pty,utf-8-validate
```

The service listens on `http://127.0.0.1:2233/` by default and opens your default browser when launched in an interactive terminal. Keep the process running while you work; press Ctrl+C to stop it. To use another port, set `WEBUI_SERVER_PORT`.

Check the installed command without starting the service:

```bash theme={null}
mcode-webui --version
mcode-webui --help
```

WebUI has its own npm package and launcher, `mcode-webui`. The CLI installer installs `mcode`; one doesn't replace the other. To build from source, see [Build from source](https://github.com/mcode-webui/minimax-code#build-from-source) in the repo README.

### Uninstall

Stop WebUI with Ctrl+C, then uninstall with the same npm you installed it with:

```bash theme={null}
npm uninstall --global @minimax-webui/minimax-code
```

Uninstalling leaves the data directory in place. Back up account configuration and sessions before deleting data, and check whether another CLI or WebUI install shares the directory.

## Open the page

If the browser doesn't open on its own, visit the address printed in the terminal (`http://127.0.0.1:2233/` by default). The address carries an access token generated for this launch, which the page uses to connect to the local WebSocket service.

![WebUI home](https://mintcdn.com/agent-en/xNmZzH3iAXrG3Mfs/images/cli/webui/01-home.png?fit=max\&auto=format\&n=xNmZzH3iAXrG3Mfs\&q=85\&s=21d2c3df7c49526b6665e036a1202a25)

## Create your first task

1. On the home page, click **Select folder** and choose the project directory you want to work on. Sessions without a directory are grouped under **No project**.
2. Type a goal in the input box, for example "Get this repo running and fix the failing tests."
3. Click send. The agent reads files and runs commands in that directory. When an action needs permission, a confirmation appears above the input box; click approve.

## Core workflows

### Work modes

Switch in **Settings → General → Mode**:

| Mode | Characteristics | Best for |
| - | - | - |
| For development | Keeps technical details and developer tools | Writing code, changing projects, running tests, debugging pages |
| For everyday work | Same capability, fewer technical details | Documents, research, spreadsheets, office automation |

![Settings (General)](https://mintcdn.com/agent-en/xNmZzH3iAXrG3Mfs/images/cli/webui/08-settings.png?fit=max\&auto=format\&n=xNmZzH3iAXrG3Mfs\&q=85\&s=5444440803ddbcd52f5a1bc640ebf7be)

### Projects and sessions

Sessions are grouped by project directory. The agent can only see a directory's files, commands, and changes after you select it.

The left sidebar has New, Import session, workspace entries (Plugins, Scheduled Tasks, Apps, Remote), Pinned, and project groups. Account and settings are at the bottom.

| Action | Description |
| - | - |
| Import session | Import history from a session file |
| Pin | Keep important sessions at the top of the sidebar |
| Archive | Hide sessions you rarely use; find them again under Archived tasks |
| Search | Find past sessions or run commands by keyword |
| Quick navigation | Jump back to a specific turn in a long conversation |

### Permissions

The permission switch is at the bottom left of the input area:

| Mode | Behavior |
| - | - |
| Ask for approval (default) | Asks before each file write, command, or external action |
| Full access | Stops asking; use it in environments you already trust |

When the agent needs clarification it sends a questionnaire, and when it needs permission it shows a confirmation card. You answer both right in the conversation.

### Code review

There are three ways to review:

* Type `/` and choose the `code-review` command to review the whole repository.
* Click **Review** on a change card in a reply to see that turn's diff.
* Open the **Changes** tab in the workspace panel to review all changes by file, and undo or roll back a turn.

![Conversation and change card](https://mintcdn.com/agent-en/xNmZzH3iAXrG3Mfs/images/cli/webui/06-transcript.png?fit=max\&auto=format\&n=xNmZzH3iAXrG3Mfs\&q=85\&s=efca075ef3376938025591b20071469e)

Inline comments on selected text and reply feedback from the desktop app aren't available in WebUI yet. Write feedback directly in the conversation instead.

## Workspace panel

The workspace panel sits to the right of the conversation as a row of tabs. Each tab is a fixed slot whose content can be replaced in place: if you open a page in a new tab and then navigate elsewhere, it stays the same tab.

| Tab | Purpose |
| - | - |
| Files | Browse the workspace file tree and preview files |
| Changes | The current change set: per-file diffs, review, and rollback |
| Terminal | Open a terminal in the project directory |
| Canvas | An infinite canvas where image, video, and text nodes can be arranged and connected |
| Web | Pages opened in the built-in browser, with back and forward |
| Apps | Pages of installed Mini Apps |

A new tab offers five entries (Changes, Terminal, Canvas, Apps, Files) and an address bar for typing a URL.

![Workspace panel](https://mintcdn.com/agent-en/xNmZzH3iAXrG3Mfs/images/cli/webui/07-workspace-panel.png?fit=max\&auto=format\&n=xNmZzH3iAXrG3Mfs\&q=85\&s=4af2f425885ba05f468df4c60c258280)

### Built-in browser

Browser Use runs either in an isolated Chromium or through a paired Chrome / Edge extension. Once paired, the agent can operate real browser pages; availability depends on the selected provider and setup.

### Appearance and shortcuts

**Settings → General → Appearance** switches between light, dark, and system. The personalization page has theme settings, and the shortcuts page lets you view and rebind input shortcuts.

## Agent capabilities

* **Goal**: Use `/目标` (Goal) to give the agent a verifiable end goal. It keeps going until the goal is met or it gets blocked.
* **Agent Team and custom agents**: Team mode splits work across several agents that check each other. In plugin management you can assign an agent to run a specific plugin.
* **Mini Apps**: **Apps** lists the Mini Apps available on this machine; click one to open it in a tab on the right.
* **Plugins and skills**: **Plugins** has two tabs, Plugins and Skills. Browse plugins by category, see install status on each card, or import a plugin from a GitHub repository.
* **MCP servers**: Connect external tools and data sources in plugin management. Local stdio and remote HTTP transports are supported; HTTP lets you set headers, parameters, and more.
* **Memory**: Maintain memory and global instructions in settings. Memory keeps long-term preferences and project conventions; global instructions apply to every session.

![Plugins and skills](https://mintcdn.com/agent-en/xNmZzH3iAXrG3Mfs/images/cli/webui/02-plugins.png?fit=max\&auto=format\&n=xNmZzH3iAXrG3Mfs\&q=85\&s=4b9c4d72a6aa72015a1810fb7f562766)

![Mini App list](https://mintcdn.com/agent-en/xNmZzH3iAXrG3Mfs/images/cli/webui/04-mini-apps.png?fit=max\&auto=format\&n=xNmZzH3iAXrG3Mfs\&q=85\&s=13f9a57079222a8b786128f30ab9c40f)

## Automation and remote

### Scheduled tasks

Tasks run on schedule and write results back to their session. Four templates are built in:

| Template | Description |
| - | - |
| Daily summary | Review project progress and to-dos at the end of the day |
| Weekly plan | Lay out the week's priorities at the start of the week |
| Periodic project check | Check code changes on a schedule and summarize what needs attention |
| One-time reminder | Create a scheduled task for a single item |

When editing a task you set its name, request, and the agent that runs it. The list shows upcoming tasks and past runs.

![Scheduled tasks](https://mintcdn.com/agent-en/xNmZzH3iAXrG3Mfs/images/cli/webui/03-schedule.png?fit=max\&auto=format\&n=xNmZzH3iAXrG3Mfs\&q=85\&s=7cc44a2737e1b97e4a02351b6bf38ded)

### Remote control and IM

The **Remote** page has two tabs:

* **Remote control**: Pair with the mobile app. The pairing code is single-use, never written to disk, and never sent back to the browser. After the service restarts it reconnects on its own, so you don't need to pair the phone again.
* **IM**: Bind IM channels such as Feishu or WeChat to the local agent. You can then give tasks, see results, and approve permissions from chat. Channel status and message filter rules are managed here too.

![Remote control and IM](https://mintcdn.com/agent-en/xNmZzH3iAXrG3Mfs/images/cli/webui/05-remote.png?fit=max\&auto=format\&n=xNmZzH3iAXrG3Mfs\&q=85\&s=a622300ae8f7ec2f0aab5624c94d2d42)

## Models and account

* **Usage**: **Settings → Usage & Models** shows quotas such as the 5-hour limit, weekly limit, and video limit, plus context window usage. The account menu has a daily check-in; consecutive check-ins earn points.
* **Models**: Use MiniMax account models or the official MiniMax API, or add your own provider in **Settings → Usage & Models → Custom models** with its endpoint and API key, then choose a model. Supported API formats include `openai-completions`, `openai-responses`, and `anthropic-messages`.

## Differences from the desktop app

| Capability | WebUI | Notes |
| - | - | - |
| Device-to-cloud task handoff | Not supported | Cloud sessions and handoff are desktop features |
| Inline comments / reply feedback | Not supported | Desktop feature |
| Change graph | Not supported | The desktop workspace panel shows commit history and branches |
| Quick window | Not applicable | Desktop only |
| App self-update | Not applicable | Upgrade through the npm package |
| Computer use | Available as a plugin | "Computer Use" in the plugin marketplace |
| Voice input | Not available yet | The voice settings page is disabled |
| Data directory migration | Not supported | The location is shown only |
| Naming web tabs | Isolated browser only | Edge / Chrome pages can't be named |

### Known limitations

* Some services are desktop-only, and WebUI hides their entries.
* The progress panel is unavailable when the window is narrower than 1080px.
* When the sidebar is collapsed, navigation items aren't shown.

## FAQ

**The page keeps showing "Loading projects and sessions"?**

The service usually isn't ready or the connection was refused. Check the connection indicator in the status bar at the bottom left; refreshing the page fetches a new credential.

**The agent says no model is available?**

Check the model source and credentials in **Settings → Usage & Models**.

**Can't find a feature?**

Some capabilities sit behind a switch. Check authorization and enablement in **Settings → Browser** or on the plugin and MCP pages.

**Can I access it from another machine?**

The service binds to loopback by default. To reach it on your LAN, start it with `WEBUI_HOST=0.0.0.0` (optionally `WEBUI_OPEN_BROWSER=0`) and open the printed LAN URL, which includes the per-launch token. For remote Mini Apps, the shared Mini App port must be reachable too. Project folders and terminals then belong to the machine running the server. Don't expose it directly to the internet.

**Can it share an account with the terminal client?**

Yes. The data directory `~/.minimax` (override with `MINIMAX_DATA_DIR`) shares the same login, skills, and plugins with the CLI.

## Quick reference

| Item | Value |
| - | - |
| Start command | `mcode-webui` |
| Default address | `http://127.0.0.1:2233/` |
| npm package | `@minimax-webui/minimax-code` |
| Node.js | 22.19+ (22.x), 24.2+ (24.x), 25, 26 |
| Bind address | `WEBUI_HOST`, default `127.0.0.1` |
| Port override | `WEBUI_SERVER_PORT`, default `2233` |
| Mini App port | `WEBUI_MINIAPP_PORT`, default `49152` |
| Auto-open browser | `WEBUI_OPEN_BROWSER`, set `0` to disable |
| Data directory | `~/.minimax` (override with `MINIMAX_DATA_DIR`) |
| Source and feedback | [mcode-webui/minimax-code](https://github.com/mcode-webui/minimax-code) (MIT) |
