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

# Client API reference

> Page-side window.miniapp signatures, parameters, return values, permissions, and lifetimes.

This reference describes host page interfaces available in official releases, with version differences noted in the relevant sections. See the [Client API guide](https://agent.minimax.io/docs/miniapp/authors/client-api.md) for examples and [Capabilities and progress](https://agent.minimax.io/docs/miniapp/progress.md) for version support.

## Entry and availability

```typescript theme={null}
const api = window.miniapp;
```

From v3.1.20, the host injects `window.miniapp` into a managed Mini App's main page through preload as a read-only, non-configurable global property. No runtime SDK or plugin ID is required. Ordinary browsers, other pages, and older hosts may omit this object, so check before calling (the legacy `window.mcode.miniapp` shell remains as a warning alias; see [Legacy compatibility and migration](https://agent.minimax.io/docs/miniapp/reference/manifest.md#legacy)).

> [!WARNING]
>
> Because `window.miniapp` is a non-configurable global property, a classic script (`<script>` without `type="module"`) cannot declare a top-level `const miniapp`, `let miniapp`, `class miniapp`, or `function miniapp` (`SyntaxError` or `TypeError` prevents the script from running). Hold it in a differently named variable such as `const api = window.miniapp`, or use an ES module script.

From v3.1.20, `window.miniapp` includes every page namespace below. On each protected call, the host checks the page identity, the manifest's `permissions` declarations, and current permission settings (v3.1.24 and earlier store switches per package and source; per-account three-state grants are Coming soon). Node uses the separate [Node API](https://agent.minimax.io/docs/miniapp/reference/node-api.md).

| Member | Page entry | Purpose |
| - | - | - |
| `host` | `window.miniapp.host.composer` / `host.ui` / `host.navigation` | Append to the chat draft after confirmation (moved here in v3.1.20), read host preferences, observe navigation, and open destinations (from v3.1.11) |
| `files` | `window.miniapp.files.subscribe` | Receive local file-open events routed to this Mini App (from v3.1.18) |
| `window` | `window.miniapp.window` | This page's window handle; experimental |
| `speech` | `window.miniapp.speech.transcribe` | Host speech transcription |
| `tool` | `window.miniapp.tool.request` | Request tool permission ahead of time; no page `list` or `call` |
| `agent` | `window.miniapp.agent` | Page Agent API for starting and managing this Mini App's own sessions; see the [full reference](https://agent.minimax.io/docs/miniapp/reference/agent-api.md) |
| `session` | `window.miniapp.session` | Read-only listing, inspection, and observation of user conversations (from v3.1.20); see the [Agent and Session API reference](https://agent.minimax.io/docs/miniapp/reference/agent-api.md#session-namespace) |
| `capabilities` | `window.miniapp.capabilities.has` | Synchronous page-side host interface detection |

Every rejected call under `window.miniapp` throws a plain object `{ code, message }` rather than an `Error` (`error instanceof Error` is `false`): `code` is an upper-case token, `message` keeps the legacy lower-case string, and `agent.*` / `session.*` rejections also include `retryable` plus optional `BUSY` `reason`. Subscription errors arrive via `onError({ code, message })`. See the [page error convention](https://agent.minimax.io/docs/miniapp/reference/errors.md#client).

## host

`window.miniapp.host` provides draft appending, host UI preference reads, and bounded navigation (`ui` and `navigation` from v3.1.11; `composer.append` moved from `message.append` in v3.1.20). Older hosts may omit this namespace, so check `window.miniapp?.host` first. Node has no `context.host`. See the [Host guide](https://agent.minimax.io/docs/miniapp/authors/client-api.md#host) for examples.

```typescript theme={null}
interface MiniAppHostAPI {
  readonly composer: {
    append(text: string): Promise<void>;
  };
  readonly ui: {
    getState(): Promise<MiniAppHostUIState>;
    subscribe(
      listener: (state: MiniAppHostUIState) => void,
      options?: MiniAppHostSubscribeOptions,
    ): MiniAppHostDisposable;
  };
  readonly navigation: {
    getState(): Promise<MiniAppHostNavigationState>;
    subscribe(
      listener: (state: MiniAppHostNavigationState) => void,
      options?: MiniAppHostSubscribeOptions,
    ): MiniAppHostDisposable;
    open(target: MiniAppHostOpenTarget): Promise<MiniAppHostOpenResult>;
  };
}
```

### composer.append(text)

| Parameter | Type | Description |
| - | - | - |
| `text` | `string` | Plain text, up to 100,000 UTF-16 code units; preserves spaces, tabs, and newlines. HTML is treated as text |

Every call opens host confirmation, with no remembered choice. Even an empty string needs confirmation, leaving the draft unchanged. After confirmation, the host preserves existing text, references, and attachments, and appends the new text. Resolution means the append completed, not that a message was sent or an Agent ran.

The target is the local, writable session containing the page. An unavailable target does not fall back to another session, a home draft, or a new session. This API grants no session reads and cannot change sent messages. There is no page cancellation parameter; the user can refuse confirmation. After `RESULT_UNKNOWN`, inspect the input before deciding to retry.

Error `code` values are `USER_CANCELLED`, `INVALID_ARGUMENTS`, `TEXT_TOO_LARGE`, `NOT_ALLOWED`, `TARGET_UNAVAILABLE`, and `RESULT_UNKNOWN`; see [Error codes](https://agent.minimax.io/docs/miniapp/reference/errors.md#message). `window.miniapp.message.append(text)` stays as a deprecated alias (`MINIAPP-DEP-005`).

### ui.getState / ui.subscribe

```typescript theme={null}
interface MiniAppHostUIState {
  readonly theme: 'light' | 'dark';
  readonly language: string;
}
```

| Field or method | Description |
| - | - |
| `theme` | Effective theme; following the system also returns the resolved `light` or `dark` value |
| `language` | Active interface language, currently `en` or `zh-Hans`. Saving a language setting does not make it active; it changes after the host restarts |
| `getState()` | Takes no arguments and returns the current preference snapshot |
| `subscribe(listener, options?)` | Returns a subscription handle, delivering a full initial snapshot and then changes |

Neither read requires `permissions.host` or `permissions.session`. The page applies its own styles and translations. State contains no account, location, or other settings. Use the Mini App's defaults if the API is missing or temporarily unavailable.

### navigation.getState / navigation.subscribe

```typescript theme={null}
interface MiniAppHostNavigationState {
  readonly key: string;
  readonly view: 'home' | 'conversation' | 'plugins' | 'schedule' | 'other';
  readonly overlay: { readonly type: 'settings' } | null;
}
```

| Field or condition | Description |
| - | - |
| `key` | A short-lived opaque marker scoped to this page and authorization generation. It changes after a context commits, including A→B→A; repeated reads of the same state are stable |
| `view` | Public page type, without a URL or conversation identity |
| `overlay` | Whether settings are open, without the selected settings section |
| Permission | Declare `permissions.host: ["navigation.read"]`, with the user-controlled `host:navigation.read` switch enabled. See [Host navigation permission](https://agent.minimax.io/docs/miniapp/reference/manifest.md#host-access) |
| Visibility | Delivery requires logical page visibility. Settings temporarily covering an inline page still counts as visible |

`getState()` takes no arguments and rejects with `NOT_PERMITTED` while hidden. An authorized subscription may be established before the page is shown; it stays paused and delivers its full baseline on first visibility. It records no hidden history and sends only the latest state on return.

State contains no session ID, URL, or content. Do not pass `key` to `open()` or use it to correlate plugins. Observing a host conversation change does not rebind the Mini App's original conversation; default Agent calls and `host.composer.append` retain their original target.

### navigation.open(target)

```typescript theme={null}
type MiniAppHostOpenTarget =
  | { readonly id: 'home' }
  | { readonly id: 'plugins' }
  | { readonly id: 'schedule' }
  | { readonly id: 'settings'; readonly section?: 'appearance' | 'language' }
  | { readonly id: 'session'; readonly sessionId: string; readonly source: 'local' };

type MiniAppHostOpenResult =
  | { readonly status: 'opened' }
  | { readonly status: 'cancelled'; readonly reason: 'user_cancelled' | 'superseded' };
```

| Item | Rule |
| - | - |
| User interaction | `navigator.userActivation.isActive` must be true when called. Call directly in a click or keyboard callback, before awaiting async work. Transient activation does not enforce a single call |
| Declarations | Neither `permissions.host` nor `permissions.session` is required. Target access checks still apply, and this grants no content reads |
| Targets | Only the public destinations above; no arbitrary path, URL, or extra fields |
| `sessionId` | A local session ID the Mini App already legitimately obtained: non-empty, at most 256 UTF-16 code units, without control characters |
| `source` | Must explicitly be `local`. Cloud, SSH, and Remote Control targets do not fall back to local |
| `opened` | The destination interface was actually presented, not necessarily that all its data loaded |
| `cancelled` | `user_cancelled` when leave/save confirmation is refused; `superseded` when a later navigation or open replaces this request |

Opening follows the host's existing leave and save guards. Missing and inaccessible sessions both reject with `TARGET_UNAVAILABLE`. Opening settings preserves the underlying page and drafts; unsaved settings are checked when settings actually close or change sections.

A pop-out remains bound to its original host window, regardless of system focus. If that window is destroyed, the old page's Host calls reject with `HOST_UNAVAILABLE`. If navigation ends the calling document, its Promise continuation may not run. The host waits up to 60 seconds for presentation, then rejects with `RESULT_UNKNOWN`; inspect the current interface rather than automatically repeating an operation with UI side effects.

### Subscriptions and errors

```typescript theme={null}
interface MiniAppHostDisposable {
  dispose(): void;
}

interface MiniAppHostSubscribeOptions {
  readonly onError?: (error: MiniAppHostError) => void;
}

type MiniAppHostErrorCode =
  | 'INVALID_ARGUMENTS'
  | 'NOT_PERMITTED'
  | 'PERMISSION_DENIED'
  | 'HOST_UNAVAILABLE'
  | 'UNSUPPORTED_SOURCE'
  | 'UNSUPPORTED_TARGET'
  | 'TARGET_UNAVAILABLE'
  | 'RESULT_UNKNOWN';

interface MiniAppHostError {
  readonly code: MiniAppHostErrorCode;
  readonly message: string;
}
```

`subscribe()` establishes reception before providing the baseline, so do not assemble a separate read-then-listen sequence. Each page may keep at most 64 Host subscriptions. Call `dispose()` when done; leaving the page also cleans them up. Listener exceptions are logged to the console and do not end a subscription.

Invalid arguments, setup failures, and subscription termination use `options.onError({ code, message })` (upper-case `code`, legacy lower-case `message`), or the console when `onError` is absent. Undeclared `permissions.host` reports `NOT_PERMITTED`; turning `host:navigation.read` off reports `PERMISSION_DENIED` and ends active navigation subscriptions; a temporarily unreachable permission source gives `HOST_UNAVAILABLE`. Subscribe again after recovery; old subscriptions do not resume automatically.

Host Promises reject with a plain object `{ code, message }`; do not depend on `instanceof Error`. See [Host error codes](https://agent.minimax.io/docs/miniapp/reference/errors.md#host) for all `MiniAppHostErrorCode` values and recovery. A new document must read or subscribe again; old document subscriptions and pending Promises do not carry over.

## files.subscribe

Available from MiniMax Code v3.1.18 (at `window.miniapp.files.subscribe` from v3.1.20; fall back to `window.mcode.miniapp.files` on v3.1.18–v3.1.19), this API delivers local file-open requests routed to this Mini App through [`fileHandlers`](https://agent.minimax.io/docs/miniapp/reference/manifest#file-handlers). Feature-detect with `window.miniapp?.files` or `window.miniapp?.capabilities?.has('files.subscribe')`.

```typescript theme={null}
interface MiniAppOpenedFile {
  readonly path: string;
  readonly name: string;
  readonly extension: string;
}

interface MiniAppFileOpen {
  readonly handlerId: string;
  readonly files: readonly MiniAppOpenedFile[];
}

interface MiniAppFilesAPI {
  subscribe(
    listener: (open: MiniAppFileOpen) => void,
    options?: MiniAppHostSubscribeOptions,
  ): MiniAppHostDisposable;
}
```

| Field or parameter | Description |
| - | - |
| `handlerId` | The matched `fileHandlers[].id` |
| `files` | 1–64 opened files; `path` is an absolute local path without `.` or `..` segments, `name` is the basename, and `extension` is lower-case with a leading dot |
| `options.onError` | Optional failure callback receiving `{ code, message }`; when omitted, termination of an established subscription logs to the page console, while invalid arguments or calls after `pagehide` silently return a no-op handle |
| Return `{ dispose() }` | Removes this listener; once no listeners remain, later opens queue again on the tab |

* No `permissions` switch is required, though the host routes files only when `fileHandlers` is declared in `miniapp.json`. File paths never appear in the page URL or browser history; the page cannot read the local filesystem directly and should pass `path` to its own Node service.
* **Pending queue and replay**: before the page subscribes, up to 16 opens are queued per tab (a 17th drops the oldest). When the first listener attaches on the current document, the host replays queued opens once in order; every listener present when replay arrives receives them, while listeners added later receive only subsequent opens. Navigating to a different URL (ignoring `#hash`), closing the tab, or restarting the Mini App drops the queue; reloading the same URL preserves the queue for the reloaded document to subscribe again.
* **In-place delivery on existing tabs**: only a fresh tab starts at `fileHandlers[].path`. An existing same-origin tab is selected, brought forward, and invoked in place on its current page without reloading or navigating, even when on another route. Register `files.subscribe` at the app root, keep it alive across in-app routes, and use `handlerId` to switch views.
* Listener exceptions are logged to the console without ending the subscription. `onError` `code` values are `INVALID_ARGUMENTS`, `HOST_UNAVAILABLE`, and `RESULT_UNKNOWN`; see [File open subscription errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#files).

## window

The window handle interface may change, so feature-detect before use. It controls only its calling page's window. `id` is a stable opaque string, not a session or run ID; popping out or returning to the file panel does not change it.

```typescript theme={null}
interface MiniAppWindowHandle {
  readonly id: string;
  getState(): Promise<MiniAppWindowState>;
  update(patch: MiniAppWindowPatch): Promise<MiniAppWindowState>;
  focus(): Promise<void>;
  onDidChangeState(
    listener: (state: MiniAppWindowState) => void,
  ): { dispose(): void };
}

type MiniAppWindowState =
  | { readonly mode: 'inline'; readonly modeChangeReloadsPage?: boolean }
  | {
      readonly mode: 'window';
      readonly window: MiniAppWindowOptions;
      readonly modeChangeReloadsPage?: boolean;
    };
```

### State fields

`getState()` takes no arguments. `inline` means the page is in the file panel, with no `window` field. `window` means a separate window, with every field below.

Either state may also return a top-level `modeChangeReloadsPage` field indicating whether a mode change rebuilds the page; see [Page rebuilds and confirmation](#window-reload).

| `window` field | Type | Meaning |
| - | - | - |
| `width` / `height` | `number` | Content size, using the same dimensions as updates |
| `minWidth` / `minHeight` | `number` | Manifest minimum size, defaulting to 480 and 360 respectively |
| `x` / `y` | `number` | Screen coordinates of the content area, not the outer frame |
| `visible` | `boolean` | Whether the window is visible |
| `resizable` | `boolean` | Whether the current window can be resized |
| `frame` | `boolean` | Whether it has a system frame |
| `transparent` | `boolean` | Whether it uses a transparent window |
| `alwaysOnTop` | `boolean` | Whether it stays on top |
| `clickThrough` | `boolean` | Whether mouse events pass through |
| `skipTaskbar` | `boolean` | Whether it is hidden from the taskbar |

### update(patch)

```typescript theme={null}
interface MiniAppWindowPatch {
  readonly mode?: 'inline' | 'window';
  readonly width?: number;
  readonly height?: number;
  readonly x?: number;
  readonly y?: number;
  readonly visible?: boolean;
  readonly resizable?: boolean;
  readonly alwaysOnTop?: boolean;
  readonly clickThrough?: boolean;
  readonly skipTaskbar?: boolean;
}
```

A successful reply contains the full `MiniAppWindowState`. All fields are optional; omitted or `undefined` fields remain unchanged, and an empty object is valid. Unknown fields, wrong types, and non-finite numbers reject with `INVALID_ARGUMENTS`. From v3.1.10, cancelling window-transfer confirmation resolves with the current state and the original `mode`: a successful reply does not prove that the requested `mode` took effect. See [Page rebuilds and confirmation](#window-reload).

| Field or action | Rule |
| - | - |
| `mode` | Only `inline` or `window`. Even setting the current mode requires a user gesture while `navigator.userActivation.isActive` is `true` |
| `width` / `height` | Finite numbers greater than 0 and no greater than 10,000; rounded and clamped to the minimum size when applied. Programmatic resizing is refused when the manifest or the resulting window disallows it |
| `x` / `y` | Finite numbers from −100,000 to 100,000; rounded when applied |
| `alwaysOnTop: true` / `clickThrough: true` | The manifest's `surface.window` must already declare the corresponding field `true`; switching it off does not need that ceiling |
| `visible` | Hiding does not itself close the page; scripts, timers, and network requests keep running. Showing without a user gesture does not actively take focus |
| `frame`, `transparent`, `minWidth`, `minHeight` | Manifest-only construction options; including them in a runtime patch rejects with `NOT_PERMITTED` |
| Inline state | If the target remains `inline`, fields other than `mode` reject with `INLINE_MODE` |

When updating `x`, `y`, `width`, or `height`, the host checks the final content rectangle after rounding and applying minimum dimensions. It must overlap the same display work area by at least 40 px on both axes; otherwise the update fails with `NOT_PERMITTED`. This rule also applies to size-only updates, not just window moves.

Updates without `mode` in the same animation frame are merged, with later fields winning. All callers in that frame share one result or rejection. A `mode` update is sent immediately to preserve its user gesture.

### focus()

Takes no arguments and returns `Promise<void>`. A user gesture is required. A separate window is restored from minimization, shown, and focused; an inline page requests host focus and selects its own tab. Do not rely on it to expand a collapsed file panel. It does not create a page or control another Mini App.

### onDidChangeState(listener)

Synchronously returns `{ dispose() }`. On `window.miniapp.window`, a non-function listener synchronously throws `{ code: 'INVALID_ARGUMENTS', message: 'invalid_request' }`. An `update()` delivers state if the current document remains alive and receives a successful reply. This does not prove that `mode` changed; inspect the delivered state. While the document remains alive, periodic checks detect external changes such as dragging a window, with no guarantee of every intermediate state. Initial subscription does not immediately deliver an initial value; call `getState()` for one.

Call `dispose()` to unsubscribe; leaving the page also clears listeners. A throwing listener does not interrupt a window update. Window error `code` values are `INLINE_MODE`, `NOT_PERMITTED`, `BUSY`, `RESULT_UNKNOWN`, and `INVALID_ARGUMENTS`. After `RESULT_UNKNOWN`, use `getState()` to reconcile; see [Window errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#window).

### Page rebuilds and confirmation

Official releases from v3.1.9 may return the optional `modeChangeReloadsPage?: boolean` field. Check the runtime result of `getState()`; this field is not an `update` patch option. When it is `true`, an actual change between `inline` and `window` rebuilds the page. Hosts that move the native page do not return this flag, so not every window transfer reloads the page.

A rebuild preserves the logical window ID and Node service, but the current document, JavaScript memory, media streams, page subscriptions, and pending page Promises do not survive. Save necessary state first. Do not put required work after `await update({ mode })` or wait for the old document's `onDidChangeState` to confirm completion. When the destination document starts, call `getState()`, restore saved content, and subscribe again. An absent flag does not guarantee that a host reload, crash, or another page-ending event cannot end the document.

From v3.1.10, popping out or returning a page that requires rebuilding first displays the impact in the main host window and waits for user confirmation. Closing the separate window or pressing Cmd/Ctrl+W uses the same flow; the original window is not hidden or destroyed while waiting. Cancellation leaves the page, requests, and window intact. `update()` resolves with the current state, whose `mode` may still be the original value, rather than rejecting with `USER_CANCELLED`. After confirmation, the old page's requests and subscriptions are cancelled or cleaned up when the page ends. Completed operations are not undone, and requests are not replayed automatically.

## speech.transcribe

```typescript theme={null}
interface MiniAppSpeechAudioFormat {
  readonly sampleRate: 16000;
  readonly channelCount: 1;
  readonly sampleFormat: 's16';
}

interface MiniAppSpeechTranscribeInput {
  readonly audio: ArrayBuffer | ArrayBufferView;
  readonly format: MiniAppSpeechAudioFormat;
}

interface MiniAppSpeechTranscribeOptions {
  readonly onPartial?: (text: string) => void;
}

interface MiniAppSpeechAPI {
  transcribe(
    input: MiniAppSpeechTranscribeInput,
    options?: MiniAppSpeechTranscribeOptions,
  ): Promise<{ readonly text: string }>;
}
```

| Parameter | Description |
| - | - |
| `input.audio` | One raw PCM utterance: at least one sample, an even byte count, and at most 16,000,000 bytes (500 seconds). Accepts `Int16Array`, `ArrayBuffer`, or a view over an ordinary `ArrayBuffer`; shared buffers are refused |
| `input.format` | Exactly the three fields and values above: 16 kHz, mono, signed 16-bit little-endian PCM. Other rates, channels, or extra format fields are refused |
| `options.onPartial` | Optional callback receiving intermediate text while the host transcribes; returned `text` is final. A callback error is logged to the page console and does not stop transcription |

Declare `permissions.device: ["microphone"]` and keep its switch on. The page captures audio, chooses the utterance boundary, converts samples, and stops all media tracks. The host transcribes the complete utterance; `onPartial` is not live recognition while recording. Do not pass WAV, WebM, Ogg, FLAC, MP3, or `MediaRecorder` output directly.

Only one transcription per Mini App can run at once; another rejects with `BUSY`. There is no page `signal` or `cancel()` parameter. Ending the page aborts the in-flight transcription, and host processing has a 180-second deadline. Switching microphone access off rejects later calls with `PERMISSION_DENIED` (an undeclared grant rejects with `NOT_PERMITTED`) without forcibly stopping a media stream the page already owns.

Error `code` values are `INVALID_ARGUMENTS`, `NOT_PERMITTED`, `PERMISSION_DENIED`, `AUDIO_TOO_LARGE`, `BUSY`, `RUNTIME_UNAVAILABLE`, `TRANSCRIPTION_FAILED`, and `RESULT_UNKNOWN`; see [Speech errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#speech). See the [guide](https://agent.minimax.io/docs/miniapp/authors/client-api.md#speech) for recording examples.

## tool.request

```typescript theme={null}
interface MiniAppToolRequestAPI {
  request(
    names: readonly string[],
  ): Promise<Record<string, 'allow' | 'ask' | 'deny'>>;
}
```

| Parameter or return | Description |
| - | - |
| `names` | 1–10 distinct, nonempty runtime tool names, each at most 1,024 UTF-8 bytes. Obtain them from Node `context.tool.list()` and pass them to the page through a business endpoint; never construct them |
| Return | A permission snapshot keyed by the requested names: `allow` permits a call, `ask` still needs confirmation, and `deny` currently refuses it. This is not an authorization credential for later calls |

Declare `permissions.tool: ["call"]`, keep the Node service running, and call this method directly from a user gesture.

* The host prompts only for tools still at `ask`. It leaves `allow` and `deny` entries out of the prompt and keeps them unchanged (including tools from a Connector denied for this Mini App Coming soon). The request can still resolve if the user leaves boxes unticked or refuses. Read the returned snapshot.
* An undeclared `permissions.tool` gives `NOT_PERMITTED`. A stopped Node service or unavailable tool channel gives `RUNTIME_UNAVAILABLE`. If `tool:call` is already off when the request starts, the host returns `deny` for every name without a prompt; tools from a denied Connector also return `deny` without a prompt Coming soon. If the switch turns off while the host resolves names, the request rejects with `PERMISSION_DENIED`.
* The page method takes no cancellation parameter. Only the [Node tool API](https://agent.minimax.io/docs/miniapp/reference/node-api.md#tools) offers `list()` and `call()`. The host checks permission again on every call.

> [!NOTE]
>
> Coming soon In an upcoming release, selecting tools and choosing **Always allow** saves grants for this Mini App only (removable per tool in plugin details), leaving the user's global tool rules and their own Agents' permissions unchanged. Current released versions (v3.1.24 and earlier) still write **Always allow** to the user's global tool rules.

Error `code` values are `INVALID_ARGUMENTS`, `NOT_PERMITTED`, `PERMISSION_DENIED`, `APPROVAL_REQUIRED`, `RUNTIME_UNAVAILABLE`, and `RESULT_UNKNOWN`; see [Tool permission errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#tool-request). Read `error.code` on the rejected object; do not rely on the `permissions` field attached to Node-side errors.

## capabilities.has

```typescript theme={null}
interface MiniAppHostCapabilities {
  has(name: string): boolean;
}
```

Returns a boolean synchronously without asking for permission or making an async host call. Unknown names return `false`; a non-string passed at runtime also returns `false`. Older hosts may omit `capabilities`, so use `window.miniapp?.capabilities?.has(name)` or `context.capabilities?.has(name)`.

From v3.1.20, `window.miniapp.capabilities.has` returns `true` only for methods this host version implements on the page. Node-only names such as `tool.list` and `connector.call` return `false`. `context.capabilities.has` returns `true` only for Node methods, so page-only names such as `window.getState` return `false`. The host checks the manifest declaration and the user's grant when you call the method.

| Capability name | Page `window.miniapp.capabilities.has` | Node `context.capabilities.has` |
| - | - | - |
| `agent.answer` | `true` | `true` |
| `agent.cancel` | `true` | `false` |
| `agent.create` | `true` | `true` |
| `agent.list` | `true` | `true` |
| `agent.models` | `true` | `true` |
| `agent.open` | `true` | `false` |
| `agent.reply` | `true` | `true` |
| `agent.run` | `true` | `true` |
| `connector`, `connector.list`, `connector.call` | `false` | `true` |
| `files.subscribe` | `true` | `false` |
| `host.composer.append` | `true` | `false` |
| `host.navigation.getState`, `host.navigation.open`, `host.navigation.subscribe` | `true` | `false` |
| `host.ui.getState`, `host.ui.subscribe` | `true` | `false` |
| `session.get`, `session.list`, `session.observe` | `true` | `true` |
| `speech.transcribe` | `true` | `false` |
| `tool`, `tool.request` | `true` | `true` |
| `tool.list`, `tool.call` | `false` | `true` |
| `window`, `window.focus`, `window.getState`, `window.onDidChangeState`, `window.update` | `true` | `false` |

While deprecated aliases remain supported, their legacy names continue to return `true` on their owning surface (`agent.agents`, `agent.observe`, `agent.session`, `agent.sessions` on both surfaces; `message.append` on the page; `hostConnector`, `hostConnector.list`, `hostConnector.call` in Node). New code should probe the replacement method path. The deprecated `window.mcode.miniapp.capabilities.has` shell retains its legacy single-table behavior and returns `true` for any name offered on either surface.

## Agent and Session namespaces

For `window.miniapp.agent` (`run`, `reply`, `answer`, `cancel`, `open`, `models`, `list`, `create`) and `window.miniapp.session` (`list`, `get`, `observe`), including events and parameter differences from Node, see the [Agent and Session API reference](https://agent.minimax.io/docs/miniapp/reference/agent-api.md).

## Camera and system notifications

These capabilities are supported from MiniMax Code v3.1.9. They use standard browser APIs, with no new host namespace or capability-detection name. Declare the required items in `permissions.device` (and set `engines.mcode`); users can turn access off in plugin details.

| Declaration | Page operation | Conditions |
| - | - | - |
| `camera` | `navigator.mediaDevices.getUserMedia({ video: true })` | Camera is declared and enabled; the operating system may also require permission |
| `notifications` | `new Notification(...)` | Notifications are declared and enabled; the creating page handles the notification |

A combined audio/video request requires both `microphone` and `camera` to be declared and enabled. Turning a permission off blocks new capture requests; the page must still stop media streams it already holds. Standard capture errors, such as `NotAllowedError`, come from the browser API and do not use host speech-transcription error codes.

A notification click handler can call the window handle's `focus()` while the original page remains alive. Do not rely on it to expand a collapsed file panel. After that page closes or reloads, an old notification cannot reopen it. This API does not provide background notifications after the page closes.

See the [Camera](https://agent.minimax.io/docs/miniapp/authors/client-api.md#camera) and [System notifications](https://agent.minimax.io/docs/miniapp/authors/client-api.md#notifications) guides for examples and limits.
