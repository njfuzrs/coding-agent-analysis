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

# Client API 参考

> 页面侧 window.miniapp 的方法签名、参数、返回值、权限和生命周期。

本页介绍正式版已提供的宿主页面接口，并在对应章节注明版本差异。场景示例见[页面 Client API 指南](https://agent.minimaxi.com/docs/miniapp/authors/client-api.md)，版本支持见[能力与进展](https://agent.minimaxi.com/docs/miniapp/progress.md)。

## 入口与存在性

```typescript theme={null}
const api = window.miniapp;
```

v3.1.20 起，宿主通过 preload 向受管理的 Mini App 主页面注入只读、不可配置的全局属性 `window.miniapp`，不需要安装运行时 SDK，也不需要传插件 ID。普通浏览器、其他网页和较旧宿主可能没有这个对象，调用前先检查是否存在（旧入口 `window.mcode.miniapp` 仍作为兼容别名保留，首次调用方法时在控制台告警一次，见[旧写法兼容与迁移](https://agent.minimaxi.com/docs/miniapp/reference/manifest.md#legacy)）。

> [!WARNING]
>
> `window.miniapp` 是不可配置的全局属性。未加 `type="module"` 的普通 `<script>` 不能在顶层声明同名的 `const miniapp`、`let miniapp`、`class miniapp` 或 `function miniapp`，否则会抛 `SyntaxError` 或 `TypeError`，整段脚本不执行。请改用其他变量名（如 `const api = window.miniapp`），或使用 ES Module 脚本。

v3.1.20 起，下表列出的页面命名空间始终存在。对象存在不代表已经声明或获得权限。每次调用需要权限的方法时，宿主都会核对页面身份、`permissions` 声明和当前权限设置（v3.1.24 及更早版本按包与来源保存权限开关；按当前登录账号保存三态授权 即将发布）。Node 使用另一套 [Node API](https://agent.minimaxi.com/docs/miniapp/reference/node-api.md)。

| 成员 | 页面入口 | 说明 |
| - | - | - |
| `host` | `window.miniapp.host.composer` / `host.ui` / `host.navigation` | 经确认追加输入框草稿（v3.1.20 迁入）、读取宿主偏好、观察导航和打开入口（v3.1.11 起） |
| `files` | `window.miniapp.files.subscribe` | 接收路由到本 Mini App 的本地文件打开事件（v3.1.18 起） |
| `window` | `window.miniapp.window` | 自己的窗口句柄，实验性 |
| `speech` | `window.miniapp.speech.transcribe` | 宿主语音转写 |
| `tool` | `window.miniapp.tool.request` | 提前请求工具授权；页面没有 `list` 或 `call` |
| `agent` | `window.miniapp.agent` | 页面侧 Agent API，运行和管理自有会话，见[完整参考](https://agent.minimaxi.com/docs/miniapp/reference/agent-api.md) |
| `session` | `window.miniapp.session` | v3.1.20 起提供，只读列出、读取和观察用户对话会话，见 [Agent 与 Session API 参考](https://agent.minimaxi.com/docs/miniapp/reference/agent-api.md#session-namespace) |
| `capabilities` | `window.miniapp.capabilities.has` | 同步查询宿主在页面侧实现的接口能力 |

`window.miniapp` 下所有调用失败都以普通对象 `{ code, message }` 拒绝，不再构造 `Error`（`error instanceof Error` 为 `false`）：`code` 是大写错误码，`message` 保留旧版小写字符串，`agent.*` 和 `session.*` 另带 `retryable` 与可选的 `BUSY` `reason`；订阅错误通过 `onError({ code, message })` 通知。详见[页面错误约定](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#client)。

## host

`window.miniapp.host` 提供草稿追加、宿主外观偏好读取和受控导航接口（`ui` 与 `navigation` 从 v3.1.11 起提供，`composer.append` 在 v3.1.20 从 `message.append` 迁入）。旧宿主可能没有该命名空间，调用前先检测 `window.miniapp?.host`。Node 没有 `context.host`。使用场景见 [Host 指南](https://agent.minimaxi.com/docs/miniapp/authors/client-api.md#host)。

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

| 参数 | 类型 | 说明 |
| - | - | - |
| `text` | `string` | 纯文本，最多 100,000 个 UTF-16 码元；保留空格、制表符和换行，HTML 也按文字处理 |

每次调用都会弹出宿主确认框，不支持「记住选择」。空字符串也需要确认，但不改变草稿。用户确认后，宿主保留输入框已有的文字、引用和附件，再追加新文字；Promise 完成只表示草稿已追加，不表示消息已发送或 Agent 已开始运行。

目标始终是页面所在的本地可写会话；目标不可用时，不会改投其他会话、首页草稿或新建会话。此接口不授予会话读取能力，也不能修改已发送的消息。没有页面侧取消参数；用户可在确认框拒绝。`RESULT_UNKNOWN` 表示结果未确认，应先查看输入框再决定是否重试。

错误 `code` 为 `USER_CANCELLED`、`INVALID_ARGUMENTS`、`TEXT_TOO_LARGE`、`NOT_ALLOWED`、`TARGET_UNAVAILABLE`、`RESULT_UNKNOWN`，见[错误码](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#message)。旧名 `window.miniapp.message.append(text)` 仍作为兼容别名保留（`MINIAPP-DEP-005`）。

### ui.getState / ui.subscribe

```typescript theme={null}
interface MiniAppHostUIState {
  readonly theme: 'light' | 'dark';
  readonly language: string;
}
```

| 字段或方法 | 说明 |
| - | - |
| `theme` | 实际生效的明暗主题；跟随系统时也返回解析后的 `light` 或 `dark` |
| `language` | 已生效的界面语言，当前为 `en` 或 `zh-Hans`；保存语言设置不代表已生效，宿主重启后才切换 |
| `getState()` | 无参数，返回当前偏好快照 |
| `subscribe(listener, options?)` | 返回订阅句柄，先发送完整快照，再通知变化 |

两种读取均不需要 `permissions.host` 或 `permissions.session`。页面自行应用样式和翻译；状态不包含账号、定位或其他设置。宿主接口缺失或暂时不可用时，使用 Mini App 自己的默认值。

### navigation.getState / navigation.subscribe

```typescript theme={null}
interface MiniAppHostNavigationState {
  readonly key: string;
  readonly view: 'home' | 'conversation' | 'plugins' | 'schedule' | 'other';
  readonly overlay: { readonly type: 'settings' } | null;
}
```

| 字段或条件 | 说明 |
| - | - |
| `key` | 仅在当前页面、本次授权期间有效的不透明短期标记。宿主实际切换上下文后会变化，A→B→A 也会产生新值；重复读取同一状态保持一致 |
| `view` | 公开页面类型，不是 URL 或会话身份 |
| `overlay` | 设置是否打开，不包含具体设置页签 |
| 权限 | manifest 声明 `permissions.host: ["navigation.read"]`，且用户开启 `host:navigation.read` 开关，见 [Host 导航权限](https://agent.minimaxi.com/docs/miniapp/reference/manifest.md#host-access) |
| 可见性 | 宿主只在页面逻辑可见时发送状态；设置弹层临时覆盖内嵌页面仍算可见 |

`getState()` 无参数；隐藏时以 `NOT_PERMITTED` 拒绝。已授权的订阅可在页面尚未显示时建立，保持暂停，首次可见后给出完整快照。隐藏期间不记录轨迹，恢复时只提供最新状态。

状态不包含会话 ID、URL 或正文，`key` 不能传给 `open()` 或跨插件关联。观察到宿主切换会话，不会改变 Mini App 原本绑定的会话；默认 Agent 调用和 `host.composer.append` 仍使用原目标。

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

| 项目 | 规则 |
| - | - |
| 用户操作 | 调用时必须满足 `navigator.userActivation.isActive`。在点击或键盘回调中直接调用，避免先等待异步工作；该短时激活不保证只允许调用一次 |
| 声明 | 不要求 `permissions.host` 或 `permissions.session`；仍执行目标访问检查，不授予读取正文的权限 |
| 目标 | 只接受上述公开入口；不接受任意路径、URL 或额外字段 |
| `sessionId` | 已知的本地会话 ID，非空、最多 256 个 UTF-16 码元、不含控制字符 |
| `source` | 必须显式为 `local`；cloud、SSH 和远程控制目标不回退本地 |
| `opened` | 目标界面已实际呈现，不表示其中全部数据已加载 |
| `cancelled` | 用户取消离开或保存确认时为 `user_cancelled`；后来的导航或打开请求取代本次请求时为 `superseded` |

打开入口遵守宿主现有的离开和保存保护。不存在与无权访问的会话统一返回 `TARGET_UNAVAILABLE`。打开设置保留底层页面和草稿；真正关闭或切换设置页时才检查设置中的未保存内容。

弹出页面仍关联原宿主窗口，不会随当前聚焦的窗口改变关联；所属窗口销毁后，旧页面的 Host 调用返回 `HOST_UNAVAILABLE`。若导航结束了调用文档，不保证旧 Promise 后续代码执行。宿主等待呈现结果最多 60 秒，超时返回 `RESULT_UNKNOWN`；先核对当前界面，不自动重试有界面副作用的操作。

### 订阅与错误处理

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

`subscribe()` 会先注册监听，再提供初始状态，无需先读取状态再建立订阅。每页最多同时保留 64 个 Host 订阅；用完调用 `dispose()`，页面离开时也会自动清理。监听器抛错只记录到控制台，不结束订阅。

参数无效、建立失败或订阅终止时，通过 `options.onError({ code, message })` 通知（`code` 为大写码，`message` 保留旧版小写串）；未提供 `onError` 时记录到控制台。未声明 `permissions.host` 返回 `NOT_PERMITTED`；用户关闭 `host:navigation.read` 开关返回 `PERMISSION_DENIED` 并结束旧订阅；宿主暂时无法确认权限时返回 `HOST_UNAVAILABLE`。恢复后需要重新订阅，旧订阅不会自动恢复。

Host 的 Promise 使用普通对象 `{ code, message }` 拒绝，不能依赖 `instanceof Error`。各码值及恢复建议见 [Host 错误码](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#host)。新文档启动后自行重新读取或订阅，旧文档的订阅和待完成 Promise 不会延续。

## files.subscribe

MiniMax Code v3.1.18 起提供文件打开订阅接口（v3.1.20 起位于 `window.miniapp.files.subscribe`，兼容 v3.1.18–v3.1.19 可回退 `window.mcode.miniapp.files`），用于接收宿主按 [`fileHandlers`](https://agent.minimaxi.com/docs/miniapp/reference/manifest#file-handlers) 路由给本 Mini App 的本地文件打开请求。调用前可用 `window.miniapp?.files` 或 `window.miniapp?.capabilities?.has('files.subscribe')` 探测。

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

| 字段或参数 | 说明 |
| - | - |
| `handlerId` | 命中的 `fileHandlers[].id` |
| `files` | 单次打开的 1–64 个文件；`path` 为本机绝对路径（不含 `.` / `..` 段），`name` 为文件名，`extension` 为带前导点的小写后缀 |
| `options.onError` | 可选错误回调，接收 `{ code, message }`；省略时，已建立订阅的终止错误会输出到页面控制台，参数非法或 `pagehide` 之后发起的调用静默返回空句柄 |
| 返回值 `{ dispose() }` | 结束当前监听器；全部监听器移除后，后续打开请求重新进入标签待处理队列 |

* 此接口不需要 `permissions` 开关，但只有 manifest 声明了 `fileHandlers` 时宿主才会把对应后缀的文件路由过来。文件路径不会写入页面 URL 或浏览器历史；页面不能直接读本地文件系统，需将 `path` 传给自己的 Node 服务读取。
* **待处理队列与回放**：页面尚未订阅时，宿主按标签最多缓存 16 次打开请求（第 17 次到达时丢弃最早的一条）。当前文档首个监听器注册时，宿主按顺序一次性回放队列；回放到达时已注册的所有监听器都会收到通知，之后再注册的监听器只接收新的打开请求。切换到其他 URL（忽略 `#hash`）、关闭标签或 Mini App 重启会清空队列；同一 URL 刷新保留队列，新文档需重新订阅。
* **已有标签原地投递**：只有新建标签会从 `fileHandlers[].path` 启动；已有同源标签会被选中并置前，直接在当前页面触发回调，不会刷新或跳转路由（即使当前不在该 handler 的路由上）。因此应在应用根部注册 `files.subscribe`，跨应用内路由保持订阅，再用 `handlerId` 切换视图。
* 监听器自身抛错只记录到控制台，不中断订阅。`onError` 的错误 `code` 为 `INVALID_ARGUMENTS`、`HOST_UNAVAILABLE`、`RESULT_UNKNOWN`，见[文件打开订阅错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#files)。

## window

窗口句柄接口仍可能调整，使用前先做特性检测。它只控制调用页面自己的窗口。`id` 是不透明的稳定字符串，不是会话 ID，也不是运行 ID；页面弹出或回到文件面板时不改变。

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

### 状态字段

`getState()` 无参数。`inline` 表示页面在文件面板中，没有 `window` 字段；`window` 表示独立窗口，并返回以下全部字段。

两种状态都可能在顶层返回 `modeChangeReloadsPage`，说明切换模式是否会重建页面，见[页面重建与确认](#window-reload)。

| `window` 字段 | 类型 | 含义 |
| - | - | - |
| `width` / `height` | `number` | 内容区宽高，与更新时使用的尺寸一致 |
| `minWidth` / `minHeight` | `number` | manifest 的最小尺寸；未声明时分别为 480、360 |
| `x` / `y` | `number` | 内容区在屏幕中的坐标，不是外边框坐标 |
| `visible` | `boolean` | 窗口是否可见 |
| `resizable` | `boolean` | 当前窗口是否允许调整尺寸 |
| `frame` | `boolean` | 是否有系统边框 |
| `transparent` | `boolean` | 是否使用透明窗口 |
| `alwaysOnTop` | `boolean` | 是否置顶 |
| `clickThrough` | `boolean` | 是否让鼠标事件穿透 |
| `skipTaskbar` | `boolean` | 是否不在任务栏显示 |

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

成功回复包含完整的 `MiniAppWindowState`。字段均可省略，省略或值为 `undefined` 的字段保持不变；空对象合法。未知字段、错误类型或非有限数值以 `INVALID_ARGUMENTS` 拒绝。v3.1.10 起用户取消切窗确认时，调用成功返回当前状态，`mode` 仍为原值，不能把成功回复当作目标 `mode` 已生效，见[页面重建与确认](#window-reload)。

| 字段或操作 | 规则 |
| - | - |
| `mode` | 只能为 `inline` 或 `window`；即使目标模式相同，也必须在 `navigator.userActivation.isActive` 为 `true` 的用户手势中调用 |
| `width` / `height` | 有限数值，必须大于 0 且不超过 10,000；应用时取整并至少达到窗口最小尺寸。如果 manifest 声明或更新后的窗口不允许调整尺寸，通过程序调整尺寸也会被拒绝 |
| `x` / `y` | 有限数值，范围为 −100,000 到 100,000；应用时取整 |
| `alwaysOnTop: true` / `clickThrough: true` | manifest 的 `surface.window` 必须预先将对应项声明为 `true`；关闭这两项不需要该上限 |
| `visible` | 隐藏本身不关闭页面，脚本、计时器和网络请求继续运行；无用户手势时显示窗口不会主动抢焦点 |
| `frame`、`transparent`、`minWidth`、`minHeight` | 只能在 manifest 声明，运行时 patch 包含这些字段会返回 `NOT_PERMITTED` |
| 内嵌状态 | 目标仍为 `inline` 时，patch 不能带 `mode` 之外的窗口属性，否则返回 `INLINE_MODE` |

更新 `x`、`y`、`width` 或 `height` 时，宿主会检查取整并应用最小尺寸后的最终内容矩形：它与同一显示器工作区在横纵方向都必须至少重叠 40 px；不满足时返回 `NOT_PERMITTED`。仅更新尺寸也会检查这条规则。

同一帧内不带 `mode` 的更新会合并，后写的字段覆盖先写的字段；该帧内的所有调用收到相同结果，或一同被拒绝。带 `mode` 的更新立即发出，避免等待下一帧时失去用户手势。

### focus()

无参数，返回 `Promise<void>`，必须在用户手势中调用。独立窗口会恢复最小化、显示并聚焦；内嵌页面会请求聚焦宿主并选中自己的标签，不应依赖它自动展开已折叠的文件面板。它不会创建新页面，也不允许控制其他 Mini App。

### onDidChangeState(listener)

同步返回 `{ dispose() }`。非函数监听器在 `window.miniapp.window` 上同步抛出 `{ code: 'INVALID_ARGUMENTS', message: 'invalid_request' }`。当前文档仍存活且 `update()` 收到成功回复时，会通知监听器；这不保证 `mode` 已改变，应检查收到的状态。文档存活期间，拖动窗口等外部变化由周期检查发现，不保证每一个中间状态都会触发通知。首次订阅不立即发送初始状态，需要初始值时先调用 `getState()`。

调用 `dispose()` 结束订阅；页面离开时也会清理监听。监听器自身抛错不会中断窗口更新。窗口方法的错误 `code` 为 `INLINE_MODE`、`NOT_PERMITTED`、`BUSY`、`RESULT_UNKNOWN`、`INVALID_ARGUMENTS`；`RESULT_UNKNOWN` 后用 `getState()` 核对状态，见[窗口错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#window)。

### 页面重建与确认

v3.1.9 及以上正式版可在状态中返回 `modeChangeReloadsPage?: boolean`。这是可选字段，应按 `getState()` 的运行时结果判断，不能写进 `update` 的 patch。值为 `true` 时，实际切换 `inline` / `window` 模式会重建页面。使用原生页面移动方式的宿主不返回这个标志，不能把所有窗口切换都视为重载。

重建会保留逻辑窗口 ID 和 Node 服务，但当前文档、JavaScript 内存状态、媒体流、页面订阅和待完成的页面 Promise 不会延续。先保存必要状态，不要把必须执行的工作放在 `await update({ mode })` 后，也不要等待旧文档的 `onDidChangeState` 确认切换完成。目标文档启动后重新调用 `getState()`、恢复已保存的内容并重新订阅。未返回标志也不能保证页面不会因宿主刷新、崩溃等原因结束。

从 v3.1.10 起，需要重建页面的弹出和收回操作，会先在宿主主窗口中提示影响并等待用户确认。关闭独立窗口或按 Cmd/Ctrl+W 也走这条确认流程，等待期间不会先隐藏或销毁原窗口。用户取消时，页面和请求保持不变，原窗口继续保留；`update()` 成功返回当前状态，`mode` 可能仍是原值，不会以 `USER_CANCELLED` 拒绝。用户确认后，旧页面的请求和订阅随页面结束而取消或清理；不会撤销已完成的操作，也不会自动重放请求。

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

| 参数 | 说明 |
| - | - |
| `input.audio` | 一段原始 PCM，至少一个样本，字节数必须为偶数，最多 16,000,000 字节（500 秒）。可传 `Int16Array`、`ArrayBuffer` 或基于普通 `ArrayBuffer` 的 view；不接受共享缓冲区 |
| `input.format` | 必须只包含上述三个字段和值：16 kHz、单声道、有符号 16 位 little-endian PCM。其他采样率、声道或额外 format 字段均拒绝 |
| `options.onPartial` | 可选回调，接收宿主转写期间的阶段文本；最终文本以返回的 `text` 为准。回调抛错会记录到页面控制台，不中断转写 |

需声明 `permissions.device: ["microphone"]` 并保持麦克风开关开启。页面负责采集音频、决定录音何时结束、转换样本并停止所有媒体 track；宿主收到完整录音后才转写，`onPartial` 不是边录边识别的实时字幕。不要直接传 WAV、WebM、Ogg、FLAC、MP3 或 `MediaRecorder` 产物。

同一 Mini App 同时只能有一个转写，另一次返回 `BUSY`。没有页面侧 `signal` 或 `cancel()` 参数；页面结束会中止在途转写，宿主处理时限为 180 秒。关闭麦克风开关会让后续调用以 `PERMISSION_DENIED` 拒绝（未声明则为 `NOT_PERMITTED`），不会强制停止页面已经持有的媒体流。

错误 `code` 为 `INVALID_ARGUMENTS`、`NOT_PERMITTED`、`PERMISSION_DENIED`、`AUDIO_TOO_LARGE`、`BUSY`、`RUNTIME_UNAVAILABLE`、`TRANSCRIPTION_FAILED`、`RESULT_UNKNOWN`，见[语音转写错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#speech)。录音示例见[指南](https://agent.minimaxi.com/docs/miniapp/authors/client-api.md#speech)。

## tool.request

```typescript theme={null}
interface MiniAppToolRequestAPI {
  request(
    names: readonly string[],
  ): Promise<Record<string, 'allow' | 'ask' | 'deny'>>;
}
```

| 参数或返回值 | 说明 |
| - | - |
| `names` | 1–10 个互不重复、非空的运行时工具名，每项最多 1,024 个 UTF-8 字节。必须从 Node 的 `context.tool.list()` 获取，再通过业务接口传给页面，不要自行拼接 |
| 返回值 | 以请求的工具名为键的权限快照；`allow` 可调用，`ask` 仍需确认，`deny` 当前不允许。它不是后续调用的授权凭据 |

先声明 `permissions.tool: ["call"]`，确认 Node 服务正在运行，再在用户手势中直接调用。

* 宿主只在有 `ask` 项时询问，用户只能勾选仍为 `ask` 的工具。已经是 `allow` 或 `deny` 的工具不会出现在弹窗里（后续版本中，用户已拒绝的 Connector 下的工具也一样 即将发布）。本次请求不会改动这些工具的状态。用户未勾选或拒绝时，整个请求不一定会失败，以返回的快照为准。
* 未声明 `permissions.tool` 时会报 `NOT_PERMITTED`。Node 未运行或工具通道不可用时会报 `RUNTIME_UNAVAILABLE`。如果开始调用时 `tool:call` 已关闭（或用户已拒绝工具所属的 Connector 即将发布），相应工具名直接返回 `deny`，不弹窗。如果在解析工具名途中关闭 `tool:call` 开关，调用会报 `PERMISSION_DENIED`。
* 页面没有工具的 `list()`、`call()` 或取消参数。列出和调用工具要用 [Node tool API](https://agent.minimaxi.com/docs/miniapp/reference/node-api.md#tools)，每次调用时宿主仍会检查权限。

> [!NOTE]
>
> 即将发布 后续版本中，用户勾选工具并点击「始终允许」后，宿主只把授权记在当前 Mini App 名下，可在插件详情逐条移除，全局工具权限规则和用户自己的 Agent 都不受影响。当前已发布版本（v3.1.24 及更早）选择「始终允许」仍会写入全局工具权限规则。

错误 `code` 为 `INVALID_ARGUMENTS`、`NOT_PERMITTED`、`PERMISSION_DENIED`、`APPROVAL_REQUIRED`、`RUNTIME_UNAVAILABLE`、`RESULT_UNKNOWN`，见[工具授权错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#tool-request)。页面读取拒绝对象的 `error.code`，不能依赖 Node 端错误附带的 `permissions` 字段。

## capabilities.has

```typescript theme={null}
interface MiniAppHostCapabilities {
  has(name: string): boolean;
}
```

同步返回布尔值，不发起授权或宿主异步调用。未知名称返回 `false`；运行时传入非字符串也返回 `false`。旧宿主可能没有 `capabilities`，使用 `window.miniapp?.capabilities?.has(name)` 或 `context.capabilities?.has(name)` 做检测。

v3.1.20 起，`window.miniapp.capabilities.has` 与 `context.capabilities.has` 各自检查当前宿主在本端提供的方法。页面只对页面方法返回 `true`，查询 `tool.list`、`connector.call` 等 Node 方法会返回 `false`。Node 只对 Node 方法返回 `true`，查询 `window.getState` 等页面方法会返回 `false`。返回 `true` 只表示当前宿主版本在该端提供接口，权限声明和用户授权要另行确认。

| 能力名称 | 页面 `window.miniapp.capabilities.has` | Node `context.capabilities.has` |
| - | - | - |
| `agent.answer` | `true` | `true` |
| `agent.cancel` | `true` | `false` |
| `agent.create` | `true` | `true` |
| `agent.list` | `true` | `true` |
| `agent.models` | `true` | `true` |
| `agent.open` | `true` | `false` |
| `agent.reply` | `true` | `true` |
| `agent.run` | `true` | `true` |
| `connector`、`connector.list`、`connector.call` | `false` | `true` |
| `files.subscribe` | `true` | `false` |
| `host.composer.append` | `true` | `false` |
| `host.navigation.getState`、`host.navigation.open`、`host.navigation.subscribe` | `true` | `false` |
| `host.ui.getState`、`host.ui.subscribe` | `true` | `false` |
| `session.get`、`session.list`、`session.observe` | `true` | `true` |
| `speech.transcribe` | `true` | `false` |
| `tool`、`tool.request` | `true` | `true` |
| `tool.list`、`tool.call` | `false` | `true` |
| `window`、`window.focus`、`window.getState`、`window.onDidChangeState`、`window.update` | `true` | `false` |

兼容期内，已弃用别名在所属端仍返回 `true`（双端的 `agent.agents`、`agent.observe`、`agent.session`、`agent.sessions`；页面的 `message.append`；Node 的 `hostConnector`、`hostConnector.list`、`hostConnector.call`），新代码应直接探测替换后的方法路径。旧外壳 `window.mcode.miniapp.capabilities.has` 保留原有的单表语义，只要任一端支持该名称就返回 `true`。

## Agent 与 Session 命名空间

`window.miniapp.agent`（`run`、`reply`、`answer`、`cancel`、`open`、`models`、`list`、`create`）和 `window.miniapp.session`（`list`、`get`、`observe`）的方法签名、事件及与 Node 的参数差异，统一见 [Agent 与 Session API 参考](https://agent.minimaxi.com/docs/miniapp/reference/agent-api.md)。

## 摄像头与系统通知

这两项从 MiniMax Code v3.1.9 起正式支持，使用标准浏览器 API，不增加宿主命名空间或能力探测名称。使用前在 `permissions.device` 中声明对应项（并在 `engines.mcode` 声明最低版本）；用户可在插件详情关闭权限。

| 声明项 | 页面操作 | 条件 |
| - | - | - |
| `camera` | `navigator.mediaDevices.getUserMedia({ video: true })` | 摄像头已声明且开关开启；操作系统也可能要求授权 |
| `notifications` | `new Notification(...)` | 通知已声明且开关开启；通知由创建它的页面处理 |

同时请求音视频时，`microphone` 和 `camera` 两项都必须声明并开启。用户关闭权限后，新采集请求会被拒绝；页面已经取得的媒体流仍需自行停止。标准采集错误（例如 `NotAllowedError`）由浏览器 API 抛出，不采用宿主语音转写错误码。

通知点击回调可在原页面仍存活时调用窗口句柄的 `focus()`，不应依赖它展开已折叠的文件面板。原页面关闭或重载后，旧通知不能重新打开页面；这里不提供页面关闭后的后台通知能力。

示例与使用限制见[摄像头](https://agent.minimaxi.com/docs/miniapp/authors/client-api.md#camera)和[系统通知](https://agent.minimaxi.com/docs/miniapp/authors/client-api.md#notifications)指南。
