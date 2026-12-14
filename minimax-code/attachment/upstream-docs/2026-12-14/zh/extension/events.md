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

# 事件（Hook）

> 用 on() 注册 Hook，在状态条和面板上绘制内容，响应用户运行的 / 命令，并在会话、对话轮次和工具调用发生时做出反应。

本组文档里的 Hook 指扩展代码里用 `on(...)` 注册的处理函数；`hooks.json` 里按事件执行命令的那套功能叫命令 Hook，不在本组文档范围内。MCode 在对应事件发生时调用你的 Hook。这页讲怎么注册 Hook、注册时要遵守的静态规则、每个事件什么时候触发以及 `e` 里有什么，最后讲 Hook 出错或超时后会怎样。

扩展的事件有三类：

* `ui.render`：MCode 需要绘制某个 Site 时调用，你返回要显示的元素。详见[界面](https://agent.minimaxi.com/docs/extension/interface.md#render-chain)。
* 观察事件：会话开始、对话轮次开始和结束、工具调用前后、上下文用量变化、用户关闭面板。观察事件在事件发生后通知你的 Hook，运行慢或出错都不会拖慢对话。
* `command.run`：用户运行了你的插件注册的 `/` 命令，见 [command.run](#command-run)。

Site 有三个。**状态条**是会话输入框上方、输入框边框里的一条区域，所有插件共用这一条，每个插件在里面画一两行，在代码里对应的 Site 是 `above-prompt`。**面板**是会话右侧"侧边面板"里的一个标签页，和"文件""浏览器"这些标签页并列，在代码里对应的 Site 是 `pane`。**背景**是主窗口里会话后面、所有面板下面的一层，插件主题生效时代替壁纸，在代码里对应的 Site 是 `backdrop`。

> [!NOTE]
>
> 开发目录里的 `.minimax-plugin/types/` 和本页不一致时，字段以类型文件为准。

## 注册 Hook

扩展模块 `hooks/register.tsx` 导出一个 `register` 函数。MCode 加载模块时调用它一次，把 `on` 传进来；你在函数体里调用 `on()` 注册所有 Hook。

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';

export const register: Register = (on) => {
  // 不带 matcher：每次对话轮次结束都会调用
  on('turn.complete', async (ctx, e) => {
    // ...
  });

  // 带 matcher：只在调用 read 工具时调用
  on('tool.call', { tool: 'read' }, async (ctx, e) => {
    // ...
  });
};
```

`on` 有两种写法：

| 写法 | 用于 |
| - | - |
| `on(event, handler)` | 没有 matcher 的观察事件，或者想接收某个事件的全部情况 |
| `on(event, matcher, handler)` | `ui.render` 和 `command.run`（matcher 必填），以及 `tool.call`、`tool.result`、`ui.close` |

handler 的参数：

| Hook | 参数 | 返回值 |
| - | - | - |
| 观察事件 | `(ctx, e)` | 无需返回值 |
| `command.run` | `(ctx, e)` | `{ text }`，或者不返回。见 [command.run](#command-run) |
| `ui.render` | `(ctx, e, next)` | 要显示的元素树；`await next()` 是排在你后面的插件画的内容 |

`ctx` 是这次激活（Activation）的 [扩展 API](https://agent.minimaxi.com/docs/extension/api.md)，同一次激活里所有 Hook 共用一个 `ctx`。`e` 是事件内容，只读。

只有 Hook 能拿到 `ctx`。`<Button onPress>`、`<Input onSubmit>`、`ctx.clock` 和 `ctx.store.onDidChange` 的回调都只收到自己的值（例如 `onPress={() => …}`、`onSubmit={(value) => …}`），要用 `ctx` 时直接用外层 Hook 的 `ctx`。回调里自己声明一个 `ctx` 参数不会报错，但这个参数拿不到 `ctx`，运行时会失败。

> [!WARNING]
>
> 模块顶层的变量被所有会话共用。只属于某个会话的数据用 [`ctx.state`](https://agent.minimaxi.com/docs/extension/api#state) 保存。

### matcher

matcher 用来缩小 Hook 接收的范围。只有下面这些事件有 matcher，字段都是可选的（`ui.render` 的 `site` 和 `command.run` 的 `command` 除外）。名字必须完全一致才算匹配，`command` 除外，它比较时不分大小写：

| 事件 | matcher 字段 | 说明 |
| - | - | - |
| `ui.render` | `site`（必填）、`id` | `site` 是 `'above-prompt'`、`'pane'` 或 `'backdrop'`，还有 [`'above-prompt-list'`](https://agent.minimaxi.com/docs/extension/interface#above-prompt-list) 即将发布；`id` 只用于 `pane`，指定面板 id，省略则匹配所有面板 |
| `tool.call`、`tool.result` | `tool`、`server` | `tool` 是 Agent 看到的工具名，如 `read`、`mcp__server__get_item`；`server` 是 MCP 工具所属的 MCP 服务器 |
| `ui.close` | `id` | 只接收这个 id 的面板被关闭 |
| `command.run` | `command`（必填） | 本模块用 `ctx.command.register` 注册的命令名，不带 `/` |

`session.start`、`session.measure`、`turn.start`、`turn.complete` 没有 matcher。

```tsx theme={null}
// 只看 notes 服务器上的工具结果
on('tool.result', { server: 'notes' }, async (ctx, e) => {
  if (e.status !== 'ok') await ctx.ui.toast(`${e.toolName} 失败`, { tone: 'danger' });
});
```

## 静态规则

预览和 `test` 会先静态扫描你的源码，MCode 靠扫描结果确定你注册了哪些 Hook、会调用哪些 `ctx` 方法。因此写法有几条硬性规则，违反时报下面的诊断，扩展不会加载。类型检查发现不了这些问题，要自己注意。

| 规则 | 违反时的诊断 |
| - | - |
| `on()` 只能在 `register` 函数体的顶层调用，不能放在 `if`、循环、回调里，也不能放在 `await` 之后 | [`EXTENSION_REGISTER_SHAPE_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| 传给 `on()` 的 Hook 必须是内联函数，或者本模块顶层声明的函数 | [`EXTENSION_REGISTER_SHAPE_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| matcher 必须是对象字面量，值是字符串字面量，字段和 Site 必须是上表列出的 | [`EXTENSION_MATCHER_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| `command.run` 必须带 matcher，`command` 要写本模块 `ctx.command.register` 注册过的名字（大小写可以不同） | [`EXTENSION_MATCHER_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| 事件名只能是 `ui.render`、`command.run` 或下文列出的观察事件 | [`EXTENSION_EVENT_UNSUPPORTED`](https://agent.minimaxi.com/docs/extension/errors) |
| 每个 Site 只能有一个 `ui.render`（`pane` 按 `id` 算，不带 `id` 的也只能有一个） | [`EXTENSION_DUPLICATE_ENTRY`](https://agent.minimaxi.com/docs/extension/errors) |
| `ctx` 要完整书写，如 `ctx.state.set(…)`；不能解构、起别名、用 `ctx[name]` 动态访问，也不能把 `ctx` 传给别的函数 | [`EXTENSION_CALL_SHAPE_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| `ctx.mcp.call` 的第一个参数（server 名）要写字符串字面量 | [`EXTENSION_CALL_SHAPE_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| `ctx.command.register` 的参数要写成普通对象字面量，只含 `name`、`description`、`argumentHint` 三个键，`name` 写字符串字面量；不能用展开、计算键、getter、setter 或方法 | [`EXTENSION_CALL_SHAPE_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| `ctx.command.register` 的 `name` 要符合 `^[A-Za-z0-9_-]{1,64}$`，并且不是内置命令的名字 | [`EXTENSION_COMMAND_NAME_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| 模块要导出 `register` 函数 | [`HOOK_MODULE_EXPORT_INVALID`](https://agent.minimaxi.com/docs/extension/errors) |
| `ui.render` 的绘制里要用到 `next`，否则会盖住排在后面的插件（警告，不阻止预览）。即将发布 状态条分两步绘制后，`above-prompt` 只画本插件自己的一行，不写 `next` 也不再警告；`above-prompt-list`、`pane`、`backdrop` 这些渲染链上的 Site 仍然要用到 `next` | [`EXTENSION_SHADOWING`](https://agent.minimaxi.com/docs/extension/errors) |
| 绘制里不能写 `ctx.state.set` / `ctx.state.update` | [`EXTENSION_RENDER_SIDE_EFFECT`](https://agent.minimaxi.com/docs/extension/errors) |

加载时还有两项运行时检查：`register` 执行时抛错报 [`EXTENSION_REGISTER_FAILED`](https://agent.minimaxi.com/docs/extension/errors)；实际执行的 `on()` 和静态扫描的结果不一致时报 [`EXTENSION_ENTRY_MISMATCH`](https://agent.minimaxi.com/docs/extension/errors)。

下面是几种常见的错误写法：

```tsx theme={null}
// 错：on() 放在 if 里
if (enabled) on('turn.complete', handler);

// 错：matcher 的值不是字面量
const tool = 'read';
on('tool.call', { tool }, handler);

// 错：解构 ctx
on('turn.complete', async ({ state }, e) => { /* ... */ });

// 错：server 名用变量
const server = 'notes';
await ctx.mcp.call(server, 'sync');
```

## 观察事件

观察事件在事件发生**之后**调用你的 Hook，每次触发都是一次新的调用（Invocation），用的仍是这次激活的同一个 `ctx`。Hook 里可以写 `ctx.state` 和 `ctx.store`、调用 MCP、弹 toast 提示、要求重绘、往输入框里填文字，也可以调用模型或启动后台子 Agent。

几条共同的规则：

* **不会拖慢对话。** Hook 运行慢或出错，对话照常进行。
* **能拿到对话内容。** 事件里有你的提问、工具调用的输入和输出，原样提供，不截断、不脱敏。思考过程不会出现；Agent 的回复只会以 `answer` 字段出现在你的插件启动的子 Agent 的 `turn.complete` 里。
* **没人听就不读。** 只有会话里有已激活的插件注册了某个事件，MCode 才会读取这个事件的内容。
* **只包含 Agent 自己的工具调用。** 扩展自己的 `ctx.mcp.call` 不会产生 `tool.call` / `tool.result`，在观察事件里调用 MCP 不会造成循环。
* **子 Agent 也会触发。** `turn.start`、`turn.complete`、`tool.call`、`tool.result` 都带 `agentId`：主 Agent 没有这个字段，子 Agent 或它启动的任务是子会话 id。只想看主 Agent 时，先判断 `e.agentId === undefined`。

| 事件 | 什么时候触发 | matcher |
| - | - | - |
| [`session.start`](#session-start) | 插件在会话里激活时 | 无 |
| [`session.measure`](#session-measure) | 主 Agent 一轮结束后，上下文用量有变化时 | 无 |
| [`turn.start`](#turn-events) | 一轮对话开始 | 无 |
| [`turn.complete`](#turn-events) | 一轮对话结束 | 无 |
| [`tool.call`](#tool-events) | Agent 调用工具时 | `tool`、`server` |
| [`tool.result`](#tool-events) | 工具调用结束 | `tool`、`server` |
| [`ui.close`](#ui-close) | 用户关闭了你的面板标签页 | `id` |

### session.start

插件在会话里变为激活状态时触发，每次激活一次。下面这些情况都会产生新的激活：在会话中途预览或安装、修改后重新加载、Runtime 重启。重新加载后的新版本也会收到自己的 `session.start`。

| 字段 | 类型 | 说明 |
| - | - | - |
| `cwd` | `string` | 会话的工作目录，和 `ctx.session.cwd` 相同 |

`session.start` 没有 `sessionId`、`turnId`、`agentId`，在这次激活的其他事件之前运行。适合用来准备初始数据，或者用固定的 `id`、不带 `focus` 打开一个一开始就该在的面板。同一个会话可能多次收到它，初始化代码要能安全地重复执行。

```tsx theme={null}
on('session.start', async (ctx, e) => {
  // 面板在 Runtime 重启后不会恢复，在这里重新打开；不抢焦点
  await ctx.ui.open({ id: 'board', title: '看板' });
});
```

### session.measure

主 Agent 每轮结束后，MCode 测量一次上下文用量；只有和上次发出的结果不同时才发这个事件。子 Agent 或任务的轮次不会测量。

| 字段 | 类型 | 说明 |
| - | - | - |
| `sessionId` | `string` | 本会话 id |
| `context` | `{ window, tokens?, percent?, breakdown? }` | 和 [`ctx.session.usage()`](https://agent.minimaxi.com/docs/extension/api#session) 的 `context` 含义相同 |
| `rateLimits` | `never[]` | 目前总是空数组 |
| `changed` | `'context'[]` | 哪些内容变了。窗口、token 数或百分比变化都算，只换了模型导致窗口变化也算 |

插件加载后的第一个 `session.measure` 一定列出 `'context'`。测量不会堆积：一次还没发完时，后面几轮的结果会合并成下一次。Hook 失败后，同一个变化不会重发。

```tsx theme={null}
// 上下文用量变了，让状态条重画；绘制里用 ctx.session.usage() 读最新数字
on('session.measure', (ctx, e) => ctx.ui.invalidate());
```

### turn.start 和 turn.complete

一轮对话开始和结束时触发。两个事件都有 `sessionId`（本会话 id）、`turnId`，子 Agent 的轮次还有 `agentId`。

`turn.start`：

| 字段 | 类型 | 说明 |
| - | - | - |
| `startedAt` | `number` | 开始时间，Unix 毫秒 |
| `prompt` | `{ text, attachments? }`，可能没有 | `text` 是用户发的消息。`attachments` 只列出每个附件的 `{ kind, name? }`（`kind` 如 `image`、`file`），不包含内容和路径；没有附件时没有这个字段 |

`turn.complete`：

| 字段 | 类型 | 说明 |
| - | - | - |
| `status` | `'completed'` / `'aborted'` / `'error'` | 这一轮怎么结束的 |
| `durationMs` | `number` | 耗时，毫秒 |
| `usage` | `{ inputTokens, outputTokens }`，可能没有 | 这一轮的 token 用量 |
| `answer` | `string`，可能没有 | 子 Agent 的最终回复，最多 32 KB |
| `answerTruncated` | `true`，可能没有 | `answer` 被截断时出现 |
| `reason` | `'answer'` / `'aborted'` / `'refusal'` / `'error'`，可能没有 | 子 Agent 的结束原因 |

`answer`、`answerTruncated`、`reason` 只会发给**启动这个子 Agent 的插件**（包括它重新加载后的新版本），其他插件收到的同一个事件里没有这三个字段。子 Agent 结束后，这个事件最多可能晚 10 秒到达。用法见[后台子 Agent](https://agent.minimaxi.com/docs/extension/api.md#agent-spawn)。

`prompt` 只在 MCode 读不到时缺失，例如事件到达时这一轮已经结束；事件本身照样会来。

### tool.call 和 tool.result

Agent 调用工具时触发 `tool.call`，工具调用结束时触发 `tool.result`。内置工具和 MCP 工具都会触发。用 matcher 的 `tool` 或 `server` 只接收部分工具。两个事件都有 `sessionId`、`turnId`，子 Agent 的调用还有 `agentId`。

`tool.call`：

| 字段 | 类型 | 说明 |
| - | - | - |
| `toolCallId` | `string` | 这次调用的 id，和对应的 `tool.result` 相同 |
| `toolName` | `string` | 工具名 |
| `server` | `string`，可能没有 | MCP 工具所属的服务器 |
| `startedAt` | `number` | 开始时间，Unix 毫秒 |
| `input` | JSON，可能没有 | Agent 传给工具的参数，原样提供，不截断 |

`tool.result`：

| 字段 | 类型 | 说明 |
| - | - | - |
| `toolCallId` | `string` | 对应的 `tool.call` 的 id |
| `toolName` | `string` | 工具名 |
| `status` | `'ok'` / `'error'` / `'denied'` | 成功、出错，或被权限拒绝 |
| `durationMs` | `number` | 耗时，毫秒 |
| `output` | `{ text?, result? }`，可能没有 | 返回给 Agent 的结果。`text` 是所有文本块用换行连起来的结果；只有结果里有图片等非文本块时才有 `result`，它是完整的内容块列表，包括内联的 base64。两者都可能很大 |

`input` 和 `output` 只在 MCode 读不到时缺失，例如调用结束时这一轮已经结束。

### ui.close

用户关闭了你的插件打开的面板标签页时触发，只发给打开它的插件。你自己调用 `ctx.ui.close(id)` 不会触发。

| 字段 | 类型 | 说明 |
| - | - | - |
| `sessionId` | `string` | 本会话 id |
| `id` | `string` | 被关闭的面板 id |

没有 `turnId` 和 `agentId`。面板的打开和关闭见[界面](https://agent.minimaxi.com/docs/extension/interface.md)。

```tsx theme={null}
on('ui.close', { id: 'board' }, async (ctx, e) => {
  await ctx.store.set('boardClosedAt', ctx.clock.now());
});
```

## command.run

即将发布

用户在输入框里运行你的插件注册的 `/` 命令时触发：在 `/` 菜单里选中它，或者输入 `/<命令名> 参数` 后按回车。命令怎么注册、在菜单里怎么显示，见[添加 `/` 命令](https://agent.minimaxi.com/docs/extension/api#command)。

```tsx theme={null}
on('command.run', { command: 'note' }, async (ctx, e) => {
  await ctx.state.update('notes', (notes) => [...notes, e.args]);
  return { text: '已记下' };
});
```

matcher `{ command }` 必填，写本模块注册过的命令名，不带 `/`，比较时不分大小写。下文的提示文案都以这个 `/note` 命令为例。

| 字段 | 类型 | 说明 |
| - | - | - |
| `sessionId` | `string` | 本会话 id |
| `command` | `string` | 命令名，按你注册时的写法，不带 `/` |
| `args` | `string` | 用户在命令名后面输入的文字，去掉了首尾空白，其余原样。从 `/` 菜单里直接选中、没有参数时是空字符串。最长 4096 个字符，超出时命令不会运行，用户看到"/note 的参数过长" |

没有 `turnId` 和 `agentId`。只有注册了这个命令的插件会收到它的 `command.run`。

> [!WARNING]
>
> `args` 是用户输入的原文。把它交给模型（`ctx.model.complete`、`ctx.agent.spawn`）或 MCP 工具（`ctx.mcp.call`）之前，要当作不可信输入处理。

### 返回什么

| 返回 | 结果 |
| - | - |
| `{ text }` | MCode 把 `text` 以 toast 显示给运行命令的用户。最多 500 个字符，超出的部分被截掉，并记一条 `COMMAND_TEXT_TRUNCATED` |
| 不返回，或者 `{}` | 什么也不显示 |
| 其他值，例如带 `text` 以外的键的对象，或者 `text` 不是字符串 | 什么也不显示，记一条 `COMMAND_ANSWER_INVALID` |

`text` 只给用户看，模型看不到，也不会进入对话。它不是 `ctx.ui.toast` 调用，不计入 toast 的频率限制。写一句短话就够了。

### 什么时候运行

命令和按钮操作一样，是用户的一次操作：

* **马上运行。** 命令不等这一轮对话结束，也不等本插件的观察事件。所以本插件的某个观察事件 Hook 可能正和它同时运行。命令改动了这一轮对话依赖的东西时，后果要你自己处理。
* **和按钮操作排同一个队。** 本插件在这个会话里的命令和按钮操作按到达顺序逐个运行，见[排队上限](#queue)。
* **15 秒没有结果就超时。** MCode 报 `COMMAND_TIMEOUT`，用户看到"/note 超时，可能已经执行过"。还在排队的命令不会再运行；已经在运行的 Hook 会继续跑完（包括它正在等的授权卡片），但结果被丢弃，跑完之前它一直占着队列里的位置。超时的命令可能已经执行过，所以会改动东西的命令要能安全地重复运行，或者先检查自己的 `ctx.state`。

命令 Hook 和按钮回调都要写得短。

### 运行失败时

下面这些情况下，命令没有给出结果，用户会看到一条提示。标了"诊断"的，`inspect` 里也会记一条同样的码：

| 码 | 什么时候 | 用户看到 |
| - | - | - |
| `COMMAND_UNHANDLED`（诊断） | 没有 `command.run` Hook 处理这个命令，即缺少 `on('command.run', { command }, …)` | /note 没有响应 |
| `COMMAND_FAILED`（诊断） | Hook 抛错、超过 10 秒的自身耗时上限或运行环境崩溃。另外还会有一条 Hook 自己的诊断 | /note 运行出错 |
| `COMMAND_PAUSED`（诊断） | 这个 Hook 连续出错，已在本会话暂停 | /note 暂时不可用：插件已暂停 |
| `COMMAND_RETIRED`（诊断） | 插件正在撤下或重新加载 | /note 暂时不可用：插件正在重新加载或已停用 |
| `COMMAND_TIMEOUT`（诊断） | 15 秒内没有结果 | /note 超时，可能已经执行过 |
| `COMMAND_BUSY` | 本插件的操作队列满了，Hook 没有运行 | /note 没有运行：插件正忙，请稍后再试 |

## ui.render

`on('ui.render', { site, id? }, async (ctx, e, next) => …)` 在 MCode 需要绘制某个 Site 时调用。`e` 由 MCode 决定：状态条是 `{ site: 'above-prompt' }`，面板是 `{ site: 'pane', id }`，背景是 `{ site: 'backdrop', props }`。即将发布 编排状态条各行的 `above-prompt-list` 是 `{ site: 'above-prompt-list', props: { rows } }`，见[状态条行编排](https://agent.minimaxi.com/docs/extension/interface.md#above-prompt-list)。背景的 `e.props` 说明当前生效的是哪个插件的哪个主题，见[界面：背景](https://agent.minimaxi.com/docs/extension/interface.md#backdrop)。一个 Site 由所有匹配的插件分层绘制，每层的绘制里都要保留 `await next()`。

渲染链、什么时候重绘、绘制里能做什么，见[界面：渲染链](https://agent.minimaxi.com/docs/extension/interface.md#render-chain)。

## 示例：统计工具调用次数

下面这个扩展在状态条上显示本会话主 Agent 调用工具的次数和最近一次的工具名，一轮对话出错结束时弹一条提示。

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({
  calls: { default: 0 },
  lastTool: { default: '' },
});

// 让编辑器知道 ctx.state 有哪些键、值是什么类型
declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // 主 Agent 每调用一次工具就记一次。子 Agent 的调用带 agentId，这里跳过
  on('tool.call', async (ctx, e) => {
    if (e.agentId !== undefined) return;
    await ctx.state.update('calls', (n) => n + 1);
    // 绘制读过这两个键，写入后状态条会自己重绘
    await ctx.state.set('lastTool', e.toolName);
  });

  // 一轮对话出错结束时提示一下
  on('turn.complete', async (ctx, e) => {
    if (e.agentId === undefined && e.status === 'error') {
      await ctx.ui.toast('上一轮对话出错结束', { tone: 'warning' });
    }
  });

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
    const last = ctx.state.get('lastTool');
    return (
      <Box direction="column" gap="1">
        <Box direction="row" gap="2" align="center">
          <Text size="sm" tone="secondary">
            {`本会话调用工具 ${ctx.state.get('calls')} 次${last ? `，最近一次：${last}` : ''}`}
          </Text>
          <Button
            key="reset"
            label="清零"
            icon="refresh"
            variant="plain"
            onPress={async () => {
              await ctx.state.set('calls', 0);
            }}
          />
        </Box>
        {/* 其他插件画在状态条上的内容 */}
        {await next()}
      </Box>
    );
  });
};
```

`ctx.state` 只属于当前会话，写入后读过它的绘制会自动重绘，所以 Hook 里不需要调用 `ctx.ui.invalidate()`。

## 出错与暂停

扩展出错只影响它自己，不会影响对话。

### 时间限制

| 限制 | 超出时 |
| - | - |
| 一次调用（一个观察事件、一次按钮操作、一次命令、一次绘制）自身耗时最多 10 秒 | 报 `EXTENSION_HOOK_EXPIRED`，这次调用被中止 |
| 其中一段同步代码最多连续运行 2 秒 | 报 `timeout` |
| 一次绘制（整条渲染链）从开始到结束最多 30 秒，等待 `ctx` 请求的时间也算在内 | 报 `EXTENSION_RENDER_DEADLINE`，整条渲染链作废，整个 Site 回落到宿主默认视图，所有插件的内容一起消失 |

"自身耗时"只算你的代码在运行的时间。等待 `ctx` 请求（等 MCP 服务器、等用户处理授权卡片、等模型回复）的时间不算在内。

Hook 抛出的错误报 `thrown`，消息里带着错误内容。

### 连续失败后暂停

同一个 Hook 在同一个会话里**连续 3 次**出错或超时，就会在这个会话里暂停，报 `EXTENSION_DISABLED`。中间成功一次，计数清零。

* 暂停只影响当前会话，其他会话里的同一个扩展照常运行。
* 暂停的那一层在状态条或面板上会被跳过，其他插件照常显示。只有某个位置上的所有层都暂停时，才显示"已暂停 · 本会话"和"连续 3 次出错或超时，已在本会话暂停"，并提供"重试"按钮。
* 点"重试"会清除这个插件在本会话的暂停状态。修好代码后重新加载的新版本也会重新计数。
* 绘制如果在等待 `ctx` 请求时到了截止时间，不计入暂停；截止时间到时还在运行自己代码的绘制才计入。

### 运行环境崩溃

扩展代码在 MCode 单独准备的运行环境里执行。死循环或者内存不断增长会让这个运行环境崩溃并重启，报 `EXTENSION_WORKER_CRASHED`，正在进行的调用都会失败。如果能确定是哪个扩展的哪个版本导致的，MCode 会暂停这个版本，界面上显示"插件卡死、崩溃或加载失败，已在本会话暂停"，同样可以点"重试"。加载失败也会这样显示。

### 排队上限

在每个会话里，每个插件有两个常驻队列，按到达顺序逐个运行：一个是用户操作的队列，按钮操作和 `/` 命令共用；另一个是观察事件的队列。前一个 Hook 还没结束，同一个队列里后面的就排队等它。最常见的情况是 `ctx.mcp.call` 弹出的授权卡片还没处理，Hook 一直在等。

| 排队的内容 | 上限（含正在运行的那个） | 超出时 |
| - | - | - |
| 按钮操作和命令 | 合计 10 个 | 最新的被拒绝。按钮操作报 `GESTURE_QUEUE_FULL`，用户看到"操作过于频繁，请稍后再试"；命令报 `COMMAND_BUSY`，用户看到"/note 没有运行：插件正忙，请稍后再试" |
| 观察事件 | 32 个 | 最新的被丢弃，`inspect.runtime.diagnostics` 记一条 `GESTURE_QUEUE_FULL` |

命令在队列里等待的时间也算在 15 秒的超时里，超时报 `COMMAND_TIMEOUT`，见 [command.run](#command-run)。

所有诊断码的含义和修复方法见[诊断码](https://agent.minimaxi.com/docs/extension/errors.md)。

## 下一步

> [card] [扩展 API](https://agent.minimaxi.com/docs/extension/api.md)
>
> 在 Hook 里保存状态、调用 MCP、填写输入框、调用模型、添加 `/` 命令。

> [card] [界面：Site 与元素](https://agent.minimaxi.com/docs/extension/interface.md)
>
> 状态条、面板、渲染链和元素。

> [card] [测试与排错](https://agent.minimaxi.com/docs/extension/testing.md)
>
> 写测试，用 inspect 查看诊断。

> [card] [诊断码](https://agent.minimaxi.com/docs/extension/errors.md)
>
> 每个诊断码的含义和修复方法。
