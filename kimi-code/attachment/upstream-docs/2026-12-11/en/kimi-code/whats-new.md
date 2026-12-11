---
status: mirror
era: timeless
last_verified: 2026-12-11
title: "What's New"
lang: en
menu: "Kimi Code"
source: https://www.kimi.com/code/docs/en/kimi-code/whats-new.html
---

# What's New

A record of new features and key fixes across Kimi Code products — focused on the changes most worth knowing about.

Latest

Kimi Code Desktop

## v1.7.0 December 10, 2026

#### Go back and forward between viewed sessions

When comparing information across sessions, press `Cmd + [` and `Cmd + ]` on macOS or `Alt + Left` and `Alt + Right` on Windows and Linux, or use your mouse side buttons, to move back and forward through your viewing history. → [Session management](../kimi-code-desktop/project-and-session-management.md#session-management) · [Default shortcuts](../kimi-code-desktop/settings-and-extensions.md#default-shortcuts)

#### View and act on images right in the conversation

Images returned by tools appear inside their tool row so you can expand them in place. Reply images stay compact, and the image viewer adds actions to copy, save, reveal in the file manager, and open with the default app. → [File Preview](../kimi-code-desktop/task-execution-and-review.md#file-preview)

Also in this release: session history opens faster, Lab adds **Unified image and video reading**, and turning on **Session mentions** also shows back and forward buttons at the top left of the window. → [Lab](../kimi-code-desktop/settings-and-extensions.md#experimental)

Kimi Code CLI

## v2.10.0 December 10, 2026

#### Apply Hooks configuration changes immediately

With file watching enabled, saving changes to `[[hooks]]` in `config.toml` applies the new rules to running sessions automatically, without restarting the session or running `/reload`. → [Hooks](../kimi-code-cli/customization/hooks.md#configuration)

#### Batch-schedule Tower subagents via scripts

When you turn on experimental Tower mode with `/tower on`, subagents are orchestrated through the `TowerExec` JavaScript sandbox, letting a single script spawn and check tasks in batches to reduce token usage in multi-agent workflows. → [Tower multi-agent collaboration](../kimi-code-cli/guides/tower.md)

Also in this release: parallel tool calls run in a more predictable order and agent responses are more direct; global full-text search `/api/v1/search` is removed in favor of a built-in `node:sqlite` session index; business workspaces support organization-level instructions, and administrators can set `update_channel` to follow a managed stable update channel. → [Organization-Managed Policy](../kimi-code-cli/configuration/managed-policy.md#managed-update-channel-update-channel)

Kimi Code Desktop

## v1.6.0 December 3, 2026

#### Run sessions in isolated Git worktrees

Choose **Worktree** in the **Environment** selector of a local Git project to run a session on its own branch and directory, keeping parallel tasks from overwriting each other. View and clean up existing worktrees under **Settings → Worktrees**. → [Run sessions in a Git worktree](../kimi-code-desktop/project-and-session-management.md#run-sessions-in-a-git-worktree)

#### Switch between personal and business workspaces

Use the **Workspaces** section in the lower-left account menu to switch between your personal workspace and joined business workspaces, with sessions and plan usage scoped to the active workspace. → [Switch between personal and business workspaces](../kimi-code-desktop/settings-and-extensions.md#switch-between-personal-and-business-workspaces)

#### Insert skill pills mid-draft

Type `/` after a space or newline in a draft to insert a skill tag at the cursor while keeping the surrounding text, without clearing and retyping your draft. → [Skills](../kimi-code-desktop/settings-and-extensions.md#skills)

Also in this release: the redesigned model menu adds recent models, search, and a thinking submenu, and Lab splits options into Beta and Experimental groups with a single switch for all Beta features. → [Lab](../kimi-code-desktop/settings-and-extensions.md#lab)

Kimi Code CLI

## v2.9.0 December 3, 2026

#### Isolate parallel tasks with Git worktrees

Run `kimi -w` to start a new session in an isolated worktree, optionally set a base ref with `--worktree-base`, or use `/worktree` in the TUI to list, create, switch, and delete worktrees. → [Git worktrees](../kimi-code-cli/guides/sessions.md#isolating-work-in-a-git-worktree)

#### Fullscreen TUI by default with conversation search

The terminal UI now starts in fullscreen mode by default, where you can press `Ctrl+F` or run `/find` to search the current conversation. Switch back to Regular under `TUI mode` in `/settings` if you prefer the classic layout. → [Keyboard shortcuts](../kimi-code-cli/reference/keyboard.md#general-shortcuts) · [Slash commands](../kimi-code-cli/reference/slash-commands.md#session-management)

#### Load MCP tools on demand by default

Every MCP server's tools now load on demand by default, and session startup waits at most 2 seconds for initial discovery while slower servers keep connecting in the background, saving context and startup time. → [Loading tools on demand](../kimi-code-cli/customization/mcp.md#loading-tools-on-demand)

Also in this release: switch between personal and business workspaces with `/workspace`, open Lab with `/lab`, and let IT administrators enforce configuration, plugins, and permission boundaries through organization-managed policy. → [Slash commands](../kimi-code-cli/reference/slash-commands.md#account-configuration) · [Organization-Managed Policy](../kimi-code-cli/configuration/managed-policy.md)

Kimi Code Desktop

## v1.5.0 November 25, 2026

#### Edit global AGENTS.md directly

Edit the connected server's global AGENTS.md in **Settings → Agent & Sessions → Custom instructions**. Local and SSH remote projects use the file on their respective hosts. → [Custom instructions](../kimi-code-desktop/settings-and-extensions.md#custom-instructions)

#### Inspect what the model actually receives

Enable experimental Context usage in **Settings → Lab** to inspect context composition in the Composer ring or session info sidebar, with a details panel listing each item the model receives. → [Lab](../kimi-code-desktop/settings-and-extensions.md#lab)

#### Resume active sessions after an update

When restarting to install an update, the confirmation dialog lists sessions that are still running and resumes them by default, so you do not need to describe the task again. → [App settings](../kimi-code-desktop/settings-and-extensions.md#app-settings)

Also in this release: enable Prompt prediction and Session mentions in Lab. → [Lab](../kimi-code-desktop/settings-and-extensions.md#lab) · [Input and context](../kimi-code-desktop/input-and-context.md#provide-context)

Kimi Code CLI

## v2.8.0 November 25, 2026

#### Accept prompt predictions more naturally

Predictions hide while you type and reappear when the input is cleared. Press Tab or Right Arrow to insert one, edit it, and submit it yourself; it is never sent automatically. → [Prompt prediction](../kimi-code-cli/guides/interaction.md#prompt-prediction-beta)

#### Fewer repeated approvals for read-only shell commands

Always Ask mode automatically approves shell commands that can be statically proven to be read-only. Add an `ask` permission rule when you want to keep confirming them. → [Approval flow](../kimi-code-cli/guides/interaction.md#the-three-permission-modes)

Also in this release: consecutive queued turns skip intermediate completion alerts, and sessions whose model became unavailable can be restored.

Kimi Code Desktop

## v1.4.0 November 19, 2026

#### Use SSH remote projects

Add an SSH host in Settings and choose a remote directory to create a project. Files, tools, and sessions run on the remote host, so tasks continue while this machine is offline. → [SSH remote projects](../kimi-code-desktop/project-and-session-management.md#use-ssh-remote-projects)

#### Pin projects and mark sessions to revisit

Reorder pinned projects alongside pinned sessions, and use **Mark as unread** or **Mark as read** in the session context menu to track what needs another look. → [Session management](../kimi-code-desktop/project-and-session-management.md#session-management)

#### Steer running agents immediately by default

Messages sent during a running turn now steer into it immediately by default; restore queueing in the Composer settings when you prefer to wait. → [Follow up and adjust direction](../kimi-code-desktop/input-and-context.md#follow-up-and-adjust-direction)

Also in this release: select and copy regions, rows, or columns in Markdown tables. → [Interface tour](../kimi-code-desktop/interface-and-sessions.md#main-areas)

Kimi Code CLI

## v2.7.0 November 19, 2026

#### Connect to Amazon Bedrock

Set `type = "bedrock"` to use Amazon Bedrock with Anthropic Messages or OpenAI-compatible APIs selected per model, with support for the AWS credential chain and regional configuration. → [Bedrock configuration](../kimi-code-cli/configuration/providers.md#bedrock)

#### Choose how follow-ups reach a running turn

Select Steer under `/settings` → **Follow-up behavior** to send a message into the running turn with Enter instead of always queueing it. → [During streaming output](../kimi-code-cli/guides/interaction.md#during-streaming-output)

#### Experimental next-prompt prediction

Set `KIMI_CODE_EXPERIMENTAL_PROMPT_PREDICTION=1` to see a suggested next prompt after completed TUI turns. Press Tab or Right Arrow to accept it; the suggestion is never sent automatically. → [Prompt prediction](../kimi-code-cli/guides/interaction.md#prompt-prediction-beta)

Also in this release: view running foreground agents and their activity in `/tasks`. → [Session management commands](../kimi-code-cli/reference/slash-commands.md#session-management)

Kimi Code Desktop

## v1.3.4 November 12, 2026

#### Customize UI, transcript, code, and terminal fonts

Customize UI, transcript, code, and terminal fonts separately in Settings, or choose the bundled Kimi Code fonts. → [App settings](../kimi-code-desktop/settings-and-extensions.md#app-settings)

#### Fold long pasted text automatically

Long pasted text automatically folds into a snippet in the Composer; click it to view or edit the full text before sending it in full. → [Provide context](../kimi-code-desktop/input-and-context.md#provide-context)

#### Open local files with muted tabs by default

Open local files from the built-in browser's address bar. New tabs start muted and block audible autoplay, with per-site or global sound controls. → [Built-in Browser](../kimi-code-desktop/built-in-browser.md#open-pages)

Also in this release: magnify pixels and copy colors when taking screenshots, change a project's primary directory, and move terminal tabs between the bottom and right panels. → [Provide context](../kimi-code-desktop/input-and-context.md#provide-context) · [Workspace management](../kimi-code-desktop/project-and-session-management.md#workspace-management)

Kimi Code CLI

## v2.6.0 November 12, 2026

#### Fullscreen folding and selection copy

Fullscreen mode folds consecutive tool calls and thinking into summary lines by default, and supports copying selected text with `Ctrl-C` or `Cmd-C`. Adjust folding density and Copy on select in `/settings` or `tui.toml`. → [Terminal UI configuration](../kimi-code-cli/configuration/config-files.md#tui-toml)

#### Persistent user and project permission rules

Permission rules in user `config.toml` and trusted `.kimi-code/local.toml` load automatically when a session starts, with deny rules taking precedence over ask and allow rules. → [Permission configuration](../kimi-code-cli/configuration/config-files.md#permission)

#### Artifact missions in Tower

Tower adds the `artifact` mission kind for reports, build outputs, and other deliverables that require committed key files and explicit human acceptance before merging. → [Choose a mission kind](../kimi-code-cli/guides/tower.md#choose-a-mission-kind)

Also in this release: `@` file path completion includes paths ignored by `.gitignore` by default, and same-name Skills in multi-directory workspaces remain selectable by source directory. → [File references](../kimi-code-cli/guides/interaction.md#file-references) · [Skill locations](../kimi-code-cli/customization/skills.md#skill-locations)

Kimi Code Desktop

## v1.3.0 November 4, 2026

#### Organize multiple working directories in a project

Choose a primary directory and add source folders when creating a project. Edit the directory list or import legacy additional directories later, and switch roots in the file tree. → [Workspace management](../kimi-code-desktop/project-and-session-management.md#workspace-management)

#### Fork from a historical turn or a running session

Choose **Fork from here** below a completed historical turn to retain only that turn and earlier content. You can also fork a running session while the source continues executing. → [Fork a session](../kimi-code-desktop/project-and-session-management.md#fork-a-session)

#### Export diagnostics in one step

Choose **Help → Export Diagnostics…** to package logs and crash reports into a ZIP in your system Downloads folder. You can also export from the loading page when startup is slow or fails. → [Export diagnostics](../kimi-code-desktop/help.md#how-do-i-export-diagnostics)

Also in this release: the right Session Information panel shows branches, changes, and PRs for each directory, and macOS 13 is now the minimum supported version. → [Right panel](../kimi-code-desktop/interface-and-sessions.md#right-panel) · [Install and launch](../kimi-code-desktop/getting-started.md#install-and-launch)

Kimi Code CLI

## v2.5.0 November 4, 2026

#### Run tools on a remote machine or container

Declare an SSH, Docker, or custom-command environment and bind it with `--environment` when creating a session. File and Shell tools run in the target environment while model requests and credentials stay on your machine. → [Remote environments](../kimi-code-cli/guides/remote-environment.md)

#### Fork from a historical turn or a running session

Derive an independent session from a selected historical turn. You can also fork while the source session is still running and retain the current user prompt. → [Forking a session](../kimi-code-cli/guides/sessions.md#forking-a-session)

#### Switch model and reasoning effort while the Agent works

Use `/model` and `/effort` while the Agent is running. New settings apply from the next turn, and Compact and continue runs after the current turn ends. → [Slash commands](../kimi-code-cli/reference/slash-commands.md)

Also in this release: multi-directory projects merge Skills from every source directory, and global full-text search is off by default with a configuration option to re-enable it. → [Skill locations](../kimi-code-cli/customization/skills.md#skill-locations) · [Global search configuration](../kimi-code-cli/configuration/config-files.md#database)

Kimi Code CLI

## v2.4.0 October 28, 2026

#### Import Claude Code and Codex sessions

Run `/import-sessions` or `kimi import-sessions` to import Claude Code and Codex sessions from the last 15 or 30 days as regular sessions, then continue working on them in Kimi Code. → [Session import](../kimi-code-cli/reference/kimi-command.md#kimi-import-sessions)

#### Plan mode starts only when you enable it

The Agent can no longer enter Plan mode on its own. Every plan waits for your review, and Never Ask no longer approves plans automatically. → [Plan mode](../kimi-code-cli/guides/interaction.md#plan-mode)

Also in this release: Tower supports per-task model selection. → [Tower model selection](../kimi-code-cli/guides/tower.md#mode-exclusivity-and-secondary-model)

Kimi Code Desktop

## v1.2.0 October 28, 2026

#### Prevent your computer from sleeping

Enable sleep prevention under **Settings → General** to keep the computer from going to sleep. → [App settings](../kimi-code-desktop/settings-and-extensions.md#app-settings)

#### Automatically mention pasted images

Enable auto-mention for pasted images under **Settings → Agent & Sessions → Composer**; pasted images then become mentions automatically. → [Provide context](../kimi-code-desktop/input-and-context.md#provide-context)

Also in this release: archived sessions can be deleted directly. → [Session management](../kimi-code-desktop/project-and-session-management.md#session-management)

Model Release

## K3.1 Pro Series is live October 23, 2026

🎉 **K3.1 Pro** is now fully rolled out in Kimi Code. It is the first model in the new K3.1 series and our most capable 3T-class model to date, with a 1-million-token context window and substantial improvements in coding, 3D creation, financial research, and other long-horizon agent capabilities. We also launched **K3.1 Pro Highspeed**. With the same model quality, it delivers approximately 2–3× the speed of K3.1 Pro. → [Technical report](https://www.kimi.ai/blog/kimi-k3-1-pro)

#### Membership access

- **K3.1 Pro**: available on Plus / Moderato and above; Pro / Allegretto and above unlock up to 1M context.
- **K3.1 Pro Highspeed**: available on Pro / Allegretto and above.

For a full plan comparison, see [Model configuration](models.md)

#### Usage recommendations

- **Keep thinking enabled**: K3.1 Pro models only support thinking mode, with `low` / `high` / `max` levels and `high` as the default. Disabling thinking returns a 400 error.
- **Start a new session before use**: Do not switch to the new models in existing K3 series, K2.8 Preview, or K2.7 Code Highspeed sessions, as this may cause unexpected model behavior and reduce cache hit rates.
- **Use native API protocols**: For the most stable results, use the Kimi Coding Plan's native Responses, chat completion, and message API protocols; protocol conversion through proxy tools may cause behavior to vary.

Kimi Code Desktop

## v1.1.1 October 21, 2026

#### Workspace trust prompt

Opening an untrusted folder asks whether to trust the workspace; declining blocks sending messages. → [Workspace management](../kimi-code-desktop/project-and-session-management.md#workspace-management)

#### Model switch confirmation

Switching models mid-session asks what to do next: start a new session, compact the context and continue, or continue directly. → [Interface Tour](../kimi-code-desktop/interface-and-sessions.md#main-areas)

#### Session reload

After changing AGENTS.md, skills, or configuration outside the app, run `/reload` or choose **Reload session** in the session menu to apply the changes immediately—no restart needed. → [Session management](../kimi-code-desktop/project-and-session-management.md#session-management)

Also in this release: `/compact` can be queued while the Agent is running and executes when its turn comes; fixed UI stutter and device heating during streaming in long conversations. → [Common commands](../kimi-code-desktop/input-and-context.md#common-commands) · [Changelog](../kimi-code-desktop/changelog.md)

Kimi Code CLI

## v2.3.0 October 21, 2026

#### Qualified names for plugin skills

Plugin skills are listed and invoked as `<plugin-id>:<skill-name>`, so same-named skills from different plugins no longer shadow each other; bare-name invocation no longer works. → [Skills and Session Start](../kimi-code-cli/customization/plugins.md#skills-and-session-start)

#### Model switch confirmation

Switching models in a session now asks: start a new session, compact and continue, or continue directly. → [`/model`](../kimi-code-cli/reference/slash-commands.md)

#### Streaming for Remote Control

Remote Control now streams large requests and responses, raising the transfer limit from 10 MiB to 100 MiB. → [Remote Control](../kimi-code-cli/guides/remote-control.md)

Also in this release: an occupancy prompt with retry or cancel appears when the same session is open in multiple clients; session titles are generated after the first turn and shown as the terminal window title. → [Changelog](../kimi-code-cli/changelog.md)

Kimi Code Desktop

## v1.1.0 October 14, 2026

#### Linux support

Desktop is now available for x86_64 Linux, with AppImage, deb, and RPM packages. → [Install and launch](../kimi-code-desktop/getting-started.md#install-and-launch)

#### Remote Control

Enable it under Settings → Remote Control, then use a link or QR code to control the local Agent from a phone, tablet, or another computer. Tasks and local tools still run on the computer running Desktop. → [Remote Control](../kimi-code-desktop/remote-control.md)

#### File Tree panel

The new File Tree in the right sidebar browses, searches, and refreshes workspace files, with click-to-preview. Toggle it with `Cmd + Shift + E` on macOS or `Ctrl + Shift + E` on Windows and Linux. → [Right panel](../kimi-code-desktop/interface-and-sessions.md#right-panel)

Also in this release: experimental progress updates can be enabled under Settings → Lab for newly created sessions; the new `kimi app` command opens a new Desktop session in the current or a specified directory. → [Lab](../kimi-code-desktop/settings-and-extensions.md#lab) · [Open a workspace from the terminal](../kimi-code-desktop/getting-started.md#open-a-workspace-from-the-terminal)

Kimi Code CLI

## v2.2.0 October 14, 2026

#### Open a new Desktop chat from the terminal

The new `kimi app [path]` command opens Kimi Code Desktop with a new draft in the current or specified directory, making it easy to move from the CLI into the graphical interface. → [`kimi app`](../kimi-code-cli/reference/kimi-command.md#kimi-app)

#### Experimental progress updates

NotifyUser lets the Agent post short progress updates mid-turn. It is off by default and can be enabled in the TUI `/experiments` panel or in the Web / Desktop settings Lab, applying only to sessions created afterward. → [Collaboration tools](../kimi-code-cli/reference/tools.md#collaboration-tools)

#### Interruptible background waits

`WaitFor` is capped at 90 seconds. While it waits, pressing `Enter` or `Ctrl-S` steers your message into the current turn and ends the wait early, while background tasks keep running. → [During streaming output](../kimi-code-cli/guides/interaction.md#during-streaming-output)

Also in this release: fullscreen mode keeps a one-line summary of each user message and lets you jump back to it; user skill cards are now highlighted prompts that can be sent with `Ctrl-S`.

Kimi Code CLI

## v2.1.0 September 23, 2026

#### Fullscreen mode (experimental)

A new experimental fullscreen interface: the transcript scrolls independently, text can be selected with the mouse, fold blocks expand or collapse on click, and a clickable "Jump to bottom" indicator sits at the bottom. Enable it under `/settings` → TUI mode, or set `tui_mode = "fullscreen"` in `~/.kimi-code/tui.toml`, then restart Kimi Code. → [tui.toml](../kimi-code-cli/configuration/config-files.md#tui-toml)

#### Faster startup, lower memory

Shorter CLI startup time and reduced memory usage — first paint arrives noticeably sooner in large projects.

#### File watching is now off by default

Filesystem watching for config and workspace files no longer runs by default; to hot-reload AGENTS.md, skills, or MCP config, set `[watch] enabled = true` or `KIMI_CODE_WATCH=1`. → [watch](../kimi-code-cli/configuration/config-files.md#watch)

Also in this release: hardened workspace trust boundaries — file tools can no longer reach outside the working directory through symbolic links, and project-local config only takes effect after the workspace is trusted; new `auto_session_title` config to turn off automatic session title generation by clients. → [Config files](../kimi-code-cli/configuration/config-files.md#top-level-fields)

Kimi Code Desktop

## Kimi Code Desktop is here September 17, 2026

The Kimi Code desktop client is officially available: it carries the Agent core of Kimi Code CLI into a graphical interface, where you open a project, talk to the Agent, and ship changes in one window. Available now for macOS (Apple Silicon / Intel) and Windows. → [Quick Start](../kimi-code-desktop/getting-started.md)

#### Every step stays visible

Tool calls, thinking, and the files changed in each turn are all presented in the interface; sensitive operations raise approval prompts, and three permission modes (Always Ask / Ask When Needed / Never Ask) keep you in control. → [Handle approvals](../kimi-code-desktop/task-execution-and-review.md#approvals-and-permissions)

#### A complete workflow from conversation to delivery

Goal mode keeps long-running objectives moving and can be paused, resumed, or cancelled; plan mode proposes an approach before touching files, and the plan can be reviewed and refined; long tasks can move to the background, where you can check progress or stop them at any time. → [Choose a task mode](../kimi-code-desktop/task-execution-and-review.md#task-modes)

#### Built-in browser and visual annotation

The browser lives in the right panel, with tabs that stay with the session and page context shared with the Agent; screenshot annotation, text selection comments, `@` file mentions, and element picking on web pages tell the Agent exactly what to change. → [Verify in the terminal](../kimi-code-desktop/task-execution-and-review.md#built-in-terminal)

Download: [macOS · Apple Silicon](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-mac-arm64.dmg) · [macOS · Intel](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-mac-x64.dmg) · [Windows](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-win-x64.exe)

Kimi Code CLI

## v2.0.0 September 17, 2026

#### New `/desktop` command

The new `/desktop` slash command (alias `/install-desktop`) and the `kimi install-desktop` subcommand open the desktop app page in your browser, so you can download and install the desktop client without leaving the terminal. → [`kimi install-desktop`](../kimi-code-cli/reference/kimi-command.md#kimi-install-desktop)

#### Mermaid diagrams in the terminal

Mermaid code blocks now render as diagrams in the terminal; turn this off under `/settings` → Mermaid diagrams, or set `mermaid = "off"` in the `[markdown]` section of tui.toml.

Also in this release: the built-in browser plugin is renamed to Kimi Browser Extension; when accumulated media in a session exceeds 20 MB, the oldest images and videos are omitted from requests with a warning → [Paste images and videos](../kimi-code-cli/guides/interaction.md#pasting-images-and-video). Since v2.0.1, a provider's API key can be read from a named environment variable via `api_key_env` instead of being written into the config file → [Config files](../kimi-code-cli/configuration/config-files.md#providers).

Kimi Code CLI

## v0.43.0 September 14, 2026

#### AI session titles in Web, on by default

A title is generated automatically after the first turn, and you can regenerate it from the rename box — no more naming sessions by hand.

#### Delete sessions from the session selector

Select a session in the session selector, press `Ctrl-X`, then `y` to confirm — cleaning up old sessions is much easier.

#### Fairer time budgets in Goal Mode

Time budgets no longer count the time while a session is closed, and the 24-hour cap is gone, so long-running goals no longer burn budget while you are away. → [Goal mode](../kimi-code-cli/guides/interaction.md#goal-mode)

Also in this release: `kimi upgrade` (alias `kimi update`) gains a `-y, --yes` flag to skip the confirmation prompt; the new `KIMI_CODE_PERMISSION_MODE_REMINDER` environment variable (set to `0`) stops injecting auto-permission-mode reminders into the model context. v0.43.1 fixes pressing `Ctrl-C` while a subagent is running quitting the entire CLI — it now only interrupts the running subagent.

Model Release

## K2.8 Preview September 11, 2026

🎉 **K2.8 Preview** is now fully rolled out in Kimi Code! The Model ID is unchanged — still `kimi-for-coding` — so clients and third-party tools work with no configuration changes. → [Model configuration](models.md)

#### Performance close to K3, with more efficient thinking

Coding and agent capabilities are improved across the board, with significantly more efficient thinking than K2.7 Code.

#### Adjustable thinking effort

Same thinking levels as K3: `low` / `high` / `max` (default `max`). With thinking turned off, requests to the K3 series and K2.8 Preview are served by K2.8 Preview (no thinking).

#### 1M ultra-long context

A context window of up to 1M is available across all membership tiers.

Kimi Code CLI

## v0.42.0 September 9, 2026

#### Remote Control is now generally available

Remote Control is out of the experimental stage — no experimental flag needed. Take over a local session from your phone or another computer, anywhere. → [Remote Control](../kimi-code-cli/guides/remote-control.md)

#### Sortable media preview bar in the Web input box

Attachments appear in a sortable preview bar, so you can reference images and videos inline in your text, and previews survive queuing and sending. HEIC, HEIF, and BMP images are now supported too. → [Pasting images and video](../kimi-code-cli/guides/interaction.md#pasting-images-and-video)

#### Completed tool calls collapse into summaries

Finished tool calls now collapse into a title plus a one-line result summary, keeping the transcript clean — press `Ctrl-O` to expand the full output. → [Keyboard shortcuts](../kimi-code-cli/reference/keyboard.md#tool-output)

Also in this release: the `/btw` side-chat subagent gains read-only tools; the subagent model pool (`[secondary_model]`) is now always on and its experimental flag has been removed.

Kimi Code CLI

## v0.41.0 September 4, 2026

#### Tower multi-agent collaboration in Web

The web version adds an experimental tower multi-agent mode — enable it with the `/tower` command or the plus menu in the input box, and set the base branch with `/tower <base-branch>`.

#### Text selection annotations in Web

Select text in messages, file previews, diff and per-turn change panels, or the terminal to add a comment or quote it into the conversation.

#### Dangerous commands no longer blocked

Auto permission mode no longer blocks dangerous commands or commands that cannot be statically analyzed. → [The three permission modes](../kimi-code-cli/guides/interaction.md#the-three-permission-modes)

Also in this release: a new session rating prompt (can be disabled in config); answers to background questions are now delivered directly to the agent instead of through an output file.

Kimi Code CLI

## v0.40.0 September 2, 2026

#### Renamed permission modes and a new dangerous-command guard

The former YOLO / Auto modes are now Ask When Needed (`/ask-when-needed`) and Never Ask (`/never-ask`); Manual is Always Ask. A built-in dangerous-command guard also ships in this release: commands such as `shutdown`, `reboot`, or `rm -rf` are blocked outright in Never Ask mode and always require your confirmation in the other modes; disable it with `[permission] dangerous_command_guard = false`. → [Interaction & input](../kimi-code-cli/guides/interaction.md#the-three-permission-modes)

#### Subagent model pool graduates from experimental

The `[secondary_model]` subagent settings are now generally available and enabled by default in every launch mode; you can still opt out with `KIMI_CODE_EXPERIMENTAL_SECONDARY_MODEL=0` or `[experimental] secondary-model = false`. → [Config files](../kimi-code-cli/configuration/config-files.md#secondary-model)

#### Plugins panel in web settings

The web settings now include a Plugins panel for browsing the plugin marketplace and installing, enabling, disabling, or removing plugins. → [Plugins](../kimi-code-cli/customization/plugins.md)

Also in this release: Tower mode (experimental) no longer starts on its own — turn it on explicitly with `/tower on` or `/tower <base-branch>`; the new `kimi session list` command lists sessions from the command line. v0.40.1 fixes the kimi-cli migration prompt reappearing after the migration had completed or been dismissed.

Kimi Code CLI

## v0.39.0 August 27, 2026

#### Remote control for local web sessions

Set `KIMI_CODE_EXPERIMENTAL_REMOTE_CONTROL=1`, then run `kimi rc`, `kimi web --remote-control`, or `/remote-control` to access a local web session remotely. → [Remote control](../kimi-code-cli/guides/remote-control.md)

#### Experimental Tower multi-agent orchestration

Set `KIMI_CODE_EXPERIMENTAL_TOWER=1`, then use `/tower on` and `/tower <objective>` to start Tower mode and coordinate multiple agents toward an objective.

#### Fork subagents from the current conversation

Set `KIMI_CODE_EXPERIMENTAL_SUBAGENT_FORK=1`, or `subagent_fork = true` under `[experimental]`, to let the subagent and swarm tools use `fork` to start from a snapshot of the calling agent's conversation history. → [Agents and subagents](../kimi-code-cli/customization/agents.md)

Also in this release: Configure an independent AgentSwarm timeout with `[swarm] timeout_ms` or `KIMI_CODE_SWARM_TIMEOUT_MS`; file tools and Shell now resolve Git Bash paths correctly on Windows. v0.39.1 fixes the web permission mode leaking across sessions, the first typed character being swallowed in an empty composer, and startup hanging on "Connecting…" with many workspaces, and adds a file mode to the OpenIn menu.

Kimi Code CLI

## v0.38.0 August 20, 2026

#### New WaitFor tool

The agent can now wait for a background task to finish within the current turn — no need to end the turn and get woken up again. → [Background Tasks](../kimi-code-cli/reference/tools.md#background-tasks)

#### 13 new data sources in Kimi Datasource

The official data plugin adds Chinese government data (NDA/NBS) and standards (GB/HB/DB/TT), eight international organization datasets (WHO, FAO, UNSD, ECB, Eurostat, UNICEF, OECD, FRED), Xinhua Finance, and Caixin. Update the plugin from the Official tab in `/plugins`. → [Kimi Datasource](../kimi-code-cli/customization/plugins.md#kimi-datasource)

Also in this release: Edit and Write now require reading an existing file before modifying it; overly long `!` shell command output is collapsed automatically — press ctrl+o to expand it together with tool output.

Kimi Code CLI

## v0.37.0 August 18, 2026

#### Activate multiple skills in one prompt

Type `/` after whitespace in the input to insert a skill tag — a single prompt can now activate multiple skills. Skill slash commands typed while the agent is busy are also queued instead of rejected. → [Invoking a Skill](../kimi-code-cli/customization/skills.md#invoking-a-skill)

#### Web session management upgrade

The sidebar gains Open / Done / Workspaces tabs, sessions can be marked as Done, and there's a new dedicated session management page; the search dialog can now search workspaces and scrolls to the selected entry. → [Using Kimi Code in the browser](../kimi-code-cli/guides/web.md)

#### Auto-update for the native Windows CLI

The single-file Windows CLI now updates itself — no more manual downloads.

Also in this release: @-mentioned files, folders, and skills in chat messages render as icon capsules, and the browser tab title shows the current workspace directory; the web Subagent panel is renamed to Background Agent; 0.37.1 fixes pasted images and videos failing to reach the model.

Kimi Code CLI

## v0.36.0 August 13, 2026

#### Subagent model pool

The experimental subagent model configuration is now a model pool: list candidate models with descriptions under `[secondary_model]`, and the main agent picks one per spawn based on the task; you can also pin a default with `/secondary-model` or `default_model`. Enable it with `KIMI_CODE_EXPERIMENTAL_SECONDARY_MODEL=1`. → [Subagent model pool](../kimi-code-cli/configuration/config-files.md#subagent-model-pool)

#### Experimental fullscreen TUI mode

Set `KIMI_CODE_TUI_FULL_SCREEN=1` to switch to a fullscreen alternate-screen UI: scrollable transcript viewport, mouse text selection, clickable links, and Ctrl-Shift-F search. → [Environment Variables](../kimi-code-cli/configuration/env-vars.md)

#### LaTeX math rendering

The TUI now renders LaTeX math formulas (`$…$` / `$$…$$`) in messages as Unicode formulas.

Also in this release: the workspace trust prompt now shows project MCP launch targets and defaults to declining trust, and untrusted workspaces can no longer plant same-named `fd`/`stty` executables; fixed Ctrl+C being ignored during automatic retries of failed API requests.

Kimi Code CLI

## v0.35.0 August 12, 2026

#### Modern Web Guidance plugin in the bundled marketplace

Run `/plugins` and select Modern Web Guidance to install it and get modern web development guidance. → [Plugins](../kimi-code-cli/customization/plugins.md)

#### Live background-subagent progress in the `/tasks` panel

The `/tasks` panel now shows the live work progress of background subagents, so you can follow along without waiting for them to finish. → [Slash Commands](../kimi-code-cli/reference/slash-commands.md)

Also in this release: fixed the token counts reported after compaction reading far below the real context size — they now match the numbers shown while the session runs; fixed coder subagents spawning further subagents by default.

Kimi Code CLI

## v0.34.0 August 6, 2026

#### Kimi Computer Use comes to Windows

Kimi Computer Use now supports Windows x64 (Windows 10 1903+ / Windows 11) — install it from the Official tab in `/plugins`. → [Kimi Computer Use](../kimi-code-cli/customization/plugins.md#kimi-computer-use)

#### Cache-expiry reminder

Resuming a long-idle session or sending a message after a long idle stretch now shows a reminder that the context cache may have expired, with options to compact or start a new session first; set [`cache_expiry_hint`](../kimi-code-cli/configuration/config-files.md#tui-toml) to `false` to disable it.

#### `kimi web` stability and experience improvements

When a model request fails, a failure card now stays in the session with one-click resume; the sidebar session list adds a flat view; subagent tasks show the model and thinking level they use; and the working status shows retry progress (attempt N of M) during automatic retries.

Also in this release: browser extension links and activation steps are shown after installing Kimi WebBridge; UTF-16 text files can now be read; `/feedback` works for all signed-in users; fixed `kimi -p` exiting before background tasks and subagents finish; fixed removing an MCP server breaking open sessions (its tools stay visible, but calls fail with a removal notice).

Kimi Code CLI

## v0.33.0 August 5, 2026

#### Official built-in plugins: Kimi Computer Use and Kimi WebBridge

The Official tab of the `/plugins` marketplace now lists two official built-in capabilities — press Enter to deploy the managed runtime in one step, with retry after interrupted installs and automatic backup of legacy WebBridge skills on upgrade. → [Installation and Management](../kimi-code-cli/customization/plugins.md#installation-and-management)

#### agent-core-v2 engine enabled by default

The interactive TUI, `kimi -p`, `kimi acp`, and other CLI surfaces now run on the agent-core-v2 engine by default; set `KIMI_CODE_LEGACY_FLAG=1` to fall back to the legacy engine if needed. → [Environment Variables](../kimi-code-cli/configuration/env-vars.md)

#### `kimi web` enhancements

The web UI now supports adding and managing custom providers in settings, pinning sessions in the sidebar, setting emoji session titles, and viewing your signed-in account and plan usage.

Also in this release: new `/bug` command as an alias for `/feedback`; startup now asks whether to trust the current folder; fixed MCP OAuth re-authorization always failing with `Invalid redirect URI`.

Kimi Code CLI

## v0.32.0 August 4, 2026

#### Four new hook events

Four new hook events — `TurnStarted`, `UserPromptQueued`, `TaskStarted`, and `SessionHeartbeat` — let you observe turn starts, queued user input, sub-task launches, and session heartbeats by configuring them under `[[hooks]]` in `config.toml`. → [Event Reference](../kimi-code-cli/customization/hooks.md#event-reference)

#### `loop_control` config keys renamed

`max_retries_per_step` is now `max_attempts_per_step`, and `max_steps_per_run` is now `max_steps_per_turn`. The old keys no longer take effect — a rename warning is shown at startup, so update your config. → [loop_control](../kimi-code-cli/configuration/config-files.md#loop-control)

#### Local token-usage estimation

A new `[token_counting]` config section: when the provider doesn't report token usage, the context-size display can switch to a local estimate. → [token_counting](../kimi-code-cli/configuration/config-files.md#token-counting)

Also in this release: when the models.dev catalog is unreachable, Kimi Code falls back to a built-in snapshot so known third-party providers can still be imported offline; fixed auto-compaction retrying an oversized request until failure.

Kimi Code CLI

## v0.31.0 July 30, 2026

#### Plugins can contribute custom agents

A plugin can now ship its own agents: declare directories in the manifest's `agents` field, or simply place an `agents/` directory at the plugin root. The agent files are discovered automatically while the plugin is enabled and are available for sub-agent delegation. → [Plugin Agents](../kimi-code-cli/customization/plugins.md#plugin-agents)

#### Plugins can inject system-prompt instructions

`kimi.plugin.json` gains `systemPrompt` and `systemPromptPath` fields, letting an enabled plugin contribute instructions to the agent's system prompt — effective in the TUI, `kimi -p`, and `kimi web`. → [System-prompt instructions](../kimi-code-cli/customization/plugins.md#system-prompt-instructions)

#### Markdown-defined custom agents in the TUI

Markdown agent files, previously limited to `kimi web`, now work in the TUI as well: frontmatter declares the name, description, and tool permissions, and the body is the system prompt. → [Custom Agents](../kimi-code-cli/customization/agents.md#custom-agents)

Also in this release: the new `/secondary_model` slash command configures the secondary model used by sub-agents (experimental — enable it in `/experiments` first); TaskOutput is now always non-blocking, returning an immediate snapshot while completion still arrives via automatic notification.

Kimi Code CLI

## v0.30.0 July 29, 2026

#### Customizable footer status line

`tui.toml` gains a `[status_line]` section: arrange the built-in slots (mode, goal, model, tasks, git, and more) with `items`, or plug in your own status-line command with `command`. → [Configuration files](../kimi-code-cli/configuration/config-files.md#tui-toml)

#### Fail fast when quota runs out

When your account quota or balance is exhausted, Kimi Code now errors immediately instead of silently retrying for about 3 minutes.

Also in this release: installing an official plugin that bills against plan quota (like Kimi Datasource) now shows a quota note, and you're nudged to run `/plugins` when a plugin used in the session has an update; repeated invalid tool calls now stop the turn instead of retrying indefinitely.

Kimi Code CLI

## v0.29.1 July 24, 2026

#### Web search and web fetch without OAuth

v0.29.1 adds `KIMI_WEB_SEARCH_*` and `KIMI_WEB_FETCH_*` environment variables so you can configure web search and web fetch services without OAuth login. → [Environment variables](../kimi-code-cli/configuration/env-vars.md#environment-switches)

#### Global default MCP server timeouts

`config.toml` and environment variables now support global default MCP server timeouts, so you don't have to set them per server. → [Configuration files](../kimi-code-cli/configuration/config-files.md#mcp)

Also in this release: experimental secondary-model bindings for newly spawned subagents; fix loss of thinking content with OpenAI-compatible endpoints that return reasoning under a different field name.

Kimi Code CLI

## v0.29.0 July 22, 2026

#### Web: Define agents with Markdown files

You can now define your own agents as Markdown files: frontmatter at the top declares name, description, and tool permissions, and the body is the system prompt. Custom agents are discovered automatically by the main agent and delegated alongside built-in sub-agents. → [Agents and Sub-Agents](../kimi-code-cli/customization/agents.md#custom-agents)

#### Web: SYSTEM.md overrides the main agent's system prompt

Write a plain Markdown `$KIMI_CODE_HOME/SYSTEM.md` to permanently override the default main agent's system prompt without passing `--agent` or `--agent-file` every launch; explicitly passed agent files still take precedence. → [Agents and Sub-Agents](../kimi-code-cli/customization/agents.md#overriding-the-main-agent-s-system-prompt-with-system-md)

#### Enable/disable tools globally in config.toml

A new `[tools]` table in `config.toml` lets you enable or disable specific tools across all sessions, so you don't have to adjust them manually each time. → [Configuration files](../kimi-code-cli/configuration/config-files.md#tools)

Also in this release: videos attached to prompts are now delivered to the model with the prompt itself; the ACP client supports choosing thinking effort; v0.29.1 adds environment variables for web search and web fetch services without OAuth login, plus global default MCP server timeouts in `config.toml`.

Kimi Code CLI

## v0.28.0 July 20, 2026

#### `kimi web` runs in the foreground, `kimi server` deprecated

`kimi web` now runs in the current terminal foreground and opens the browser automatically; stop it with `Ctrl+C`. The old `kimi server` command tree is deprecated, its subcommands removed, with only `kimi server kill` retained as a fallback for stopping background services launched before v0.28.0. → [kimi web](../kimi-code-cli/reference/kimi-command.md#kimi-web)

#### Thinking effort persists more conservatively

Thinking effort is now persisted only for levels below a model's top tier (`max`), so switching models no longer leaves you with an empty or unresponsive effort picker when the old `max` setting isn't supported. → [Model configuration](../kimi-code-cli/configuration/config-files.md#models)

Also in this release: the web model switcher now warns that switching models or thinking effort invalidates the existing prompt cache; the YOLO and Auto permission mode descriptions are corrected — YOLO auto-approves tool actions but may still ask questions, while Auto is fully autonomous and never asks.

Kimi Code CLI

## v0.27.0 July 17, 2026

#### `/copy` for the last reply

New `/copy` slash command copies the last assistant message to the clipboard — no more manually selecting long answers. → [Slash Commands](../kimi-code-cli/reference/slash-commands.md)

#### Auto-refresh of the model list for API key users

When calling Kimi coding models with an API key, Kimi Code now automatically fetches the latest model list, so new models are usable without manual config changes. → [Model configuration](../kimi-code-cli/configuration/config-files.md#models)

Also in this release: OAuth connection failures now show the underlying network cause (DNS, refused connection, TLS, timeout) instead of a bare `fetch failed`; the built-in URL fetch tool's network safeguards are hardened so crafted domains and redirect chains can no longer reach loopback or internal network services.

Model Release

## Kimi K3 July 16, 2026

**Kimi K3**, our most capable model to date, is now released and open-sourced, and available in Kimi Code.

#### Model scale & architecture

2.8 trillion parameters, built on KDA hybrid linear attention and Attention Residuals — the first open-source model at the 3-trillion-parameter scale.

#### Long context & multimodal

Native visual understanding with up to 1M-token context, handling large codebases and extended coherent reasoning.

#### Coding & agent strengths

Excels at long-horizon programming, game dev / 3D, and knowledge work; sustains long engineering tasks with minimal human supervision across kernel optimization, GPU compilers, chip design, and scientific computing.

#### Benchmark positioning

A top-tier model that outperforms Opus 4.8, GPT 5.5, and other mainstream models; on challenging coding tasks such as kernel optimization, it performs close to the strongest proprietary models.

#### Membership

Moderato members and above can use Kimi K3; Allegretto members and above unlock the 1M context window. K3 now supports `low` / `high` / `max` thinking effort levels, so you can pick the right intensity for each task. → [Model configuration](models.md)

#### Usage tip

Switching models invalidates the existing context cache, so consumption is higher right after switching; start a new session before using Kimi K3 for better results and lower consumption.

Kimi Code CLI

## v0.26.0 July 16, 2026

#### Coder sub-agent capabilities aligned with the main agent

The coder sub-agent now supports background tasks, todo lists, plan mode, skill invocation, and nested agents, so it can handle more complex coding workflows on its own. → [Agents and Sub-Agents](../kimi-code-cli/customization/agents.md)

#### Cache-invalidation hints in `/model` and `/effort`

Switching the model or effort now warns that the existing prompt cache will be invalidated, and suggests using `/new` to avoid extra token costs. → [Slash Commands](../kimi-code-cli/reference/slash-commands.md)

Also in this release: the context-size indicator no longer under-reports the model's actual context usage; a resumed session without new activity is no longer incorrectly marked as just updated.

Kimi Code CLI

## v0.25.0 July 16, 2026

#### Attach any file in web chat

The built-in web UI now supports attaching files of any type in chat: drop a file anywhere on the window to send it, and files, images, and videos are shown as attachment tags in the message bubble. → [Using Kimi Code CLI in IDEs](../kimi-code-cli/guides/ides.md)

#### Aligned Anthropic effort configuration

Anthropic-compatible providers now apply the official effort configuration, with unknown models falling back to a 128k output limit and custom-named models getting correct thinking-strength controls for new sessions. → [Providers and models](../kimi-code-cli/configuration/providers.md)

Also in this release: model request failures now show full diagnostics; two security issues were fixed — the web server's bearer-token check could be bypassed via percent-encoded API paths, and the session filesystem API could follow symlinks outside the workspace and access host files.

Kimi Code CLI

## v0.24.2 July 15, 2026

#### Built-in docs Q&A skill

A new built-in `/check-kimi-code-docs` answers Kimi Code product questions (CLI usage, configuration, membership, error codes) straight from the official docs, citing source links in its answers — so you no longer have to leave the terminal to look something up. → [Built-in Skill Commands](../kimi-code-cli/reference/slash-commands.md#built-in-skill-commands)

Also in this release: the per-step LLM retry cap has been raised from 3 to 10, so transient provider-side failures (429 / overload) are retried automatically before the whole turn fails; and print mode (`kimi -p`) no longer exits after a single turn — as long as background tasks are pending it stays alive and feeds each result back to the main agent (`print_background_mode` now defaults to `steer`, and background tasks and subagents no longer time out by default).

Kimi Code CLI

## v0.24.0 July 14, 2026

#### Session export

The web UI can now export a session: run `/export`, or pick "Export session" from a session's overflow menu, to bundle the conversation and troubleshooting logs into a downloadable ZIP (up to 64 MiB) — handy for archiving or filing a report. → [Exporting a session](../kimi-code-cli/guides/sessions.md#exporting-a-session)

#### Foreground commands background on timeout

When a foreground `Bash` command hits its timeout it is no longer killed — it moves to the background and keeps running, reporting its result when it finishes, so long-running commands are no longer lost midway. Set `bash_auto_background_on_timeout = false` under `[background]` to restore the kill-on-timeout behavior. → [Built-in Tools · Shell](../kimi-code-cli/reference/tools.md#shell)

Also in this release: forking a session now fully preserves media attachments, plan files, background task output, and cron jobs, and a failed fork no longer leaves a partial copy behind; `kimi web` now defaults to the rebuilt agent engine.

Kimi Code

## HighSpeed & Extra Usage are live July 9, 2026

#### ⚡ HighSpeed is now available

Kimi Code now offers two tiers — **Standard** and **HighSpeed** — built on the same model with identical coding ability; HighSpeed delivers roughly **5–6× the output speed** of Standard. Switch instantly with `/model` in the CLI, or set the model ID to `kimi-for-coding-highspeed` in third-party tools. HighSpeed requires an [Allegretto](https://www.kimi.ai/membership/pricing?from=kfc_membership_topbar&track_id=a7764d49-73ad-4d08-b2f3-a8d7433917f8) plan or above. → [How to Switch Models](models.md#switch-model)

#### Extra Usage is now available

When your subscription quota runs out, keep making requests with your Extra Usage balance — it **bypasses the monthly / weekly / hourly membership quota limits**, works whenever any limit is reached, only deducts the Extra Usage balance, and doesn't affect your membership quota refresh. Only subscribed members can enable it, at Kimi homepage → Settings → Membership Plan → My Quota. → [About Extra Usage](membership.md#extra-usage)

Kimi Code CLI

## v0.23.0 July 6, 2026

#### Archived sessions

The web UI adds an Archived sessions page where you can browse and restore archived sessions in one click — open Settings → Archived to view them.

#### Reasoning preserved across turns

With Thinking enabled, Kimi models now keep their reasoning across turns by default so the model can build on its earlier thought; set `[thinking] keep = "off"` to disable it. → [Model configuration](../kimi-code-cli/configuration/config-files.md#thinking)

#### Compaction summary at a glance

After the context is compacted, the TUI shows a summary of what was compacted; press `Ctrl-O` to show or hide it within the compaction block — the same shortcut that collapses tool output. → [Interaction and input](../kimi-code-cli/guides/interaction.md#during-streaming-output)

Also in this release: an experimental on-demand tool loader (`select_tools`) — with the `tool-select` flag enabled, capable models load MCP tools on demand instead of sending them all on every request, preserving the provider's prompt cache; and sessions that existed on disk but were missing from the list or returned 404 on direct access are fixed, as the server now rebuilds the session index on startup.

Kimi Code CLI

## v0.22.0 July 2, 2026

#### Automatic oversized-image compression

Images that exceed model limits are now automatically downsampled and re-encoded before reaching the model, cutting vision-token cost and avoiding provider image-size errors.

#### Model configuration overrides

A new `[models."<alias>".overrides]` table lets you override model metadata after provider-catalog refreshes — useful for pinning thinking-effort levels, default effort, and other fields so custom configs survive refreshes. → [Model configuration](../kimi-code-cli/configuration/config-files.md#model-overrides)

#### New web UI design system

The built-in web UI gets a refreshed design system with updated colors, typography, spacing, light and dark palettes, and subtler enter/exit and expand/collapse animations for a more consistent look and feel.

Also in this release: a new Cmd/Ctrl+K session-search palette filters by title, workspace, and recent prompt; consecutive tool calls are now grouped into a collapsible stack with diff line counts and inline previews for image, video, and audio results.

Kimi Code CLI

## v0.21.0 July 1, 2026

#### Plugins can provide slash commands

Plugins can now declare slash commands via a `commands` field in their manifest, registered as `<plugin>:<command>` and invoked with `$ARGUMENTS` expansion — turning common workflows into commands with no extra setup. → [Plugin slash commands](../kimi-code-cli/customization/plugins.md#plugin-slash-commands)

#### Mermaid diagrams in web chat

Fenced `mermaid` blocks in assistant responses now render as diagrams in the built-in web UI, and KaTeX math and Mermaid parsing run in Web Workers to keep the UI responsive during live streaming.

Kimi Code CLI

## v0.20.2 June 29, 2026

#### Video input and Anthropic-compatible protocol

Kimi Code now supports the Anthropic-compatible protocol, and the `ReadMediaFile` tool can send video to the model as multimodal content — availability follows the current model's `image_in` / `video_in` capabilities. → [Built-in tools](../kimi-code-cli/reference/tools.md#file-tools)

#### Web completion sound and notifications

The built-in web UI gains a completion sound, a completion notification, and an issue notification, each with its own toggle in settings. Issue notifications are off by default; only after you opt in is the issue text pushed to the desktop.

#### Custom outbound request headers

A new `KIMI_CODE_CUSTOM_HEADERS` environment variable lets you customize headers on outbound LLM requests (one `Name: Value` per line), and a `User-Agent` header is now sent to non-Kimi providers.

Also in this release: a provider 413 context overflow now recovers by compacting and retrying first, and compaction output is capped at 128k tokens by default to avoid provider `max_tokens` errors.

Kimi Code CLI

## v0.20.0 June 26, 2026

#### Shell mode

Type `!` in the input box to enter shell mode and run terminal commands without leaving the conversation — output is written into the context for later turns. For long-running commands, press `Ctrl+B` to move them into the background. For example, run `!gh auth login` to sign in to the GitHub CLI without opening a new terminal. → [Shell mode](../kimi-code-cli/guides/interaction.md#shell-mode)

#### Expose the web server to the internet

`kimi web` gains a `--host` option to expose the web server beyond your local machine, hardened with token authentication and rate limiting so you can reach the session UI from a remote box. → [kimi web](../kimi-code-cli/reference/kimi-command.md#kimi-web)

#### Redesigned plugin manager

`/plugins` is now a single tabbed panel: **Installed** to manage installed plugins, **Official** for the Kimi-maintained marketplace, **Third-party** for marketplace plugins from other publishers, and **Custom** to install from a GitHub URL, zip, or local path — switch tabs with `Tab` / `Shift-Tab`. A confirmation prompt now appears before installing third-party plugins. → [Plugins](../kimi-code-cli/customization/plugins.md#installation-and-management)

Also in this release: fixed a startup crash on Linux caused by a native clipboard error, and `/reload` now refreshes plugin Skills so plugin changes take effect in the current session without starting a new one.

Kimi Code CLI

## v0.19.0 June 22, 2026

#### Extra workspace directories

You can now add directories beyond your working directory to a session: use `/add-dir <path>` to add one to the current session, or `kimi --add-dir <path>` at startup. When you choose to remember a directory, the path is written to the project-level `.kimi-code/local.toml` so it applies automatically in every session of that project. → [Project-local configuration](../kimi-code-cli/configuration/config-files.md#project-local-configuration)

#### Background tasks

Press `Ctrl+B` to move long-running foreground commands and sub-agents into the background, freeing up the session to continue, and view their status from the `/tasks` panel. → [Session Management](../kimi-code-cli/reference/slash-commands.md#session-management)

Also in this release: provider safety-policy blocks are now surfaced instead of being silently treated as a completed turn, and the file-mention experience is improved.

Kimi Code CLI

## v0.18.0 June 18, 2026

#### Web session filtering and lazy loading

The web sidebar gains a session filter that matches on title and the most recent user prompt, and the chat view lazy-loads earlier messages as you scroll up — making long sessions easier to browse. → [kimi web](../kimi-code-cli/reference/kimi-command.md#kimi-web)

#### Cap AgentSwarm ramp-up concurrency

A new `KIMI_CODE_AGENT_SWARM_MAX_CONCURRENCY` environment variable limits how many sub-agents AgentSwarm runs at once during its initial ramp-up, making large swarms less likely to hit provider rate limits. → [Runtime switches](../kimi-code-cli/configuration/env-vars.md#environment-switches)

Also in this release: the web app no longer loads only the 20 most recent sessions, and web settings now display the current version.

Kimi Code CLI

## v0.17.0 June 17, 2026

#### Kimi Code Web Mode

A new web mode you can launch with `kimi web` or the in-CLI `/web`, continuing the current session in a browser chat interface. `kimi web` is an alias for `kimi server run --open` — it starts the local server in the background and opens the web UI automatically. → [kimi web](../kimi-code-cli/reference/kimi-command.md#kimi-web)

Also in this release: when an OAuth token refresh still fails after internal retries, the underlying connection error is shown instead of a misleading re-login prompt; and `kimi web` failing to start in the background is fixed (v0.17.1).

Kimi Code CLI

## v0.16.0 June 16, 2026

#### `kimi vis` session visualizer

A new built-in `kimi vis` command launches the session visualizer in your browser, pointed at your local sessions, so you can see a whole session unfold at a glance. It supports `--port`/`--host`, `--no-open`, and `kimi vis <sessionId>` to deep-link straight to a specific session. → [kimi vis](../kimi-code-cli/reference/kimi-command.md#kimi-vis)

Also in this release: Anthropic-compatible providers no longer read ambient Anthropic shell credentials and custom headers, avoiding accidental credential leakage; and repeated compaction is fixed for cases where context stays over the blocking threshold.

Kimi Code CLI

## v0.15.0 June 15, 2026

#### All-sessions picker

A new all-sessions picker view lets you browse sessions across every working directory, search them by name, page through the list, and copy a ready-to-run resume command for sessions started elsewhere.

#### Reasoning follows your language

The same-language rule now extends to the model's reasoning, so its thinking follows the language you use while keeping code and technical terms in their original form.

Also in this release: MCP now supports legacy SSE servers alongside stdio and streamable HTTP transports (→ [connection methods](../kimi-code-cli/customization/mcp.md#connection-methods)); and TUI components now wrap, compact, or truncate over-wide content to stay readable in narrow terminals.

Model Release

## Kimi K2.7 Code June 12, 2026

**Kimi K2.7 Code**, our latest coding model, is now released and open-sourced — and available in Kimi For Coding. The new model takes effect only with Thinking On (thinking mode enabled).

#### Improved coding & agent performance over K2.6

+10.4% on Program-Bench, +11.4% on MCP Mark Verified, and +76.2% on SWE Marathon.

#### Reasoning efficiency

Less overthinking, with 30% lower reasoning-token usage compared to K2.6.

#### Long-horizon coding

Improved instruction following and higher end-to-end coding task success rates.

#### ⚡ Kimi K2.7 Code HighSpeed Edition (beta coming soon)

The same model at roughly 5-6× the output speed.

Kimi Code CLI

## v0.14.0 June 10, 2026

#### `Interrupt` hook event

When you interrupt a turn (for example by pressing Esc), hooks now receive a dedicated `Interrupt` event — it fires in place of `Stop`, so external tooling no longer mistakes an interrupted turn for one that is still running. Programmatic interruptions such as timeouts don't trigger it. → [Event reference](../kimi-code-cli/customization/hooks.md#event-reference)

#### Kimi Datasource adds legal data

The official data plugin is now at v3.2.0, adding Chinese laws, regulations, and judicial cases — coverage now spans five data domains: stock market, macroeconomics, corporate registry, academic literature, and legal. → [Plugin overview](../kimi-code-cli/customization/plugins.md#kimi-datasource)

Also in this release: images in tool outputs are no longer dropped when using OpenAI-compatible Chat Completions; since v0.13.1, running `/undo` without a count opens an interactive picker for choosing which prompts to roll back (→ [Session management](../kimi-code-cli/reference/slash-commands.md#session-management)).

Kimi Code CLI

## v0.13.0 June 10, 2026

#### Custom color themes

Beyond the built-in dark and light palettes, you can now define your own as a JSON file — override only the colors you care about, the rest fall back to a base palette, and the file name becomes the theme name. Or run `/custom-theme` and let Kimi pick colors with you and write the theme file into `~/.kimi-code/themes/`. → [Custom themes](../kimi-code-cli/customization/themes.md)

#### `/import-from-cc-codex` one-step import

Import selected instructions, Skills, and MCP settings from Claude Code and Codex — no need to reconfigure everything by hand when moving to Kimi Code. → [Built-in skill commands](../kimi-code-cli/reference/slash-commands.md#built-in-skill-commands)

Also in this release: the marketplace list now flags installed plugins that have updates available — select one and press `Enter` to upgrade (→ [Plugins](../kimi-code-cli/customization/plugins.md#installation-and-management)); device login keeps the URL and code visible when the browser fails to open.

Kimi Code CLI

## v0.12.0 June 9, 2026

#### `/swarm` multi-agent parallel tasks

Use `/swarm <task>` to start swarm mode — multiple agents work on the same objective in parallel, with live progress display and rate-limit-aware automatic retries. Swarm mode exits automatically when the task completes. → [Slash commands](../kimi-code-cli/reference/slash-commands.md#modes-run-control)

#### Proxy support

The standard `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY`, and `NO_PROXY` environment variables are now fully honored, including SOCKS proxies (`socks5://`, `socks4://`, and similar schemes). Loopback addresses always bypass the proxy, so local MCP servers on localhost continue to work after setting one. → [Environment variables](../kimi-code-cli/configuration/env-vars.md)

#### Goals, background questions, and Sub-Skill discovery are now stable

These three features no longer require experimental opt-ins and are available by default. Micro compaction is also enabled by default — it trims older oversized tool results to reduce context overhead. To opt out, set `experimental.micro_compaction = false` in `config.toml`. (Removed in v0.22.1.)

Also in this release: Homebrew installations are detected and updated with `brew upgrade kimi-code`; Skills and global agent instructions load from `KIMI_CODE_HOME` when set; long shell commands in approval prompts now wrap to show the full command; multiple goal mode and ACP routing fixes.

Kimi Code CLI

## v0.11.0 June 5, 2026

#### Built-in Skills as direct slash commands

Built-in Skills (such as `update-config`) now appear directly in the slash command panel — no `skill:` prefix needed. Type `/` and they show up immediately, grouped ahead of external Skills. → [Slash commands](../kimi-code-cli/reference/slash-commands.md#skill-dynamic-commands)

#### Sub-Skill discovery (experimental)

A new experimental Sub-Skill system ships built-in `sub-skill.review` (audit existing Skills) and `sub-skill.consolidate` (merge Skills into hierarchical groups). Enable with `KIMI_CODE_EXPERIMENTAL_SUB_SKILL=1`. → [Agent Skills](../kimi-code-cli/customization/skills.md)

Also in this release: YOLO mode now asks for confirmation before starting a goal and suggests switching to Auto for unattended work; sub-agents show resume instructions on timeout; multiple goal queue bug fixes.

Kimi Code CLI

## v0.10.0 June 4, 2026

#### Goal queue

Use `/goal next <objective>` to line up upcoming tasks — when the current goal completes, Kimi picks up the next one automatically, no waiting, no manual trigger. Open `/goal next manage` to reorder the queue interactively. → [Using Goals](../kimi-code-cli/guides/interaction.md#goal-mode)

#### Experimental features panel (`/experiments`)

Type `/experiments` in the TUI to open a visual toggle panel — flip a switch, confirm, and Kimi writes the change to `config.toml` and reloads the session. No manual config editing needed.

#### New built-in `update-config` Skill

You can now ask Kimi to edit its own configuration files directly.

This release also includes: `/reload` to hot-reload the session after config changes (→ [Slash commands](../kimi-code-cli/reference/slash-commands.md#account-configuration)); `kimi doctor` to validate config file syntax (→ [kimi doctor](../kimi-code-cli/reference/kimi-command.md#kimi-doctor)); Windows now fails early when Git Bash is missing.

Kimi Code CLI

## v0.9.0 June 3, 2026

#### `kimi acp` subcommand

Connect the CLI to your IDE via the ACP (Agent Client Protocol) — Zed, JetBrains AI Chat, and other editors can directly drive Kimi's sessions and tool calls without switching to a browser or terminal. → [Use in IDEs](../kimi-code-cli/guides/ides.md)

#### `/btw` side-channel conversation

Open a side conversation without interrupting the current main turn — ask a quick question or add context without affecting the Agent's main task. Entering `/btw` with no content opens the panel and waits for your input. → [Slash Commands](../kimi-code-cli/reference/slash-commands.md#information-status)

Also: fixed `Ctrl-G` external editor invocation on Windows; unified TUI dialog and selector interaction.

Kimi Code CLI

## v0.8.0 June 2, 2026

#### Autonomous Goal mode (experimental)

Start with `/goal <objective>` and Kimi will work toward that goal across multiple turns until it's done or hits a decision point that needs you. → [Autonomous goal](../kimi-code-cli/reference/slash-commands.md#autonomous-goal)

#### Background structured questions

When the Agent needs a decision from you, it parks that question in the background and keeps working on other steps — no more blocking on a single small choice. → [AskUserQuestion](../kimi-code-cli/reference/tools.md#collaboration-tools)

#### `kimi provider` subcommand

Add or remove providers directly from the terminal without entering the TUI — useful for scripts and CI. → [kimi provider](../kimi-code-cli/reference/kimi-command.md#kimi-provider)

Also: **background auto-update** is now on by default (disable in `tui.toml`); **context compaction** ([`/compact`](../kimi-code-cli/guides/sessions.md#context-compression)) now attaches the to-do list to the summary so the Agent doesn't forget where it left off.

Kimi Code CLI

## v0.7.0 June 2, 2026

#### `/provider` interactive provider manager

Type `/provider` in the TUI to open a visual interface for viewing, adding, and removing providers — no more manually editing config files to switch models. → [Platforms & Models](../kimi-code-cli/configuration/providers.md#provider-—-interactive-provider-management)

#### `KIMI_MODEL_ADAPTIVE_THINKING` environment variable

When connecting to a custom endpoint, force-specify whether adaptive thinking is enabled instead of relying on model-name inference. → [Model fields](../kimi-code-cli/configuration/config-files.md#models)

Also: scheduled task trigger times now display in **local timezone**.

Kimi Code CLI

## v0.6.0 May 29, 2026

#### `KIMI_MODEL_*` environment variable channel

Set a few environment variables to temporarily switch models without touching config files — changes expire on restart, ideal for testing or CI. → [Define a model via environment variables](../kimi-code-cli/configuration/env-vars.md#define-a-model-from-environment-variables-kimi-model)

#### Install plugins directly from a GitHub URL

Paste a repo link to install community plugins, with support for pinning specific versions. The plugin manager labels each install with a trust level. → [Installation & Management](../kimi-code-cli/customization/plugins.md#installation-and-management)

#### Removed default step limit

The per-turn 1000-step cap is gone — long tasks no longer get force-interrupted. → [loop_control](../kimi-code-cli/configuration/config-files.md#loop-control)

Kimi Code CLI

## v0.5.0 May 28, 2026

#### Scheduled tasks

Set timed schedules or one-off reminders in natural language — Kimi executes automatically at the right time without you having to watch. → [Scheduled Tasks](../kimi-code-cli/reference/tools.md#scheduled-tasks)

#### `/auto` permission mode

A more restrained automation mode than `/yolo` — tool approvals are handled automatically, but the Agent won't ask you questions. Good for unattended runs where you don't want to fully open the gates. → [Interaction & Input](../kimi-code-cli/guides/interaction.md#the-three-permission-modes)

Kimi Code CLI

## v0.4.0 May 27, 2026

#### Plugin system launched

Install plugin packages that bundle Skills and MCP servers. The official marketplace is live, with Kimi Datasource as the first published plugin. → [Plugins](../kimi-code-cli/customization/plugins.md)

#### Session export

Export conversation history as a Markdown file, or package it as a ZIP to submit feedback. → [Sessions & Context](../kimi-code-cli/guides/sessions.md#exporting-a-session)

#### Permission system redesign

Read-only operations outside the working directory no longer trigger approval prompts — fewer unnecessary interruptions. → [Permission config](../kimi-code-cli/configuration/config-files.md#permission)

Kimi Code CLI

## v0.2.0 – v0.3.0 May 26, 2026

#### OpenAI-compatible reasoning models work out of the box

DeepSeek, Qwen, One API, and other models with thinking tokens need no extra configuration. → [openai provider](../kimi-code-cli/configuration/providers.md#openai)

#### `/logout` with provider selection

A provider picker now appears on logout to avoid accidentally logging out of the wrong provider.

#### `/connect` command

Search a public directory of providers and configure one in a single step — no need to write config files by hand. (Superseded by `/provider` in v0.7.0.)

Kimi Code CLI

## v0.1.0 May 2026

**Kimi Code CLI — initial release.** The entire codebase has been rewritten from Python / uv to TypeScript / Node.js. This isn't an incremental update — it's a new foundation, with a redesigned architecture, installation flow, and configuration format.

Key differences from the legacy kimi-cli:

|  | Legacy kimi-cli | Kimi Code CLI |
| --- | --- | --- |
| Runtime | Python + uv | Node.js (no Python dependency) |
| Install | `uv tool install` | One-line `curl` script or `npm install -g` |
| Config file | `~/.kimi/config.toml` | `~/.kimi-code/config.toml` (incompatible format) |
| Terminal UI | Basic text output | Full TUI (chat view + status bar + approval panel) |
| Startup speed | Slower (Python cold start) | Faster (Node.js native binary) |
| Multi-provider | Limited | Built-in Anthropic / OpenAI / Gemini / Vertex, and more |
| Sub-agents | Not supported | Built-in coder / explore / plan sub-agents |
| Plugin system | Not supported | Supported (since v0.4.0) |
| Scheduled tasks | Not supported | Supported (since v0.5.0) |

Existing kimi-cli data (config, sessions, MCP declarations) can be migrated in one step with `kimi migrate`. → [Version Upgrade](../kimi-code-cli/guides/migration.md)
