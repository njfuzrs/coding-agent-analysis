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

# Capabilities and progress

> The status of every Mini App capability by module: released, experimental, coming soon, or planned.

Status as of December 9, 2026. "Released" means available in a production release; see each capability's documentation for its minimum version. "Coming soon" previews capabilities that will be available in a future release; features and release dates depend on the shipped release.

* Released Available in the current release
* Experimental Interface may change; feature-detect before use
* Coming soon Shipping in an upcoming release; the interface is final only once released
* Planned Not available yet

## Working with the Agent

| Capability | Status | Description |
| - | - | - |
| [The Agent calls your tools](https://agent.minimax.io/docs/miniapp/authors/agent.md#mcp) | Released | Managed MCP: the Node service exposes business capabilities as tools, so the page and the Agent work on the same data |
| [Hand off to the message input](https://agent.minimax.io/docs/miniapp/authors/client-api.md#append) | Released | `host.composer.append` puts prepared content into the current session's input; the user confirms before sending |
| [Start Agent sessions](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-api) | Released | Both the page and the Node service can start one: replies stream in, approvals and questionnaires are handled in the page, or `open(sessionId)` shows the session in the chat side panel; Node sets a concurrency limit and extra calls wait in line; you can choose the model and agent |
| [Follow up while a session is busy](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-busy) | Released | Since v3.1.15, `run` with `whenBusy`: when the target session is busy, wait in line for it to go idle or inject the message into the running turn; omitting `whenBusy` reliably rejects with `BUSY` |

## Sessions

| Capability | Status | Description |
| - | - | - |
| [Open in a session](https://agent.minimax.io/docs/miniapp/sessions.md#open) | Released | A reference in the input starts the backend and opens the page; `open` with a `path` opens any address inside the plugin; reopening in the same session preserves the route and state if the service hasn't restarted, the page hasn't reloaded, and no explicit `path` is supplied |
| [One service for every session](https://agent.minimax.io/docs/miniapp/sessions.md#shared) | Released | One service per plugin, one page per session |
| [Survives sign-in changes](https://agent.minimax.io/docs/miniapp/sessions.md#accounts) | Released | Refreshing sign-in credentials doesn't affect running Mini Apps; after the same account signs back in, list the tools again and continue without republishing |
| [Read and observe user sessions](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-read) | Released | `session.list` lists the user's sessions, `session.get` reads one, and `session.observe` subscribes to its progress. Declare `permissions.session: ["read"]` in the manifest; users manage access in the permission panel, with first-use page prompts in an upcoming release Coming soon |

## Interface and windows

| Capability | Status | Description |
| - | - | - |
| [Open local files](https://agent.minimax.io/docs/miniapp/authors/client-api.md#files) | Released | Since v3.1.18, declare `fileHandlers` in the manifest so matching files opened in chat, on home, or handed to MiniMax Code from the OS can be handled by the Mini App (showing an "Open with" chooser when a built-in preview or another app also claims the extension) and delivered via `files.subscribe` |
| [Standalone window](https://agent.minimax.io/docs/miniapp/authors/client-api.md#window) | Released | Pop the page out of the file panel; `surface.window` declares size, always-on-top, transparency, and click-through, the position is remembered, and visibility doesn't follow the main window; switching modes may rebuild the page, see [rebuild and confirmation](https://agent.minimax.io/docs/miniapp/reference/client-api.md#window-reload) |
| [Page-side window handle](https://agent.minimax.io/docs/miniapp/authors/client-api.md#window) | Experimental | `window.miniapp.window` reads and adjusts the pop-out window |

## Host awareness and navigation

| Capability | Status | Description |
| - | - | - |
| [Theme and interface language](https://agent.minimax.io/docs/miniapp/authors/client-api.md#host-ui) | Released | Since v3.1.11, read and subscribe to the host's effective light/dark theme and interface language from the page |
| [Observe navigation state](https://agent.minimax.io/docs/miniapp/authors/client-api.md#host-navigation) | Released | Since v3.1.11, declare `permissions.host: ["navigation.read"]` and obtain user permission to read and subscribe to public host navigation state while the page is visible |
| [Open host destinations](https://agent.minimax.io/docs/miniapp/authors/client-api.md#host-open) | Released | Since v3.1.11, open home, plugins, scheduled tasks, settings, or a specific local session within a user gesture |

## Devices

| Capability | Status | Description |
| - | - | - |
| [Microphone and speech-to-text](https://agent.minimax.io/docs/miniapp/authors/client-api.md#speech) | Released | With `permissions.device: ["microphone"]` declared in the manifest, the page can use the microphone, and `speech.transcribe` hands the recording to the host for transcription |
| [Camera](https://agent.minimax.io/docs/miniapp/authors/client-api.md#camera) | Released | Available since v3.1.9: use the camera in a Mini App page, with access controlled by the user |
| [System notifications](https://agent.minimax.io/docs/miniapp/authors/client-api.md#notifications) | Released | Available since v3.1.9: send system notifications from a Mini App to let users know when results are ready |

## Backend and data

| Capability | Status | Description |
| - | - | - |
| [Backend service](https://agent.minimax.io/docs/miniapp/authors/node-runtime.md#contract) | Released | Export `start(context)`; the host assigns the port and handles start and stop. The Node entry can also launch Python, Go, or other services and reverse-proxy to them from the assigned port |
| [Persistent data](https://agent.minimax.io/docs/miniapp/authors/data.md#state) | Released | Each plugin gets an isolated `dataDir` that survives service restarts and plugin updates |
| [Data access](https://agent.minimax.io/docs/miniapp/authors/data.md#methods) | Released | `context.connector` calls Notion and other apps with the account the user authorized in MiniMax Code, and the plugin stores no credentials; CLIs, HTTP APIs, SDKs, and local files work directly too |
| [Unified tool entry](https://agent.minimax.io/docs/miniapp/authors/data.md#tools) | Released | Declare `permissions.tool: ["call"]` in the manifest to list and call the host's mounted MCP tools and Connectors through one API, `context.tool`. The host checks the user's global tool rules on every call and prompts when it needs confirmation; saving **Always allow** for this Mini App only is Coming soon |

## Permissions and security

| Capability | Status | Description |
| - | - | - |
| [Port authentication](https://agent.minimax.io/docs/miniapp/authors/node-runtime.md#auth) | Released | Each run gets its own credential, so only the Mini App page and managed MCP can reach the service port; no plugin code changes |
| [Plugins and pages never handle credentials](https://agent.minimax.io/docs/miniapp/host/security.md#boundaries) | Released | The host makes third-party calls on the user's behalf; host credentials, internal ports, and tool references never reach the page |
| [Grants and confirmation](https://agent.minimax.io/docs/miniapp/host/security.md) | Released | The six `permissions` groups, always-on-top, and click-through must be declared in the manifest; handing off to the input always needs confirmation; Agent approvals are only "allow once" and "deny", and a Mini App can't write the user's global permission rules |
| [Permission panel](https://agent.minimax.io/docs/miniapp/host/security.md#permissions) | Released | Manage all six declared permission groups in plugin details. Changes take effect immediately, distinguishing `PERMISSION_DENIED` from undeclared `NOT_PERMITTED` |
| [First-use prompts and per-account grants](https://agent.minimax.io/docs/miniapp/host/security.md#permissions) | Coming soon | Save grants per signed-in account: `agent:run`, `session:read`, and each Connector start undecided and prompt over the page on first use with **Allow this time**, **Always allow**, or **Deny** (or return `APPROVAL_REQUIRED` when nobody can be asked); **Always allow** in `context.tool` and `tool.request` saves grants for that Mini App only, removable per tool in plugin details |
| System permissions denied by default | Released | Microphone, camera, and notification access must be declared in the manifest and enabled; unavailable system permissions, such as location, are denied by default |

## Building, publishing, and operations

| Capability | Status | Description |
| - | - | - |
| [Create and install](https://agent.minimax.io/docs/miniapp/authors/quickstart.md) | Released | `/miniapp-creator` builds from one sentence and checks the result with screenshots in the built-in browser (from v3.1.18, the Agent can also scrub sensitive data and help open a community PR); you can also hand an existing directory or ZIP to the Agent to publish; official Mini Apps install, update, and uninstall through the marketplace |
| [Import from a Git repository](https://agent.minimax.io/docs/miniapp/authors/share.md#git-import) | Released | Since v3.1.11, preview and import a ready-to-run package from a public Git repository through the dedicated Mini App entry, including subdirectories in GitHub repositories |
| [Operations](https://agent.minimax.io/docs/miniapp/authors/publish.md) | Released | Publishing happens in steps and a failed install restores the previous version; `inspect` shows the source, runtime status, and diagnostics; `stop` and `restart`, with a restart offered from the failed state |
| [Controlled marketplace updates](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#marketplace-updates) | Released | When the new Mini App definition remains compatible and needs a restart, running instances keep the current package until you apply the update or the service stops. Removing the definition or withholding it because of its version requirement retires the old service without waiting for confirmation |
| [Memory-based runtime capacity](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#capacity) | Released | Since v3.1.11, device total memory sets a capacity of 3–10 different Mini App services; multiple pages of one service share a slot |
| [Background sleep and restore](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#sleep) | Released | Since v3.1.11, reclaim eligible background pages or services under memory pressure or to make room for a Mini App opened by the user; restoring reloads the page, so save business state explicitly |
| Mini App Pad | Released | Available since v3.1.15: describe an app or reference an existing task snapshot to create one, browse recent static previews and favorites, choose side-panel or separate-window opening, and view or stop running services in one place; from v3.1.20, conversations also suggest turning reusable work into a Mini App |
| [Start with app](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#autostart) | Coming soon | Turn on "Start with app" from an installed card in Mini App Pad (saved per device, capped at the 3–10 service limit) to open it once per launch after sign-in while the main window is visible, either minimized in the Dock or taskbar or placed in the home side panel; never sleeps running services, and combines limit or startup failures into one toast in the main window |
| [Uninstall and auto-resume cleanup](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#uninstall) | Coming soon | Explicitly uninstalling a Mini App clears scheduled quota-reset auto-continue plans and aborts running auto-continue turns on its private Agent sessions, clears its Start-with-app switch and source grants, and keeps session history and `dataDir` |
| Scheduled work | Planned | Update data or run recurring work on a schedule |

## Versions and compatibility

| Capability | Status | Description |
| - | - | - |
| [Minimum version and capability detection](https://agent.minimax.io/docs/miniapp/reference/manifest.md#compat) | Released | `engines.mcode` in `miniapp.json` declares the minimum version (compared from v3.1.20 against the later of the app version and the contract version carried by the build). Hosts below the bound withhold the Mini App while keeping Skills and ordinary MCP. `capabilities.has(name)` probes per-surface interface support, not a grant to the plugin |
| [Legacy compatibility and migration](https://agent.minimax.io/docs/miniapp/reference/manifest.md#legacy) | Released | v3.1.20 aligns `permissions`, `window.miniapp`, `session.*`, `context.connector`, and plain `{ code, message }` page errors while silently reading legacy `*Access` fields and keeping warning aliases |

Need a runtime capability Mini App doesn't have yet? Comment on the pinned [capability wishlist](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/issues/9) in the community repository.
