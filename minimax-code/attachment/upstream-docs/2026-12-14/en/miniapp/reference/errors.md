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

# Error reference

> Error shapes, codes, and recovery for Mini App page, Node, Agent, and lifecycle APIs.

This page targets MiniMax Code v3.1.20 and describes Mini App interfaces available in official releases and their error handling, with version differences noted inline. Method signatures are in [Client API](https://agent.minimax.io/docs/miniapp/reference/client-api.md), [Node API](https://agent.minimax.io/docs/miniapp/reference/node-api.md), and [Agent and Session API](https://agent.minimax.io/docs/miniapp/reference/agent-api.md).

## Identify the error shape first

| Entry point | Read | Recovery basis |
| - | - | - |
| Page `window.miniapp` (every namespace) | Thrown or rejected plain object `{ code, message }` (upper-case `code`, legacy lower-case `message`; `agent.*` / `session.*` also carry `retryable` and optional `reason`); subscription errors use `onError({ code, message })` | Branch on `error.code`; do not depend on `instanceof Error` (always `false`), and forward `error.code` explicitly to error trackers |
| Node `context.connector` / `context.tool` | `code`, `disposition`, `retryable`, and optional `invocationId` and `diagnostic` | `disposition` determines dispatch state; the same timeout or cancellation code can have different outcomes |
| Node `context.agent` / `context.session` | `code`, `retryable`, and `reason` with `BUSY` | `retryable` means nothing started and the call may be retried later; do not repeat a turn with an unknown outcome |
| The Agent's `miniapp` lifecycle tool | `{ ok: false, action, error }` | Inspect `error.code`, `retryable`, and optional `diagnostic`; this is not a rejected page Promise |

Do not depend on `instanceof` or a concrete Error subclass across process or preload boundaries. Branch on upper-case `code` across Node and `window.miniapp` (for the deprecated `window.mcode.miniapp` shell, see [Legacy error shapes and migration](#legacy)).

## miniapp tool

These errors belong to the Agent tool used for `init`, `publish`, `open`, `inspect`, `restart`, and `stop`, rather than Node `context.tool`.

| `error.code` | Meaning and handling |
| - | - |
| `INVALID_ARGUMENTS` | Invalid action or argument combination; correct it before retrying |
| `NOT_FOUND` | The Mini App was not found; check `pluginId` and installation |
| `NOT_ENABLED` | The plugin is disabled; enable it first |
| `PLUGIN_ALREADY_EXISTS` | A plugin with the same name exists; inspect `diagnostic`, and do not overwrite an official package with local publishing |
| `BUSY` | Inspect `busyReason`: `operation_busy` means another action is in progress; `capacity_busy` means this device's runtime capacity is full. Agent-initiated startup does not put other Mini Apps to sleep automatically; free a slot before retrying |
| `SERVICE_RESTARTED` | The service generation changed during the action; refresh state and follow `retryable` |
| `PREPARATION_FAILED` | Package, manifest, installation, or startup preparation failed; follow `diagnostic.recovery` and `hint` below |
| `RUNTIME_FAILED` | The runtime could not complete the action; inspect `runtimeError` and `inspect` rather than treating this as one root cause |
| `OPEN_UNAVAILABLE` | This host provides no surface for opening the page |
| `INTERNAL_ERROR` | Internal host failure; may include `diagnosticId` and `lastGoodAvailable`; retain diagnostics and do not repeat unchanged |
| `CANCELLED` | The action was cancelled; the user or application decides whether to start again |

`error.retryable` is a host recovery hint. Retrying `capacity_busy` does not free a slot. Even when `PREPARATION_FAILED` suggests a `retry` recovery, satisfy the condition in its hint first.

### Publishing diagnostics

`error.diagnostic` has `{ stage, reasonCode, recovery, hint }`. `stage` is `workspace`, `runtime`, `mcp`, `connector`, or `host`; `recovery` is `edit_workspace`, `retry`, or `user_action`. The following are public publishing `reasonCode` values, not top-level `error.code` values.

| `reasonCode` | What to check |
| - | - |
| `OFFICIAL_PLUGIN_READ_ONLY` | Official plugins cannot be edited or republished locally; accompanies `PLUGIN_ALREADY_EXISTS` |
| `MINIAPP_WORKSPACE_CANDIDATE_MISSING` | No candidate package in the current workspace; pass a finished directory with `sourcePath` |
| `MINIAPP_SOURCE_UNAVAILABLE`, `MINIAPP_SOURCE_INVALID` | Whether the supplied directory is readable and contains a complete package |
| `MINIAPP_SOURCE_IDENTITY_MISMATCH`, `MINIAPP_SOURCE_OVERLAP` | Whether the package matches `pluginId` and the source overlaps the installation directory |
| `WORKSPACE_PLUGIN_INVALID`, `MINIAPP_REFERENCE_INVALID` | `plugin.json` and the declaration entry in `package.json` |
| `MINIAPP_MANIFEST_INVALID`, `MINIAPP_MANIFEST_FIELD_UNSUPPORTED` | Manifest format, schema, route paths (including `surface.path` and `fileHandlers[].path`), and whether the host recognizes top-level fields (older hosts validate the field allowlist before `engines.mcode`, reporting `MINIAPP_MANIFEST_FIELD_UNSUPPORTED` for `permissions` or `fileHandlers`) |
| `MINIAPP_ARTIFACTS_INVALID`, `MINIAPP_RUNTIME_INVALID`, `MINIAPP_RUNTIME_ENTRY_INVALID` | Payload roots, process runtime declaration, and entry coverage |
| `MINIAPP_SURFACE_INVALID`, `MINIAPP_MCP_ENDPOINTS_INVALID` | Page route, window fields, and MCP endpoint declarations |
| `MINIAPP_FILE_HANDLERS_INVALID` | From v3.1.18: invalid `fileHandlers` array, field names, `id`, `extensions` format, count limits, or duplicate extensions across entries (an invalid `path` surfaces `MINIAPP_MANIFEST_INVALID`) |
| `MINIAPP_PERMISSIONS_INVALID` | From v3.1.20: an unknown group or item in `permissions`, duplicate items/providers, or mixing `permissions` with legacy `*Access` fields |
| `MINIAPP_CONNECTOR_ACCESS_INVALID`, `MINIAPP_AGENT_ACCESS_INVALID`, `MINIAPP_TOOL_ACCESS_INVALID`, `MINIAPP_DEVICE_ACCESS_INVALID`, `MINIAPP_HOST_ACCESS_INVALID` | Invalid values, shapes, or host support when using the legacy `*Access` fields |
| `MINIAPP_AGENT_CONCURRENCY_INVALID` | Whether concurrency is an integer from 1 to 32 |
| `MINIAPP_ENGINES_INVALID` | Whether `engines.mcode` uses the supported `>=MAJOR.MINOR.PATCH` syntax |
| `MINIAPP_HOST_TOO_OLD` | Whether the host satisfies `engines.mcode`; update it or verify that the package needs this minimum |
| `WORKSPACE_CHANGED`, `WORKSPACE_INSTALL_FAILED` | Concurrent edits during preparation, local installation conflicts, or file access |
| `RUNTIME_START_FAILED`, `RUNTIME_START_EXPORT_MISSING`, `RUNTIME_LIFECYCLE_INVALID`, `RUNTIME_NOT_READY` | Entry loading, the `start` export, its return value, and readiness |
| `MCP_INVENTORY_INVALID`, `MCP_INVENTORY_MISMATCH`, `MCP_PUBLICATION_INVALID` | MCP tool inventories, digests, and safe publication |
| `MCP_ENDPOINT_UNREACHABLE`, `MCP_PROTOCOL_INVALID` | Whether each endpoint is running and returns valid protocol responses |
| `HOST_CONNECTOR_UNAVAILABLE`, `HOST_CONNECTOR_PROTOCOL_INVALID` | Host bridge availability and use of the public Connector API |
| `HOST_CAPACITY_UNAVAILABLE` | Whether to stop an unused Mini App or wait for the current action |

## Node outcomes and retries

Connector and the unified tool entry share these error fields:

```typescript theme={null}
interface HostCallError extends Error {
  code: string; // Public codes are listed below.
  disposition: 'not_dispatched' | 'provider_reported' | 'unknown_after_dispatch';
  retryable: boolean;
  invocationId?: string;
  diagnostic?: {
    issues: { path: string; constraint: string; limit?: number }[];
  };
}
```

* `not_dispatched`: nothing was sent to the target; address the cause before considering a retry.
* `provider_reported`: the provider returned a failure. Interpret its business outcome; this does not prove that no write occurred.
* `unknown_after_dispatch`: the call may have executed. Read business state first and do not repeat a write based only on an error name or retry hint.
* `invocationId` correlates the call and may be absent. `diagnostic.issues` contains safe field paths, constraints, and limits, not user argument values.

## Connector

| Node `code` | Meaning and handling |
| - | - |
| `TOOL_REF_STALE` | The reference expired; call `list()` again instead of constructing a `toolRef` |
| `SERVICE_RESTARTED` | The service restarted before dispatch; list tools again and check current state |
| `REQUEST_CANCELLED` | The request was cancelled; still inspect `disposition` rather than inferring non-execution from its name |
| `CONNECTOR_TIMEOUT` | Waiting timed out before dispatch; loss of confirmation after dispatch is treated as an unknown outcome |
| `INVALID_ARGUMENTS` | Invalid local input, arguments that do not match the schema, or a request exceeding the 256 KiB JSON limit; inspect `diagnostic.issues` when present and reduce oversized arguments |
| `NOT_PERMITTED` | `permissions.connector` was not declared or does not include this provider; nothing was sent (packaging error) |
| `PERMISSION_DENIED` | The user denied this declared provider for the Mini App. The host sent nothing. Tell the user they can change the grant in plugin details. This code replaces `CONNECTOR_NOT_PERMITTED`, which v3.1.20 removed |
| `APPROVAL_REQUIRED` Coming soon | The user hasn't chosen and the host can't ask. No non-sleeping page is open, 16 calls for this Mini App are already waiting, or the last non-sleeping page closed or went to sleep, the account changed, or the generation retired during the wait. The host doesn't send or retain the call (`not_dispatched`, `retryable: false`). Call again while a page is open. Never retry in a loop |
| `CONNECTOR_PROVIDER_ERROR` | The provider reported a failure; this does not always mean authorization expired |
| `CONNECTOR_UNAVAILABLE` | Connector calls are unavailable for this generation; follow `retryable` |
| `CONNECTOR_OUTCOME_UNKNOWN` | Confirmation was lost after dispatch, including transport failure, timeout, or cancellation; reconcile business state first |

See [Node API](https://agent.minimax.io/docs/miniapp/reference/node-api.md#connector) for signatures and result structures.

## Node unified tool entry

`context.tool` uses the Node error shape above. Calling a Connector tool can also retain [Connector codes](https://agent.minimax.io/docs/miniapp/reference/errors.md#connector).

| Node `code` | Meaning and handling |
| - | - |
| `INVALID_ARGUMENTS` | Invalid tool name, JSON arguments, permission request list, or a request exceeding the 256 KiB JSON limit; confirm names and schemas with `list()` and reduce oversized arguments. `diagnostic` may be absent |
| `NOT_PERMITTED` | `permissions.tool: ["call"]` was not declared; nothing was sent (packaging error) |
| `PERMISSION_DENIED` | `tool:call` switched off, the tool's Connector was denied for this Mini App Coming soon, a global `deny` rule matched, or the user denied this call in the prompt (replaces `TOOL_NOT_PERMITTED`, removed in v3.1.20) |
| `TOOL_APPROVAL_REQUIRED` | Confirmation is needed but nobody can answer; request permission from an interactive host surface |
| `TOOL_UNAVAILABLE` | Tools are unavailable for this process generation or channel |
| `TOOL_REF_STALE` | The runtime tool name is no longer available; list again |
| `TOOL_TIMEOUT` | The approval or execution phase timed out; `disposition` distinguishes no dispatch from an unknown outcome after dispatch |
| `TOOL_RESULT_TOO_LARGE` | The result exceeded the response-frame limit; the call may have executed, so inspect `disposition` and reduce the business result |
| `TOOL_OUTCOME_UNKNOWN` | A dispatched result cannot be confirmed or represented safely as JSON; reconcile business state first |
| `MCP_SERVER_UNAVAILABLE` | The MCP server is unavailable; follow `retryable` after restoring it |
| `REQUEST_CANCELLED` | The call was cancelled; cancelling after dispatch does not guarantee rollback at the target |
| `SERVICE_RESTARTED` | The child-to-host channel was replaced; obtain tools and state again |

When nobody can approve Node `request(names)`, it rejects with `TOOL_APPROVAL_REQUIRED` and attaches a `permissions` snapshot for display. If `tool:call` is already off when the request starts, `request()` returns `deny` for every name without a prompt; tools from a denied Connector also return `deny` without a prompt Coming soon. If the switch turns off while the host resolves names, the request rejects with `PERMISSION_DENIED`. An MCP tool can report a business failure with `isError: true` in a resolved Promise.

See [Node API](https://agent.minimax.io/docs/miniapp/reference/node-api.md#tools) for signatures and result unions.

## Agent and Session API

Both Node and the page (`window.miniapp.agent` / `window.miniapp.session`) expose upper-case `error.code` and boolean `error.retryable` (with identical retry semantics on both surfaces); page rejections keep the legacy lower-case string in `error.message`. Most `code` tokens match across surfaces, with three differences:

| Node `code` | Page `code` | Page `message` | Meaning and handling |
| - | - | - | - |
| `NOT_PERMITTED` | `NOT_PERMITTED` | `not_permitted` | Missing required `permissions.agent` / `permissions.session`, or an author-fixable context error such as `agent.open` without a host chat; the two grants do not imply one another |
| `PERMISSION_DENIED` | `PERMISSION_DENIED` | `permission_denied` | The user denied a declared `agent:run` or `session:read` grant. The denial can affect calls in the queue or admitted but not yet delivered, and the host checks again before a session read returns |
| `APPROVAL_REQUIRED` Coming soon | `APPROVAL_REQUIRED` | `approval_required` | The grant is undecided and the host can't ask. This happens when a Node call has no open, non-sleeping page or loses the last one to closure or sleep, when 16 grant waits are already pending, or when the account changes or the generation retires during a wait. If the calling page closes, sleeps, or leaves, its call gets `CANCELLED`. With `APPROVAL_REQUIRED`, the host doesn't dispatch or retain the call (`retryable: false`). Call again while a page is open. Never retry in a loop |
| `BUSY` | `BUSY` | `busy` | A busy session, full queue, start-rate limit, full observer set, or duplicated in-flight page `requestId` |
| `SESSION_NOT_FOUND` | `SESSION_NOT_FOUND` | `session_not_found` | The session does not exist, is not owned by this Mini App, or is not visible; do not bypass ownership |
| `INVALID_ARGUMENTS` | `INVALID_ARGUMENTS` | `invalid_request` | Invalid arguments, model, target combination, or questionnaire answers |
| `AGENT_UNAVAILABLE` | `RUNTIME_UNAVAILABLE` | `runtime_unavailable` | The operation could not start, or a read/observation is unavailable (including a read that crossed an account switch Coming soon); follow `retryable` |
| `REQUEST_CANCELLED` | `CANCELLED` | `cancelled` | Caller cancelled before dispatch (or the signed-in account changed while queued or in setup Coming soon); cancellation (or an account switch Coming soon) after a turn starts resolves `{ status: 'aborted' }` once confirmed |
| `AGENT_OUTCOME_UNKNOWN` | `RESULT_UNKNOWN` | `result_unknown` | A turn or write may have occurred; do not resend automatically |
| `REQUEST_NOT_FOUND` | `REQUEST_NOT_FOUND` | `request_not_found` | The approval or questionnaire does not exist, was already answered, or is outside the caller's answer scope |

Node `BUSY.reason` is `session_busy`, `queue_full`, `rate_limited`, or `observer_limit` (page `BUSY` carries `reason` for `session_busy` and `queue_full`, while rate or observer caps surface as `BUSY` only). `whenBusy` handles follow-ups to busy sessions, not other limits.

Page transport failures also depend on the method: bridge failures for `agent.run`, `agent.answer`, `agent.reply`, `agent.open`, `agent.models`, `agent.list`, and `agent.create` may yield `RESULT_UNKNOWN`; failures for `session.observe`, `session.list`, and `session.get` yield `RUNTIME_UNAVAILABLE`.

See [Agent and Session API](https://agent.minimax.io/docs/miniapp/reference/agent-api.md) for methods, returned `error` fields, and events. A fulfilled `run()` with `status: 'error'` differs from a rejected Promise; handle result status as well as `catch`.

## Page APIs

From v3.1.20, every asynchronous method under `window.miniapp` rejects with a plain object `{ code, message }` rather than an `Error` (`error instanceof Error` is `false`, because custom fields on `Error` do not cross Electron's `contextBridge`). Subscriptions report the same shape through `onError({ code, message })`. Switch on upper-case `error.code` in new code; `error.message` retains the legacy lower-case token for compatibility. `capabilities.has()` is synchronous and returns a boolean; see [Capability detection](#capabilities).

### Host preferences and navigation

| `code` | `message` | Meaning and handling |
| - | - | - |
| `INVALID_ARGUMENTS` | `invalid_request` | Invalid argument, listener, target field, or type; follow the method contract |
| `NOT_PERMITTED` | `not_permitted` | `permissions.host` undeclared, reading navigation while hidden, opening without transient user activation, or the limit of 64 Host subscriptions per page reached |
| `PERMISSION_DENIED` | `permission_denied` | Declared `host:navigation.read` switched off by the user (also ends active navigation subscriptions) |
| `HOST_UNAVAILABLE` | `host_unavailable` | The page or owning host ended, state is unavailable, or the permission source is temporarily unreachable; read or subscribe again after recovery |
| `UNSUPPORTED_SOURCE` | `unsupported_source` | The session target is not a supported local source, including cloud, SSH, or Remote Control. Never fall back to a local ID with the same name |
| `UNSUPPORTED_TARGET` | `unsupported_target` | Unsupported destination ID or settings section; use only public targets |
| `TARGET_UNAVAILABLE` | `target_unavailable` | Session missing or inaccessible, or target preparation failed. Missing and inaccessible sessions are handled identically |
| `RESULT_UNKNOWN` | `result_unknown` | A bridge, response, or timeout leaves the outcome unconfirmed. Opening may have changed the interface; inspect it before repeating |

Navigation observation is delivered only while logically visible. Hidden subscriptions pause and send only the latest state on return. Revocation ends old subscriptions; subscribe again after permission is re-enabled. User cancellation and superseding navigation resolve `open()` with `{ status: 'cancelled', reason: 'user_cancelled' | 'superseded' }` rather than these errors. `opened` means only that the target interface was presented. See [Host API](https://agent.minimax.io/docs/miniapp/reference/client-api.md#host) for methods and types.

### host.composer.append

| `code` | `message` | Meaning and handling |
| - | - | - |
| `USER_CANCELLED` | `user_cancelled` | The user cancelled confirmation; nothing was appended, and do not immediately prompt again |
| `INVALID_ARGUMENTS` | `invalid_request` | The argument is not a string or the request is malformed |
| `TEXT_TOO_LARGE` | `text_too_large` | More than 100,000 UTF-16 code units; shorten the text |
| `NOT_ALLOWED` | `not_allowed` | The page identity or operation is not allowed |
| `TARGET_UNAVAILABLE` | `target_unavailable` | The target is not writable, was deleted, or is unavailable; no fallback to another draft |
| `RESULT_UNKNOWN` | `result_unknown` | Text may have been appended; inspect the target input before repeating |

### File open subscriptions

`window.miniapp.files.subscribe` (available from v3.1.18, moved under `window.miniapp` in v3.1.20) reports setup failures or termination through `options.onError({ code, message })`. When `onError` is omitted, termination of an established subscription logs to the page console, while invalid arguments or calls after `pagehide` return a no-op handle directly:

| `code` | `message` | Meaning and handling |
| - | - | - |
| `INVALID_ARGUMENTS` | `invalid_request` | `listener` is not a function, or `options` / `options.onError` has an invalid type |
| `HOST_UNAVAILABLE` | `host_unavailable` | The page fired `pagehide`, or the host does not recognize this managed page; subscribe again when the new document loads |
| `RESULT_UNKNOWN` | `result_unknown` | The host main process could not confirm subscription setup; inspect page state and subscribe again if needed |

See [Client API](https://agent.minimax.io/docs/miniapp/reference/client-api.md#files) for signatures and pending-queue behavior.

### Window handle

The table describes window behavior from v3.1.10 (`window.miniapp.window` exposes upper-case `code`). Differences in v3.1.9 are noted below it.

| `code` | `message` | Meaning and handling |
| - | - | - |
| `INVALID_ARGUMENTS` | `invalid_request` | Invalid patch field, numeric range, or listener type |
| `INLINE_MODE` | `inline_mode` | The page is in the file panel and this action needs a standalone window |
| `NOT_PERMITTED` | `not_permitted` | Missing user gesture, a requested window capability exceeds the manifest grant, or the updated window does not overlap one display's work area by at least 40 px on both axes |
| `BUSY` | `busy` | This page already has a transfer confirmation, mode switch, or rebuild in progress, or the same host window is confirming another Mini App's transfer; wait for the current operation to finish |
| `RESULT_UNKNOWN` | `result_unknown` | Page identity, response, or transport cannot be confirmed; reconcile with `getState()` |

`not_found` is an internal window response and is not exposed as a page code; the page receives `RESULT_UNKNOWN`. See [Client API](https://agent.minimax.io/docs/miniapp/reference/client-api.md#window) for methods and writable fields.

From v3.1.10, cancelling confirmation for a transfer that rebuilds the page resolves `update()` with the current state and the original `mode`, without `USER_CANCELLED` or `BUSY`; inspect the returned `mode`. Active page requests or subscriptions no longer block a transfer by themselves. After confirmation, they are cancelled or cleaned up when the old page ends. Promises and listeners from the old document do not survive; see [Page rebuilds and confirmation](https://agent.minimax.io/docs/miniapp/reference/client-api.md#window-reload).

In v3.1.9, active requests, observation subscriptions, permission prompts, or capture can also make a transfer return `busy`. A page with a microphone grant has a separate transfer confirmation, where cancellation also returns `busy`. Do not apply the v3.1.10 cancellation rule to these older hosts.

### Tool preauthorization

| `code` | `message` | Meaning and handling |
| - | - | - |
| `INVALID_ARGUMENTS` | `invalid_request` | No user gesture, or the list is not 1–10 distinct valid runtime tool names |
| `NOT_PERMITTED` | `not_permitted` | `permissions.tool: ["call"]` was not declared, or the calling page's identity does not permit this request |
| `PERMISSION_DENIED` | `permission_denied` | The `tool:call` switch was turned off while resolving the requested tool names |
| `APPROVAL_REQUIRED` | `approval_required` | A tool needs confirmation but no host approval prompt can be shown |
| `RUNTIME_UNAVAILABLE` | `runtime_unavailable` | The Node service is not running, or the host tool channel is unavailable |
| `RESULT_UNKNOWN` | `result_unknown` | Response, timeout, or bridge outcome is unknown; read current permissions rather than treating an old snapshot as a grant |

If `tool:call` is already off when the request starts, page `tool.request()` resolves with `deny` for every name without a prompt; tools from a denied Connector also resolve to `deny` without a prompt Coming soon. Only Node failure objects carry `error.permissions`. See [Client API](https://agent.minimax.io/docs/miniapp/reference/client-api.md#tool-request).

### Speech transcription

| `code` | `message` | Meaning and handling |
| - | - | - |
| `INVALID_ARGUMENTS` | `invalid_request` | Invalid input, exact format, sample bytes, or encoded container; convert to the required PCM first |
| `NOT_PERMITTED` | `not_permitted` | `permissions.device: ["microphone"]` undeclared, or caller is not a managed Mini App page |
| `PERMISSION_DENIED` | `permission_denied` | The user switched microphone access off |
| `AUDIO_TOO_LARGE` | `audio_too_large` | More than 16,000,000 bytes or the host transcription duration limit |
| `BUSY` | `busy` | Another transcription from this plugin is in flight; wait for it to end |
| `RUNTIME_UNAVAILABLE` | `runtime_unavailable` | Host speech recognition disabled, no sign-in, or a session could not be established |
| `TRANSCRIPTION_FAILED` | `transcription_failed` | Upstream failure, transcription deadline, or page lifecycle ended; the deadline is currently 180 seconds |
| `RESULT_UNKNOWN` | `result_unknown` | Response or bridge failure; the page has no handle for resuming the original request |

Transcription returns text and does not cancel or stop the page's capture stream. See [Client API](https://agent.minimax.io/docs/miniapp/reference/client-api.md#speech) for format, results, and `onPartial`. Standard microphone and camera capture errors, such as `NotAllowedError`, come from the browser API rather than this transcription table.

### Camera and system notifications

These capabilities are officially supported from MiniMax Code v3.1.9. They use standard browser APIs and have no additional host error codes.

If `getUserMedia()` fails, read the browser exception's `name`, such as `NotAllowedError`. Handle notifications through the standard `Notification` API: check `Notification.permission` and the result of `requestPermission()`, and listen for the notification object's `error` event. Actual display also depends on system notification settings. Do not interpret these results as the speech transcription error codes above. See [Page device APIs](https://agent.minimax.io/docs/miniapp/authors/client-api.md#devices) for declarations and usage.

### Capability detection

`capabilities.has(name)` synchronously returns `boolean`; an unknown name returns `false`. It has no host error code or rejected Promise. Older hosts may omit the object, so check with optional chaining. Calling a missing object produces a JavaScript error, not a Mini App permission failure. See [Client API](https://agent.minimax.io/docs/miniapp/reference/client-api.md#capabilities) for names and surfaces.

## Legacy error shapes and migration

To keep packages written before v3.1.20 working, the deprecated `window.mcode.miniapp` shell (`MINIAPP-DEP-006`) preserves its original rejection shapes:

* Every page namespace except `host` and `files` (`message`, `window`, `speech`, `tool`, `agent`, `session`) still rejects on `window.mcode.miniapp` with `Error(message)` (`instanceof Error` is `true`, with no `code` field).
* `window.mcode.miniapp.host` and `window.mcode.miniapp.files` still reject or report `onError` with lower-case `{ code, message: code }` (such as `{ code: 'not_permitted', message: 'not_permitted' }`).
* Across every namespace on `window.mcode.miniapp`, `permission_denied` is normalized back to `not_permitted`.

When migrating existing code to the v3.1.20 contract:

1. On the page (`window.miniapp`), remove `error instanceof Error` checks and switch on upper-case `error.code` (for example `'RESULT_UNKNOWN'` and `'USER_CANCELLED'`).
2. Split the old `not_permitted` handling. For `error.code === 'PERMISSION_DENIED'`, tell users the permission is off or denied and that they can change it in plugin details. Handle `error.code === 'NOT_PERMITTED'` as a missing declaration or a problem with the call context. For `error.code === 'APPROVAL_REQUIRED'`, page `tool.request()` already uses this code when a tool needs confirmation and no host approval prompt can be shown; Coming soon in an upcoming release, Agent and Session calls also return `APPROVAL_REQUIRED` when a grant is undecided and the host couldn't ask (ask the user to open the Mini App, then call again while a page is open, and never retry in a loop).
3. In Node, replace checks for `TOOL_NOT_PERMITTED` and `CONNECTOR_NOT_PERMITTED`. Handle `PERMISSION_DENIED` for a permission the user switched off or denied, and `NOT_PERMITTED` for an undeclared permission. Tool calls still reject with `TOOL_APPROVAL_REQUIRED` when nobody can answer a tool prompt; Coming soon in an upcoming release, handle `APPROVAL_REQUIRED` on Agent, Session, and Connector calls when the user hasn't decided and the host can't ask. See [Legacy compatibility and migration](https://agent.minimax.io/docs/miniapp/reference/manifest.md#legacy) for the full deprecation table.

## Startup and runtime diagnostics

`inspect` exposes `diagnostics.failure.code`, `diagnostics.run.failure.code`, and log `code` fields for runtime investigation. They are different layers from the lifecycle tool's `error.code` and `diagnostic.reasonCode`. For example, a low-level `READINESS_TIMEOUT` helps locate listener/readiness problems, while the public publishing diagnostic uses `RUNTIME_NOT_READY`.

Check that the entry exports `start(context)`, binds the assigned port with `node:http`, and returns after the listener and routes are installed. Keep missing exit, time, and failure details unknown; a diagnostic name alone does not prove process exit. See [Node API](https://agent.minimax.io/docs/miniapp/reference/node-api.md#lifecycle), [Port authentication](https://agent.minimax.io/docs/miniapp/authors/node-runtime.md#auth), and [Publishing and troubleshooting](https://agent.minimax.io/docs/miniapp/authors/publish.md).
