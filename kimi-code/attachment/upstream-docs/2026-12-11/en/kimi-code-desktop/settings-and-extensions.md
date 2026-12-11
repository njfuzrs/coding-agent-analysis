---
status: mirror
era: timeless
last_verified: 2026-12-11
title: "Settings and Extensions"
lang: en
menu: "Kimi Code Desktop"
source: https://www.kimi.com/code/docs/en/kimi-code-desktop/settings-and-extensions.html
---

# Settings and Extensions

Manage your account, models, app options, and shortcuts in Settings, and extend the Agent's capabilities with plugins, Skills, MCP, and Hooks.

## App settings

The Settings panel includes General, Account, Agent & Sessions, Model Providers, SSH, Worktrees, Remote Control, Plugins, Hotkeys, Browser, About, Lab, and Archived Sessions. It is used to manage appearance, account, models and providers, remote hosts, message folding, permissions, shortcuts, agreement links, and experimental options.

On first launch, choose the interface language and theme—you can adjust them later in Settings. The app checks for updates on launch, downloads new versions in the background, and installs them when prompted; you can also download the latest installer from the website at any time and install it over the current version. Check the current version in the About area of Settings.

When restarting to install an update, the confirmation dialog lists sessions that are still running and resumes them after the restart by default. Clear the continuation option if you prefer not to resume them.

To keep the computer from going to sleep, enable sleep prevention under **Settings → General**. You can customize UI, transcript, code, and terminal fonts separately in Settings or choose the bundled Kimi Code fonts. Under **Model Providers**, you can import Google GenAI providers from a custom model registry and configure search and feedback URLs for custom model providers.

![General page of the Settings panel](https://www.kimi.com/code/docs/images/kimi-code-desktop/en/ui-06.jpg)The Settings sidebar lists General, Account, Model Providers, Plugins, and other areas; the right side shows the options for the selected area.

### Custom instructions

Edit the connected server's global AGENTS.md directly in **Settings → Agent & Sessions → Custom instructions** to define how the Agent should work. Local and SSH remote projects use the file on their respective hosts. To apply your changes immediately in an open session, [reload the session](project-and-session-management.md#session-management).

### Switch between personal and business workspaces

When your account belongs to a business workspace, open the account menu in the lower-left corner and use the **Workspaces** section to switch between your **Personal workspace** and joined business workspaces, with search when the list is long. Sessions and plan usage follow the selected workspace.

## Lab

Options under **Settings → Lab** are grouped by maturity into **Beta** and **Experimental**, all off by default. Desktop toggles are saved under `[experimental.desktop]` in `config.toml`, separate from the CLI's `[experimental.cli]`.

### Beta

- **Context usage**: inspect context usage and composition in the Composer ring and session info sidebar; the details panel lists each item the model receives.
- **Prompt prediction**: show a predicted next prompt as the Composer placeholder after a turn completes; press `Tab` or Right Arrow to insert it without sending automatically.

Turning on **Enable all Beta features** and confirming enables all current and future Beta features; you can still turn off an individual feature if you run into issues.

### Experimental

- **Progress updates**: show the Agent's real-time work updates in new sessions. The latest update is expanded by default and older updates collapse automatically. Existing sessions are not affected.
- **Wait for background tasks**: let the Agent use `WaitFor` to wait for background tasks within the current turn instead of ending the turn first.
- **Unified image and video reading**: in new sessions, let the Agent read text, images, and videos with a single tool.
- **Session mentions**: type `@` in the Composer and open Sessions to search for and reference another session by title, last message, or session ID. When enabled, back and forward buttons for [navigating between viewed sessions](project-and-session-management.md#session-management) also appear at the top left of the window.
- **Tabbed session list**: split the session list into **Open**, **Done**, and **Projects** tabs.
- **Tower multi-agent mode**: coordinate multiple agents on a shared objective with `/tower`; restart Desktop for changes to take effect.

## Keyboard shortcuts

### Default shortcuts

The table below lists the default shortcuts for macOS and Windows. You can change the default key combinations in the **Hotkeys** area of Settings; see "Custom shortcuts" below for the steps.

| Action | macOS | Windows |
| --- | --- | --- |
| Open Settings | `Cmd + ,` | `Ctrl + ,` |
| New session | `Cmd + N` | `Ctrl + N` |
| Close current session tab | `Cmd + W` | `Ctrl + W` |
| Open folder | `Cmd + O` | `Ctrl + O` |
| Show or hide the terminal panel | `` Ctrl + ` `` | `` Ctrl + ` `` |
| Screenshot | `Shift + Cmd + S` | `Shift + Ctrl + S` |
| Go back / forward between viewed sessions | `Cmd + [` / `Cmd + ]` | `Alt + Left` / `Alt + Right` |

### Custom shortcuts

1. Open Settings and go to the **Hotkeys** area.
2. Click the edit icon to the right of the action you want to change.
3. Press the new key combination.

The global summon shortcut brings Kimi Code Desktop forward while you are using other apps. It is unbound by default; follow the steps above to assign a key combination to "Global summon".

## Plugins

Plugins bring specific tools, workflows, or external services into the desktop app. In the Plugins area of Settings, you can browse the plugin marketplace, install, enable, update, or remove plugins, and add custom plugin sources.

The official extensions currently available include:

- **Kimi Computer Use**: lets the Agent operate apps and interfaces on your Mac.
- **Kimi WebBridge**: lets the Agent drive your real browser and reuse your existing sign-in state. If the browser extension is missing, the Plugins area provides an install entry for the Chrome or Edge extension. To verify pages inside the app, use the [Built-in Browser](built-in-browser.md) in the right panel; use WebBridge when you need your real browser's sign-in state.
- **Kimi Datasource**: gives the Agent data-query and datasource-related capabilities, suitable for tasks that query external data or connect to a datasource.

For how to add plugins, the plugin marketplace, and custom sources, see [Plugins](../kimi-code-cli/customization/plugins.md).

## Skills

A Skill is a Markdown file that describes domain knowledge or a workflow, so things like project code conventions or review processes can be saved and reused.

In the desktop app, you can simply ask the Agent in a session to create a Skill for you—for example, "save our team's PR review process as a Skill"—and the Agent will generate the corresponding Skill file.

To invoke it, type `/` at the beginning of the Composer and pick the Skill's command, or type `/` after a space or newline mid-draft to insert a skill tag at the cursor while keeping the surrounding text. You can also type `/skill:` followed by the Skill name directly:

```
/skill:review-pr #1234
```

Typing `、` mid-draft stays plain punctuation and does not open the skills list. To use slash commands only at the start of the Composer, turn off **Use / for skills in drafts** under **Settings → Agent & Sessions → Composer**.

When a multi-directory project has same-name Skills, the menu groups them under Skills with directory, global, or built-in labels so you can select, invoke, or open a specific variant. The model can also invoke a Skill automatically when its `description` and `whenToUse` match the situation. Skills use the same file format, storage locations, and priority rules as the CLI—see [Agent Skills](../kimi-code-cli/customization/skills.md).

## MCP

The desktop app uses the same MCP configuration as the CLI: MCP servers are defined in `mcp.json`—the user-level `~/.kimi-code/mcp.json` (shared across projects) and the project-level `.kimi-code/mcp.json` (applies only to the current project). After saving, newly created sessions can use the tools provided by that server; sessions that are already open are not affected. The `[mcp]` section of `config.toml` only adjusts global defaults such as timeouts.

For MCP server configuration fields, tool permissions, and security notes, see [Model Context Protocol](../kimi-code-cli/customization/mcp.md).

## Hooks

Hooks run local scripts at key moments such as before and after tool calls or when a session starts—for example, to check or block dangerous commands automatically. Rules configured in the `[[hooks]]` array of `~/.kimi-code/config.toml` also apply to the desktop app.

For the list of hook events, configuration fields, and examples, see [Hooks](../kimi-code-cli/customization/hooks.md).

## Share configuration with the CLI

Desktop and the CLI can be installed on the same machine and share some local configuration, such as account, model, provider, and plugin-related settings. Refer to each product's settings and configuration files for the exact shared scope.

## Local data locations

The desktop app stores local data in the following places:

| Content | Location |
| --- | --- |
| Configuration, account credentials, sessions, and logs (shared with the CLI) | `~/.kimi-code/` |
| UI state and other app data | macOS: `~/Library/Application Support/kimi-code-app/` Windows: `%APPDATA%\kimi-code-app\` |
| Update download cache | macOS: `~/Library/Caches/kimi-code-app-updater/` Windows: `%LOCALAPPDATA%\kimi-code-app-updater\` |
