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

# Security model

> What a Mini App can access, and how the host restricts ports, credentials, and the Agent API.

## Mini App runtime

A Mini App's Node code runs locally as the current user, just like local plugins and MCP servers. It can read and write any file the user can access, start programs, and make network requests. Install Mini Apps only from sources you trust, and read the README before installing to see what data it accesses.

The host doesn't use operating-system sandboxes such as seccomp or seatbelt, mainly because of their cost to cross-platform support, debugging, and third-party dependencies. Instead, it strictly limits the capabilities it exposes to a Mini App, to guard against poisoned third-party Mini Apps and harmful code from Agent hallucinations.

## Host security boundaries

| Boundary | Implementation |
| - | - |
| Local only | Each Mini App runs in its own process and listens only on its assigned port on `127.0.0.1` |
| Port access | Each run gets one credential, usable only by the Mini App page and the managed MCP client; other local processes, other browser tabs, and DNS rebinding requests get `401` |
| Plugins never handle credentials | Third-party services are called through `context.connector` with the account the user authorized in MiniMax Code; the Mini App stores no credentials |
| Pages never handle credentials | Host credentials, internal ports, run IDs, and Connector tool references are never exposed to the page |
| Explicit grants | Declare required grants under `permissions` in `connector`, `agent` (`run`), `session` (`read`), `tool` (`call`), `device`, and `host` (`navigation.read`). Legacy `*Access` fields map to the same permission IDs. Calls to undeclared capabilities reject with `NOT_PERMITTED` |
| Host grants and switches | Users manage declared permissions in plugin details, and the host checks every call without restarting the Mini App. Per-account grants where `agent:run`, `session:read`, and `connector:<provider>` start undecided and prompt over the page on first use, plus per-Mini-App tool grants under `tool:call`, are Coming soon; `device:*` and `host:navigation.read` start on |
| Immutable runtime copy | The process starts only from a copy the host made and re-verified, so changes to source files after publishing don't take effect |
| Window limits | Always-on-top and click-through can be turned on at runtime only if the manifest declares them; switching window mode requires a user action; the window must overlap a visible display |

## Ports and credentials

A Mini App listens only on a local address, but other processes and browser pages on your machine can still reach its port, including malicious pages that use DNS rebinding. The host therefore checks the caller's identity at the port:

![Credential flow](https://mintcdn.com/agent-en/mM6ovYl9sr4HdU6x/images/miniapp/credentials-en.svg?fit=max\&auto=format\&n=mM6ovYl9sr4HdU6x\&q=85\&s=ea2348c8dd3928d59421b6b657e428eb)

The credential passes only between the host, the request guard, and the Agent's MCP client; the page, plugin code, and outside callers can't obtain it.

* **One credential per run.** Each time the host starts the process, it generates a random 32-byte credential and gives it to the request guard in the child process, the host main process, and the Agent's MCP client. The page never holds it.
* **The guard loads before plugin code.** The child process receives an initialization message over IPC, and a missing or extra field fails startup. It then installs the guard at the request dispatch entry of Node's built-in HTTP server, and only then loads plugin code. Every `node:http` server the plugin creates therefore receives requests only after the guard has checked them.
* **Host and credential checks.** `Host` must equal `127.0.0.1:port` exactly, which blocks DNS rebinding, and the credential is compared in constant time. WebSocket upgrades and CONNECT requests are checked the same way. Once a request passes, the credential is removed from its headers before plugin code sees it.
* **The host adds the credential to page requests.** When the page sends a request, the host main process checks its real origin and then adds the header, overwriting any header with the same name the page set itself. When the Agent reaches the MCP endpoint, its MCP client carries the credential in request headers, never in visible configuration.

The request guard runs in the same process as plugin code, so it can only stop outside callers from posing as the host; it can't isolate a malicious plugin.

## Declarations and user grants

The manifest defines what a Mini App can ask for, and the host checks current permissions on each call (v3.1.24 and earlier store permission switches per package and source; per-account three-state grants with first-use prompts are Coming soon). Changing permissions leaves the declarations and interface objects in place without restarting the Mini App. See the [miniapp.json permission state table](https://agent.minimax.io/docs/miniapp/reference/manifest.md#permission-state).

* Coming soon `agent:run`, `session:read`, and `connector:<provider>` start undecided, and the host saves choices per signed-in account (in current released versions v3.1.24 and earlier, declared items start on without a first-use prompt). The first call that needs a decision waits if the Mini App has an open, non-sleeping page. A hidden or still-opening tab also counts for Node calls. The wait has no deadline and doesn't count toward the 30-second Node or 60-second page request timeout. When the user views a page of that Mini App, the host displays one permission prompt at a time. The **Allow this time**, **Always allow**, and **Deny** buttons have equal weight. The prompt ignores clicks for the first 500 ms and doesn't steal focus. Users can choose **Ask next time**, **Always allow**, or **Deny** in plugin details at any time.
* `tool:call` has a master switch in plugin details. In current released versions (v3.1.24 and earlier), each `context.tool.call()` checks the master switch, host built-in tool allowance, and the user's global tool rules and permission mode, then prompts when still `ask` (where **Always allow** writes a global tool rule). Coming soon In an upcoming release, `context.tool.call()` evaluates in order: master switch, whether the user denied the tool's Connector for this Mini App, host built-in tool allowance, global tool rules and permission mode, this Mini App's saved grant for the tool, and then a prompt if still `ask`; **Always allow** (including via `tool.request()`) saves a grant only for this Mini App (removable per tool in plugin details, without writing global `permission.json` or affecting the user's own Agents).
* `device:<item>` and `host:navigation.read` cover the microphone, camera, system notifications, and host navigation observation. These switches start on without a first-use prompt. Users can turn them off in plugin details at any time.

> [!NOTE]
>
> Coming soon With per-account three-state grants:
>
> * The host keeps **Allow this time** in memory. The grant survives page-only sleep and a republish or update that reuses the backend or replaces it directly within the same run. The host clears it on an explicit stop, full-app sleep, uninstall, unexpected exit, or an automatic republish that stops the old backend without starting a replacement. Changing the signed-in account also clears it.
> * The host rejects with `APPROVAL_REQUIRED` if no non-sleeping page is open or all 16 grant-wait slots for the Mini App are full. Page and Node calls share those slots. The host also rejects with `APPROVAL_REQUIRED` if the account changes or the backend generation retires during the wait, or if the last non-sleeping page closes or sleeps during a Node wait. In each case, the host shows no new prompt and doesn't retain the refused call. If the calling page itself closes, goes to sleep, reloads, or navigates away, its call ends with `CANCELLED`.
> * A switch turned off before an upgrade stays denied across accounts for the same package source until someone changes it in plugin details.

Turning off a switch or denying a grant (and switching accounts in the upcoming release) takes effect immediately.

* Switching off or denying a Connector hides it from `connector.list()`, and its `connector.call()` calls reject with `PERMISSION_DENIED`. Coming soon In an upcoming release, its `tool.call()` calls also reject with `PERMISSION_DENIED` even when `tool:call` is on, and `tool.list()` and `request()` mark its tools `deny`. If the `tool:call` master switch is already off when a call starts, `tool.call()` rejects with `PERMISSION_DENIED` and `tool.list()` and `tool.request()` mark every entry `deny`. If the switch turns off while `request()` resolves names, that request rejects with `PERMISSION_DENIED`.
* Turning off or denying `agent:run` aborts active Agent turns (`aborted`) and rejects queued or undelivered calls with `PERMISSION_DENIED`. It also ends active session observers unless `session:read` is declared and currently allowed. Turning off or denying `session:read` ends all active observers for this Mini App. The host rechecks authorization before an in-flight `session.list()` or `session.get()` returns; the read rejects with `PERMISSION_DENIED` if every grant that let it start is now off or denied. Coming soon With three-state grants, changing to **Ask next time** clears any **Allow this time** grant for the current run without stopping active work or showing a prompt.
* Turning off `host:navigation.read` rejects `getState()` and ends active `subscribe()` observers with `PERMISSION_DENIED`. Turning off `device:microphone` rejects `speech.transcribe` with `PERMISSION_DENIED` and the next audio `getUserMedia` call with `NotAllowedError`. Turning off `device:camera` makes the next video `getUserMedia` call reject with `NotAllowedError`. Turning off `device:notifications` blocks new notifications and makes `Notification.permission` read `denied`.
* Coming soon Switching accounts or signing out clears **Allow this time**, ends all session observers, and aborts or cancels queued and running Agent turns. The host checks later calls against the new account. A token refresh leaves this state intact.

### Host preferences and navigation

From v3.1.11, pages can read the effective theme and interface language without a permission declaration. Navigation observation separately requires `permissions.host: ["navigation.read"]` and the user-controlled `host:navigation.read` switch. State contains only a public page type, whether settings are open, and an opaque context marker, with no session ID, URL, content, or account information.

Navigation observation is delivered only while the Mini App is logically visible. It pauses while hidden and sends only the latest state on return. Turning permission off ends active subscriptions with `PERMISSION_DENIED`; subscribe again after it is re-enabled, without replaying history. Settings temporarily covering an inline page still counts as logically visible.

`host.navigation.open()` requires transient user activation. It accepts no arbitrary path or URL and follows target access checks and host leave/save confirmation. It requires neither `permissions.host` nor `permissions.session` and grants no content reads; session destinations support only already-known local session IDs. A pop-out remains bound to its original host window, and observation or opening a destination does not rebind the Mini App's conversation. See [Host API](https://agent.minimax.io/docs/miniapp/reference/client-api.md#host) for parameters and limits.

### Page device permissions

Microphone access requires `"microphone"` in `permissions.device` and its permission switch to be on. Switching it off refuses the next `getUserMedia` or `speech.transcribe` call. The host does not forcibly stop a recording stream the page already holds; the page must stop its tracks.

Camera and system notifications are officially supported from MiniMax Code v3.1.9, declared with `"camera"` and `"notifications"` respectively. Users can turn either permission off independently. Turning off camera access refuses new capture requests; the page must still stop video streams it already holds. Combined audio/video requests require both microphone and camera to be declared and enabled; disabling either refuses the whole request.

Turning off notification access refuses new notification requests. Display also depends on the operating system's notification permissions and settings. A notification click can be handled only by the page that created it while that page is still running; after the page closes or reloads, an old notification cannot reopen the Mini App. See [Page device APIs](https://agent.minimax.io/docs/miniapp/authors/client-api.md#devices) for declarations, version requirements, and usage.

Other unavailable page permissions, such as location, clipboard read, and screen capture, are denied by default. These gates apply to host-managed pages; they do not place Node code in an operating-system sandbox.

## Limits of the Agent and Session APIs

* `permissions.agent: ["run"]` (`agent:run`) lets the Mini App create and continue its own Agent sessions, handle tool approvals and questionnaires, and list models and agents. The host records ownership; this grant does not let it control the user's other sessions.
* `permissions.session: ["read"]` (`session:read`) independently grants listing, reading, and observing the user's visible sessions through the `session` namespace, including session details and final turn replies. It does not grant running turns, approving tools, or answering questionnaires. Neither grant implies the other.
* `host.composer.append` can change only the unsent input draft after confirmation. It cannot change sent messages or send on the user's behalf.
* These limits apply only to the host APIs; the Node process itself has no operating-system-level isolation.

## User confirmation

* Coming soon On first use of `agent:run`, `session:read`, or `connector:<provider>`, the host renders its own permission overlay above the Mini App page (both inline side-panel tabs and pop-out windows); Mini App code cannot draw, answer, or bypass it.
* `host.composer.append` needs user confirmation every time, and the user sends the message. The host checks the caller against the real page that Electron reports.
* `host.navigation.open()` requires recent user interaction in the page and follows existing host leave/save confirmation. A user cancellation returns `cancelled`, rather than an authorization error.
* Agent approvals offer only "allow once" and "deny". A Mini App can't change the user's global permission rules, and approvals nobody can answer are denied. See [Who can answer an approval](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-interaction).
* `context.tool` uses the host's tool approval prompt. Only the user can answer it, with **Allow once**, **Always allow**, or **Deny**. In current released versions (v3.1.24 and earlier), **Always allow** writes a global tool rule; Coming soon in an upcoming release, **Always allow** saves a grant for that tool in this Mini App only (removable in plugin details) and leaves global tool rules unchanged. See [Unified tool entry](https://agent.minimax.io/docs/miniapp/authors/data.md#tools).
* Reading and observing user sessions requires `session:read` to be declared and granted. `host.composer.append` grants no read access and cannot change sent messages.

## Known limitations

* Port authentication only defends against other local processes and browser tabs, not against a malicious plugin itself.
* The host manages only the entry Node process. The plugin must clean up any child processes it starts in `dispose`.
* After a service restart, open tabs get `401` until they are refreshed or reopened.
