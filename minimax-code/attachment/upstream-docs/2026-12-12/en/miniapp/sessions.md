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

# Mini Apps and sessions

In MiniMax Code, Mini Apps and sessions relate as follows:

* **One backend per Mini App:** Each Mini App starts only one Node process. Whichever session you call it from, you reach the same backend and read and write the same data.
* **Pages are isolated per session:** Each session has its own Mini App tab, but within one session a Mini App opens in only one tab.
* **Sessions a Mini App starts are private to it:** Sessions a Mini App starts through the Agent API don't appear in the chat list on the left; only that Mini App maintains and continues them.

![How Mini Apps relate to sessions](https://mintcdn.com/agent-en/QpsXzP9upHoVqnKr/images/miniapp/sessions-en.svg?fit=max\&auto=format\&n=QpsXzP9upHoVqnKr\&q=85\&s=2c5f80d9d98384d0a1fe1fe66ea932a9)

One service per plugin, one page per session; Agent sessions a Mini App starts belong to that Mini App.

## Opening a Mini App in a session

Inside a session, you can open a Mini App from the right panel's "+" menu, `@`-mention an installed Mini App in the input, or let the Agent call `open`. In addition, you can launch one from Mini App Pad in the side panel or a separate window (from v3.1.15), or open a local file matching [`fileHandlers`](https://agent.minimax.io/docs/miniapp/reference/manifest#file-handlers) in MiniMax Code (from v3.1.18, directly or via the "Open with" chooser). Opens initiated inside a session always stay in that session.

| Situation | What happens |
| - | - |
| A Mini App reference appears in an existing session's input | The backend starts or is reused right away, and the sidebar expands only after the page opens; a failed startup never shows an empty panel. Selecting with `@`, clicking "Use" in the marketplace, and restoring a draft with a reference all count |
| A new conversation on the home screen | Only the backend starts. After the first send creates the session, pages open for Mini Apps that are still in the message and started successfully |
| Opening from Mini App Pad (from v3.1.15) | Opens in the home side panel or a separate window according to your preference; a page opened in the home side panel has no linked chat (`agent.open` and `host.composer.append` reject there) |
| Start with app Coming soon | When turned on from an installed card's menu in Mini App Pad, opens once per launch after sign-in while the main window is visible: separate-window mode opens minimized in the Dock or taskbar; side-panel mode puts the page in the home side panel (no linked chat, expanded only while on local home). It never puts running services to sleep, and combines limit or startup failures into one main-window toast; see [Start with app](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#autostart) |
| Opening a local file with a matching `fileHandlers` Mini App (from v3.1.18) | A fresh tab starts at the handler's `path`; an existing same-origin tab keeps its current page without reloading and receives the file list in place via `files.subscribe` (`window.miniapp.files.subscribe` from v3.1.20) |
| Opening or `@`-mentioning it again in the same session | Reuses the existing tab. The current route and state remain while the service is on the same run and the page has not reloaded. An explicit `path` can navigate to a target address, and a service restart that changes the run also reloads the page |
| An existing tab is asleep (from v3.1.11) | Selecting the tab attempts to restore its page, restarting the service if needed. An `@` reference can start only the backend and leave the tab asleep until the user opens it |
| Plain-text `@xxx` and message history | Never start the service or open a page |
| Cloud, SSH, and Remote Control sessions | Never start or open Mini Apps on your machine |

* Once opening has started, removing the reference, cancelling the message, or switching sessions doesn't withdraw it. The tab stays in the session that requested it until you close it.
* The session list on the left marks sessions that have a Mini App open, so you can get back to the right workspace.

## One service for every session

* When sessions A and B open the same Mini App, both pages talk to the same Node service and read and write the same `dataDir`.
* A change made in session A shows up on session B's page only after a refresh or a pushed update. Authors should route every write through the Node business service and push SSE or WebSocket events after committing; see [State and persistence](https://agent.minimax.io/docs/miniapp/authors/data.md#state).
* Removing an `@` reference from the input doesn't stop the shared service.
* Closing a running Mini App's tab and confirming stops its shared service and closes that plugin's pages in every session.
* From v3.1.11, the host sets a limit of 3–10 different Mini App services from the device's total memory. Several sessions referencing the same service don't take extra slots. When a user opens or references a Mini App that needs a slot, the host tries to put an idle background service to sleep. If no slot can be freed, a service-limit notice appears and the reference stays; retry after freeing a slot. See [Capacity and sharing](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#capacity).
* System memory pressure can also put background pages or services to sleep. Tabs and page addresses remain, but restoring reloads the page and does not keep unsaved in-memory state; see [Background sleep and restore](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#sleep).
* After a service restart, refresh or reopen an open tab to recover.

## How the Agent uses a Mini App in a session

* **Managed MCP tools:** while the Mini App service runs, the Agent can call the tools it exposes. Tools follow the service, not any session's page.
* **Ready before sending:** when a message references a Mini App, the host starts its service, connects MCP, and confirms the tools are available before calling the model. If a required managed MCP is unavailable, the request fails instead of letting the model continue without its tools.
* **No implicit starts:** the host never starts a Mini App because of message history, quoted messages, or model output.
* **Looking at the page:** the Agent can inspect the Mini App page open in the current session with the built-in browser. That is how screenshot acceptance works when building with /miniapp-creator.

## Handing content to this session's input

* `host.composer.append` always targets the session the page belongs to. It never writes to another session or the home draft, and never creates a session.
* It only appends to local, writable sessions. If the session is deleted, becomes read-only, or switches to cloud or Remote Control, the call rejects with `TARGET_UNAVAILABLE` instead of writing somewhere else.
* It can append to the session's draft even when that session isn't in the foreground.
* Every append needs user confirmation, and the user sends the message.

## A Mini App's own Agent sessions

A Mini App that declares `permissions.agent: ["run"]` can start Agent sessions through the [Agent API](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-api). These are separate from your chat sessions:

| | Page-initiated | Node-initiated |
| - | - | - |
| Linked chat | The session the page is open in | None |
| Agent | That session's agent | The primary agent, or one chosen at creation |
| Working directory | That session's project directory; without one, this Mini App's own Agent directory | This Mini App's own Agent directory |
| Model | That session's model and thinking level at creation | The runtime default model |

* These sessions don't appear in your session list. Each Mini App can continue only sessions it created.
* The agent is fixed at creation; create a new session to use a different agent.
* The model is captured at creation and then decoupled from the chat: switching models in your main chat doesn't affect the Mini App's session. `run` and `answer` can switch models explicitly.
* A session the page creates with `create` can be handed to Node by passing its `sessionId`, and Node continues it with `run({ sessionId })`.
* Coming soon Explicitly uninstalling the Mini App clears scheduled "auto-continue on quota reset" plans on these private sessions and aborts running turns started by auto-continue, while keeping session history and `dataDir`; see [Uninstalling and auto-resume cleanup](https://agent.minimax.io/docs/miniapp/host/lifecycle.md#uninstall).

### Showing it in the chat panel

When the page calls `open(sessionId)`, the Agent session appears in the current chat's side panel, where you can follow it, approve tool calls, and answer questionnaires.

* The page can open any session this Mini App owns, including ones Node created.
* One session can show in the side panels of several chats at once; it counts as unanswerable only after all of them close.
* Tool approvals wait only while someone can answer: the call passed `onEvent`, or the session is showing in a chat side panel. The chat a session was originally created from doesn't count. Approvals nobody can answer are denied, and the model is told to continue without that tool.
* Reloading or closing the host window counts as closing the panel. After the chat is deleted or the runtime restarts, the page needs to call `open` again.

## Reading and observing user sessions

When a Mini App declares `"read"` in `permissions.session`, it can list recent user sessions, read their details and final replies, and subscribe to progress through the `session` namespace. You can change `session:read` any time in plugin details; a first-use prompt over the Mini App's page with **Allow this time**, **Always allow**, or **Deny** is Coming soon. The grant doesn't let the Mini App continue those sessions, approve their tools, or answer their questionnaires. See [Reading and observing user sessions](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-read) for the APIs and scope.

## Pop-out windows and sessions

* A popped-out window still belongs to the original session's tab. Closing it or pressing Cmd/Ctrl+W requests a return to its original file panel.
* Changing between `inline` and `window` is separate from reopening the Mini App in the same session. When the host returns `modeChangeReloadsPage: true`, changing mode rebuilds the page: unsaved memory, media streams, and page subscriptions do not survive, while the logical window ID and Node service remain. Authors need to save state first and restore it when the destination page starts; see [Page rebuilds and confirmation](https://agent.minimax.io/docs/miniapp/reference/client-api.md#window-reload).
* From v3.1.10, popping out or returning a page that requires rebuilding displays the impact and waits for confirmation. Closing the separate window or pressing Cmd/Ctrl+W keeps the original window until confirmation finishes; cancellation leaves the page and requests in the original window unchanged.
* The window's visibility doesn't follow the main window: hiding, minimizing, or closing the main window to the tray leaves popped-out windows as they are.
* When the Mini App stops, the page closes, or the app quits, the window closes with it.

## Sign-in and accounts

* When the same sign-in refreshes its credentials, running Mini Apps, managed MCP, and tools stay as they are.
* After you sign out, Connector tool lists and authorized references are revoked. Sign back in with the same account and the Mini App lists its tools again to keep working, with no republish.
* When you switch accounts, the host retires official Mini Apps running under the old account before the new account can activate them. Local Mini Apps keep running, though their Connector access from the old account is revoked for good; restart the service to use Connectors under the new account. Coming soon The host also clears in-memory **Allow this time** grants, ends active session observers and queued or running Agent turns right away, and checks later calls under the new account.
