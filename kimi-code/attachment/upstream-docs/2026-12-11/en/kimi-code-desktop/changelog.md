---
status: mirror
era: timeless
last_verified: 2026-12-11
title: "Changelog"
lang: en
menu: "Kimi Code Desktop"
source: https://www.kimi.com/code/docs/en/kimi-code-desktop/changelog.html
---

# Changelog

This page documents the changes in each Kimi Code Desktop release.

## 1.7.0 (2026-12-10)

### Polish

- Go back and forward between viewed sessions with shortcuts or mouse side buttons.
- Experimental: batch-schedule Tower subagents via scripts to reduce token usage.
- Open session history faster for smoother switching between sessions.
- Improve image display in replies and tool results, with viewer copy and save actions.

### Bug Fixes

- Fix MCP servers and background command processes remaining running after quitting the app.
- Fix messages still being sent when stopped immediately after sending.
- Fix multiple stability issues affecting sessions, projects, and local services on Windows.
- Make various refinements and fix known issues.

## 1.6.1 (2026-12-07)

### Bug Fixes

- Fix turns aborting on invalid tool arguments instead of returning failed tool results.
- Fix HTTP 400 errors from MCP or custom tools with incomplete parameter schemas.
- Preserve custom fields from OpenAI-compatible providers to fix HTTP 400 errors after tool calls.

## 1.6.0 (2026-12-03)

### Features

- Run sessions in isolated Git worktrees and manage existing worktrees in **Settings → Worktrees**.
- Switch between personal and business workspaces from the account menu.

### Polish

- Redesign the model menu with recent models, search, and thinking submenus.
- Type `/` mid-draft to insert a skill pill.
- Improve the Lab feature toggles.

### Bug Fixes

- Copying from code and diff views now preserves blank lines without line numbers.
- Reduce stuttering and memory usage when opening long conversations.
- Make various refinements and fix known issues.

## 1.5.1 (2026-11-26)

### Bug Fixes

- Fix some issues with the Gemini provider.
- Fix `unloaded_tool` session errors when tools change or a session resumes.

## 1.5.0 (2026-11-25)

### Features

- Edit the connected server's global AGENTS.md in **Settings → Agent & Sessions → Custom instructions**.
- Enable experimental Context usage in **Settings → Lab**.
- Enable experimental Prompt prediction in **Settings → Lab**.
- Enable experimental Session mentions in **Settings → Lab**.

### Polish

- Update restarts resume active sessions automatically.
- Add a Feedback entry to the Help menu.

### Bug Fixes

- Fix the built-in terminal failing to open for SSH remote projects on Windows.

## 1.4.3 (2026-11-24)

### Features

- Like or dislike messages, or submit [product feedback](../kimi-code/feedback.md) from the account menu.

### Bug Fixes

- Fix missing chat authorization buttons when MCP connections require browser sign-in.
- Fix sessions that could not open after their model became unavailable.
- Fix plugin MCP OAuth detection and authorization status display.

## 1.4.2 (2026-11-20)

### Bug Fixes

- Fix inherited thinking effort reverting to the model default after sending.

## 1.4.1 (2026-11-20)

### Polish

- Add the current folder using the primary button when no subfolder is selected.

### Bug Fixes

- Preserve the first prompt through project creation and sign-in prompts.
- Fix draft thinking effort selections reverting to the model default after sending.
- Fix turn-specific fork failures after restoring sessions with in-turn steering.

## 1.4.0 (2026-11-19)

### Features

- Support SSH remote projects that keep running while this machine is offline.

### Polish

- Select and copy regions, rows, or columns in Markdown tables.
- Pin projects and reorder them alongside pinned sessions.
- Mark sessions as unread or read from the context menu.
- Steer running agents immediately by default; restore queueing in Settings.

### Bug Fixes

- Prevent some websites from flagging the built-in browser as insecure.
- Honor system HTTP and HTTPS proxy settings for remote control connections.
- Stop expired credentials from triggering repeated cryptic model-picker errors.

## 1.3.7 (2026-11-17)

### Features

- Support custom search and feedback URLs for custom model providers.

### Bug Fixes

- Fixed background notifications unexpectedly stopping Tower tasks.
- Fixed external Stop hooks not running after each completed turn.
- Fixed background notifications starting new replies after restoring or forking sessions.
- Fixed WebBridge updates failing on Windows while the daemon is running.
- Fixed several known issues.

## 1.3.6 (2026-11-14)

### Bug Fixes

- Fixed the interface freezing after conversation loading failures.
- Fixed multi-second delays when reopening long sessions with many tool calls.
- Fixed compaction failures for tool results with notes, errors, or timing headers.
- Fixed caching unusable references from failed or unfinished Kimi media uploads.
- Fixed viewport jumps while loading conversation history.
- Fixed disabling built-in browser control blocking other tools.
- Fixed the code block word-wrap toggle not taking effect in conversations.

## 1.3.5 (2026-11-13)

### Bug Fixes

- Fixed multi-second loading delays when reopening long sessions.

## 1.3.4 (2026-11-12)

### Features

- Customize UI, transcript, code, and terminal fonts, or use bundled fonts.
- Fold long pasted text automatically in the composer, and click to view or edit.
- Include files ignored by `.gitignore` when mentioning files with `@`.
- Drag terminal tabs to reorder or move them between bottom and right panels.
- Magnify pixels and pick colors while taking screenshots.
- Open local files in the built-in browser, with tabs muted by default.
- Change the primary directory of a project.
- Import Google GenAI providers for custom models.

### Bug Fixes

- Fixed chat update issues during reconnects, network fluctuations, and model retries.
- Fixed state sync issues when restoring sessions, recalling messages, or steering.
- Fixed tool call issues after stopping a turn or upgrading the app.
- Fixed UI issues including special-path file previews and freezing on mouse Back.
- Fixed other known issues and improved overall usability.

## 1.3.3 (2026-11-10)

### Polish

- Improved steer interruption logic.

### Bug Fixes

- Fixed idle sessions showing “Requesting” instead of streaming new replies.
- Fixed MCP servers configured with `npx` script commands failing to start on Windows.

## 1.3.2 (2026-11-06)

### Bug Fixes

- Fixed duplicate tool declaration errors when MCP tool definitions change.
- Fixed steered messages being incorrectly queued while a session is running.
- Fixed project creation when accessing the Web UI over HTTP.

## 1.3.1 (2026-11-05)

### Bug Fixes

- Fixed an error page covering the normal interface after an update.
- Fixed repeated request failures caused by empty system messages.
- Fixed tool call summaries repeatedly expanding and collapsing during responses.
- Fixed image and video tool results not previewing in live or historical messages.
- Fixed missing automatic titles after the first turn of new sessions.
- Fixed local images with spaces in their paths not displaying.
- Fixed the session info panel floating over messages on narrow screens.
- Fixed sessions from deleted workspaces remaining in the session list.
- Fixed stale empty workspaces appearing unexpectedly.

## 1.3.0 (2026-11-04)

### Features

- Create projects and add multiple working directories to a project.
- A new right panel shows session details in one place.
- Diagnostic export now packages logs and crash reports for troubleshooting.
- Fork sessions from any historical turn, including while running.
- Running subagents can now control the built-in browser with your permission.
- Desktop can open Markdown documents with your default system application.
- The file tree can now expand symbolic-link directories.

### Polish

- Improved plugin marketplace UI and interactions.
- The interface, code, and terminal now use system fonts.
- The conversation outline moves left, with improved UI and interactions.
- Computer-use and tool-selection calls now show readable titles, parameters, and result summaries.
- Background questions collapse while pending, then expand with their answers.
- The task panel focuses on running jobs and accumulates detailed output live.
- Subagent model settings now include a Follow default model option.
- Queued messages now use the session's current permission mode.
- Startup now shows a loading page with diagnostic export and restart actions.
- Session details now start collapsed in the right panel and can be expanded manually.

### Bug Fixes

- Fixed startup failures, blocking error dialogs, and black screens after renderer crashes.
- Fixed Windows preventing the computer from sleeping while running in the background.
- Fixed screenshot capture failing on some Windows computers.
- Fixed multiple Windows path display and model-recognition issues.
- Fixed duplicate Windows attachment actions and occasional crashes when exiting terminals.
- Fixed approval feedback, entered content, and multi-step answers occasionally resetting.
- Fixed long-session history pagination stopping, jumping, reloading, and timing out.
- Fixed freezing and persistent stuttering in long sessions and streaming replies.
- Fixed folded answers and stopped live updates after background continuation or session switching.
- Fixed side-chat first replies mixing with the main session and missing or reordered history.
- Fixed blank panels, stuttering, stale refreshes, and misplaced latest-message buttons in the right panel.
- Fixed typing lag after large pastes and pasted image links being treated as local files.
- Fixed line-numbered file references not opening and slash menus changing selection unexpectedly.
- Fixed header copy actions and errors when opening external links or saving screenshots.
- Fixed subagents still falling back to the main model despite a configured subagent model.
- Fixed custom registry import and refresh errors, plus stale MCP tool lists.
- Fixed update error dialogs appearing after sleep or network changes.
- Fixed rendering errors and crashes involving images, inline math, and device emulation.
- Fixed root switching, file previews, and duplicate-directory errors in multi-directory projects.
- Fixed Esc not closing Settings and UI controls misbehaving during streaming output.
- Fixed narrow-window layouts and clipped buttons in remote-control conflict dialogs.
- Fixed todo lists not rolling back after undoing messages.

### Other

- macOS 13 is now required; macOS 12 no longer receives updates.

## 1.2.1 (2026-10-30)

### Polish

- Reduced context usage when reading long Chinese files.
- Optimized built-in prompts.

## 1.2.0 (2026-10-28)

### Features

- Added sleep prevention under Settings → General.
- Archived sessions can be deleted under Settings → Archived Sessions.
- Added auto-mention for pasted images under Settings → Agent & Sessions → Composer.

### Polish

- Steer messages now show unread, read, and insertion progress indicators.
- Reduced reading-position jumps when scrolling up or loading older messages.
- New sessions can open the file tree and preview workspace files.

### Bug Fixes

- Fixed Swarm mode not working in empty sessions.
- Fixed history cache invalidation during automatic compaction in long conversations.
- Fixed in-app browser crashes, click failures, and zoom rendering issues.

## 1.1.4 (2026-10-26)

### Polish

- Improved model switch prompts.
- Enabling Swarm mode now takes one step and warns about high usage.

### Bug Fixes

- Fixed failed Swarm cards appearing when Swarm mode is off.

## 1.1.3 (2026-10-25)

### Bug Fixes

- Handle tasks directly by default instead of proactively launching subagents; request delegation explicitly in your message, AGENTS.md, or a skill, or enable a multi-agent mode.
- Swarms now run only when you enable Swarm mode; the Agent no longer starts a swarm on its own.

## 1.1.2 (2026-10-23)

### Features

- You can now take over a session that stays in use after retrying.

### Polish

- The session-in-use prompt now shows the name of the client using it.

### Bug Fixes

- Fixed workspace trust checks failing on Windows without Git Bash.

## 1.1.1 (2026-10-21)

### Features

- New workspace trust prompt: opening an untrusted folder asks whether to trust it; declining blocks sending messages.
- Switching models mid-session now asks whether to start a new session, compact and continue, or continue directly.
- `/compact` can now be queued while the Agent is running, and executes when its turn comes.
- New session reload (`/reload` or the session menu) applies external AGENTS.md, skill, and config changes immediately.
- Opening a session already in use by another client now shows an occupancy confirmation with one-click retry.

### Polish

- The File Tree panel can now sit on the left or right, with a new toggle icon.

### Bug Fixes

- Fixed UI stutter and device heating during streaming in long conversations.
- Fixed message text, attachments, and queued messages being lost after send failures.
- Fixed `kimi app` on Windows failing to open workspaces or wake the desktop app, and new sessions getting stuck while loading.

## 1.1.0 (2026-10-14)

### Features

- Linux version now available, with AppImage, deb, and RPM installers.
- Remote Control: control the local Agent from another device via a link or QR code (enable in Settings).
- New File Tree panel in the right sidebar to browse and preview workspace files.
- Progress updates: see the Agent's real-time work progress in conversations (off by default; enable in Settings → Lab).
- New `kimi app` command: run it in the terminal to open a new desktop chat in the current or given directory.

### Polish

- In-app browser improvements: download progress, Agent-handled popups, and pausable Agent control.
- Messages queued or sent while the Agent waits on background tasks now arrive immediately.

### Bug Fixes

- Fixed a crash on some Macs when chat content contains emoji.
- Fixed missing line-by-line diffs and stuttering diff computation for large files.
- Fixed side chat snapping back to the bottom when scrolling up during streaming.
- Fixed display issues: hidden session list on small screens, vertical @-menu filenames, and opaque frosted backgrounds.

## 1.0.4 (2026-09-24)

### Polish

- File watching is back on by default; outside edits to config or `AGENTS.md` apply automatically.

### Bug Fixes

- Fix repo-local Git config (such as hooks) not taking effect in trusted workspaces.

## 1.0.3 (2026-09-23)

### Features

- Clicking a local HTML file in the transcript opens it as a real web page in the built-in browser on the right, so you can verify the result directly.
- Browser downloads now support pause, resume, cancel, and retry, with download speed and remaining time shown.
- Valid line-leading `/` commands are highlighted in the composer, with a parameter hint when no argument is entered yet.
- Right-clicking a file name in the transcript offers copying its path or revealing it in the folder.
- New settings toggle for automatic session title generation; turn it off to stop AI naming for new sessions.
- Free-plan accounts sending messages with subscription models are now prompted to upgrade.

### Polish

- Markdown tables in the transcript use rounded frames and can expand to the full transcript width.
- Scheduled tasks show readable names, schedules, and details in the transcript.
- Address bar suggestions support highlighting and deduplication, and distinguish between suggestion types.
- Expanded tool panels show the full Bash command.

### Bug Fixes

- Fix a security vulnerability where malicious web pages could execute arbitrary commands through the local embedded server.
- Fix long sessions freezing on open, dropped frames during streaming, and high memory usage on mobile.
- Fix the confirmation dialog spinning forever after deleting a session.
- Fix the subagent model setting showing as unconfigured in the UI and not taking effect after saving.
- Fix a series of issues with Swarm tool cards and member status display.
- Fix session titles being regenerated and overwritten after continuing a forked session.
- Fix the built-in terminal: `Cmd+K` no longer pops up the search panel by mistake, and `Ctrl+C` fails to copy when text is selected.
- Fix the sidebar and work panel overlapping and fighting each other when both are open.
- Fix side chat not showing a failure card on request failure, and the side-chat entry staying clickable on the empty new-session page.
- Fix task notification cards appearing out of order inside collapsed turns.
- Fix unstable dragging of pinned screenshots on Windows.

## 1.0.2 (2026-09-19)

### Features

- Built-in browser overhaul: the transcript shows the Agent's live browsing activity, grouped into activity summaries with sources listed; the page glows while the Agent controls a tab; the Agent proactively shows pages you ask to see.
- New "Open in default browser" button in the address bar; download history shows live progress and file actions.
- The Agent can search with your configured search engine.
- Redesigned providers settings page.
- Quit confirmation is now an in-app dialog.
- Hover to reveal subagent names.

### Polish

- Faster startup paint, lighter sidebar updates, and bounded session search.
- The transcript no longer restyles when the composer wraps.
- Screenshots are no longer re-decoded when exporting or copying.
- The screenshot global hotkey is limited to stable builds.

### Bug Fixes

- Fix page capture failing when the window is hidden or minimized.
- Restore `` ctrl+` `` as the bottom terminal toggle and drop the new-terminal-tab shortcut.
- Keep the current view after login instead of jumping to the most recent session.
- Fix address bar suggestions not updating in place while typing.
- Fix cmd-clicked and middle-clicked links not opening in a new tab.
- Fix the Agent's browser URLs being cut to a single character.
- Fix the download save dialog not appearing on the app window.
- Fix sub-agent approval and question requests not being surfaced.
- Fix session restore flicker; turn file cards are limited to the latest 3 turns.
- Fix the transcript jumping while resizing the window or toggling dock panels.
- Windows: detect editors installed in custom directories, and preserve fullscreen window chrome and media controls.

## 1.0.1 (2026-09-17)

### Features

- New "Open file" button in the changes diff detail view.
- Hovering a link in the transcript shows the full URL with open actions.
- Browser tool calls are visualized in the transcript.
- Image preview supports gallery navigation and a right-click menu.
- The confirm dialog for removing a workspace now spells out what removal does.
- Screenshot output actions are reordered to close, pin, save, copy.

### Polish

- Unify the styles of the providers, plugins, shortcuts, and browser tabs in settings.
- Improve interface clarity on low-DPI displays.

### Bug Fixes

- Failed-turn cards now show the full provider error.
- Edit and View menu role labels are localized.
- Multiple built-in browser fixes: Agent clipboard and undo keys not working on macOS, pages going blank when a non-http link is blocked, and element refs and wait polling failing intermittently.
- Fix toasts being hidden behind modal dialogs.
- Fix the app root scrolling when the right panel opens.
- Fix tool call rendering and chat interactions in side chat.

## 1.0.0 (2026-09-17)

### Features

- Kimi Code Desktop is officially available: it carries the Agent core of Kimi Code CLI into a graphical interface, where you open a project, talk to the Agent, and ship changes in one window. Available for macOS (Apple Silicon / Intel) and Windows.
- Every step stays visible: tool calls, thinking, and the files changed in each turn are all presented in the interface; sensitive operations raise approval prompts, and three permission modes (Always Ask / Ask When Needed / Never Ask) keep you in control.
- A complete workflow from conversation to delivery: goal mode keeps long-running objectives moving and can be paused, resumed, or cancelled; plan mode proposes an approach before touching files, and the plan can be reviewed and refined; long tasks can move to the background, where you can check progress at any time.
- Built-in browser and visual annotation: the browser lives in the right panel, with tabs that stay with the session and page context shared with the Agent; screenshot annotation, text selection comments, `@` file mentions, and element picking on web pages tell the Agent exactly what to change.
- Sign in to use official Kimi models out of the box, or connect third-party model providers; sessions, projects, and background tasks are managed in one place, with plugins to extend capabilities.
