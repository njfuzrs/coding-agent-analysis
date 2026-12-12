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

# Mini App 与会话

Mini App 在 MiniMax Code 中按以下规则与会话（Session）关联：

* **后端服务全局唯一：**每个 Mini App 只启动一个 Node 进程。从任何会话调用，连接的都是同一个后端，读写同一份数据。
* **前端页面按会话隔离：**每个会话都有独立的 Mini App 标签页（Tab）；同一会话内，每个 Mini App 只打开一个标签页。
* **自建会话归 Mini App 私有：**Mini App 通过 Agent API 自己发起的会话，不会出现在左侧的聊天列表里，仅供该 Mini App 内部维护和续用。

![Mini App 与会话的关系](https://mintcdn.com/agent-cn/6htbyLP0cb83zNT-/images/miniapp/sessions-zh.svg?fit=max\&auto=format\&n=6htbyLP0cb83zNT-\&q=85\&s=4ca20e576d734dfd563ec28bc614ad1d)

服务按插件共享，页面按会话分开；Mini App 发起的 Agent 会话归 Mini App 所有。

## 在会话里打开 Mini App

在会话里可以通过右侧面板的「+」、在输入框里 `@` 已安装的 Mini App，或者让 Agent 调用 `open` 打开；此外，v3.1.15 起可从轻应用页（Mini App Pad）按所选方式在侧边面板或独立窗口打开，v3.1.18 起在 MiniMax Code 中打开匹配 [`fileHandlers`](https://agent.minimaxi.com/docs/miniapp/reference/manifest#file-handlers) 后缀的本地文件时也可交由对应 Mini App 打开（或进入「打开方式」选择）。会话内发起的打开始终落在该会话里。

| 场景 | 会发生什么 |
| - | - |
| 已有会话的输入框里出现 Mini App 引用 | 立即启动或复用后台服务，页面打开成功后才展开侧栏；启动失败不会弹出空面板。`@` 选中、在插件市场点「使用」、恢复带引用的草稿都算 |
| 首页的新对话 | 只启动后台服务。第一次发送创建会话后，再为仍留在消息里、并且启动成功的 Mini App 打开页面 |
| 从轻应用页（Mini App Pad）打开（v3.1.15 起） | 可选在首页侧边面板打开或直接弹出独立窗口；首页侧边面板打开的页面不关联聊天会话（调用 `agent.open` 或 `host.composer.append` 会被拒绝） |
| 随 App 启动 即将发布 | 在轻应用页「已安装」卡片菜单开启后，桌面端已登录且主窗口可见时自动打开一次：独立窗口模式最小化到程序坞或任务栏；侧边面板模式放进首页侧边面板（不关联聊天，只在停在本地首页时展开）。不会休眠其他运行中的服务，运行数量已满或启动失败时由主窗口合并弹出一条提示，见[随 App 启动](https://agent.minimaxi.com/docs/miniapp/host/lifecycle.md#autostart) |
| 用 Mini App 打开匹配 `fileHandlers` 的本地文件（v3.1.18 起） | 新标签在对应 handler 的 `path` 打开，已有同源标签保持当前页面不刷新，文件列表通过 `files.subscribe`（v3.1.20 起位于 `window.miniapp.files.subscribe`）原地投递 |
| 同一会话里再次打开或再次 `@` | 复用原来的标签。服务仍是同一次运行且页面未重载时，保留当前路由和状态；显式指定 `path` 可导航到目标地址，服务重启导致运行代次变化时也会重新加载 |
| 已有标签处于休眠状态（v3.1.11 起） | 切回标签时自动尝试恢复页面，必要时重新启动服务；只 `@` 引用时可先启动后台，让标签继续休眠，直到用户打开它 |
| 纯文本 `@xxx`、历史消息 | 不会启动服务，也不会打开页面 |
| 云端、SSH、Remote Control 会话 | 不会启动或打开本机的 Mini App |

* 打开操作一旦发起，删除引用、取消消息或切换到别的会话都不会撤回。标签留在发起操作的会话里，直到你手动关闭。
* 左侧会话列表会标出当前打开了 Mini App 的会话，方便回到对应的工作台。

## 多个会话共用一个服务

* 会话 A 和会话 B 打开同一个 Mini App 时，两个页面连接同一个 Node 服务，读写同一份 `dataDir`。
* 在会话 A 里改了数据，会话 B 的页面要刷新或订阅推送才能看到。作者应让所有写入都经过 Node 业务服务，先落盘再通过 SSE 或 WebSocket 推送，见[状态与持久化](https://agent.minimaxi.com/docs/miniapp/authors/data.md#state)。
* 删除输入框里的 `@` 引用，不会停止共享服务。
* 关闭一个运行中 Mini App 的标签并在确认框里确认，会停止它的共享服务，并关闭所有会话里这个插件的页面。
* v3.1.11 起，宿主按设备总内存确定 3–10 个不同 Mini App 服务的运行上限；同一个服务被多个会话引用不占新名额。用户打开或引用一个需要新名额的 Mini App 时，宿主会尝试休眠闲置后台服务；无法腾出名额时，显示上限提示并保留引用，释放名额后可重试，见[容量与共享](https://agent.minimaxi.com/docs/miniapp/host/lifecycle.md#capacity)。
* 系统内存紧张时，后台页面或服务也可能休眠。标签和页面地址保留，但恢复会重新加载页面，内存中的未保存状态不会保留，见[后台休眠与恢复](https://agent.minimaxi.com/docs/miniapp/host/lifecycle.md#sleep)。
* 服务重启后，已经打开的标签点击刷新或重新打开即可恢复。

## 会话里的 Agent 怎么用 Mini App

* **托管 MCP 工具：**Mini App 服务运行期间，它暴露的工具可以被 Agent 调用。工具的可用性随服务变化，不与某个会话的页面绑定。
* **发送前就绪：**消息里引用了某个 Mini App 时，宿主在请求模型之前先启动它的服务、连好 MCP、确认工具可用。必需的托管 MCP 不可用时，这次请求直接失败，不会让模型在缺少工具时继续执行。
* **不会隐式启动：**宿主不会根据历史消息、引用的消息或模型输出启动 Mini App。
* **查看页面：**Agent 可以用内置浏览器检查当前会话里打开的 Mini App 页面。用 /miniapp-creator 构建时的截图验收就是这样做的。

## 把内容交给本会话的输入框

* `host.composer.append` 的目标固定为页面所在的会话，不会写进别的会话或首页草稿，也不会新建会话。
* 只能追加到本地、可写的会话。会话被删除、变成只读，或切到云端、远程控制后，调用以 `TARGET_UNAVAILABLE` 拒绝，不会换一个目标继续写。
* 即使这个会话当前不在前台，也能追加到它的草稿里。
* 每次都要用户确认，并由用户自行发送。

## Mini App 自己的 Agent 会话

声明了 `permissions.agent: ["run"]` 的 Mini App 可以通过 [Agent API](https://agent.minimaxi.com/docs/miniapp/authors/agent.md#agent-api) 发起 Agent 会话。这些会话与你的聊天会话相互独立：

| | 页面发起 | Node 发起 |
| - | - | - |
| 关联的聊天 | 打开这个页面的会话 | 无 |
| agent | 该会话使用的 agent | 主 agent，或创建时指定 |
| 工作目录 | 该会话的项目目录；没有项目目录时，用 Mini App 自己的 Agent 目录 | Mini App 自己的 Agent 目录 |
| 模型 | 创建时取该会话的模型和思考强度 | 运行时默认模型 |

* 这些会话不出现在会话列表里。每个 Mini App 只能续用自己创建的会话。
* agent 在创建时确定，之后不变；要换 agent 就新建会话。
* 模型在创建时确定，之后不随聊天变化：你在主聊天里切换模型，不影响 Mini App 的会话。`run` 和 `answer` 可以显式切换模型。
* 页面用 `create` 建的会话，可以把 `sessionId` 交给 Node，由 Node 用 `run({ sessionId })` 继续。
* 即将发布 显式卸载这个 Mini App 时，宿主会清除这些私有会话已排上的「额度重置后自动继续」计划，并中止由自动继续发起、仍在运行的回合；会话历史和 `dataDir` 保留，见[卸载与续跑清理](https://agent.minimaxi.com/docs/miniapp/host/lifecycle.md#uninstall)。

### 显示到聊天侧栏

页面调用 `open(sessionId)`，会把这个 Agent 会话显示在当前聊天的侧栏里，你可以在那里看过程、批准工具调用、回答问卷。

* 页面可以打开这个 Mini App 拥有的任何会话，包括 Node 创建的会话。
* 同一个会话可以同时显示在多个聊天的侧栏里，全部关闭后才算没人能回答。
* 工具审批只在有人能回答时等待：发起调用时传了 `onEvent`，或者会话正显示在某个聊天侧栏里。会话最初在哪个聊天里创建不算。没人能回答的审批会直接拒绝，并告诉模型不用这个工具继续。
* 宿主窗口刷新或关闭时，侧栏视为已关闭。聊天被删除或运行时重启后，需要页面重新 `open`。

## 读取和观察用户会话

在 `permissions.session` 中声明 `"read"` 后，Mini App 可通过 `session` 命名空间列出最近的用户会话、读取详情和最终回复、订阅会话进度。用户可随时在插件详情的权限面板修改 `session:read` 授权；首次用到时在 Mini App 页面上询问「本次允许」「始终允许」或「拒绝」 即将发布。这项权限不能用来续跑用户会话、审批或回答问卷。接口与范围见[读取和观察用户会话](https://agent.minimaxi.com/docs/miniapp/authors/agent.md#agent-read)。

## 弹出窗口与会话

* 弹出的独立窗口仍然属于原会话的那个标签。关闭窗口或按 Cmd/Ctrl+W 会请求将它收回原来的文件面板。
* 切换 `inline` / `window` 与同一会话里重复打开是不同操作。宿主返回 `modeChangeReloadsPage: true` 时，切换模式会重建页面，未保存的内存状态、媒体流和页面订阅不会保留；逻辑窗口 ID 和 Node 服务保留。作者需要先保存状态，并在目标页面启动后恢复，见[页面重建与确认](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#window-reload)。
* v3.1.10 起，需要重建页面的弹出、收回都会先提示影响并等待用户确认。关闭独立窗口或按 Cmd/Ctrl+W 时，原窗口会保留到确认结束；用户取消则仍留在原窗口，页面和请求不变。
* 独立窗口的显隐不跟随主窗口：主窗口隐藏、最小化或关到托盘，都不影响已经弹出的窗口。
* Mini App 停止、页面关闭或应用退出时，独立窗口随之关闭。

## 登录与账号

* 刷新当前登录凭据时，运行中的 Mini App、托管 MCP 和工具都保留。
* 退出登录后，Connector 的工具清单和授权引用被撤销；同一账号重新登录，Mini App 重新获取工具就能继续调用，不用重新发布。
* 切换到其他账号时，宿主先让旧账号下运行的官方 Mini App 退役，新账号才能激活它们。本地 Mini App 继续运行，但宿主会永久撤销旧账号下的 Connector 访问权限，重启服务后才能在新账号下使用 Connector。即将发布 宿主还会清空旧账号在内存里的「本次允许」，立即结束会话观察订阅以及排队或运行中的 Agent 回合，后续调用按新账号的授权判断。
