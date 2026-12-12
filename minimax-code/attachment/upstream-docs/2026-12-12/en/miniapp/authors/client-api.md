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

# Page Client API

> The host injects window.miniapp into the Mini App's main page through preload. Check that a method exists before calling it.

No npm SDK, session ID, or plugin ID is needed. Older hosts, ordinary browser tabs, and external browsers don't have this object, so always feature-detect. You can copy `client-api.ts` from the Skill into your project for type checking; don't load it at runtime.

See [Client API reference](https://agent.minimax.io/docs/miniapp/reference/client-api.md) for complete signatures, parameters, return types, and capability names. Agent and user-session methods are in the [Agent and Session API reference](https://agent.minimax.io/docs/miniapp/reference/agent-api.md).

## Feature detection

```javascript theme={null}
const api = window.miniapp;

if (!api?.host?.composer?.append) {
  showHint('This host cannot hand content to the message input.');
}
if (api?.window) {
  // Pop-out window support is available
}
if (api?.agent) {
  // The host provides Agent APIs; calls still require the declaration and user grant
}
```

`window.miniapp` is a read-only, non-configurable global property: in a classic script (`<script>` without `type="module"`), do not declare a top-level `const miniapp`, `let miniapp`, or `function miniapp`; bind it to another variable name such as `const api = window.miniapp`. Rejected async page calls throw a plain object `{ code, message }` (upper-case `code`; `error instanceof Error` is `false`); see the [Error reference](https://agent.minimax.io/docs/miniapp/reference/errors.md#client).

## Host awareness and navigation

Host UI preferences and bounded navigation are available from MiniMax Code v3.1.11 (under `window.miniapp.host` from v3.1.20). Check that the object exists; older hosts and standalone browsers may omit it. This is a page API; Node has no `context.host`.

### Theme and interface language

`host.ui.subscribe()` delivers a full initial state to the callback, followed by changes. `theme` is the effective `light` or `dark` theme, and `language` is the active interface language. The host does not apply styles or translate Mini App content; the page uses its own styles and language resources.

```javascript theme={null}
const host = window.miniapp?.host;
const preferences = host?.ui.subscribe(
  ({ theme, language }) => {
    document.documentElement.dataset.theme = theme;
    document.documentElement.lang = language;
    // Select the Mini App's own translation resources here.
  },
  { onError: ({ code }) => console.warn('Host preferences unavailable:', code) },
);
addEventListener('pagehide', () => preferences?.dispose(), { once: true });
```

For a single read, use `await host.ui.getState()`. Neither form requires `permissions.host`. Use the page's own default theme and language when the API is missing or a call fails.

### Observe navigation changes

With `permissions.host: ["navigation.read"]` declared in the manifest and its switch enabled, `host.navigation.subscribe()` delivers `{ key, view, overlay }`. `view` identifies a public page type, `overlay` indicates whether settings are open, and `key` identifies context changes without being a session ID or URL. See [Host navigation permission](https://agent.minimax.io/docs/miniapp/reference/manifest.md#host-access) for declarations and version requirements.

```javascript theme={null}
const navigation = host?.navigation.subscribe(
  ({ view, overlay }) => renderHostContext(view, overlay?.type === 'settings'),
  { onError: ({ code }) => console.warn('Host navigation subscription ended:', code) },
);
addEventListener('pagehide', () => navigation?.dispose(), { once: true });
```

Navigation observation is delivered only while the page is logically visible. It pauses while hidden and sends only the latest state on return; a hidden page's `getState()` rejects with `NOT_PERMITTED`. Turning the permission off ends the active subscription with `PERMISSION_DENIED`; subscribe again after it is re-enabled. Navigation changes do not rebind the Mini App's original conversation or draft target, or grant access to conversation content.

### Open a destination from user interaction

Call `host.navigation.open()` directly in a click or keyboard callback. Waiting for an async request first may lose transient user activation. Opening a destination requires neither `permissions.host` nor `permissions.session`, but still follows host target checks and leave/save confirmation.

```javascript theme={null}
settingsButton.addEventListener('click', () => {
  const navigation = window.miniapp?.host?.navigation;
  if (!navigation?.open) return;
  void navigation.open({ id: 'settings', section: 'appearance' }).then(
    (result) => {
      if (result.status === 'cancelled') showHint('Opening cancelled.');
    },
    ({ code }) => showHint(`Could not open host destination: ${code}`),
  );
});
```

Targets include home, plugins, scheduled tasks, settings, and a local conversation whose ID is already known. Arbitrary paths and URLs are not accepted. `opened` means the destination interface was presented; refusing confirmation or superseding the request with another navigation returns `cancelled`. If navigation ends the calling page, its Promise continuation may not run. Save required state in advance.

Host methods reject with a plain object `{ code, message }`; subscription failures use `onError`. Do not depend on `instanceof Error`. After `RESULT_UNKNOWN`, inspect the current interface instead of automatically repeating an open. See the [Host API reference](https://agent.minimax.io/docs/miniapp/reference/client-api.md#host) for parameters and lifecycle, and [Host errors](https://agent.minimax.io/docs/miniapp/reference/errors.md#host) for codes.

## host.composer.append(text)

Call it from a button the user clicked (`message.append(text)` remains as a deprecated alias). The host shows its own confirmation dialog with the plugin, the target conversation, and the text. After confirmation, the text is appended to that conversation's message input. The user can edit it and must press Send to start a turn.

```javascript theme={null}
async function handToAgent(text, button, status) {
  const composer = window.miniapp?.host?.composer;
  if (!composer?.append) {
    status.textContent = 'This host cannot add text to the message input.';
    return;
  }
  button.disabled = true;
  try {
    await composer.append(text);
    status.textContent = 'Added to the message input. Review it there and press Send.';
  } catch (error) {
    const code = error && typeof error === 'object' && 'code' in error ? error.code : '';
    if (code === 'USER_CANCELLED') status.textContent = 'Cancelled. Nothing was added.';
    else if (code === 'RESULT_UNKNOWN') status.textContent = 'Check the message input first; the text may already be there.';
    else status.textContent = 'Could not add the text. Check the conversation and try again.';
  } finally {
    button.disabled = false;
  }
}
```

* `text` is plain text, up to 100,000 UTF-16 code units per call. HTML is treated as text; add newlines yourself if you need them.
* Every call needs confirmation. There is no remembered choice and no automatic sending. Multiple calls are confirmed one at a time, in order.
* Existing draft text, references, and attachments are preserved. `host.composer` grants no access to chat history and cannot change sent messages; reading user sessions requires `permissions.session: ["read"]`. See [Read and observe user conversations](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-read).
* On failure, `error.code` is `USER_CANCELLED`, `INVALID_ARGUMENTS`, `TEXT_TOO_LARGE`, `NOT_ALLOWED`, `TARGET_UNAVAILABLE`, or `RESULT_UNKNOWN`. For `RESULT_UNKNOWN`, ask the user to check the message input first; never repeat the append automatically.

Make the destination clear on the button, for example "Ask Agent". A resolved promise only means the text reached the input, not that the Agent has started working.

## miniapp.window

A handle to the Mini App's own window: whether the page sits in the file panel (`inline`) or is popped out (`window`), plus position, size, and a few window flags while popped out. The interface may still change, so always feature-detect first.

```javascript theme={null}
const handle = window.miniapp?.window;
if (handle) {
  const state = await handle.getState(); // { mode: 'inline' } or { mode: 'window', window: {...} }

  // Save required state in advance; call a mode change inside a synchronous user gesture
  popOutButton.onclick = () => handle.update({ mode: 'window', width: 900, height: 650 });

  const subscription = handle.onDidChangeState((next) => render(next.mode));
  addEventListener('pagehide', () => subscription.dispose());
}
```

* In official releases from v3.1.9, `getState()` may return `modeChangeReloadsPage: true`. This means changing between `inline` and `window` rebuilds the page. The logical window ID and Node service survive, but the current document, memory, media streams, subscriptions, and pending Promises do not. Check the runtime result rather than assuming every window transfer reloads the page.
* Save required state before allowing the user to click the transfer button. Waiting for an asynchronous save just before the call can lose the user gesture. Do not put required work after `await update({ mode })` or depend on the old document's listener. Read `getState()`, restore saved content, and subscribe again when the destination page starts.
* From v3.1.10, transfers that rebuild the page require host confirmation, including closing the separate window or pressing Cmd/Ctrl+W to return it. Cancellation preserves the original page and requests, and `update()` resolves with the current state, whose `mode` may differ from the request. Inspect `mode` in a successful reply or state event. See [Page rebuilds and confirmation](https://agent.minimax.io/docs/miniapp/reference/client-api.md#window-reload) for the full rules.
* Changing `mode` or calling `focus()` must come from a user gesture; otherwise it rejects with `NOT_PERMITTED`.
* `frame`, `transparent`, `minWidth`, and `minHeight` can only be declared in the manifest's `surface.window` and can't change at runtime.
* `alwaysOnTop: true` and `clickThrough: true` can be turned on at runtime only if the manifest declares them as `true`.
* Multiple `update` calls in the same frame are merged into one; a patch with `mode` is sent immediately so it keeps the user gesture.
* Error `code` values: `INLINE_MODE`, `NOT_PERMITTED`, `BUSY`, `RESULT_UNKNOWN`, `INVALID_ARGUMENTS`.

### Pop-out window pitfalls

| Setting | Watch out for |
| - | - |
| `frame: false` | Removes the OS title bar and its drag region; provide your own with CSS `-webkit-app-region: drag` |
| `transparent: true` | Only removes the window's own background; the page `body` must be transparent too. The host turns off the native shadow for transparent windows, so draw one with CSS if you need it |
| Window height | The window doesn't grow with content. Use `html, body { height: 100%; overflow: hidden }` and let the main area scroll |
| `clickThrough: true` | Turn it on only for states that should be visible without catching clicks; otherwise nothing in the window, including its own buttons, is clickable |
| `visible: false` | Hiding does not itself end the page; scripts, timers, and network requests keep running |

## miniapp.agent and miniapp.session

Use `window.miniapp.agent` to start and manage the Mini App's own Agent sessions, render tool approvals and questionnaires yourself, or hand a session to the host sidebar with `open` (requires `permissions.agent: ["run"]`). Use `window.miniapp.session` for read-only listing, inspection, and observation of user conversations (requires `permissions.session: ["read"]`). See [Working with the Agent](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-api).

## Receive opened local files

From MiniMax Code v3.1.18, declaring [`fileHandlers`](https://agent.minimax.io/docs/miniapp/reference/manifest#file-handlers) lets a Mini App receive matching local files opened in a conversation or on the home screen, or handed to MiniMax Code from the OS (declare `"engines": { "mcode": ">=3.1.20" }` and use `window.miniapp.files` in new packages). Feature-detect before calling:

```javascript theme={null}
// To support v3.1.18–v3.1.19 hosts as well, read (window.miniapp ?? window.mcode?.miniapp)?.files
const miniAppFiles = window.miniapp?.files;
const subscription = miniAppFiles?.subscribe(
  ({ handlerId, files }) => {
    routeToHandlerView(handlerId);
    for (const file of files) {
      // The page cannot read local disk directly; pass the absolute path to your Node service.
      void loadFileThroughNode(file.path);
    }
  },
  { onError: ({ code }) => console.warn('File open subscription ended:', code) },
);
addEventListener('pagehide', () => subscription?.dispose(), { once: true });
```

* Each event carries `{ handlerId, files }`, where every file provides an absolute `path`, basename `name`, and lower-case dotted `extension`; paths never enter the page URL, so read file contents through your Node service.
* Subscribe at the app root and switch views by `handlerId`; see the [files.subscribe reference](https://agent.minimax.io/docs/miniapp/reference/client-api.md#files) for in-place delivery on existing tabs, pending-queue replay, and error codes.

## Devices and system permissions

Camera and system notifications are supported from MiniMax Code v3.1.9. When declaring `permissions.device` under the v3.1.20 contract, set `"engines": { "mcode": ">=3.1.20" }`; see [Version requirements](https://agent.minimax.io/docs/miniapp/reference/manifest.md#compat).

Device access must be declared in `permissions.device` in `miniapp.json` and left enabled in the plugin detail page's permission panel. Each new request checks the corresponding switch. Turning off microphone access blocks new recording requests and transcriptions; the page must still stop audio streams it already holds. Unavailable system permissions, such as location and screen capture, are denied by default.

### Microphone and speech-to-text

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "device": ["microphone"]
  }
}
```

Record on the page with `navigator.mediaDevices.getUserMedia({ audio: true })`, then call `window.miniapp.speech.transcribe` after recording ends. The host only transcribes. The page decides when to stop, shows its own recording indicator, and stops every track in the audio stream.

```javascript theme={null}
// audio must already contain 16 kHz, mono, s16 little-endian PCM samples.
async function transcribeRecordedAudio(audio) {
  const speech = window.miniapp?.speech;
  if (!speech) throw new Error('speech_unavailable');
  return speech.transcribe({
    audio,
    format: { sampleRate: 16000, channelCount: 1, sampleFormat: 's16' },
  }); // Promise<{ text }>
}
```

* `audio` accepts an `Int16Array`, `ArrayBuffer`, or view with at least one sample and no more than 16,000,000 bytes (500 seconds). Convert recorded audio to the PCM format above first; never pass `MediaRecorder` output or a WAV, WebM, Ogg, FLAC, or MP3 file directly.
* An optional second argument, `{ onPartial: (text) => ... }`, receives transcript updates while the host processes the audio. These are not live captions during recording.
* Only one transcription per Mini App can run at a time; another call rejects with `BUSY`. An undeclared grant rejects with `NOT_PERMITTED` and a switched-off grant rejects with `PERMISSION_DENIED`; a signed-out host or disabled speech recognition rejects with `RUNTIME_UNAVAILABLE`. Closing or reloading the page ends a pending transcription.

### Camera

Declare `permissions.device: ["camera"]` in the manifest and enable the corresponding permission. The page then obtains camera video through the standard Web API:

```javascript theme={null}
async function startCamera(video) {
  const stream = await navigator.mediaDevices.getUserMedia({ video: true });
  video.srcObject = stream;
  return () => {
    stream.getTracks().forEach((track) => track.stop());
    video.srcObject = null;
  };
}
```

The page must show capture status and call the returned stop function when the user finishes recording or previewing. On first use, the operating system may ask whether to allow camera access for the host application. A combined audio/video request requires both `microphone` and `camera` to be declared and enabled; if either is off, the entire request fails with `NotAllowedError`. Turning off camera permission blocks new requests; the page must still stop video streams it already holds.

### System notifications

Declare `permissions.device: ["notifications"]` in the manifest and enable the corresponding permission. The page sends notifications with the standard `Notification` API under the host application's identity. Use `Notification.permission` to check the current notification permission. `requestPermission()` does not show a separate host confirmation dialog; access still depends on the declaration and permission switch.

```javascript theme={null}
const notice = new Notification('Done', { body: 'Return to the Mini App to see the results.' });
notice.addEventListener('click', () => {
  const handle = window.miniapp?.window;
  if (handle) void handle.focus().catch(() => {});
});
```

A notification click handler can request `focus()` while the page that created it is still alive. A separate window is restored and focused; an inline page requests host focus and selection of its own tab. Do not rely on this action to expand a collapsed file panel. After the creating page closes or reloads, an old notification cannot reopen it or open another page. This API does not provide background notifications after the page closes.

## Page conventions

* Use relative or same-origin URLs, with business APIs served by the Node service. Credentials, Connector clients, and host transport never enter the page.
* Use semantic HTML: landmarks, headings, tables, forms, `role="status"`, and so on. That is how the Agent understands the page when it checks it in the browser.
* Keep third-party scripts out of the main document. Code there, including a same-origin iframe that can reach its parent, shares the page's trust.
* Don't load remote resources: use local files or inline SVG for fonts, icons, and images, never a remote CDN. Pages then work offline, and third-party scripts have less chance to reach local services under the page's identity.
* Without a specific style request, follow the MiniMax Code visual baseline in the Skill.
