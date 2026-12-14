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

# Node API reference

> Signatures, parameters, and return types for start(context), lifecycle, logging, Connector, and unified tool access.

This reference targets MiniMax Code v3.1.20 and describes public interfaces passed to the Node entry, with version differences noted inline. No SDK is installed at runtime; the Skill's `miniapp-api.ts` is a type snapshot. See [Node runtime](https://agent.minimax.io/docs/miniapp/authors/node-runtime.md) for a complete example and the [Agent and Session API reference](https://agent.minimax.io/docs/miniapp/reference/agent-api.md) for Agent and session-reading methods.

## start and dispose

```typescript theme={null}
interface MiniAppLifecycle {
  dispose(): void | Promise<void>;
}

interface MiniAppModule {
  start(context: MiniAppContext): Promise<void | MiniAppLifecycle>;
}

// The host accepts synchronous values and also awaits a Promise.
declare function start(context: MiniAppContext):
  void | MiniAppLifecycle | Promise<void | MiniAppLifecycle>;
```

The entry must export a named `start` function. The type snapshot recommends `async start(context): Promise<void | MiniAppLifecycle>`; the implementation also accepts a synchronous `undefined` or an object with a `dispose` function. Other return values fail startup.

* **Input**: the host creates `context`; plugin code must not construct or substitute host clients.
* **Readiness**: listen with `node:http` at `context.listen` and install every route before completing `start`. The host also probes port authentication; resolving `start` alone does not establish complete service readiness.
* **Return**: returning nothing is supported when no cleanup is needed. Return `{ dispose }` for listeners, child processes, timers, subscriptions, or other resources. Start Agent or tool business calls from request handling after activation, not from `start`.
* **Stop**: the host aborts `context.signal` before awaiting `dispose()`. It does not repeat that cleanup function for the same stop; failed cleanup and a process that does not exit remain subject to host retirement.

Lifecycle actions report startup and stop errors; these are separate from page and Node business call codes. See [Runtime errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#runtime) and [Running and updating](https://agent.minimax.io/docs/miniapp/host/lifecycle.md).

## MiniAppContext

The host supplies these fields; do not overwrite them.

| Field | Type | Meaning and availability |
| - | - | - |
| `pluginId` | `string` | Adopted plugin ID |
| `pluginRoot` | `string` | This run's runtime copy, not the workspace or installation directory |
| `dataDir` | `string` | Persistent directory isolated for the plugin; write business state here |
| `listen` | `{ host: '127.0.0.1', port: number }` | Assigned listener address; do not select a port yourself |
| `signal` | `AbortSignal` | Entry lifecycle signal, aborted on stop or failed startup; it does not close plugin-owned resources automatically |
| `logger` | `MiniAppLogger` | The four-level logging interface below |
| `connector` | `HostConnectorClient` | Always present from v3.1.20; requires declared providers in `permissions.connector` |
| `tool` | `MiniAppToolClient` | Always present from v3.1.20; requires `permissions.tool: ["call"]` |
| `agent` | `MiniAppAgentClient` | Always present from v3.1.20; requires `permissions.agent: ["run"]` |
| `session` | `MiniAppSessionClient` | Available from v3.1.20 and always present; read-only access to user conversations requires `permissions.session: ["read"]` |
| `capabilities?` | `{ has(name: string): boolean }` | Synchronous probe of Node-side host interface support; older hosts may omit the object |

From v3.1.20, `connector`, `tool`, `agent`, and `session` are always present on `context`. The host checks permission when you call a method. An undeclared capability rejects with `NOT_PERMITTED`. Coming soon If the user hasn't chosen, methods that need a decision wait while a Mini App page is open or reject with `APPROVAL_REQUIRED` if the host can't ask. A capability the user switched off or denied rejects with `PERMISSION_DENIED` or returns a restricted inventory, as described below. The deprecated `context.hostConnector` alias is always present and forwards to the same client through a separate object. Don't compare the two with `===` or mix them as Map keys. The alias logs a warning on its first method call (`MINIAPP-DEP-007`). See [miniapp.json fields](https://agent.minimax.io/docs/miniapp/reference/manifest.md#permissions) for declarations.

`context.signal` and a call's `options.signal` are distinct: the former represents runtime lifecycle, and the caller supplies the latter to cancel an individual request. Pass the lifecycle signal as a request option when appropriate.

## Request budget

Each Node process has 16 ordinary in-flight request slots shared by Connector `list` / `call`, tool `list` / `call` / `request`, Agent `run` / `answer` / `models` / `list` / `create`, and Session `list` / `get`. When those slots are full, the host refuses new requests before dispatch. Coming soon Once first-use prompts ship, a call releases its ordinary slot while waiting for the user's grant choice (`ask`), and the wait doesn't count toward the request timeout; up to 16 calls per Mini App can wait for grant choices at once across page and Node, and any further call that needs to wait rejects immediately with `APPROVAL_REQUIRED`.

Agent `reply` has 16 separate slots, and `session.observe` has 4 separate slots, so approvals can still be answered while ordinary requests fill their budget. These process communication budgets are separate from the `agentConcurrency` turn limit. See [Agent concurrency and cancellation limits](https://agent.minimax.io/docs/miniapp/reference/agent-api.md#limits).

Every Node-to-host request must also fit within 256 KiB of UTF-8 JSON, including the request ID, method, and parameters. A Connector or tool call that exceeds this limit rejects locally with `INVALID_ARGUMENTS`, `disposition: 'not_dispatched'`, and `retryable: false`; it may have no `diagnostic`. Reduce, paginate, or split the arguments before retrying. This request-size limit is separate from the 8 MiB response-frame limit.

## JSON types

Connector and tool arguments, schemas, and results use these JSON types. Functions, `undefined`, and cyclic references are not valid values.

```typescript theme={null}
type JsonPrimitive = null | boolean | number | string;
type JsonObject = { readonly [key: string]: JsonValue };
type JsonValue = JsonPrimitive | JsonObject | readonly JsonValue[];

declare const HOST_CONNECTOR_TOOL_REF: unique symbol;
type HostConnectorToolRef = string & {
  readonly [HOST_CONNECTOR_TOOL_REF]: 'HostConnectorToolRef';
};

interface HostConnectorCallOptions {
  readonly signal?: AbortSignal;
}
```

## logger

```typescript theme={null}
interface MiniAppLogger {
  debug(message: string, fields?: JsonObject): void;
  info(message: string, fields?: JsonObject): void;
  warn(message: string, fields?: JsonObject): void;
  error(message: string, fields?: JsonObject): void;
}
```

All four methods accept the same parameters and return `void`; only the log level changes. Use a stable event name or diagnostic text without business content for `message`. `fields` is optional.

From v3.1.6, the implementation truncates `message` to its first 4096 UTF-16 code units and forwards the **keys** of `fields`, not their values. This is not complete structured business-log storage. Diagnostic retention is bounded; do not rely on every record being kept, or include credentials, raw inputs, or user data.

## connector

Available only in Node, using third-party accounts authorized by the user. Manifest fragment:

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "connector": ["notion"]
  }
}
```

### list(options?)

```typescript theme={null}
interface HostConnectorClient {
  list(options?: HostConnectorCallOptions): Promise<HostConnectorListResult>;
  call(
    toolRef: HostConnectorToolRef,
    arguments_: JsonObject,
    options?: HostConnectorCallOptions,
  ): Promise<HostConnectorCallResult>;
}

interface HostConnectorListResult {
  readonly tools: readonly HostConnectorTool[];
  readonly partial: boolean;
}

interface HostConnectorTool {
  readonly toolRef: HostConnectorToolRef;
  readonly provider: string;
  readonly name: string;
  readonly description?: string;
  readonly inputSchema: JsonValue;
  readonly outputSchema?: JsonValue;
}
```

| Parameter or result | Description |
| - | - |
| `options.signal` | Optional; aborts this listing |
| `tools` | Inventory for the signed-in account and manifest, omitting switched-off or denied providers (and including undecided declared providers once three-state grants ship Coming soon). Select by `provider`, `name`, and actual schema |
| `partial` | The inventory is incomplete; available entries remain usable but are not the complete tool set |
| `toolRef` | Opaque host-issued reference, typed as a branded string; obtain it only from the inventory |
| `inputSchema` / `outputSchema?` | Service-provided JSON schemas, not a normalized business-data format |

`list()` is available before and after activation, does not wait for user approval, and performs no business tool call; without `permissions.connector` it rejects with `NOT_PERMITTED`. References are bound to the current run and account; relisting replaces this process's Connector inventory. Do not construct, persist, or send a `toolRef` to the page. List after startup, a stale-reference error, or an account change.

### call(toolRef, arguments\_, options?)

```typescript theme={null}
interface HostConnectorCallResult {
  readonly invocationId: string;
  readonly value: JsonValue;
}
```

| Parameter or result | Description |
| - | - |
| `toolRef` | Reference obtained from the latest `list()` |
| `arguments_` | JSON object matching the tool's `inputSchema` |
| `options.signal` | Optional; cancels the request and wait, without proving an external write did not run |
| `invocationId` | Host-assigned identifier for this call |
| `value` | Raw provider JSON result: object, array, string, or another JSON value; the host does not normalize it |

Call only from request handling after service activation, never inside `start`. A normal result resolves the Promise; a provider-reported error rejects with `CONNECTOR_PROVIDER_ERROR`. Requests have a default 30-second limit. After cancellation, timeout, or connection loss, use the error's `disposition` to determine whether the operation may have run.

* If `permissions.connector` is missing or omits the provider, the call rejects with `NOT_PERMITTED`.
* Coming soon If the user hasn't chosen, the call can wait while the Mini App has an open, non-sleeping page. The host prompts when the user views the page, so you don't need to ask ahead. The wait doesn't count toward the 30-second timeout. The call rejects with `APPROVAL_REQUIRED` (`disposition: 'not_dispatched'`, `retryable: false`) if there's no open, non-sleeping page, all 16 grant-wait slots are full, or the wait ends without a choice.
* If the user denies a declared provider, new `list()` results omit it and calls to existing references reject with `PERMISSION_DENIED`. The reference works again if the user allows the provider. v3.1.20 removed `CONNECTOR_NOT_PERMITTED`. Signing out revokes the inventory and references. List again after the same account signs back in and never reuse references across accounts.

> [!WARNING]
>
> With `APPROVAL_REQUIRED`, the host doesn't dispatch or retain the call. Call again while a page is open, for example on page load or the user's next action. Never retry in a loop. After the user chooses **Always allow**, the backend can run without a page.

Verify the actual result shape before decoding `value`; arbitrary `content`, `text`, and `value` fields are not host envelopes. See [Data access](https://agent.minimax.io/docs/miniapp/authors/data.md#host-connector) for handling examples and [Connector errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#connector) for codes.

## tool

With `permissions.tool: ["call"]`, Node can call plugin MCP, user MCP, host built-in MCP, and connected Connector tools mounted by the host. This interface does not provide Agent built-in file, shell, or browser tools.

```typescript theme={null}
type MiniAppToolPermission = 'allow' | 'ask' | 'deny';

interface MiniAppToolClient {
  list(options?: HostConnectorCallOptions): Promise<MiniAppToolListResult>;
  call(
    name: string,
    arguments_: JsonObject,
    options?: HostConnectorCallOptions,
  ): Promise<MiniAppToolCallResult>;
  request(
    names: readonly string[],
    options?: HostConnectorCallOptions,
  ): Promise<Record<string, MiniAppToolPermission>>;
}
```

### list(options?)

```typescript theme={null}
type MiniAppTool = {
  readonly name: string;
  readonly tool: string;
  readonly description?: string;
  readonly inputSchema: JsonValue;
  readonly permission: MiniAppToolPermission;
} & (
  | { readonly kind: 'connector'; readonly provider: string }
  | { readonly kind: 'mcp'; readonly server: string }
);

interface MiniAppToolListResult {
  readonly tools: readonly MiniAppTool[];
  readonly partial: boolean;
}
```

* `options.signal` can abort the listing; `list()` also works before activation.
* `name` is the runtime call name; `tool` is the underlying provider or MCP tool name. Match `kind`, `server` / `provider`, and `tool`, then read `name` from the inventory instead of constructing it.
* `permission` is a snapshot taken while listing. Every `call` is judged again; a previous `allow` does not bypass permission checks.
* `partial: true` means the inventory is incomplete: a source may be unavailable or metadata problems may have omitted tools. Listed entries remain callable subject to current permissions. Listing can reject if every source fails.
* `list()` rejects with `NOT_PERMITTED` if the manifest omits `permissions.tool`. With a declaration and the `tool:call` master switch off, the list still returns with every entry marked `permission: 'deny'`. Coming soon Tools from a Connector the user denied for this Mini App are also marked `permission: 'deny'`.

### call(name, arguments\_, options?)

```typescript theme={null}
type MiniAppToolCallResult =
  | {
      readonly invocationId: string;
      readonly kind: 'connector';
      readonly value: JsonValue;
    }
  | {
      readonly invocationId: string;
      readonly kind: 'mcp';
      readonly isError: boolean;
      readonly content: readonly JsonValue[];
      readonly structuredContent?: JsonObject;
    };
```

| Parameter or result | Description |
| - | - |
| `name` | Listed runtime name; refresh the inventory to investigate an unknown name |
| `arguments_` | JSON object matching the tool schema |
| `options.signal` | Optional; cancels this call but does not guarantee an external operation already sent was rolled back |
| `kind: 'connector'` | `value` is the raw provider JSON result |
| `kind: 'mcp'` | `content` preserves MCP content blocks; `structuredContent` is an optional structured result |
| `isError` | The MCP tool reported a business failure; the Promise still resolves when true, so the caller must inspect it |
| `invocationId` | Call identifier for diagnostic correlation |

Call only from request handling after activation. Do not route back through this Mini App's own managed MCP endpoint; reuse its local business function directly.

If the manifest omits `permissions.tool`, the host rejects the call with `NOT_PERMITTED`. With a declaration, the host evaluates every `call()` in the following order. v3.1.20 removed `TOOL_NOT_PERMITTED`.

1. If the `tool:call` master switch is off, the call rejects with `PERMISSION_DENIED` (including host built-in tools).
2. Coming soon If the user denied the tool's Connector for this Mini App, the call rejects with `PERMISSION_DENIED`. Tools from an allowed Connector still go through the checks below.
3. Host built-in tools run without a check, as for an Agent.
4. The host uses the user's global tool rules and global permission mode without applying any Agent or session rules. The global permission mode applies only to `tool:call` and has no effect on the Agent, Session, or Connector APIs. Mode `off` allows the call. A global `deny` rejects it with `PERMISSION_DENIED` and a global `allow` runs the tool. `bypassPermissions` treats `ask` as `allow`. With no matching rule, the host allows MCP and Connector tools as it does for Agents, and asks if the arguments name paths outside the host data directory.
5. Coming soon The host applies any grant saved for this tool and Mini App through **Always allow**. Users can remove individual grants in plugin details.
6. If the decision is still `ask`, the host shows **Allow once**, **Always allow**, and **Deny**. It doesn't save **Allow once** or **Deny**. Choosing **Deny** rejects the call with `PERMISSION_DENIED`.

> [!NOTE]
>
> Coming soon In an upcoming release, choosing **Always allow** in the tool prompt or via `tool.request()` saves the grant only for this Mini App, without writing to the user's global `permission.json` or changing permissions for the user's own Agents. Current released versions (v3.1.24 and earlier) skip steps 2 and 5 and still write **Always allow** to the user's global `permission.json`. Agent tool hooks (`PreToolUse` / `PostToolUse`) don't run on this path.

If nobody can approve, the call rejects with `TOOL_APPROVAL_REQUIRED`. Approval waits at most 5 minutes. After approval, Connector calls have a default 30-second limit and MCP calls at most 120 seconds; an MCP server's own timeout can fire earlier. A result must fit a single 8 MiB frame. Exceeding it rejects with `TOOL_RESULT_TOO_LARGE` even if the tool already ran.

Switching `tool:call` off (or changing a Connector to deny Coming soon) rejects new calls and calls still awaiting prompt approval before dispatch with `PERMISSION_DENIED`; a dispatched call can finish. The host does not automatically retry a dispatched business operation. If a Connector handle is stale before dispatch, it relists and attempts the call once. For timeouts, cancellation, and unknown outcomes, inspect `disposition` below instead of deciding whether to repeat a write from the code alone.

### request(names, options?)

`names` must contain 1–10 distinct runtime names obtained from `list()`. `options.signal` can cancel the request. This method asks ahead for approval; it does not execute the tools.

* The host prompts only for tools still at `ask` and leaves out `allow` and `deny` entries. Coming soon In an upcoming release, tools from a denied Connector are also omitted from the prompt, and selecting tools with **Always allow** saves grants for this Mini App only while leaving the user's global tool rules unchanged (current released versions v3.1.24 and earlier still write global tool rules).
* The resolved object includes every requested name's current `allow`, `ask`, or `deny` state. It is a UI snapshot; later calls are judged again.
* When nobody can approve, Node rejects with `TOOL_APPROVAL_REQUIRED`. Its error also carries a `permissions` property containing the unchanged permission map.
* `request()` rejects with `NOT_PERMITTED` if the manifest omits `permissions.tool`. If `tool:call` is already off when the request starts (or the tool's Connector was denied Coming soon), the host returns `deny` for the affected names without a prompt. If the switch turns off while the host resolves the names, the request rejects with `PERMISSION_DENIED`. Invalid names still fail.
* The page can also request approval, but cannot list or call tools; see [Page tool approval](https://agent.minimax.io/docs/miniapp/reference/client-api.md#tool-request). Node is not subject to the page's user-gesture requirement, but a host prompt must still be able to reach the user.

`context.tool` and `context.connector` share this process's Connector inventory. Relisting through `connector` can supersede the unified tool entry's Connector handles; `tool` relists once itself. Saved `connector` references are not refreshed automatically.

## Node tool errors

Connector and unified tool rejections use this shape. Do not depend on `instanceof` across processes:

```typescript theme={null}
interface HostConnectorError extends Error {
  readonly code: string;
  readonly disposition:
    | 'not_dispatched'
    | 'provider_reported'
    | 'unknown_after_dispatch';
  readonly retryable: boolean;
  readonly invocationId?: string;
  readonly diagnostic?: {
    readonly issues: readonly {
      readonly path: string;
      readonly constraint: string;
      readonly limit?: number;
    }[];
  };
}
```

`string` here shows how to read `code`; known values are listed under [Connector errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#connector) and [Tool errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#tools). When present, `diagnostic.issues` describes schema violations without rejected argument values; `INVALID_ARGUMENTS` can also arise from local input or request-size validation without this field. A `TOOL_APPROVAL_REQUIRED` error from `request()` can also carry the `permissions` map.

| Field | Handling |
| - | - |
| `disposition: 'not_dispatched'` | Nothing reached the tool. Correct the cause, then retry the same request only when `retryable` is true |
| `disposition: 'provider_reported'` | The provider reported failure; handle the business error without assuming the write had no side effects |
| `disposition: 'unknown_after_dispatch'` | The tool may have run; read business state before repeating a write |
| `retryable` | Whether the host considers the original request retryable later; it does not replace `disposition` |

## agent and session

See the [Agent and Session API reference](https://agent.minimax.io/docs/miniapp/reference/agent-api.md) for `context.agent` (turns, approvals, questionnaires, model/agent catalogs, and creating owned sessions) and `context.session` (listing, reading, and observing user conversations). Node cancels through `options.signal`; the page's `cancel` and `open` methods are not Node interfaces.

## capabilities

```typescript theme={null}
interface MiniAppHostCapabilities {
  has(name: string): boolean;
}
```

`has` is synchronous. From v3.1.20, `context.capabilities.has(name)` returns `true` only for methods the host implements in Node. Page-only methods such as `window.getState` and `agent.open` return `false` here. The host checks the manifest declaration and the user's grant when you call the method. Older hosts may omit the object. See [Capability names](https://agent.minimax.io/docs/miniapp/reference/client-api.md#capabilities) for names, supported surfaces, and declarations.
