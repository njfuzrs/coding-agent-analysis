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

# miniapp.json fields

> Every field of the Mini App declaration. Unknown fields are rejected.

## Top-level fields

| Field | Type | Description |
| - | - | - |
| `schemaVersion` | `1` | Always 1 |
| `artifacts.client` | `string[]` | Required. Page payload roots, non-empty and unique, under `miniapp/` |
| `artifacts.node` | `string[]` | Required. Node payload roots; may overlap `client` |
| `runtime.kind` | `"process"` | Always `process` |
| `runtime.entry` | `string` | Node entry, `.js` / `.mjs` / `.cjs`, inside the Node payload |
| `runtime.lifecycle` | `"on-demand"` | May be omitted. Only on-demand is supported; the legacy `background` value is treated as `on-demand` |
| `surface.path` | `string` | Page entry route starting with `/`, without origin, query, fragment, or backslashes |
| `surface.window` | `object` | Optional. Properties for the pop-out window; see [below](https://agent.minimax.io/docs/miniapp/reference/manifest.md#window) |
| `mcpEndpoints` | `{ server, path }[]` | Managed MCP. `server` must be an MCP server declared in `plugin.json`; use an empty array if you have none |
| `permissions` | `object` | Optional. Unified permission declaration from v3.1.20 across six optional string-array groups (`agent`, `session`, `tool`, `device`, `host`, `connector`); see [Capability declarations and grants](#permissions). Legacy `*Access` fields remain readable; see [Legacy compatibility and migration](#legacy) |
| `agentConcurrency` | `integer` | Optional, 1–32, default 4. How many Agent turns run at once; no effect without an Agent run grant |
| `fileHandlers` | `{ id, path, extensions }[]` | Optional. Declares local file extensions and entry routes handled by this Mini App (from v3.1.18); see [Local file routing](#file-handlers) |
| `engines.mcode` | `string` | Optional. Minimum MiniMax Code version; only `>=MAJOR.MINOR.PATCH` is accepted. See [Version requirement](https://agent.minimax.io/docs/miniapp/reference/manifest.md#compat) |

## Capability declarations and grants

From v3.1.20, Mini Apps declare every user-controlled capability under the six optional groups of `permissions`. Each group name matches the API namespace it opens. Declare only the capabilities the app uses:

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "agent": ["run"],
    "session": ["read"],
    "tool": ["call"],
    "device": ["microphone"],
    "host": ["navigation.read"],
    "connector": ["notion"]
  }
}
```

| Group | Accepted items | Granted capability | Permission ID |
| - | - | - | - |
| `agent` | `"run"` | Start and manage this Mini App's own Agent sessions via `window.miniapp.agent` / `context.agent` | `agent:run` |
| `session` | `"read"` | List, read, and observe the user's chat sessions via `window.miniapp.session` / `context.session` | `session:read` |
| `tool` | `"call"` | Call mounted MCP and Connector tools under the user's global tool rules via `context.tool` (plus page `window.miniapp.tool.request`), with per-Mini-App tool grants Coming soon | `tool:call` |
| `device` | `"microphone"`, `"camera"`, `"notifications"` | Page audio capture and `speech.transcribe`, camera capture, and system notifications; see [Device permissions](#devices) | `device:<item>` |
| `host` | `"navigation.read"` | Read and subscribe to public host navigation state while logically visible; see [Host navigation permission](#host-access) | `host:navigation.read` |
| `connector` | Provider IDs (`[a-z0-9_-]`) | Call that third-party service via `context.connector` | `connector:<provider>` |

* An unknown group or item, a duplicate item, or a duplicate provider rejects the package with `MINIAPP_PERMISSIONS_INVALID`.
* Declare either `permissions` or the legacy `*Access` fields, never both: mixing them in one manifest rejects with `MINIAPP_PERMISSIONS_INVALID` so a package is never half-migrated.
* `agent: ["run"]` and `session: ["read"]` do not imply each other. `agent: ["run"]` covers reading and observing this Mini App's own sessions; `session: ["read"]` covers read-only access to the user's conversations and is always required for `observe({ all: true })`.

Namespaces remain available on their supported surfaces. The host checks the manifest and current permissions on every protected call, and changes take effect without a restart. In current released versions (v3.1.24 and earlier), declared permissions start on unless switched off without a first-use prompt, and choosing **Always allow** in a tool prompt writes a global tool rule. Coming soon Per-account three-state grants, first-use page prompts (plus `APPROVAL_REQUIRED`), and per-Mini-App tool grants ship in an upcoming release:

| State | Node (`context.*`) | Page (`window.miniapp`) |
| - | - | - |
| Undeclared | Rejects with `NOT_PERMITTED` | Rejects with `{ code: 'NOT_PERMITTED', message: 'not_permitted' }` (including `tool.request()` when `permissions.tool` is undeclared) |
| Not chosen yet Coming soon | Methods that need a decision wait while a non-sleeping page is open. If the host can't ask the user, it rejects with `APPROVAL_REQUIRED` before dispatch. Catalog methods and `agent.reply()` don't wait | Methods that need a decision wait while the page is open. They reject with `{ code: 'APPROVAL_REQUIRED', message: 'approval_required' }` if the host can't ask the user, or `CANCELLED` if the calling page closes or leaves |
| Switched off or denied | Rejects with `PERMISSION_DENIED`; `connector.list()` omits off or denied providers, and `tool.list()` / `request()` return `deny` for restricted tools (filtering tools from a denied Connector is Coming soon) | Rejects with `{ code: 'PERMISSION_DENIED', message: 'permission_denied' }`; `tool.request()` returns `deny` when `tool:call` is off (or its Connector is denied Coming soon) |
| Granted | Proceeds (`context.tool` follows the user's global tool rules, plus this Mini App's tool grants Coming soon) | Proceeds (`tool.request()` prompts under the user's global tool rules, plus this Mini App's tool grants Coming soon) |

Coming soon Under per-account three-state grants (v3.1.24 and earlier store switches per package and source and start declared items on without a prompt), the host saves `agent:run`, `session:read`, and `connector:<provider>` grants per signed-in account, and each starts as "Not chosen yet":

* `agent.run`, `agent.answer`, `agent.create`, page `agent.open`, `session.list()`, `session.get(id)`, page `session.get()` without an ID inside a chat tab, `session.observe()`, and Node `connector.call()` wait for the user's choice while the Mini App has an open, non-sleeping page. A hidden or still-opening tab also counts for Node calls.
* The host rejects immediately with `APPROVAL_REQUIRED` before dispatch if there's no open, non-sleeping page or if all 16 grant-wait slots for the Mini App are full. Page and Node calls share those slots. The host also ends a wait with `APPROVAL_REQUIRED` if the account changes, the backend generation retires, or the last non-sleeping page closes or goes to sleep during a Node wait. If the calling page itself closes, goes to sleep, reloads, or navigates away, its call ends with `CANCELLED`.
* `agent.models()`, `agent.list()` (`agents()`), `agent.reply()`, page `session.get()` without an ID outside a chat tab, and Node `connector.list()` proceed without waiting. `connector.list()` includes declared providers the user hasn't decided on and omits only denied providers.
* On the first call that waits, the host prompts over the page the user is viewing, asking about one permission at a time with **Allow this time**, **Always allow**, and **Deny**. The wait has no deadline and doesn't count toward the Node 30-second or page 60-second request timeout. There's no API to ask ahead of a call, and you don't need to write code for the wait.
* The host keeps **Allow this time** in memory. The grant survives a republish or update that keeps the backend or replaces it directly as part of the same update or restart. The permission returns to undecided when the Mini App stops, goes fully to sleep, is uninstalled, exits unexpectedly, or an automatic republish stops the backend without starting a replacement. Changing the signed-in account also clears the grant.
* A switch turned off before an upgrade stays denied across accounts for the same package source until someone changes it in plugin details.

`tool:call` uses a host prompt for each call that needs confirmation, with no first-use page overlay. If the master switch is off (or the user denied the tool's Connector for this Mini App Coming soon), `tool.call()` rejects with `PERMISSION_DENIED`, and `tool.list()` and both surfaces' `tool.request()` report those tools as `deny` without a prompt.

`device:*` and `host:navigation.read` use switches and start on without a prompt. If camera access or notifications are undeclared or off, the standard Web APIs report the denial with no Mini App error code: `getUserMedia` rejects with `NotAllowedError`, and `Notification.permission` reads `denied`.

> [!WARNING]
>
> Handle these three permission errors at the call site.
>
> * `NOT_PERMITTED` means you can fix the declaration or the call context. Check for an undeclared grant, `agent.open` without a host chat, a missing user gesture, out-of-bounds window geometry, a hidden page, or a full subscription budget.
> * `PERMISSION_DENIED` means the user denied or switched off a declared permission. Tell them they can change it in plugin details.
> * `APPROVAL_REQUIRED` (`approval_required` on pages): on page `tool.request()`, a tool needs confirmation when no host approval prompt can be shown (Node tool methods use `TOOL_APPROVAL_REQUIRED`); Coming soon on Agent, Session, and Connector calls, the permission is undecided and the host couldn't ask the user (the host doesn't dispatch or retain the refused call; call again while a Mini App page is open, never retry in a loop, and once the user chooses **Always allow** while a page is open, the backend can run without a page). See the [Security model](https://agent.minimax.io/docs/miniapp/host/security.md#permissions).

## Host navigation permission

Public navigation observation is available from MiniMax Code v3.1.11. Under `permissions.host`, only `"navigation.read"` is accepted:

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "host": ["navigation.read"]
  }
}
```

| Declaration | Effect |
| - | - |
| Omitted or `[]` | No permission to observe host navigation |
| `["navigation.read"]` | Adds an independent `host:navigation.read` permission switch for the page to read and subscribe to public navigation state |

State contains only the public page type, whether settings are open, and a context marker without conversation identity. It contains no session ID, URL, or content. Delivery requires logical page visibility: single reads reject with `NOT_PERMITTED` while hidden, and returning sends only the latest state without replaying hidden changes. Turning the switch off ends the active subscription with `PERMISSION_DENIED`; subscribe again after it is re-enabled.

Reading the theme and active interface language, or opening a known host destination after user interaction, requires neither `permissions.host` nor `permissions.session`. Do not request extra permissions for these operations. See [Host API](https://agent.minimax.io/docs/miniapp/reference/client-api.md#host) for methods.

For packages targeting v3.1.11–v3.1.19 hosts, use the legacy `"engines": { "mcode": ">=3.1.11" }` and `"hostAccess": ["navigation.read"]` spelling (invalid values produce `MINIAPP_HOST_ACCESS_INVALID`). Feature detection cannot bypass manifest validation; see [Version requirement](#compat).

## Device permissions

v3.1.6 supports `microphone`; `camera` and `notifications` are officially supported from v3.1.9.

| `permissions.device` item | Allowed page operation |
| - | - |
| `microphone` | Record with `getUserMedia({ audio: true })` and transcribe through the host's `speech.transcribe` |
| `camera` | Get a camera stream with `getUserMedia({ video: true })` |
| `notifications` | Send system notifications with `new Notification(...)` |

The corresponding permission switch must also be on. A combined audio/video request requires both `microphone` and `camera` to be declared and enabled. Other unavailable page permissions, including location, clipboard read, and screen capture, remain denied. See [Page device APIs](https://agent.minimax.io/docs/miniapp/authors/client-api.md#devices) for usage.

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "device": ["camera", "notifications"]
  }
}
```

Camera and notifications have no separate capability names, and an interface probe does not replace declarations or user permission switches. For packages targeting v3.1.9–v3.1.19 hosts, use `"deviceAccess": ["camera", "notifications"]` with `"engines": { "mcode": ">=3.1.9" }`; see [Version requirement](#compat) and [Legacy compatibility and migration](#legacy).

## Local file routing: fileHandlers

From MiniMax Code v3.1.18, a Mini App can declare top-level `fileHandlers` so matching local files opened in a conversation or on the home screen, or handed to MiniMax Code from the OS, can be handled by this app:

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "fileHandlers": [
    {
      "id": "model",
      "path": "/viewer",
      "extensions": [".stl", ".step"]
    }
  ]
}
```

| Field or limit | Rule |
| - | - |
| `fileHandlers` | Non-empty array of at most 256 entries; each entry accepts only `id`, `path`, and `extensions` |
| `id` | Matches `^[a-z0-9-]{1,32}$`, unique across the manifest, and delivered verbatim as `handlerId` to the page callback |
| `path` | Follows the canonical `surface.path` route rules (starts with `/`, no origin, query, fragment, backslash, control characters, `.`, or `..`), at most 4,096 characters once normalized |
| `extensions` | Non-empty array of at most 256 extensions per entry and at most 512 across the whole manifest, with no duplicates across entries; each extension is lower-case with a leading dot (`^\.[a-z0-9]{1,16}$`) |

* An invalid `path` surfaces `MINIAPP_MANIFEST_INVALID` in publishing diagnostics (sharing route validation with `surface.path`); any other malformed entry, count overflow, or duplicate extension surfaces `MINIAPP_FILE_HANDLERS_INVALID`.
* **Routing priority**: code files (such as `.json`, `.yaml`, `.ts`, `.html`, and `Makefile`) always stay with the built-in editor regardless of `fileHandlers`; extensions that have a built-in MiniMax Code preview (such as `.md`, `.txt`, `.csv`, images, and PDF) display an "Open with" chooser offering declaring Mini Apps alongside the built-in preview unless a remembered default applies; extensions without a built-in preview and declared by a single Mini App open directly. Installing a Mini App does not dynamically change default OS file associations; when opening from the OS, explicitly open or drop the file into MiniMax Code.
* **Page delivery**: opened file lists arrive through [`files.subscribe`](https://agent.minimax.io/docs/miniapp/reference/client-api#files) (see that section for fresh-tab vs. existing-tab delivery rules). Declare `"engines": { "mcode": ">=3.1.20" }` when calling `window.miniapp.files`; for v3.1.18–v3.1.19 hosts, use `"engines": { "mcode": ">=3.1.18" }` (with legacy `*Access` fields for permissions) and fall back to `window.mcode.miniapp.files`. Hosts older than v3.1.18 reject `fileHandlers`.

## Version requirement

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" }
}
```

Only `>=` followed by three numeric segments is supported, without `^`, `~`, or multiple ranges (anything else fails with `MINIAPP_ENGINES_INVALID`). Declare `"engines": { "mcode": ">=3.1.20" }` whenever the manifest or code uses a v3.1.20 name (`permissions`, `window.miniapp`, `session.*`, `agent.list`, `host.composer.append`, `context.connector`). The only exception is a package intentionally targeting older hosts: write the legacy manifest fields and method names throughout and omit the `>=3.1.20` bound.

The manifest reader checks the top-level field allowlist before evaluating the `engines.mcode` gate:

* When an older host (v3.1.6 or later) recognizes every top-level field in `miniapp.json` (for example, a package that only calls newer runtime APIs in code), `engines.mcode` rejects workspace publishing with `MINIAPP_HOST_TOO_OLD`; for an installed package, it withholds the Mini App and its managed MCP endpoints while keeping the package's Skills and ordinary MCP available.
* When `miniapp.json` contains a top-level field unknown to that older host (such as `permissions` on `<3.1.20` or `fileHandlers` on `<3.1.18`), the older host rejects the manifest at the first step with `MINIAPP_MANIFEST_FIELD_UNSUPPORTED`. On an installed host, that diagnostic likewise indicates the client must be updated. Earlier hosts that predate `engines` also reject unknown fields outright; a version bound cannot make unknown fields degrade gracefully.

From v3.1.20, the `engines.mcode` gate compares against the later of the Desktop app version and the contract version carried by the build (`3.1.20`), so preview or dev builds between releases that already carry the v3.1.20 contract satisfy `>=3.1.20`.

On the page, use `window.miniapp?.capabilities?.has(name)`; in Node, use `context.capabilities?.has(name)` to synchronously probe whether this host offers a method on that surface. From v3.1.20, each surface answers `true` only for its own methods (page-only names return `false` in Node and vice versa). Older hosts may omit `capabilities`, so check for its presence first. A `true` result does not mean the plugin declared or was granted the capability. See [Capability reference](https://agent.minimax.io/docs/miniapp/reference/client-api.md#capabilities) for the full list.

## Legacy compatibility and migration

v3.1.20 aligns page entry points, the session-reading namespace, Connector naming, and manifest permission declarations while keeping previously released spellings working without altering stored user permission records:

| Deprecation ID | Kind | Legacy spelling | v3.1.20 replacement | Compatibility behavior |
| - | - | - | - | - |
| `MINIAPP-DEP-001` | Runtime call | `agent.agents()` | `agent.list()` (probe `agent.list`) | Forwards to the same implementation; logs one warning on first use per surface |
| `MINIAPP-DEP-002` | Runtime call | `agent.sessions()` | `session.list()` (probe `session.list`) | Same as above |
| `MINIAPP-DEP-003` | Runtime call | `agent.session(id?)` | `session.get(id?)` (probe `session.get`) | Same as above |
| `MINIAPP-DEP-004` | Runtime call | `agent.observe(target, options)` | `session.observe(target, options)` (probe `session.observe`) | Same as above |
| `MINIAPP-DEP-005` | Runtime call | `window.miniapp.message.append(text)` | `window.miniapp.host.composer.append(text)` (probe `host.composer.append`) | Same as above |
| `MINIAPP-DEP-006` | Runtime call | `window.mcode.miniapp.*` | `window.miniapp.*` | Legacy shell keeps pre-v3.1.20 error shapes and single-table `capabilities.has`; warns once per page load on the first method call |
| `MINIAPP-DEP-007` | Runtime call | `context.hostConnector`, `capabilities.has('hostConnector*')` | `context.connector`, `capabilities.has('connector.list' \| 'connector.call')` | Forwards to the same client and warns once on the first method call; not the same object reference, so do not compare with `===` |
| `MINIAPP-DEP-008` | Manifest field | `agentAccess: ["session.run", "session.read"]` | `permissions: { agent: ["run"], session: ["read"] }` | Read silently and mapped to `agent:run` and `session:read`, without reader diagnostics or skipped-component notices |
| `MINIAPP-DEP-010` | Manifest field | `toolAccess: ["call"]` | `permissions.tool: ["call"]` | Read silently and mapped to `tool:call` |
| `MINIAPP-DEP-011` | Manifest field | `deviceAccess: [...]` | `permissions.device: [...]` | Read silently and mapped to `device:<item>` |
| `MINIAPP-DEP-012` | Manifest field | `hostAccess: ["navigation.read"]` | `permissions.host: ["navigation.read"]` | Read silently and mapped to `host:navigation.read` |
| `MINIAPP-DEP-013` | Manifest field | `hostConnectorAccess: { "providers": ["notion"] }` | `permissions.connector: ["notion"]` | Read silently and mapped to `connector:<provider>` |

When migrating an existing Mini App:

1. **Migrate manifest fields as one block**: never mix `permissions` with a legacy `*Access` field (`MINIAPP_PERMISSIONS_INVALID`), and add `"engines": { "mcode": ">=3.1.20" }`.
2. **Update page `catch` handlers**: moving from `window.mcode.miniapp` to `window.miniapp` changes page rejections to plain `{ code, message }` objects with upper-case `code` tokens (`error instanceof Error` is `false`); see [Legacy error shapes and migration](https://agent.minimax.io/docs/miniapp/reference/errors.md#legacy).
3. Update permission error handling in Node and on the page. v3.1.20 removes `TOOL_NOT_PERMITTED` and `CONNECTOR_NOT_PERMITTED`, including from `context.hostConnector`. Handle `NOT_PERMITTED` for undeclared permissions and `PERMISSION_DENIED` for permissions the user denied or switched off. Page `tool.request()` returns `APPROVAL_REQUIRED` when no host tool prompt can be shown (`TOOL_APPROVAL_REQUIRED` in Node); Coming soon in an upcoming release, Agent, Session, and Connector calls also return `APPROVAL_REQUIRED` when the user hasn't decided and the host can't ask them (retry only while a page is open, and never in a loop).

## surface.window

Properties applied when the page pops out: a whitelisted subset of Electron window options. Every field is optional.

| Field | Default | Description |
| - | - | - |
| `width` / `height` | The page's size in the file panel before it popped out | Integers, 200–10000 |
| `minWidth` / `minHeight` | 480 / 360 | When both are given, can't exceed `width` / `height` |
| `resizable` | `true` | When `false`, the size can't change at runtime either |
| `frame` | `true` | When `false`, provide your own drag region |
| `transparent` | `false` | When `true`, `frame: false` must also be declared |
| `alwaysOnTop` | `false` | Upper bound for turning on always-on-top at runtime |
| `skipTaskbar` | `false` | Keeps the window out of the taskbar |
| `clickThrough` | `false` | Mouse events pass through to windows below while the page still gets move events; also the upper bound at runtime |

You can't declare the window's relationship to the main window (it is always an independent top-level window whose visibility doesn't follow the main window: hiding, minimizing, or closing the main window to the tray leaves it as is), its title (always `displayName`), its screen position, or open and close behavior. The page can enter a separate window through the file panel's pop-out action or by calling [`window.update({ mode: 'window' })`](https://agent.minimax.io/docs/miniapp/reference/client-api#window-update) during a user gesture. Closing the window returns the page to the file panel.
