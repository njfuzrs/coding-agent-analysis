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

# miniapp.json 字段

> Mini App 声明的全部字段。未知字段一律拒绝。

## 顶层字段

| 字段 | 类型 | 说明 |
| - | - | - |
| `schemaVersion` | `1` | 固定为 1 |
| `artifacts.client` | `string[]` | 必填。页面载荷根目录，非空、不重复，位于 `miniapp/` 下 |
| `artifacts.node` | `string[]` | 必填。Node 载荷根目录，可以和 `client` 重叠 |
| `runtime.kind` | `"process"` | 固定为 `process` |
| `runtime.entry` | `string` | Node 入口，`.js` / `.mjs` / `.cjs`，必须在 Node 载荷内 |
| `runtime.lifecycle` | `"on-demand"` | 可省略。只支持按需启动；旧的 `background` 按 `on-demand` 处理 |
| `surface.path` | `string` | 页面入口路由，以 `/` 开头，不带 origin、query、fragment 和反斜杠 |
| `surface.window` | `object` | 可选。弹出成独立窗口时的属性，见[下表](https://agent.minimaxi.com/docs/miniapp/reference/manifest.md#window) |
| `mcpEndpoints` | `{ server, path }[]` | 托管 MCP。`server` 必须是 `plugin.json` 已声明的 MCP 服务器；没有就写空数组 |
| `permissions` | `object` | 可选。v3.1.20 起的权限声明，按 `agent`、`session`、`tool`、`device`、`host`、`connector` 六个可选数组声明所需能力，见[能力声明与授权](#permissions)；旧的 `*Access` 字段仍兼容读取，见[旧写法兼容与迁移](#legacy) |
| `agentConcurrency` | `integer` | 可选，1–32，默认 4。同时运行的 Agent 回合数；没有 Agent 运行授权时不生效 |
| `fileHandlers` | `{ id, path, extensions }[]` | 可选。v3.1.18 起声明可由本 Mini App 打开的本地文件后缀与入口路由，见[本地文件路由](#file-handlers) |
| `engines.mcode` | `string` | 可选。所需的最低 MiniMax Code 版本，仅接受 `>=MAJOR.MINOR.PATCH`，见[版本要求](https://agent.minimaxi.com/docs/miniapp/reference/manifest.md#compat) |

## 能力声明与授权

v3.1.20 起，Mini App 用 `permissions` 声明需要用户授权的能力。六个分组都可省略，组名对应开放的接口命名空间。只声明实际用到的项。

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

| 分组 | 允许的项 | 授予的能力 | 权限 ID |
| - | - | - | - |
| `agent` | `"run"` | 通过 `window.miniapp.agent` / `context.agent` 发起与管理 Mini App 自己的 Agent 会话 | `agent:run` |
| `session` | `"read"` | 通过 `window.miniapp.session` / `context.session` 列出、读取和观察用户的对话会话 | `session:read` |
| `tool` | `"call"` | 通过 `context.tool`（及页面 `window.miniapp.tool.request`）按用户的全局工具权限规则调用已挂载的 MCP 工具和 Connector（单应用工具授权 即将发布） | `tool:call` |
| `device` | `"microphone"`、`"camera"`、`"notifications"` | 页面录音与 `speech.transcribe`、摄像头采集、发送系统通知，见[设备权限](#devices) | `device:<item>` |
| `host` | `"navigation.read"` | 页面可见时读取和订阅宿主公开导航状态，见 [Host 导航权限](#host-access) | `host:navigation.read` |
| `connector` | 小写字母、数字、`_`、`-` 组成的 provider ID | 通过 `context.connector` 调用该第三方服务 | `connector:<provider>` |

* 未知分组、未知项、重复项或重复 provider 会以 `MINIAPP_PERMISSIONS_INVALID` 拒绝整包。
* 同一个 manifest 只用一套写法：`permissions` 与任一旧 `*Access` 字段并存会以 `MINIAPP_PERMISSIONS_INVALID` 拒绝，避免半迁移状态。
* `agent: ["run"]` 与 `session: ["read"]` 互不包含：前者可读写和观察本 Mini App 自己的会话，后者只读访问和观察用户的聊天会话（`observe({ all: true })` 始终需要 `session: ["read"]`）。

页面和 Node 的各命名空间始终存在。调用需要授权的方法时，宿主会检查 manifest 声明和当前授权状态，修改授权无需重启 Mini App。当前已发布版本（v3.1.24 及更早）中，已声明且未关闭的权限默认开启，不弹首次提示，工具审批选择「始终允许」写入全局工具规则；即将发布 后续版本将提供按登录账号保存的三态授权、首次使用页面遮罩询问（及 `APPROVAL_REQUIRED`）和单应用工具授权：

| 权限状态 | Node（`context.*`） | 页面（`window.miniapp`） |
| - | - | - |
| 未声明 | 拒绝为 `NOT_PERMITTED` | 以 `{ code: 'NOT_PERMITTED', message: 'not_permitted' }` 拒绝（含未声明 `permissions.tool` 时的 `tool.request()`） |
| 尚未选择 即将发布 | 需等待的方法在有非休眠页面期间等待用户选择，无法询问时拒绝为 `APPROVAL_REQUIRED`（未派发）；目录类方法与 `agent.reply()` 不等待 | 需等待的方法在页面打开期间等待用户选择；无法询问时以 `{ code: 'APPROVAL_REQUIRED', message: 'approval_required' }` 拒绝，页面自身关闭或离开时按 `CANCELLED` 取消 |
| 已关闭或已拒绝 | 拒绝为 `PERMISSION_DENIED`；`connector.list()` 省略已关闭或已拒绝项，`tool.list()` / `request()` 对受限工具返回 `deny`（按已拒绝 Connector 过滤工具 即将发布） | 以 `{ code: 'PERMISSION_DENIED', message: 'permission_denied' }` 拒绝；`tool:call` 关闭（或所属 Connector 被拒绝 即将发布）时 `tool.request()` 返回 `deny` |
| 已授权 | 正常执行（`context.tool` 按用户全局工具规则判定；结合本应用工具授权 即将发布） | 正常执行（`tool.request()` 按用户全局工具规则询问；结合本应用工具授权 即将发布） |

即将发布 在按登录账号保存的三态授权中（v3.1.24 及更早版本按包与来源保存权限开关，默认开启且不弹首次提示），`agent:run`、`session:read`、`connector:<provider>` 初始状态均为尚未选择：

* `agent.run`、`agent.answer`、`agent.create`、页面 `agent.open`、`session.list()`、`session.get(id)`、聊天标签页内的页面无参 `session.get()`、`session.observe()`，以及 Node `connector.call()` 都会在 Mini App 有非休眠页面时等待用户选择。Node 调用时，隐藏或正在打开的标签页也算。没有非休眠页面，或每个 Mini App 的 16 个授权等待名额已满时，宿主不派发请求，直接报 `APPROVAL_REQUIRED`。页面与 Node 共用这 16 个名额。等待期间切换登录账号或旧后台进程退役，也会报同一个错误。Node 等待时，最后一个非休眠页面关闭或休眠同样会触发这个错误。发起调用的页面关闭、休眠、刷新或导航离开时，该页面的调用按 `CANCELLED` 结束。
* `agent.models()`、`agent.list()`（`agents()`）、`agent.reply()`、聊天标签页外的页面无参 `session.get()`，以及 Node `connector.list()` 都不等待。Connector 清单包含已声明但尚未选择的 provider，只省略用户已拒绝的 provider。
* 首次调用需要等待的方法时，等待本身没有超时，也不计入 Node 30 秒或页面 60 秒的请求超时。用户查看页面时，宿主逐项询问「本次允许」「始终允许」或「拒绝」。宿主没有预申请 API，调用方也不用自己写等待逻辑。
* 「本次允许」只保存在内存里。应用停止、整应用休眠、卸载、意外退出，或本地自动重新发布停掉旧后台而新进程未启动时，授权会清空，回到尚未选择。切换登录账号也会清空。重新发布或更新时，如果沿用后台进程，或在同一轮更新或重启中直接换到新进程，授权会保留。
* 如果升级前已在插件详情关闭某个开关，只要包来源不变，所有账号都会继续按拒绝处理，直到用户在插件详情修改。

`tool:call` 不使用首次授权遮罩，每次调用都由宿主按工具规则决定是否弹出确认框。如果 `tool:call` 总开关已关闭（或用户已在当前 Mini App 拒绝工具所属的 Connector 即将发布），`tool.call()` 会报 `PERMISSION_DENIED`，`tool.list()` 和两端的 `tool.request()` 都会直接为相应工具返回 `deny`，不弹窗。

`device:*` 与 `host:navigation.read` 用开关管理，默认开启。摄像头和系统通知使用标准浏览器 API，不抛宿主错误码；未声明权限或开关已关闭时，`getUserMedia` 抛 `NotAllowedError`，`Notification.permission` 为 `denied`。

> [!WARNING]
>
> * `NOT_PERMITTED` 表示作者可以修正的问题，例如未在 manifest 声明权限、无关联聊天时调用 `agent.open`、缺少用户手势、窗口位置或尺寸越界、页面不可见，或达到订阅上限。
> * `PERMISSION_DENIED` 表示用户拒绝或关闭了已声明的权限。请在界面提示用户可以到插件详情修改。
> * `APPROVAL_REQUIRED`（页面 `message: 'approval_required'`）：在页面 `tool.request()` 中表示有工具需要确认但当前无法显示宿主审批框（Node 工具接口对应 `TOOL_APPROVAL_REQUIRED`）；即将发布 在 Agent、Session 与 Connector 调用中，表示用户尚未选择授权且宿主现在无法询问（请求未派发，宿主也不会记住这次调用；请等到有页面打开时再调用，不要在循环里自动重试，用户在页面上选择「始终允许」后后台即可无页面独立运行）。见[安全模型](https://agent.minimaxi.com/docs/miniapp/host/security.md#permissions)。

## Host 导航权限

公开导航观察从 MiniMax Code v3.1.11 起提供，在 `permissions.host` 中只接受 `"navigation.read"`：

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "host": ["navigation.read"]
  }
}
```

| 声明 | 作用 |
| - | - |
| 缺省或 `[]` | 不允许观察宿主导航 |
| `["navigation.read"]` | 提供独立的 `host:navigation.read` 权限开关，允许页面读取和订阅公开导航状态 |

状态只包含公开页面类型、设置是否打开，以及不含会话身份的上下文标记，不包含会话 ID、URL 或正文。宿主只在页面逻辑可见时发送状态；隐藏时单次读取以 `NOT_PERMITTED` 拒绝，恢复后只提供最新状态，不补发隐藏期间的变化。用户关闭开关后，旧订阅以 `PERMISSION_DENIED` 结束，重新开启后需重新订阅。

读取主题和已生效的界面语言，以及用户操作后打开已知宿主入口，都不需要 `permissions.host` 或 `permissions.session`。不要为这些操作多申请权限。方法签名见 [Host API](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#host)。

在 v3.1.20 之前的宿主上兼容时，使用旧写法 `"engines": { "mcode": ">=3.1.11" }` 与 `"hostAccess": ["navigation.read"]`（非法值返回 `MINIAPP_HOST_ACCESS_INVALID`）。特性检测不能绕过清单校验，见[版本要求](#compat)。

## 设备权限

v3.1.6 支持 `microphone`；`camera` 和 `notifications` 从 v3.1.9 起正式提供。

| `permissions.device` 项 | 允许的页面操作 |
| - | - |
| `microphone` | `getUserMedia({ audio: true })` 录音，以及宿主的 `speech.transcribe` 转写 |
| `camera` | `getUserMedia({ video: true })` 获取摄像头画面 |
| `notifications` | `new Notification(...)` 发送系统通知 |

声明后还需开启对应的权限开关；同时请求音视频需要声明并开启 `microphone` 和 `camera` 两项。定位、剪贴板读取、屏幕捕获等未开放的页面系统权限仍被拒绝。用法见[页面设备 API](https://agent.minimaxi.com/docs/miniapp/authors/client-api.md#devices)。

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "device": ["camera", "notifications"]
  }
}
```

摄像头和通知没有独立的 capability 名称；接口探测也不能代替权限声明和用户开关。需兼容 v3.1.9–v3.1.19 宿主时，改用旧字段 `"deviceAccess": ["camera", "notifications"]` 与 `"engines": { "mcode": ">=3.1.9" }`，见[版本要求](#compat)与[旧写法兼容与迁移](#legacy)。

## 本地文件路由 fileHandlers

MiniMax Code v3.1.18 起，Mini App 可在顶层声明 `fileHandlers`，让在会话、首页中打开，或通过系统交给 MiniMax Code 打开的匹配后缀本地文件由本应用处理：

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

| 字段或限制 | 规则 |
| - | - |
| `fileHandlers` | 非空数组，最多 256 项；每项只接受 `id`、`path`、`extensions` 三个字段 |
| `id` | 匹配 `^[a-z0-9-]{1,32}$`，在整份 manifest 内唯一，原样传给页面回调的 `handlerId` |
| `path` | 遵循 `surface.path` 规范路由规则（以 `/` 开头，不含 origin、query、fragment、反斜杠、控制字符、`.` 或 `..`），规范化后最多 4,096 个字符 |
| `extensions` | 非空数组，单项最多 256 个后缀，整份 manifest 合计最多 512 个后缀且跨项不可重复；每个后缀必须为带前导点的小写字母或数字，匹配 `^\.[a-z0-9]{1,16}$` |

* `path` 格式非法时，发布诊断返回 `MINIAPP_MANIFEST_INVALID`（与 `surface.path` 共用路由校验）；其余格式、数量或重复后缀错误返回 `MINIAPP_FILE_HANDLERS_INVALID`。
* **打开优先级**：代码类文件（如 `.json`、`.yaml`、`.ts`、`.html`、`Makefile` 等）始终由内置编辑器打开，不受 `fileHandlers` 影响；带内置预览的后缀（如 `.md`、`.txt`、`.csv`、图片、PDF 等）在未记住默认打开方式时弹出「打开方式」选择框，提供声明该后缀的 Mini App 与内置预览；无内置预览且仅一个 Mini App 声明的后缀直接打开。安装 Mini App 不会动态修改操作系统的默认文件关联，从系统外部打开时需主动用 MiniMax Code 打开或拖入应用。
* **页面接收入口**：文件列表通过 [`files.subscribe`](https://agent.minimaxi.com/docs/miniapp/reference/client-api#files) 传给页面（详见该节的新建标签与已有标签投递规则）。页面使用 `window.miniapp.files` 时声明 `"engines": { "mcode": ">=3.1.20" }`；如需兼容 v3.1.18–v3.1.19 宿主，改写 `"engines": { "mcode": ">=3.1.18" }`（权限声明用旧 `*Access` 字段）并在页面回退 `window.mcode.miniapp.files`。早于 v3.1.18 的宿主不认识 `fileHandlers` 字段，会拒绝整包。

## 版本要求

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" }
}
```

只支持 `>=` 加三段数字，不支持 `^`、`~` 或多个范围（其他写法报 `MINIAPP_ENGINES_INVALID`）。manifest 或代码用到 v3.1.20 新增名称（`permissions`、`window.miniapp`、`session.*`、`agent.list`、`host.composer.append`、`context.connector`）时，应声明 `"engines": { "mcode": ">=3.1.20" }`。唯一例外是需要继续在旧宿主加载的包：此时全部使用旧字段和旧方法名，并省略 `>=3.1.20` 下限。

宿主读包时先校验 `miniapp.json` 顶层字段白名单，再执行 `engines.mcode` 门禁：

* 若旧宿主（v3.1.6 及以上）认识 manifest 中的全部顶层字段（例如包仅在代码侧调用新接口），版本不足时工作区发布会报 `MINIAPP_HOST_TOO_OLD`；对已安装的包则不加载其 Mini App 和托管 MCP，保留同包的 Skill 和普通 MCP。
* 若 manifest 含有旧宿主尚不认识的顶层字段（例如 `<3.1.20` 遇到 `permissions`，或 `<3.1.18` 遇到 `fileHandlers`），旧宿主会在读包第一步直接报 `MINIAPP_MANIFEST_FIELD_UNSUPPORTED`；在已安装宿主上看到该诊断同样表示客户端版本过旧，需要升级。更早不认识 `engines` 本身的宿主也会直接拒绝未知字段，不能依靠版本下限让新字段自动降级。

v3.1.20 起，`engines.mcode` 门禁取客户端 app 版本与当前构建所带契约版本（`3.1.20`）中较新的一个做比较；已带新契约的 preview 或开发构建即使 app 版本号还没升上去，也能加载声明了 `>=3.1.20` 的包。

页面用 `window.miniapp?.capabilities?.has(name)`，Node 用 `context.capabilities?.has(name)` 同步探测当前宿主是否在该端提供对应方法。v3.1.20 起，两端只对本端支持的方法名返回 `true`（页面查 Node 方法返回 `false`，反之亦然）。旧宿主可能没有 `capabilities`，先用可选链检测；返回 `true` 也不表示当前插件已声明或获准使用该能力。完整名称见[能力探测参考](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#capabilities)。

## 旧写法兼容与迁移

v3.1.20 对齐了页面入口、会话读取命名空间、Connector 命名和 manifest 权限声明，同时兼容已发布过的旧写法，不改动磁盘上保存的用户权限记录：

| 弃用编号 | 类型 | 旧写法 | v3.1.20 新写法 | 兼容期行为 |
| - | - | - | - | - |
| `MINIAPP-DEP-001` | 运行时调用 | `agent.agents()` | `agent.list()`（探测 `agent.list`） | 转发同一实现；每端首次调用打印一次弃用告警 |
| `MINIAPP-DEP-002` | 运行时调用 | `agent.sessions()` | `session.list()`（探测 `session.list`） | 同上 |
| `MINIAPP-DEP-003` | 运行时调用 | `agent.session(id?)` | `session.get(id?)`（探测 `session.get`） | 同上 |
| `MINIAPP-DEP-004` | 运行时调用 | `agent.observe(target, options)` | `session.observe(target, options)`（探测 `session.observe`） | 同上 |
| `MINIAPP-DEP-005` | 运行时调用 | `window.miniapp.message.append(text)` | `window.miniapp.host.composer.append(text)`（探测 `host.composer.append`） | 同上 |
| `MINIAPP-DEP-006` | 运行时调用 | `window.mcode.miniapp.*` | `window.miniapp.*` | 外壳保留旧错误形态与旧单表 `capabilities.has`；页面每次加载首次调用方法时告警一次 |
| `MINIAPP-DEP-007` | 运行时调用 | `context.hostConnector`、`capabilities.has('hostConnector*')` | `context.connector`、`capabilities.has('connector.list' \| 'connector.call')` | 转发同一客户端，首次方法调用告警一次；注意两者不是同一对象引用，不要做 `===` 比较 |
| `MINIAPP-DEP-008` | manifest 字段 | `agentAccess: ["session.run", "session.read"]` | `permissions: { agent: ["run"], session: ["read"] }` | 静默读取并映射为 `agent:run`、`session:read`，不产生读包诊断或导入跳过提示 |
| `MINIAPP-DEP-010` | manifest 字段 | `toolAccess: ["call"]` | `permissions.tool: ["call"]` | 静默读取并映射为 `tool:call` |
| `MINIAPP-DEP-011` | manifest 字段 | `deviceAccess: [...]` | `permissions.device: [...]` | 静默读取并映射为 `device:<item>` |
| `MINIAPP-DEP-012` | manifest 字段 | `hostAccess: ["navigation.read"]` | `permissions.host: ["navigation.read"]` | 静默读取并映射为 `host:navigation.read` |
| `MINIAPP-DEP-013` | manifest 字段 | `hostConnectorAccess: { "providers": ["notion"] }` | `permissions.connector: ["notion"]` | 静默读取并映射为 `connector:<provider>` |

迁移已有 Mini App 时注意三点：

1. **manifest 一次性整块迁移**：不要逐个字段改成 `permissions`，新旧字段并存会返回 `MINIAPP_PERMISSIONS_INVALID`；迁移后一并加上 `"engines": { "mcode": ">=3.1.20" }`。
2. **更新页面错误处理**：从 `window.mcode.miniapp` 迁到 `window.miniapp` 后，页面拒绝值改为普通对象 `{ code, message }`（大写 `code`），`error instanceof Error` 不再成立，详见[错误形态与迁移说明](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#legacy)。
3. v3.1.20 移除了 Node 侧的 `TOOL_NOT_PERMITTED` 和 `CONNECTOR_NOT_PERMITTED`，通过 `context.hostConnector` 调用也一样。Node 和页面都用 `NOT_PERMITTED` 处理未声明的权限，用 `PERMISSION_DENIED` 处理用户拒绝或关闭开关的情况。页面 `tool.request()` 无法显示工具审批框时返回 `APPROVAL_REQUIRED`（Node 工具接口为 `TOOL_APPROVAL_REQUIRED`）；即将发布 后续版本中，Agent、Session 与 Connector 调用在用户尚未选择授权且宿主无法询问时也返回 `APPROVAL_REQUIRED`（等有页面打开时再发起调用，不要在循环里自动重试）。

## surface.window

这些属性在弹出窗口时应用，仅支持白名单中的 Electron 窗口参数。所有字段都可选。

| 字段 | 默认值 | 说明 |
| - | - | - |
| `width` / `height` | 弹出前在文件面板里的尺寸 | 整数，200–10000 |
| `minWidth` / `minHeight` | 480 / 360 | 同时给出时，不能大于对应的 `width` / `height` |
| `resizable` | `true` | 为 `false` 时，运行时也不能改尺寸 |
| `frame` | `true` | 为 `false` 时要自己提供拖动区域 |
| `transparent` | `false` | 为 `true` 时必须同时声明 `frame: false` |
| `alwaysOnTop` | `false` | 运行时开启置顶的上限 |
| `skipTaskbar` | `false` | 不在任务栏显示 |
| `clickThrough` | `false` | 鼠标事件穿透到下层窗口，页面仍能收到移动事件；也是运行时开启的上限 |

以下属性不能声明：与主窗口的关系（始终是独立的顶层窗口，主窗口隐藏、最小化或关到托盘都不影响它的显隐）、标题（始终为 `displayName`）、屏幕位置，以及打开和关闭行为。页面可通过文件面板的弹出操作，或在用户手势中调用 [`window.update({ mode: 'window' })`](https://agent.minimaxi.com/docs/miniapp/reference/client-api#window-update) 进入独立窗口；关闭窗口后回到文件面板。
