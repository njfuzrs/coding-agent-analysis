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

# 安全模型

> Mini App 的运行权限，以及宿主对端口、凭据和 Agent 接口的限制。

## Mini App 运行时

Mini App 的 Node 代码以当前用户身份在本机运行，和本地插件、MCP 服务器一样，可以读写用户有权限访问的文件、启动程序、发起网络请求。请只安装来源可信的 Mini App，安装前先阅读它的 README，确认它会访问哪些数据。

宿主没有使用 seccomp、seatbelt 等操作系统沙箱，主要是考虑到跨平台支持、调试和第三方依赖的成本。相应地，宿主严格限制向 Mini App 开放的能力，防止第三方 Mini App 投毒，也防止 Agent 因幻觉生成有害代码。

## 宿主的安全边界

| 边界 | 实现方式 |
| - | - |
| 只对本机可见 | 每个 Mini App 在独立进程中运行，只监听 `127.0.0.1` 上分配的端口 |
| 端口访问 | 每次运行生成一个凭据，只有 Mini App 页面和托管 MCP 客户端能使用；其他本地进程、其他浏览器标签和 DNS rebinding 请求都会收到 `401` |
| 插件不接触凭证 | 第三方服务通过 `context.connector` 调用，使用用户在 MiniMax Code 中授权的账号；Mini App 不保存凭证 |
| 页面不接触凭证 | 宿主凭据、内部端口、运行 ID 和 Connector 工具引用都不会暴露给页面 |
| 显式授权 | `permissions` 按 `connector`、`agent`（`run`）、`session`（`read`）、`tool`（`call`）、`device`、`host`（`navigation.read`）分组显式声明（旧包的 `*Access` 字段映射为同一套权限 ID）；未声明的能力在调用时默认以 `NOT_PERMITTED` 拒绝 |
| 宿主授权与开关 | 用户可在插件详情逐项管理已声明权限，宿主每次调用都会检查，修改无需重启 Mini App。后续版本将按当前登录账号保存授权：`agent:run`、`session:read` 与 `connector:<provider>` 默认尚未选择并在首次用到时于页面上询问，`tool:call` 支持只对当前 Mini App 生效的单工具授权 即将发布；`device:*` 与 `host:navigation.read` 默认开启 |
| 不可变的运行副本 | 进程只从宿主复制并重新校验过的副本启动，发布后再修改源文件不会生效 |
| 窗口能力上限 | 置顶和鼠标穿透必须在 manifest 中声明，才能在运行时开启；切换窗口模式需要由用户操作触发；窗口必须位于某块屏幕的可见范围内 |

## 端口与凭据

Mini App 只监听本机地址，但本机的其他进程和浏览器页面仍可能访问它的端口，包括利用 DNS rebinding 的恶意网页。因此，宿主会在端口上校验调用方身份：

![凭据流向](https://mintcdn.com/agent-cn/cVBevhAJXWhxEBzo/images/miniapp/credentials-zh.svg?fit=max\&auto=format\&n=cVBevhAJXWhxEBzo\&q=85\&s=73d7caf3340e9be463ae97673597df24)

凭据只在宿主、请求守卫和 Agent 的 MCP 客户端之间传递，页面、插件代码和外部调用方都无法获取。

* **每次运行生成一个凭据。**宿主每次启动进程时生成一个 32 字节的随机凭据，交给子进程里的请求守卫、宿主主进程和 Agent 的 MCP 客户端。页面不持有凭据。
* **守卫在插件代码之前加载。**子进程通过 IPC 接收初始化消息，缺少或多出字段都会导致启动失败；随后在 Node 内置 HTTP 服务的请求分发入口装上守卫，最后才加载插件代码。因此，插件创建的任何 `node:http` 服务收到的请求都已经过守卫检查。
* **校验 Host 和凭据。**`Host` 必须精确等于 `127.0.0.1:端口`，用于防范 DNS rebinding；凭据使用常量时间比对。WebSocket 升级和 CONNECT 请求也做同样的检查。验证通过后，凭据会从请求头中移除，不会传给插件的业务代码。
* **页面请求的凭据由宿主添加。**页面发出请求时，宿主主进程先核对请求的真实来源，再添加请求头；页面自行设置的同名请求头会被覆盖。Agent 访问 MCP 端点时，由 MCP 客户端在请求头中携带凭据，凭据不会写入对外可见的配置。

请求守卫和插件代码运行在同一个进程中，只能阻止外部调用方冒充宿主，无法隔离恶意插件。

## 声明与用户授权

manifest 决定 Mini App 能申请哪些能力，宿主在每次调用时按当前权限设置判定（v3.1.24 及更早版本按包与来源保存权限开关；按当前登录账号保存三态授权并在首次用到时询问 即将发布）。运行期间，声明和接口对象保持不变，修改权限不用重启 Mini App。完整规则见 [miniapp.json 权限状态表](https://agent.minimaxi.com/docs/miniapp/reference/manifest.md#permission-state)。

* 即将发布 宿主按当前登录账号保存 `agent:run`、`session:read`、`connector:<provider>` 的授权，默认尚未选择（当前已发布版本 v3.1.24 及更早版本默认开启，不弹首次提示）。首次调用需要等待的方法时，只要 Mini App 有非休眠页面，调用就会等用户选择。对 Node 调用，隐藏或正在打开的标签页也算。等待本身没有超时，也不计入 Node 30 秒或页面 60 秒的请求超时。只有用户正在查看这个 Mini App 的页面时，宿主才会显示遮罩，逐项询问，「本次允许」「始终允许」和「拒绝」三个按钮权重相同。遮罩不抢焦点，显示后的前 500 毫秒会忽略点击，防止误触。用户也可随时在插件详情切换为「下次询问」「始终允许」或「拒绝」。
* `tool:call` 在插件详情中提供总开关。在当前已发布版本（v3.1.24 及更早）中，每次 `context.tool.call()` 依次检查总开关、宿主内置工具放行规则、用户的全局工具规则和权限模式，若仍需确认则弹窗（选择「始终允许」写入用户的全局工具规则）。即将发布 后续版本改为依次检查：总开关、用户是否已在当前 Mini App 拒绝工具所属的 Connector、宿主内置工具放行规则、全局工具规则与权限模式、当前 Mini App 对该工具保存的授权，仍为 `ask` 时再弹窗；在工具弹窗与 `tool.request()` 中选择「始终允许」只记在当前 Mini App 名下（可在插件详情逐个移除，不再写入全局 `permission.json`，也不影响用户自己的 Agent）。
* `device:<item>` 和 `host:navigation.read` 分别控制页面设备和 Host 导航观察。麦克风、摄像头、系统通知和 Host 导航观察默认开启，首次使用时不询问，可随时在插件详情关闭。

> [!NOTE]
>
> 即将发布 以下规则随按账号三态授权一同生效：
>
> * 「本次允许」只保存在内存里。应用停止、整应用休眠、卸载、意外退出，或本地自动重新发布停掉旧后台而新进程未启动时，授权会清空，回到尚未选择。切换账号也会清空。仅休眠页面时会保留。重新发布或更新时，如果沿用后台进程，或同一轮直接换到新进程，也会保留。
> * 宿主找不到非休眠页面，或每个 Mini App 的 16 个授权等待名额已满时，会直接返回 `APPROVAL_REQUIRED`。页面与 Node 共用这 16 个名额。等待期间切换账号或旧后台进程退役，以及 Node 等待期间最后一个非休眠页面关闭或休眠时，宿主同样返回 `APPROVAL_REQUIRED`。这些情况下，宿主不会弹窗或记住调用。发起调用的页面关闭、休眠、刷新或离开时，该页面的调用按 `CANCELLED` 结束。
> * 如果升级前已在插件详情关闭某个开关，只要包来源不变，所有账号都会继续按拒绝处理，直到用户在插件详情修改。

运行期间关闭开关或拒绝权限（及后续版本切换账号）时，按各接口即时生效：

* 关闭或拒绝某个 Connector 后，`connector.list()` 会省略它，`connector.call()` 调用它的工具时会报 `PERMISSION_DENIED`。即将发布 后续版本中，即使 `tool:call` 总开关还开着，`tool.call()` 调用该 Connector 的工具也会报 `PERMISSION_DENIED`，`tool.list()` 和 `request()` 会把这些工具标为 `deny`。
* 关闭 `tool:call` 总开关后，`tool.call()` 会报 `PERMISSION_DENIED`。`tool.list()` 返回的每项都为 `deny`，调用开始时开关已关闭的 `tool.request()` 也一样。如果在解析工具名途中关闭开关，调用会报 `PERMISSION_DENIED`。
* 关闭或拒绝 `agent:run` 会中止运行中的回合（`aborted`），排队或等待送达的调用会报 `PERMISSION_DENIED`；如果没有同时声明并允许 `session:read`，观察订阅也会结束。关闭或拒绝 `session:read` 会结束这个 Mini App 的全部观察订阅。宿主在返回 `session.list()` 或 `session.get()` 的结果前会再查一次权限；如果放行这次读取的权限在返回前都已关闭或拒绝，调用会报 `PERMISSION_DENIED`。即将发布 支持三态授权后，改为「下次询问」只清除当次运行内的「本次允许」，不会中断在途工作或弹窗。
* 关闭 `host:navigation.read` 后，`getState()` 和活动中的 `subscribe()` 都会以 `PERMISSION_DENIED` 结束。关闭麦克风后，`speech.transcribe` 报 `PERMISSION_DENIED`，下次用 `getUserMedia` 请求音频时抛 `NotAllowedError`。关闭摄像头后，下次用 `getUserMedia` 请求视频也会抛 `NotAllowedError`。关闭通知后，宿主会拒绝新通知，`Notification.permission` 变为 `denied`。
* 即将发布 切换登录账号或退出登录时，宿主会清空「本次允许」、结束全部会话观察订阅，并中止或取消排队和运行中的 Agent 回合。后续调用按新账号的授权判断。刷新令牌不触发这些清理。

### Host 偏好与导航

v3.1.11 起，页面可读取已生效的主题和界面语言，无需权限声明。观察导航另需 `permissions.host: ["navigation.read"]`，并由用户在权限面板控制 `host:navigation.read` 开关。状态只含公开页面类型、设置是否打开和不透明上下文标记，不包含会话 ID、URL、正文或账号信息。

宿主只在 Mini App 逻辑可见时发送导航状态；页面隐藏期间暂停发送，恢复时只发送最新状态。关闭权限会以 `PERMISSION_DENIED` 结束旧订阅；重新开启后需重新订阅，不会补发历史轨迹。设置弹层临时覆盖内嵌页面仍算逻辑可见。

`host.navigation.open()` 必须在短时用户激活期间调用，不接受任意路径或 URL，仍经过目标访问检查和宿主的离开、保存确认。它不需要 `permissions.host` 或 `permissions.session`，也不授予读取正文的权限；会话目标仅支持已知 ID 的本地会话。弹出页面仍归属原宿主窗口，观察或打开入口不会改变 Mini App 关联的会话。参数与限制见 [Host API](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#host)。

### 页面设备权限

麦克风需要在 manifest 的 `permissions.device` 中声明 `"microphone"`，并保持权限开关开启。关闭后，下一次 `getUserMedia` 和 `speech.transcribe` 会被拒绝；页面已经取得的录音流不会被宿主强制停止，页面需自行停止 track。

摄像头和系统通知从 MiniMax Code v3.1.9 起正式提供，分别通过 `"camera"` 和 `"notifications"` 声明。用户可独立关闭这两项权限；关闭摄像头权限会拒绝新的采集请求，已经取得的视频流仍由页面停止。同时请求音视频需要麦克风与摄像头两项均已声明并开启，任一项关闭都会拒绝整个请求。

关闭通知权限会拒绝新的通知请求；通知能否显示还受操作系统的通知权限和设置影响。通知点击回调只能由仍在运行的创建页面处理，页面关闭或重载后，旧通知不能重新打开 Mini App。声明、版本要求和用法见[页面设备 API](https://agent.minimaxi.com/docs/miniapp/authors/client-api.md#devices)。

定位、剪贴板读取、屏幕捕获等未开放的页面系统权限默认拒绝。这些权限限制只约束受宿主管理的页面，Node 进程仍未受到操作系统沙箱隔离。

## Agent 与 Session 接口的限制

* `permissions.agent: ["run"]`（权限 `agent:run`）允许 Mini App 新建和续用自己创建的 Agent 会话、处理工具审批和问卷、查询模型和 Agent。会话归属由宿主记录；这项权限不允许控制用户的其他会话。
* 获得 `permissions.session: ["read"]`（权限 `session:read`）的授权后，Mini App 可以通过 `session` 命名空间列出、读取和观察用户可见的会话，包括会话详情和回合最终回复。这项权限不允许 Mini App 运行回合、审批或回答问卷，也不和 Agent 运行权限互相包含。
* `host.composer.append` 只能经确认修改未发送的输入框草稿，不能修改已发送的消息，也不会替用户发送。
* 这些限制只约束宿主接口，Node 进程本身没有操作系统级隔离。

## 用户确认

* 即将发布 首次用到 `agent:run`、`session:read` 或 `connector:<provider>` 时，宿主在 Mini App 页面上方显示同样的授权遮罩，侧边面板和弹出的独立窗口都是如此。Mini App 代码不能绘制、代答或跳过这个遮罩。
* `host.composer.append` 每次都需要用户确认，并由用户自行发送。宿主按 Electron 报告的真实页面核对调用方身份。
* `host.navigation.open()` 需要由页面中的近期用户操作触发，经过宿主现有的离开与保存确认；用户取消会返回 `cancelled`，不是授权失败。
* Agent 审批只有「允许一次」和「拒绝」两个选项，Mini App 不能修改用户的全局权限规则；无人能回答的审批会直接被拒绝，见[谁能回答审批](https://agent.minimaxi.com/docs/miniapp/authors/agent.md#agent-interaction)。
* `context.tool` 用宿主的工具审批框询问用户，选项是「允许一次」「始终允许」和「拒绝」，Mini App 不能代答。当前已发布版本（v3.1.24 及更早）选择「始终允许」会写入用户的全局工具规则；即将发布 后续版本只把这个工具的授权记在当前 Mini App 名下，可在插件详情移除，全局工具权限规则不变。见[统一工具入口](https://agent.minimaxi.com/docs/miniapp/authors/data.md#tools)。
* 读取和观察用户会话需要单独声明并获得 `session:read` 授权；`host.composer.append` 不授予读取权限，也不能修改已发送的消息。

## 已知限制

* 端口鉴权只防范其他本地进程和浏览器标签，不防范恶意插件本身。
* 宿主只管理入口 Node 进程。插件启动的子进程需要在 `dispose` 中自行清理。
* 服务重启后，已打开的标签会收到 `401`，刷新或重新打开后恢复。
