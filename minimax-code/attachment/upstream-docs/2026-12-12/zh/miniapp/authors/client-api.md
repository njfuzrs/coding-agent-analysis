---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://agent.minimaxi.com/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://agent.minimaxi.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 页面 Client API

> 宿主通过 preload 向 Mini App 主页面注入 window.miniapp。调用之前先确认方法存在。

不需要安装 npm SDK，也不需要传会话 ID 或插件 ID。旧版宿主、普通浏览器标签和外部浏览器里都没有这个对象，所以每次都要做特性检测。可以把 Skill 提供的 `client-api.ts` 复制到项目中做类型检查，不要在运行时引入它。

完整的方法签名、参数、返回类型与能力名称见 [Client API 参考](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md)；Agent 与用户会话接口见 [Agent 与 Session API 参考](https://agent.minimaxi.com/docs/miniapp/reference/agent-api.md)。

## 特性检测

```javascript theme={null}
const api = window.miniapp;

if (!api?.host?.composer?.append) {
  showHint('当前宿主不支持把内容交给输入框');
}
if (api?.window) {
  // 弹出窗口能力可用
}
if (api?.agent) {
  // 宿主提供 Agent 接口，调用仍需对应声明和用户授权
}
```

`window.miniapp` 是只读、不可配置的全局属性：未加 `type="module"` 的普通 `<script>` 不要在顶层声明同名的 `const miniapp` / `let miniapp` / `function miniapp`，改用其他局部变量名（如 `const api = window.miniapp`）。页面异步调用失败时抛出普通对象 `{ code, message }`（大写 `code`，`error instanceof Error` 为 `false`），见[错误码参考](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#client)。

## 感知宿主与打开入口

MiniMax Code v3.1.11 起提供宿主偏好与导航能力（v3.1.20 起位于 `window.miniapp.host`）。调用前先检查对象是否存在；旧宿主和独立浏览器可能没有它。此接口只提供给页面，Node 没有 `context.host`。

### 主题与界面语言

`host.ui.subscribe()` 会先把完整状态传给回调，之后再通知变化。`theme` 为实际生效的 `light` 或 `dark`，`language` 为已生效的界面语言。宿主不会替 Mini App 应用样式或翻译内容，页面需使用自己的样式和语言资源。

```javascript theme={null}
const host = window.miniapp?.host;
const preferences = host?.ui.subscribe(
  ({ theme, language }) => {
    document.documentElement.dataset.theme = theme;
    document.documentElement.lang = language;
    // 在这里切换 Mini App 自己的翻译资源。
  },
  { onError: ({ code }) => console.warn('无法读取宿主偏好：', code) },
);
addEventListener('pagehide', () => preferences?.dispose(), { once: true });
```

只需读取一次时，用 `await host.ui.getState()`。这两种读取都不需要 `permissions.host`；接口缺失或调用失败时，页面使用自己的默认主题和语言。

### 观察导航变化

在 manifest 声明 `permissions.host: ["navigation.read"]` 并保持对应开关开启后，用 `host.navigation.subscribe()` 接收 `{ key, view, overlay }`。`view` 表示公开页面类型，`overlay` 表示设置是否打开；`key` 只用于识别上下文变化，不是会话 ID 或 URL。声明和版本要求见 [Host 导航权限](https://agent.minimaxi.com/docs/miniapp/reference/manifest.md#host-access)。

```javascript theme={null}
const navigation = host?.navigation.subscribe(
  ({ view, overlay }) => renderHostContext(view, overlay?.type === 'settings'),
  { onError: ({ code }) => console.warn('宿主导航订阅已结束：', code) },
);
addEventListener('pagehide', () => navigation?.dispose(), { once: true });
```

宿主只在页面逻辑可见时发送导航状态。页面隐藏期间暂停发送，恢复时只给最新状态；隐藏时调用 `getState()` 会以 `NOT_PERMITTED` 拒绝。用户关闭权限后，原有订阅以 `PERMISSION_DENIED` 结束，重新开启后需重新订阅。导航变化不会改变 Mini App 原本绑定的会话或草稿追加目标，也不授予读取会话正文的能力。

### 从用户操作打开入口

在点击或键盘操作回调中直接调用 `host.navigation.open()`，不要先等待异步请求，以免失去短时用户激活。打开入口不需要 `permissions.host` 或 `permissions.session`，但仍会经过宿主的目标检查和离开、保存确认。

```javascript theme={null}
settingsButton.addEventListener('click', () => {
  const navigation = window.miniapp?.host?.navigation;
  if (!navigation?.open) return;
  void navigation.open({ id: 'settings', section: 'appearance' }).then(
    (result) => {
      if (result.status === 'cancelled') showHint('已取消打开。');
    },
    ({ code }) => showHint(`无法打开宿主入口：${code}`),
  );
});
```

支持首页、插件、定时任务、设置，以及已知 ID 的本地会话；不接受任意路径或 URL。`opened` 表示目标界面已呈现；用户取消确认或其他导航取代请求时，返回 `cancelled`。若导航结束了调用页面，不保证旧 Promise 后续代码执行，必要状态应提前保存。

Host 方法调用失败时，Promise 以普通对象 `{ code, message }` 拒绝；订阅错误通过 `onError` 通知。不要依赖 `instanceof Error`；`RESULT_UNKNOWN` 后先核对当前界面，不自动重试打开操作。完整参数和生命周期见 [Host API 参考](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#host)，码值见 [Host 错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#host)。

## host.composer.append(text)

在用户点击按钮的处理函数中调用（旧名 `message.append(text)` 仍作为兼容别名保留）。宿主会弹出确认框，显示插件、目标会话和文字；用户确认后，文字追加到该会话的输入框。用户可以继续编辑，亲自点击发送后才会开始一轮对话。

```javascript theme={null}
async function handToAgent(text, button, status) {
  const composer = window.miniapp?.host?.composer;
  if (!composer?.append) {
    status.textContent = '当前宿主不支持把内容交给输入框。';
    return;
  }
  button.disabled = true;
  try {
    await composer.append(text);
    status.textContent = '已放进输入框，确认后请自己按发送。';
  } catch (error) {
    const code = error && typeof error === 'object' && 'code' in error ? error.code : '';
    if (code === 'USER_CANCELLED') status.textContent = '已取消，没有添加任何内容。';
    else if (code === 'RESULT_UNKNOWN') status.textContent = '先看一下输入框，内容可能已经加进去了。';
    else status.textContent = '没能添加，检查会话后再试。';
  } finally {
    button.disabled = false;
  }
}
```

* `text` 是纯文本，单次最多 100,000 个 UTF-16 码元。HTML 也按文字处理；换行需包含在文字中。
* 每次调用都要确认，不支持「记住选择」，也不会自动发送。多次调用按顺序逐个确认。
* 输入框里已有的文字、引用和附件都会保留。`host.composer` 不授予读取聊天记录的能力，也不能改已发送的消息；读取用户会话需要另行声明 `permissions.session: ["read"]`，见[读取和观察用户会话](https://agent.minimaxi.com/docs/miniapp/authors/agent.md#agent-read)。
* 失败时 `error.code` 是 `USER_CANCELLED`、`INVALID_ARGUMENTS`、`TEXT_TOO_LARGE`、`NOT_ALLOWED`、`TARGET_UNAVAILABLE` 或 `RESULT_UNKNOWN`。遇到 `RESULT_UNKNOWN` 时，提醒用户先看一下输入框，不要自动重发。

按钮上应写清楚去向，比如「交给 Agent」。Promise 成功只代表文字进了输入框，不代表 Agent 已经开始工作。

## miniapp.window

这个句柄用于查看和调整 Mini App 自己的窗口，包括页面是在文件面板里（`inline`），还是弹出为独立窗口（`window`），以及弹出时的位置、尺寸和窗口属性。接口定义仍可能调整，使用前务必先做特性检测。

```javascript theme={null}
const handle = window.miniapp?.window;
if (handle) {
  const state = await handle.getState(); // { mode: 'inline' } 或 { mode: 'window', window: {...} }

  // 必要状态应提前保存；切换 mode 必须在同步的点击等用户手势里调用
  popOutButton.onclick = () => handle.update({ mode: 'window', width: 900, height: 650 });

  const subscription = handle.onDidChangeState((next) => render(next.mode));
  addEventListener('pagehide', () => subscription.dispose());
}
```

* v3.1.9 及以上正式版的 `getState()` 可返回 `modeChangeReloadsPage: true`。这表示切换 `inline` / `window` 会重建页面，逻辑窗口 ID 和 Node 服务保留，但当前文档、内存状态、媒体流、订阅和待完成的 Promise 不会延续。按运行时结果判断，不能假定所有切窗都会重载。
* 必要状态应先保存，再让用户点击切换；不要在调用前等待异步保存而丢掉用户手势，也不要把必要工作放在 `await update({ mode })` 后或依赖旧文档的监听器。目标页面启动后读取 `getState()`，恢复已保存内容并重新订阅。
* v3.1.10 起，需要重建页面的切窗会先由宿主确认，包括关闭独立窗口或按 Cmd/Ctrl+W 收回。用户取消时保留原页面和请求，`update()` 成功返回当前状态，`mode` 不一定等于请求值；收到成功回复或状态事件都应检查其中的 `mode`。完整规则见[页面重建与确认](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#window-reload)。
* 切换 `mode` 或调用 `focus()` 必须来自用户手势，否则直接以 `NOT_PERMITTED` 拒绝。
* `frame`、`transparent`、`minWidth`、`minHeight` 只能在 manifest 的 `surface.window` 里声明，运行时不能改。
* `alwaysOnTop: true` 和 `clickThrough: true` 只有 manifest 里声明为 `true`，运行时才能打开。
* 同一帧内的多次 `update` 会合并成一次；带 `mode` 的会立即发出，以免丢掉用户手势。
* 错误 `code`：`INLINE_MODE`、`NOT_PERMITTED`、`BUSY`、`RESULT_UNKNOWN`、`INVALID_ARGUMENTS`。

### 弹出窗口的常见坑

| 设置 | 要注意 |
| - | - |
| `frame: false` | 去掉了系统标题栏和拖动区域，要用 CSS `-webkit-app-region: drag` 自己提供拖动区域 |
| `transparent: true` | 只去掉窗口自身的背景，页面的 `body` 背景也要设成透明。宿主已关闭透明窗口的系统阴影，需要阴影就用 CSS 画 |
| 窗口高度 | 窗口不随内容长高。用 `html, body { height: 100%; overflow: hidden }`，让正文区域自己滚动 |
| `clickThrough: true` | 只在需要「看得见但不拦点击」时打开，否则整个窗口，包括自己的按钮，都无法点击 |
| `visible: false` | 隐藏本身不结束页面，脚本、定时器和网络请求继续运行 |

## miniapp.agent 与 miniapp.session

页面可通过 `window.miniapp.agent` 发起和管理自己的 Agent 会话，自己渲染工具审批和问卷，或者用 `open` 把会话交给宿主侧栏（需声明 `permissions.agent: ["run"]`）；通过 `window.miniapp.session` 只读列出、读取和观察用户的对话会话（需声明 `permissions.session: ["read"]`）。见[与 Agent 双向协作](https://agent.minimaxi.com/docs/miniapp/authors/agent.md#agent-api)。

## 接收打开的本地文件

MiniMax Code v3.1.18 起支持声明 [`fileHandlers`](https://agent.minimaxi.com/docs/miniapp/reference/manifest#file-handlers)，在会话、首页中打开，或通过系统用 MiniMax Code 打开匹配后缀的本地文件时，把文件路径传给页面（新包声明 `"engines": { "mcode": ">=3.1.20" }` 并使用 `window.miniapp.files`）。调用前先做特性检测：

```javascript theme={null}
// 兼容 v3.1.18–v3.1.19 宿主时可用 (window.miniapp ?? window.mcode?.miniapp)?.files
const miniAppFiles = window.miniapp?.files;
const subscription = miniAppFiles?.subscribe(
  ({ handlerId, files }) => {
    routeToHandlerView(handlerId);
    for (const file of files) {
      // 页面不能直接读本地磁盘，把绝对路径传给自己的 Node 服务读取
      void loadFileThroughNode(file.path);
    }
  },
  { onError: ({ code }) => console.warn('文件打开订阅已结束：', code) },
);
addEventListener('pagehide', () => subscription?.dispose(), { once: true });
```

* 回调接收 `{ handlerId, files }`，每项含绝对路径 `path`、文件名 `name` 和带点小写扩展名 `extension`；路径不会进入页面 URL，内容通过自己的 Node 服务读取。
* 在应用根部注册订阅并按 `handlerId` 切换视图；已有标签原地投递、待处理队列与错误码见 [files.subscribe 参考](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#files)。

## 设备与系统权限

摄像头和系统通知从 MiniMax Code v3.1.9 起支持。使用 v3.1.20 的 `permissions.device` 写法时，同时设置 `"engines": { "mcode": ">=3.1.20" }`，见[版本要求](https://agent.minimaxi.com/docs/miniapp/reference/manifest.md#compat)。

设备访问需要在 `miniapp.json` 的 `permissions.device` 中声明，并在插件详情的权限面板中保持对应开关开启。每次新请求都会检查对应开关；关闭麦克风后，新的录音请求和转写会被拒绝，页面已经持有的音频流仍需自行停止。定位、屏幕捕获等未开放的系统权限默认拒绝。

### 麦克风与语音转写

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "device": ["microphone"]
  }
}
```

页面用 `navigator.mediaDevices.getUserMedia({ audio: true })` 录音，录完后调用 `window.miniapp.speech.transcribe`。宿主只负责转写，页面自己决定录音何时结束，并负责显示录音状态、停止音频流的所有 track。

```javascript theme={null}
// audio 必须已经是 16 kHz、单声道、s16 little-endian PCM 样本。
async function transcribeRecordedAudio(audio) {
  const speech = window.miniapp?.speech;
  if (!speech) throw new Error('speech_unavailable');
  return speech.transcribe({
    audio,
    format: { sampleRate: 16000, channelCount: 1, sampleFormat: 's16' },
  }); // Promise<{ text }>
}
```

* `audio` 接受 `Int16Array`、`ArrayBuffer` 或其 view，至少一个样本，最多 16,000,000 字节（500 秒）。录音需先转成上述 PCM 格式；不要直接传 `MediaRecorder` 产物或 WAV、WebM、Ogg、FLAC、MP3 文件。
* 可传第二个参数 `{ onPartial: (text) => ... }` 接收宿主处理期间的阶段文本；它不是录音过程中的实时字幕。
* 同一 Mini App 同时只能有一个转写，第二个返回 `BUSY`。未声明返回 `NOT_PERMITTED`，用户关闭开关返回 `PERMISSION_DENIED`；宿主未登录或语音识别关闭返回 `RUNTIME_UNAVAILABLE`。页面关闭或重载会结束在途转写。

### 摄像头

在 manifest 中声明 `permissions.device: ["camera"]` 并开启对应权限后，页面通过标准 Web API 获取摄像头画面：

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

页面需显示采集状态，并在用户结束拍摄或预览时调用返回的停止函数。首次使用时，操作系统可能询问是否允许宿主应用访问摄像头。同时请求音视频时，需要声明并开启 `microphone` 和 `camera` 两项；任一项关闭，整个请求都会以 `NotAllowedError` 失败。用户关闭摄像头权限后，新的请求会被拒绝，页面已经取得的视频流仍需自行停止。

### 系统通知

在 manifest 中声明 `permissions.device: ["notifications"]` 并开启对应权限后，页面使用标准 `Notification` API 发送通知，通知以宿主应用的身份显示。页面可用 `Notification.permission` 检查当前通知权限；`requestPermission()` 不会单独弹出宿主确认框，授权仍以声明和权限开关为准。

```javascript theme={null}
const notice = new Notification('处理完成', { body: '返回 Mini App 查看结果。' });
notice.addEventListener('click', () => {
  const handle = window.miniapp?.window;
  if (handle) void handle.focus().catch(() => {});
});
```

通知点击回调可在创建通知的页面仍存活时请求 `focus()`。独立窗口会恢复并聚焦；内嵌页会请求聚焦宿主并选中自己的标签，不应依赖此操作自动展开已折叠的文件面板。创建通知的页面关闭或重载后，旧通知不能重新打开页面，也不能打开其他页面。这里不提供页面关闭后的后台通知能力。

## 写页面的约定

* 请求用相对路径或同源 URL，业务接口由 Node 服务提供。页面不接触凭证、Connector 客户端和宿主传输。
* 用语义化 HTML：landmark、heading、table、form、`role="status"` 等。Agent 用浏览器验收时，靠这些读懂页面。
* 不要把第三方脚本放进主文档。主文档里的代码，以及能访问父页面的同源 iframe，都与页面具有相同的信任级别。
* 不加载远程资源：字体、图标和图片用本地文件或内联 SVG，不用远程 CDN。这样离线也能用，也减少第三方脚本借页面身份访问本机服务的风险。
* 没有特别的风格要求时，视觉以 Skill 里的 MiniMax Code 视觉基线为准。
