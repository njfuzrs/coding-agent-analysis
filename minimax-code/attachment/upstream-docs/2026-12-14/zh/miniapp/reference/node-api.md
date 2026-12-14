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

# Node API 参考

> start(context)、生命周期、日志、Connector 和统一工具入口的签名、参数与返回类型。

本页以 MiniMax Code v3.1.20 为基准，描述宿主传给 Node 入口的公开接口，并在对应章节注明版本差异。运行时无需安装 SDK；`miniapp-api.ts` 只是 Skill 提供的类型快照。完整示例见 [Node 运行时](https://agent.minimaxi.com/docs/miniapp/authors/node-runtime.md)，Agent 与会话读取方法见 [Agent 与 Session API 参考](https://agent.minimaxi.com/docs/miniapp/reference/agent-api.md)。

## start 与 dispose

```typescript theme={null}
interface MiniAppLifecycle {
  dispose(): void | Promise<void>;
}

interface MiniAppModule {
  start(context: MiniAppContext): Promise<void | MiniAppLifecycle>;
}

// 宿主接受同步返回值，也会等待 Promise。
declare function start(context: MiniAppContext):
  void | MiniAppLifecycle | Promise<void | MiniAppLifecycle>;
```

入口必须导出命名函数 `start`。类型快照推荐 `async start(context): Promise<void | MiniAppLifecycle>`；运行时也接受同步返回 `undefined` 或包含 `dispose` 函数的对象。返回其他值会使启动失败。

* **参数**：`context` 由宿主创建，不能由插件构造或替换宿主客户端。
* **就绪**：先在 `context.listen` 上用 `node:http` 监听并安装路由，再完成 `start`。宿主还会检查端口鉴权；仅完成 `start` 不代表整个服务已就绪。
* **返回**：没有资源要清理时允许不返回值；有监听、子进程、定时器、订阅等资源时，应返回 `{ dispose }`。不要在 `start` 里发起 Agent 或工具业务调用，把它们放在激活后的请求处理里。
* **停止**：宿主先中止 `context.signal`，再等待 `dispose()`。同一次停止不会重复执行此清理函数；清理失败或进程不退出时，宿主仍会按回收流程处理。

启动和停止错误由生命周期操作报告，不是页面或 Node 业务调用的错误码，见[运行时错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#runtime)及[运行与更新](https://agent.minimaxi.com/docs/miniapp/host/lifecycle.md)。

## MiniAppContext

以下字段由宿主提供，不要修改。

| 字段 | 类型 | 含义与可用条件 |
| - | - | - |
| `pluginId` | `string` | 已接纳的插件 ID |
| `pluginRoot` | `string` | 本次运行副本的目录，不是工作区或安装目录 |
| `dataDir` | `string` | 按插件隔离的持久化目录；业务状态写在这里 |
| `listen` | `{ host: '127.0.0.1', port: number }` | 分配的监听地址；不要自己选端口 |
| `signal` | `AbortSignal` | 本次入口的取消信号；停止或启动失败时中止，不会自动关闭插件自己的资源 |
| `logger` | `MiniAppLogger` | 下文的四级日志接口 |
| `connector` | `HostConnectorClient` | v3.1.20 起始终存在；需在 `permissions.connector` 声明对应 provider |
| `tool` | `MiniAppToolClient` | v3.1.20 起始终存在；需声明 `permissions.tool: ["call"]` |
| `agent` | `MiniAppAgentClient` | v3.1.20 起始终存在；需声明 `permissions.agent: ["run"]` |
| `session` | `MiniAppSessionClient` | v3.1.20 起提供且始终存在；只读访问用户会话需声明 `permissions.session: ["read"]` |
| `capabilities?` | `{ has(name: string): boolean }` | 同步查询宿主在 Node 侧实现的接口能力；旧宿主可能没有该对象 |

v3.1.20 起，`connector`、`tool`、`agent`、`session` 始终挂在 `context` 上。宿主在调用时检查权限，不能只凭对象存在判断。manifest 未声明对应能力时返回 `NOT_PERMITTED`。即将发布 用户尚未选择时，需要等待的方法会在有非休眠页面时等用户选择，无法询问时返回 `APPROVAL_REQUIRED`。用户拒绝授权或关闭开关时，调用返回 `PERMISSION_DENIED`，部分方法按下文规则返回受限清单。旧别名 `context.hostConnector` 始终存在，调用转发到同一客户端，首次调用方法时告警一次（`MINIAPP-DEP-007`）。它与 `context.connector` 是不同的对象引用，不要用 `===` 比较或混作 Map 键。声明方式见 [miniapp.json 字段](https://agent.minimaxi.com/docs/miniapp/reference/manifest.md#permissions)。

`context.signal` 与单次调用的 `options.signal` 不是同一个参数：前者表示运行生命周期，后者由调用方传入，用于取消特定请求。需要时可将生命周期信号传给请求选项。

## 请求预算

每个 Node 进程最多有 16 个普通在途请求。Connector 的 `list` / `call`、工具的 `list` / `call` / `request`、Agent 的 `run` / `answer` / `models` / `list` / `create`，以及 Session 的 `list` / `get` 共用这些名额。名额用完时，宿主会在派发前拒绝新请求。即将发布 支持首次授权询问后，调用在等待用户选择（`ask`）期间会腾出占用的普通请求名额，等待时间不计入请求超时；每个 Mini App 另有 16 个授权等待名额，由页面和 Node 共用，超出时立即报 `APPROVAL_REQUIRED`。

Agent `reply` 另有 16 个名额，`session.observe` 另有 4 个名额，因此普通请求占满时仍可回答审批。这些进程通信预算与 `agentConcurrency` 的回合名额分别计算，详见 [Agent 并发与取消限制](https://agent.minimaxi.com/docs/miniapp/reference/agent-api.md#limits)。

Node 发给宿主的每个请求，包括请求 ID、方法名和参数，序列化为 UTF-8 JSON 后不能超过 256 KiB。Connector 或工具调用超过此限制时，会在本地以 `INVALID_ARGUMENTS` 拒绝，`disposition: 'not_dispatched'`、`retryable: false`，且可能没有 `diagnostic`。缩小参数、分页或拆分后再重试。此请求大小限制与 8 MiB 的响应帧上限分别计算。

## JSON 类型

Connector 和工具的参数、schema、结果使用以下 JSON 类型；不能传函数、`undefined` 或循环引用。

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

四个方法的参数和返回值相同，区别仅在日志级别。`message` 应是稳定的事件名称或不含业务内容的诊断文字；`fields` 可省略。

v3.1.6 起会将 `message` 截到前 4096 个 UTF-16 码元，只向宿主传递 `fields` 的**键名**，不保留字段值。这些日志只作有限的诊断记录，不能保证完整保留，也不能作为完整的结构化业务日志存储。不要写入凭据、原始输入或用户数据。

## connector

此接口仅供 Node 使用，通过用户已授权的第三方账号访问服务。声明示例：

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

| 参数或返回项 | 说明 |
| - | - |
| `options.signal` | 可选；中止本次列举 |
| `tools` | 按当前账号和插件声明列出的工具，省略已关闭或已拒绝的 provider（支持三态授权后也包含尚未选择的 provider 即将发布）。按 `provider`、`name` 和实际 schema 选择工具 |
| `partial` | 清单不完整；已列出的结果仍可使用，但不代表全部工具 |
| `toolRef` | 宿主签发的不透明引用，类型为带标记的字符串；只能从清单取得 |
| `inputSchema` / `outputSchema?` | 服务提供的 JSON schema，不代表统一业务数据结构 |

`list()` 在激活前后都可用，不等用户授权，也不执行工具。未声明 `permissions.connector` 时会报 `NOT_PERMITTED`。引用绑定当前运行和账号，每次列举都会替换本进程的 Connector 清单。不要自己构造或持久化 `toolRef`，也不要传给页面。启动后、引用失效或账号变化时，重新列出工具。

### call(toolRef, arguments\_, options?)

```typescript theme={null}
interface HostConnectorCallResult {
  readonly invocationId: string;
  readonly value: JsonValue;
}
```

| 参数或返回项 | 说明 |
| - | - |
| `toolRef` | 从最近一次 `list()` 取得的引用 |
| `arguments_` | 符合该工具 `inputSchema` 的 JSON 对象 |
| `options.signal` | 可选；取消等待和请求；取消不能证明外部写操作没有执行 |
| `invocationId` | 宿主为此次调用分配的标识 |
| `value` | 原始 provider JSON 结果，可能是对象、数组、字符串或其他 JSON 值，宿主不归一化 |

只在服务激活后的请求处理里调用，不能在 `start` 中调用。成功时 Promise 正常返回；provider 报告错误时，以 `CONNECTOR_PROVIDER_ERROR` 拒绝请求。请求默认限时 30 秒。取消、超时或连接丢失后，应按错误中的 `disposition` 判断是否可能已执行。

* `NOT_PERMITTED` 表示 manifest 未声明 `permissions.connector`，或声明里没有这个 provider。
* 即将发布 如果用户尚未选择，只要 Mini App 有非休眠页面，调用就会等待。宿主在用户查看页面时询问。等待时间不计入 30 秒超时，也不用预先申请。如果没有非休眠页面、当前 Mini App 的 16 个授权等待名额已满，或等待结束时用户仍未选择，调用会报 `APPROVAL_REQUIRED`（`disposition: 'not_dispatched'`，`retryable: false`）。
* 用户拒绝已声明的 provider 后，新的 `list()` 清单会省略它，用旧引用调用会报 `PERMISSION_DENIED`。用户重新允许后，原引用恢复可用。v3.1.20 已移除 `CONNECTOR_NOT_PERMITTED`。退出登录会撤销清单和引用。用同一账号重新登录后，再调用 `list()`。切换到其他账号后，旧引用不能继续使用。

> [!WARNING]
>
> `APPROVAL_REQUIRED` 表示宿主还没发出请求，也不会记住这次调用。等有页面打开时再调用一次，例如页面加载时或用户下次操作时。不要在循环里自动重试。用户选择「始终允许」后，后台就能在没有页面时独立运行。

解析 `value` 前先验证真实返回结构，不要把任意 `content`、`text`、`value` 字段当成宿主包装。完整处理示例见[接入数据](https://agent.minimaxi.com/docs/miniapp/authors/data.md#host-connector)，错误码见 [Connector 错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#connector)。

## tool

声明 `permissions.tool: ["call"]` 后，Node 可以调用宿主已挂载的插件 MCP、用户 MCP、宿主内置 MCP 和用户连接的 Connector。Agent 内置的文件、Shell、浏览器工具不通过此接口提供。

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

* `options.signal` 可取消此次列举；`list()` 在激活前也可用。
* `name` 是运行时调用名；`tool` 是 provider 或 MCP 服务器里的工具名。用 `kind`、`server` / `provider`、`tool` 匹配，从清单读取 `name`，不要拼接它。
* `permission` 是列举时的权限快照。每次 `call` 都会重新判定，不能凭先前的 `allow` 跳过权限检查。
* `partial: true` 表示清单不完整，可能有来源不可用或工具因元数据问题被省略；已列出的工具仍按当前权限调用。所有来源均失败时，列举可能拒绝。
* 未声明 `permissions.tool` 时，`list()` 会报 `NOT_PERMITTED`。关闭已声明的 `tool:call` 总开关后仍可列出工具，但每项 `permission` 都为 `deny`。即将发布 如果用户已在当前 Mini App 拒绝某个 Connector，它的工具的 `permission` 也会标为 `deny`。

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

| 参数或返回项 | 说明 |
| - | - |
| `name` | 最近列举到的运行时名称；未知名称应重新列举后核对 |
| `arguments_` | 符合工具 schema 的 JSON 对象 |
| `options.signal` | 可选；取消本次调用，不保证已经发出的外部操作被撤销 |
| `kind: 'connector'` | `value` 为 provider 的原始 JSON 结果 |
| `kind: 'mcp'` | `content` 保留 MCP 内容块；`structuredContent` 是可选的结构化结果 |
| `isError` | MCP 工具报告业务失败；即使为 `true`，本次 Promise 仍 resolve，需要调用方检查 |
| `invocationId` | 本次调用标识；供诊断关联使用 |

只在激活后的请求处理里调用。不要通过此接口绕回本 Mini App 自己的托管 MCP 端点，直接复用本地业务函数。

未声明 `permissions.tool` 返回 `NOT_PERMITTED`。声明后，每次 `call()` 按固定顺序判定权限（旧错误码 `TOOL_NOT_PERMITTED` 已在 v3.1.20 移除）：

1. `tool:call` 总开关关闭时，直接返回 `PERMISSION_DENIED`（含宿主内置工具）。
2. 即将发布 如果用户已在当前 Mini App 拒绝工具所属的 Connector provider，直接返回 `PERMISSION_DENIED`。允许 Connector 后，仍要检查工具权限。
3. 宿主内置工具直接放行，和 Agent 中的行为一致。
4. 检查用户的全局工具规则和全局权限模式。这里不继承某个 Agent 或会话的规则。全局权限模式只作用于 `tool:call`，不影响 Agent、Session 与 Connector。全局模式为 `off` 时放行。全局 `deny` 返回 `PERMISSION_DENIED`，全局 `allow` 放行，`bypassPermissions` 将 `ask` 视为 `allow`。没有匹配规则时，MCP 与 Connector 工具默认放行。如果参数路径超出宿主数据目录，则转为 `ask`。
5. 即将发布 检查当前 Mini App 是否曾为这个工具保存「始终允许」。用户可在插件详情逐条移除这些授权。
6. 前面的检查都没给出决定时，宿主为 `ask` 显示确认框，选项为「允许一次」「始终允许」和「拒绝」。「允许一次」和「拒绝」都不写入磁盘，选择「拒绝」会返回 `PERMISSION_DENIED`。

> [!NOTE]
>
> 即将发布 后续版本中，用户在工具审批框或通过 `tool.request()` 选择「始终允许」时，宿主只把授权记在当前 Mini App 名下，不会写入用户的全局 `permission.json`，也不影响用户自己的 Agent。当前已发布版本（v3.1.24 及更早）不执行第 2、5 步，选择「始终允许」仍会写入全局 `permission.json`。Agent 的工具 Hook（`PreToolUse` / `PostToolUse`）不在这条调用链运行。

无人可以确认时返回 `TOOL_APPROVAL_REQUIRED`；审批最多等待 5 分钟。审批结束后的 Connector 调用默认最多 30 秒，MCP 调用最多 120 秒，也可能先达到 MCP 服务器自身的时限。返回结果必须放进一个 8 MiB 帧；超过限制会以 `TOOL_RESULT_TOO_LARGE` 拒绝，即使工具已经执行。

关闭 `tool:call` 开关（或拒绝对应的 Connector 即将发布）后，新的 `call` 会报 `PERMISSION_DENIED`，仍在等审批且尚未派发的调用也一样。已发出的调用可以继续完成。宿主不会自动重试已派发的业务操作。如果 Connector 引用在派发前失效，宿主会重新列出工具并尝试一次。遇到超时、取消或结果未知时，先检查下文的 `disposition`，再决定是否重复写操作，别只看错误名。

### request(names, options?)

`names` 必须是 1–10 个不同的运行时名称，从 `list()` 取得；`options.signal` 可取消请求。此方法提前询问需要用户确认的工具，不调用工具本身。

* 宿主只询问仍为 `ask` 的工具，已经是 `allow` 或 `deny` 的工具不会出现在弹窗里。即将发布 后续版本中，用户已拒绝的 Connector 下的工具也不会进入弹窗，勾选工具并点击「始终允许」只把授权记在当前 Mini App 名下，不写入全局工具规则（当前已发布版本 v3.1.24 及更早版本仍写入全局工具规则）。
* resolve 的对象包含每个请求名称当前的 `allow`、`ask` 或 `deny`；它只是用于界面显示的权限快照，后续调用仍重新判定。
* 无人可以确认时，Node 以 `TOOL_APPROVAL_REQUIRED` 拒绝请求，错误另带 `permissions` 属性，保存未变更的权限映射。
* 未声明 `permissions.tool` 时，调用返回 `NOT_PERMITTED`。如果开始调用时 `tool:call` 已关闭（或用户已拒绝工具所属的 Connector 即将发布），相应工具名直接返回 `deny`，不弹框。如果用户在逐个解析工具名时关闭 `tool:call` 开关，调用会报 `PERMISSION_DENIED`。工具名不合法时仍会失败。
* 页面也可请求授权，但没有列出和调用工具的方法，见[页面工具授权](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#tool-request)。Node 不受页面用户手势要求限制；宿主仍需能联系到用户，才能显示确认框。

`context.tool` 与 `context.connector` 共用本进程的 Connector 清单。通过 `connector` 重新列举可能使统一工具入口的旧 Connector 引用失效，`tool` 会重新列举一次；直接保存的 `connector` 引用不会自动刷新。

## Node 工具错误对象

Connector 和统一工具入口以以下错误对象拒绝请求，不要跨进程依赖 `instanceof`：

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

这里用 `string` 展示 `code` 的读取方式；已知码值分别列在 [Connector 错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#connector)和[工具错误](https://agent.minimaxi.com/docs/miniapp/reference/errors.md#tools)中。如果存在，`diagnostic.issues` 会描述 schema 校验问题，不包含被拒绝的参数值；本地输入或请求大小校验也可能返回 `INVALID_ARGUMENTS`，且不带这个字段。`request()` 的 `TOOL_APPROVAL_REQUIRED` 还可携带 `permissions` 映射。

| 字段 | 处理方式 |
| - | - |
| `disposition: 'not_dispatched'` | 没有发给工具；修复原因后，仅在 `retryable` 为真时按原请求重试 |
| `disposition: 'provider_reported'` | provider 明确报告失败；按业务错误处理，不能推断写操作必定没有副作用 |
| `disposition: 'unknown_after_dispatch'` | 工具可能已执行；先读取业务状态，不能盲目重试写操作 |
| `retryable` | 宿主是否认为原请求可稍后重试；不能替代 `disposition` |

## agent 与 session

`context.agent`（运行、审批、问卷、模型与 agent 列表、创建自有会话）与 `context.session`（列出、读取和观察用户会话）见 [Agent 与 Session API 参考](https://agent.minimaxi.com/docs/miniapp/reference/agent-api.md)。Node 用 `options.signal` 取消；页面的 `cancel`、`open` 不属于 Node 接口。

## capabilities

```typescript theme={null}
interface MiniAppHostCapabilities {
  has(name: string): boolean;
}
```

`has` 同步返回结果。v3.1.20 起，`context.capabilities.has(name)` 只对当前宿主在 Node 侧实现的接口返回 `true`。页面专属接口如 `window.getState`、`agent.open` 在 Node 侧返回 `false`。返回 `true` 只表示接口存在，manifest 是否已声明、用户是否已授权要另行确认。旧宿主可能没有这个对象。合法名称、适用端和声明条件见[能力表](https://agent.minimaxi.com/docs/miniapp/reference/client-api.md#capabilities)。
