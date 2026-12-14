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

# 扩展 API

> 在 Hook 和回调里用 ctx 保存状态、调用 MCP、提示用户、填写输入框、调用模型、启动后台子 Agent、添加 / 命令和设置主题。

每个 Hook 的第一个参数是 `ctx`。扩展能做的事情都通过它完成：保存数据、调用插件的 MCP 工具、弹提示、往输入框里填文字、调用模型、启动后台子 Agent、添加 `/` 命令、设置主题、读取会话信息。这页按任务介绍 `ctx` 的每个部分，每节给一个例子。

定时用 [`ctx.clock`](#clock)。要访问文件或网络，通过插件自带的 MCP 工具，见[调用 MCP 工具](#mcp-call)。

本页示例大多画在状态条上。**状态条**是会话输入框上方、输入框边框里的一条区域，所有插件共用这一条，每个插件在里面画一两行，在代码里对应的 Site 是 `above-prompt`。**面板**是会话右侧"侧边面板"里的一个标签页，和"文件""浏览器"这些标签页并列，在代码里对应的 Site 是 `pane`。详见[界面](https://agent.minimaxi.com/docs/extension/interface.md#sites)。

> [!NOTE]
>
> 开发目录里的 `.minimax-plugin/types/` 和本页不一致时，方法签名以类型文件为准。

## 使用 ctx 的规则

* **只有 Hook 能拿到 `ctx`。** 按钮、输入框、定时器、`ctx.store.onDidChange` 的回调直接用外层 Hook 的 `ctx`，见[注册 Hook](https://agent.minimaxi.com/docs/extension/events.md#register)。
* **完整书写。** 写成 `ctx.state.set(…)`、`ctx.mcp.call('notes', 'sync')`，不要解构或起别名，也不要把 `ctx` 传给别的函数，否则报 [`EXTENSION_CALL_SHAPE_INVALID`](https://agent.minimaxi.com/docs/extension/errors)。
* **身份跟着调用走。** 每次 `ctx` 调用都按当前正在运行的一次调用（Invocation）确定身份和权限。按钮回调用的虽然是绘制时的 `ctx`，但它按"按钮操作"执行，不按"绘制"执行。
* **一次调用结束后不能再用。** 在模块顶层调用 `ctx`，或者一次调用已经结束后还有没等完的异步代码去用 `ctx`，会抛 [`INVOCATION_SETTLED`](https://agent.minimaxi.com/docs/extension/errors)。`ctx.command.register`、`ctx.theme.set` 这类调用也一样。需要的操作都要 `await`。

```tsx theme={null}
// 错：没有 await，onPress 已经结束，toast 执行时会抛 INVOCATION_SETTLED
onPress={() => {
  ctx.mcp.call('notes', 'sync').then(() => ctx.ui.toast('已同步'));
}}

// 对：await 每一步
onPress={async () => {
  await ctx.mcp.call('notes', 'sync');
  await ctx.ui.toast('已同步');
}}
```

### calls: 是怎么来的

预览和 `test` 会静态扫描整个模块，把所有完整书写的 `ctx.<分组>.<方法>(…)` 记下来，形成这个扩展的 `calls:` 列表；`ctx.mcp.call` 按 server 名分别记录，`ctx.command.register`、`ctx.command.list`、`ctx.theme.set`、`ctx.theme.clear` 也按同样的写法记录。`calls:` 不需要手写，让 Agent 运行 `inspect`，就能在 `source` 部分看到它。

运行时只允许调用 `calls:` 里有的方法和 MCP 服务器，其他调用报 [`CALL_NOT_DECLARED`](https://agent.minimaxi.com/docs/extension/errors)。所以文档里说"需要在 `calls:` 中声明"，意思就是在模块里按完整写法写出这个调用。

## 保存状态

扩展有两种保存数据的方式：

| | `ctx.state` | `ctx.store` |
| - | - | - |
| 范围 | 每个插件在每个会话里一份 | 每个插件一份，所有会话共用 |
| 需要先声明 | 是，用 `defineState` | 否 |
| 读取 | 同步，`ctx.state.get(key)` | 异步，`await ctx.store.get(key)` |
| 写入后自动重绘 | 是，读过这个键的绘制会重画 | 否，要自己调用 `ctx.ui.invalidate()` |
| 重新加载后 | 保留 | 保留 |
| Runtime 重启后 | 丢失，回到默认值 | 保留 |
| 单个值上限 | 64 KB | 256 KB |
| 总量上限 | 每个插件每个会话 1 MB | 每个插件 8 MB |

一般情况下，界面上要显示的、只和当前会话有关的数据放 `ctx.state`；要跨会话、跨重启保留的数据放 `ctx.store`。

### ctx.state

先在 `hooks/state.ts` 里用 `defineState` 声明有哪些键和默认值，再从模块里导出 `state`：

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({ turns: { default: 0 } });

// 让编辑器知道 ctx.state 有哪些键、值是什么类型
declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.tsx theme={null}
export { state } from './state';
```

* `defineState` 的参数必须是对象字面量，否则报 [`EXTENSION_STATE_SHAPE_INVALID`](https://agent.minimaxi.com/docs/extension/errors)。最多 256 个键，键名由字母、数字和 `_ $ . -` 组成，最长 128 个字符。
* `ctx.state.get(key)` 同步返回值。
* `await ctx.state.set(key, value)` 写入新值。
* `await ctx.state.update(key, (value) => newValue)` 根据当前值算出新值。
* 写入的值要和默认值是同一种 JSON 类型（默认值是数字，就只能写数字），否则报 `ARGUMENT_INVALID`。默认值是 `null` 时可以写任意 JSON；数组和对象只看是不是数组、对象，不检查内部结构。
* 单个值序列化后不能超过 64 KB，本插件在一个会话里的状态合计不能超过 1 MB，超出也报 `ARGUMENT_INVALID`。
* 只能写 `defineState` 里声明过的键，写其他键会抛 `EXTENSION_SERVICE_FAILED`。
* 绘制里不能写 `ctx.state`，静态扫描报 [`EXTENSION_RENDER_SIDE_EFFECT`](https://agent.minimaxi.com/docs/extension/errors)，运行时报 [`STATE_WRITE_IN_RENDER`](https://agent.minimaxi.com/docs/extension/errors)。
* 改了 `defineState` 之后重新加载，已删除的键会被丢弃；类型变了的键会回到默认值，并记一条 `EXTENSION_STATE_SHAPE_INVALID` 诊断。

### ctx.store

`ctx.store` 是一个键值存储，值可以是任意 JSON：

| 方法 | 说明 |
| - | - |
| `await ctx.store.get(key)` | 读取，没有时返回 `undefined` |
| `await ctx.store.set(key, value)` | 写入 |
| `await ctx.store.delete(key)` | 删除 |
| `await ctx.store.keys()` | 列出所有键 |
| `ctx.store.onDidChange((change) => …)` | 监听变化，`change` 是 `{ key, value }`，返回 `{ dispose() }` |

键要匹配 `^[A-Za-z0-9._-]{1,128}$`，并且不能是 `.` 或 `..`。单个值不超过 256 KB，每个插件的存储合计不超过 8 MB。键不合法或超出上限时，调用抛 `EXTENSION_SERVICE_FAILED`，`message` 里写着原因。

数据写在本机文件里，重启 Runtime 后仍在，撤下预览也不会删除。

预览中的扩展读取时能看到已安装版本的数据，但写入只进入本会话的预览副本，不会改动已安装版本的数据。`onDidChange` 只会收到监听者能看到的写入：预览副本的写入只通知同一个会话的预览；已安装数据的写入通知所有会话，预览中已经改过同一个键的除外。

写入 `ctx.store` 后，调用 `ctx.ui.invalidate()` 让绘制重画。

### 示例：本会话轮数和累计轮数

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // 其他会话改了 total 时，这里也重绘一次。
  // 监听会在这次激活结束（重新加载、撤下）时自动移除，session.start 每次激活只触发一次，不会重复注册。
  on('session.start', (ctx, e) => {
    ctx.store.onDidChange((change) => {
      if (change.key === 'total') ctx.ui.invalidate();
    });
  });

  on('turn.complete', async (ctx, e) => {
    if (e.agentId !== undefined) return;
    // ctx.state：只属于本会话，绘制读过它，写入后自动重绘
    await ctx.state.update('turns', (n) => n + 1);
    // ctx.store：本插件所有会话共用，写入不会触发重绘
    const total = await ctx.store.get('total');
    await ctx.store.set('total', (typeof total === 'number' ? total : 0) + 1);
    ctx.ui.invalidate();
  });

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
    const total = await ctx.store.get('total');
    return (
      <Box direction="column" gap="1">
        <Text size="sm" tone="secondary">
          {`本会话 ${ctx.state.get('turns')} 轮，累计 ${typeof total === 'number' ? total : 0} 轮`}
        </Text>
        {await next()}
      </Box>
    );
  });
};
```

`hooks/state.ts` 用上面声明 `turns` 的那份。

## 调用 MCP 工具

```ts theme={null}
const result = await ctx.mcp.call(server, tool, args, { signal });
```

| 参数 | 说明 |
| - | - |
| `server` | MCP 服务器名，**必须写字符串字面量** |
| `tool` | 工具名 |
| `args` | 可选，传给工具的参数，任意 JSON |
| `signal` | 可选，`AbortSignal`，用来取消，见[取消](#cancel) |

### 找到哪个服务器

`server` 按下面的顺序查找：

1. 本插件包里声明的同名 MCP 服务器（`*.mcp.json`，并列在 manifest 的 `mcpServers` 里）。本插件的服务器总是优先。
2. 用户自己配置的同名 MCP 服务器，以及其他插件的同名服务器。

调用其他插件的服务器时写成 `'<插件名>/<服务器名>'`。名字只有一个匹配时，直接写服务器名也能找到；本插件没有同名服务器，而同一个名字匹配到不止一个服务器（用户配置的或其他插件的）时，报 [`MCP_SERVER_AMBIGUOUS`](https://agent.minimaxi.com/docs/extension/errors)，要改成 `'<插件名>/<服务器名>'`。

### 权限

`ctx.mcp.call` 按 Agent 的权限规则处理：

* 已有允许规则：直接放行。
* 有拒绝规则：抛 [`PERMISSION_DENIED`](https://agent.minimaxi.com/docs/extension/errors)。
* 需要询问：弹出标准的授权卡片，卡片上标明是哪个插件发起的。卡片上的允许选项"仅本对话"只放行这一次调用，下次调用还会再问；不管怎么回复都不会保存权限规则。
* 预览中的扩展不继承已安装版本的允许规则。
* 卡片会一直等用户处理。想限制等待时间，传入 `signal`。

每个插件在一个会话里有两个队列：按钮操作和 `/` 命令共用一个，观察事件一个。前一个 Hook 还没结束，同一个队列里后面的就排队。等卡片的调用会占住它所在的队列：从按钮操作或命令里发起时，后续的按钮操作和命令排在它后面，合计最多 10 个（含正在运行的那个），再多时按钮操作报 [`GESTURE_QUEUE_FULL`](https://agent.minimaxi.com/docs/extension/errors)，命令报 `COMMAND_BUSY`；从观察事件里发起时，后续的观察事件排在它后面，最多 32 个，再多直接丢弃，`inspect.runtime.diagnostics` 记一条 `GESTURE_QUEUE_FULL`。见[排队上限](https://agent.minimaxi.com/docs/extension/events.md#queue)。

绘制里调用 `ctx.mcp.call` 也会这样询问，但等待随绘制一起结束：到了绘制的截止时间，或者这个位置有了更新的绘制，卡片会撤回，调用抛 `CANCELLED`。

| 情况 | 结果 |
| - | - |
| 用户拒绝、关闭卡片，或者停止了这一轮对话 | `PERMISSION_DENIED` |
| 撤下或重新加载预览，或者 `signal` 被中止 | `CANCELLED` |
| 权限检查或发起授权请求本身失败 | `PERMISSION_REQUIRED` |

### 频率限制

每个插件每分钟最多调用 60 次，超出报 [`MCP_CALL_RATE_LIMITED`](https://agent.minimaxi.com/docs/extension/errors)。

### 返回什么

成功时返回 MCP 的结果：

| 字段 | 类型 | 说明 |
| - | - | - |
| `content` | `{ type, ... }[]` | 内容块列表。文本块是 `{ type: 'text', text }` |
| `isError` | `boolean`，可能没有 | 工具自己报告出错时为 `true`。这种情况不抛错，正常返回 |

找不到服务器或工具、调用中途失败等情况会抛错，错误的 `message` 说明原因。

类型文件里还有一个 `McpCallOutcome` 类型，表示一次失败的调用走到了哪一步：

| 取值 | 含义 |
| - | - |
| `not_dispatched` | 请求没有发到 MCP 服务器，工具肯定没有执行 |
| `provider_reported` | 服务器返回了结果，但标记为出错（即 `isError: true`） |
| `unknown_after_dispatch` | 请求已经发出，但不知道结果，工具可能已经执行了 |

> [!NOTE]
>
> 当前版本里，这个值由 MCode 记录在自己的调用记录里，扩展收到的错误只带 `code` 和 `message`。对可能已经执行的操作（如写入、发送），不要因为抛错就直接重试。

### 示例：同步按钮

插件包里自带一个 `notes` MCP 服务器。按下按钮后调用它的 `sync` 工具，最多等 30 秒。

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button } from '@minimax/mcode-plugin-extension/ui';

export const register: Register = (on) => {
  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => (
    <Box direction="column" gap="1">
      <Button
        key="sync"
        label="同步笔记"
        icon="refresh"
        onPress={async () => {
          // 最多等 30 秒（包括等用户处理授权卡片的时间），到时取消
          const controller = new AbortController();
          const timer = ctx.clock.after(30_000, () => controller.abort());
          try {
            // server 名写字面量：本插件自带的 notes 服务器
            const result = await ctx.mcp.call('notes', 'sync', { scope: 'session' }, {
              signal: controller.signal,
            });
            const first = result.content[0];
            const text = first?.type === 'text' ? String(first.text) : '已同步';
            await ctx.ui.toast(text, { tone: result.isError ? 'danger' : 'success' });
          } catch (error) {
            const code = (error as { code?: string }).code;
            await ctx.ui.toast(
              code === 'PERMISSION_DENIED' ? '没有获得授权' : code === 'CANCELLED' ? '已取消' : '同步失败',
              { tone: 'warning' },
            );
          } finally {
            timer.dispose();
          }
        }}
      />
      {await next()}
    </Box>
  ));
};
```

## 提示用户和控制界面

| 方法 | 说明 |
| - | - |
| `await ctx.ui.toast(text, { tone? })` | 弹一条 toast 提示。`tone` 可以是 `secondary`、`success`、`warning`、`danger` |
| `ctx.ui.invalidate()` | 要求重绘本插件的绘制。写了 `ctx.store` 或者有了新数据时调用 |
| `await ctx.ui.open({ id, title, focus? })` | 在会话侧边面板里打开本插件的面板 `id`，已打开时只更新标题 |
| `await ctx.ui.close(id)` | 关闭本插件的面板 `id`，没打开时什么也不做 |

toast 的文字最多 500 个字符，超出的部分被截掉。每个插件每分钟最多 6 条，超出的会被丢弃，调用本身不报错，`inspect` 里会记一条 `toast.dropped`。

```tsx theme={null}
await ctx.ui.toast('已保存', { tone: 'success' });
```

`focus: true` 留给用户按下按钮的时候用，观察事件里打开面板时不带 `focus`。每个插件在一个会话里最多同时打开 16 个面板。面板的打开、关闭、焦点规则和重绘时机详见[界面](https://agent.minimaxi.com/docs/extension/interface.md)。

## 往输入框里填文字

```ts theme={null}
const filled = await ctx.prompt.fill({ text, mode });
```

把文字写进本会话的输入框草稿。**不会自动发送**，用户看过之后自己决定发不发。任何一次调用都可以使用：按钮、输入框、定时器、观察事件，甚至绘制。

| `mode` | 行为 |
| - | - |
| `replace`（默认） | 替换整个草稿，包括 @ 引用。**只在草稿为空时写入**，草稿不为空时不动它 |
| `append` | 在草稿末尾追加文字，保留用户已经写的内容和 @ 引用，草稿不为空也能写 |

返回值：

| 返回 | 含义 |
| - | - |
| `{ written: true }` | 输入框接受了这次写入 |
| `{ written: false, reason: 'draft' }` | 用的是 `replace`，但草稿不为空 |
| `{ written: false, reason: 'modal' }` | 有对话框开着 |
| `{ written: false, reason: 'no-composer' }` | 当前没有可用的输入框 |

返回 `written: true` 也不保证一定写入：用 `replace` 时如果用户正在打字，会放弃写入，保留用户的文字；写入那一刻如果刚好弹出对话框，两种模式都会放弃。

```tsx theme={null}
const filled = await ctx.prompt.fill({ text: '请检查本次改动的风险。' });
if (!filled.written && filled.reason === 'draft') {
  await ctx.ui.toast('输入框里已经有内容了');
}
```

## 给出灰色建议

```ts theme={null}
const shown = await ctx.prompt.suggest({ text });
```

把一行文字作为输入框里的灰色建议显示，用户按 Tab 或右方向键采纳。它不会写进草稿，也不会发送。

* `text` 只能有一行，去掉空白后不能为空，最长 120 个字符，否则报 `ARGUMENT_INVALID`。
* 建议位只有一个，以最后一次有效写入为准，之后到来的 MCode 自带建议也一样，谁都没有优先权。
* 下一轮对话开始时建议被清除。
* 任何一次调用都可以使用。

返回值：

| 返回 | 含义 |
| - | - |
| `{ isShown: true }` | 文字占到了建议位。不代表用户一定看到了 |
| `{ isShown: false, reason: 'draft-not-empty' }` | 草稿不为空 |
| `{ isShown: false, reason: 'turn-running' }` | 对话正在进行 |
| `{ isShown: false, reason: 'dismissed' }` | 用户关掉了建议、其他会话的输入框在前台、建议功能被关闭，或者建议位拒绝了这次写入 |
| `{ isShown: false, reason: 'no-turn' }` | 建议位还没有对应的对话轮次，例如会话里还没进行过对话 |
| `{ isShown: false, reason: 'no-composer' }` | 当前没有可用的输入框（2 秒内没有输入框响应） |

```tsx theme={null}
on('turn.start', async (ctx, e) => {
  if (e.prompt?.text.includes('发布')) {
    const shown = await ctx.prompt.suggest({ text: '记得先跑一遍测试' });
    if (!shown.isShown) console.log(shown.reason);
  }
});
```

## 读取草稿

```ts theme={null}
const draft = await ctx.prompt.read(); // { text }
```

返回本会话输入框草稿的纯文本，@ 引用以文字形式出现。状态条上的内容不算草稿。

* 模块里要按完整写法写出 `ctx.prompt.read()`，它才会进入 [`calls:`](#calls)，否则运行时报 `CALL_NOT_DECLARED`。
* 2 秒内没有输入框响应时抛 [`PROMPT_READ_UNAVAILABLE`](https://agent.minimaxi.com/docs/extension/errors)。
* 任何一次调用都可以使用。

用法见下一节的示例。

## 调用模型

```ts theme={null}
const reply = await ctx.model.complete({ model, prompt, system, maxTokens, timeoutMs, signal });
```

用你给的输入做一次推理，不弹确认。

| 参数 | 说明 |
| - | - |
| `model` | 必填，格式是 `provider/model`。可以直接用 `ctx.session.model`，即本会话下一轮会用的模型 |
| `prompt` | 必填，用户消息 |
| `system` | 可选，系统提示词 |
| `maxTokens` | 可选，默认 1024，不超过模型的输出上限（最多 64000） |
| `timeoutMs` | 可选，没有默认值，最大 2147483647 |
| `signal` | 可选，用来取消 |

* **只发送你给的内容。** 对话历史、工具、Agent 的系统提示词和思考设置都不附带。
* 使用本会话的账号和额度，主对话进行中也能调用。用量单独记录，不计入主对话的这一轮。
* 结果只返回给调用者，不会进入对话。要显示、填进输入框或保存，自己处理。
* 参数错误或者一次调用已经结束时抛错；模型服务出错不抛错，看返回值。

返回值先看 `isAnswered`：

| 返回 | 含义 |
| - | - |
| `{ isAnswered: true, text, usage? }` | 拿到了回复 |
| `{ isAnswered: false, reason: 'empty-reply' }` | 模型回复为空 |
| `{ isAnswered: false, reason: 'timeout' }` | 超过了 `timeoutMs` |
| `{ isAnswered: false, reason: 'aborted' }` | `signal` 被中止，或者一次调用已经结束 |
| `{ isAnswered: false, reason: 'model-unavailable' }` | 模型不可用 |
| `{ isAnswered: false, reason: 'provider-error' }` | 模型服务返回错误 |

`usage`（`{ inputTokens, outputTokens }`）在失败时也可能有。

### 示例：给草稿起标题

按下按钮后读取草稿，让模型起一个标题，显示在状态条上；再按一下把标题追加到草稿末尾。

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({
  title: { default: '' },
  busy: { default: false },
});

declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Spinner, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
    const title = ctx.state.get('title');
    return (
      <Box direction="column" gap="1">
        <Box direction="row" gap="2" align="center" wrap>
          {ctx.state.get('busy') ? (
            <Spinner label="正在起标题" />
          ) : (
            <Button
              key="make-title"
              label="给草稿起标题"
              icon="edit"
              variant="plain"
              onPress={async () => {
                // 读草稿：模块里写了 ctx.prompt.read()，它就会进入 calls:
                const draft = await ctx.prompt.read();
                if (draft.text.trim() === '') {
                  await ctx.ui.toast('输入框是空的');
                  return;
                }
                await ctx.state.set('busy', true);
                try {
                  // 用本会话下一轮会用的模型；不带对话历史和工具
                  const reply = await ctx.model.complete({
                    model: ctx.session.model,
                    system: '只输出一个不超过 15 个字的标题，不要标点。',
                    prompt: draft.text,
                    maxTokens: 64,
                    timeoutMs: 20_000,
                  });
                  if (reply.isAnswered) {
                    await ctx.state.set('title', reply.text.trim());
                  } else {
                    await ctx.ui.toast(`没有拿到回复：${reply.reason}`, { tone: 'warning' });
                  }
                } finally {
                  await ctx.state.set('busy', false);
                }
              }}
            />
          )}
          {title ? <Text size="sm" truncate>{title}</Text> : undefined}
          {title ? (
            <Button
              key="append-title"
              label="加到草稿末尾"
              variant="plain"
              onPress={async () => {
                // append 不受草稿非空限制，也不会发送
                const filled = await ctx.prompt.fill({ text: `\n标题：${ctx.state.get('title')}`, mode: 'append' });
                if (!filled.written) await ctx.ui.toast(`没有写入：${filled.reason}`);
              }}
            />
          ) : undefined}
        </Box>
        {await next()}
      </Box>
    );
  });
};
```

## 启动后台子 Agent

```ts theme={null}
const started = await ctx.agent.spawn({ prompt, description, agentType, model });
// started 是 { agentId, model }
```

在本会话里启动一个后台子 Agent，立即返回，不等它跑完。

| 参数 | 说明 |
| - | - |
| `prompt` | 必填，交给子 Agent 的任务 |
| `description` | 可选，最多 50 个字符，默认取 `prompt` 的前五个词 |
| `agentType` | 可选，默认 `worker`；只读排查用 `explore`；也可以是内置或插件提供的其他 Agent 名 |
| `model` | 可选，`provider/model`，默认用这个 Agent 自己的模型，再退回本会话的模型 |

* **不弹确认。** 启动本身不询问用户；子 Agent 自己调用工具时，按常规权限规则询问。
* **结果只发给本插件。** 子 Agent 的结果不会交给主 Agent，压缩摘要里也不会提到它。它结束时，本插件会收到一个带同一 `agentId` 的 [`turn.complete`](https://agent.minimaxi.com/docs/extension/events#turn-events)，其中 `answer` 是最终回复（最多 32 KB，被截断时 `answerTruncated: true`），`reason` 是 `answer`、`aborted`、`refusal` 或 `error`。没有回复时 `answer` 是空字符串；MCode 没来得及读到回复时没有 `answer` 字段，这时 `reason` 仍可能是 `answer`，所以使用前先检查 `answer` 本身。这个事件最多可能在子 Agent 结束后 10 秒才到。
* **记住 `agentId`。** 把它存进 `ctx.state`，用来认出对应的 `turn.complete`。没有插件在监听时到达的结果不会重发。
* **并发上限。** 每个插件在一个会话里同时运行的子 Agent 数不能超过会话的子 Agent 上限，超出时报 [`AGENT_CONCURRENCY_LIMIT`](https://agent.minimaxi.com/docs/extension/errors)（消息里有当前数量和上限）。会话本身满了也报同样的错误。`agentType` 不存在报 `AGENT_UNKNOWN_TYPE`，其他启动失败报 `AGENT_START_FAILED`。
* **子 Agent 属于会话。** 重新加载或撤下插件后，子 Agent 仍会继续运行；删除会话会结束它。用户在对话里点停止时，它也会和会话里其他后台子 Agent 一样停下（除非用户关闭了 `conversation.stopSubAgent`），这时 `reason` 为 `aborted`。
* 它会出现在工作区面板的 Subagents 栏里，用户可以打开查看它的对话。它不是后台任务。

`await ctx.agent.list()` 列出本会话的子 Agent（包括已结束的），和 Subagents 栏的数据一致，不包括主会话、Bash 任务和其他会话的子 Agent。每项包含：

| 字段 | 说明 |
| - | - |
| `id` | 子会话 id，和 `turn.complete` 的 `agentId` 相同 |
| `description` | 任务描述或会话标题 |
| `type` | Agent 名 |
| `status` | `pending`、`running`、`waiting`、`idle`、`completed`、`failed`、`killed` |
| `parentId` | 可能没有，嵌套的子 Agent 的上级 |
| `spawnedBy` | 可能没有，启动它的插件 id |
| `name` | 可能没有，显示名 |

不返回提示词、结果、模型和 token 数。

### 示例：后台查找 TODO

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({
  agentId: { default: '' },
  summary: { default: '' },
});

declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Spinner, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // 子 Agent 结束时，本插件会收到带同一个 agentId 的 turn.complete
  on('turn.complete', async (ctx, e) => {
    if (e.agentId === undefined || e.agentId !== ctx.state.get('agentId')) return;
    await ctx.state.set('agentId', '');
    // reason 为 answer 时也可能拿不到 answer，先检查 answer 本身
    if (e.answer !== undefined && e.answer !== '') {
      await ctx.state.set('summary', e.answer.split('\n')[0] ?? '');
      await ctx.ui.toast('排查完成', { tone: 'success' });
    } else {
      await ctx.ui.toast(`子 Agent 没有给出结果（${e.reason ?? e.status}）`, { tone: 'warning' });
    }
  });

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
    const running = ctx.state.get('agentId') !== '';
    const summary = ctx.state.get('summary');
    return (
      <Box direction="column" gap="1">
        <Box direction="row" gap="2" align="center">
          {running ? (
            <Spinner label="后台排查中" />
          ) : (
            <Button
              key="spawn"
              label="后台找 TODO"
              icon="search"
              variant="plain"
              onPress={async () => {
                // 不弹确认，立即返回，不等子 Agent 跑完
                const started = await ctx.agent.spawn({
                  prompt: '列出工作区里所有 TODO 注释，第一行写总数。',
                  description: '查找 TODO',
                  agentType: 'explore',
                });
                await ctx.state.set('agentId', started.agentId);
              }}
            />
          )}
          {summary ? <Text size="sm" tone="secondary" truncate>{summary}</Text> : undefined}
        </Box>
        {await next()}
      </Box>
    );
  });
};
```

`ctx.state` 在 Runtime 重启后会丢失，正在运行的子 Agent 的 `agentId` 也会一起丢。需要跨重启跟踪时，把 `agentId` 存进 `ctx.store`。

## 添加 `/` 命令

即将发布

插件可以往输入框的 `/` 菜单里加命令。用户在菜单里选中它，或者输入 `/<命令名> 参数` 后按回车，你的 [`command.run`](https://agent.minimaxi.com/docs/extension/events#command-run) Hook 就会运行。命令的内容不会发给模型。

```ts theme={null}
const registered = await ctx.command.register({ name, description, argumentHint });
// registered 是 { command }，即注册的命令名
```

| 参数 | 说明 |
| - | - |
| `name` | 必填，命令名，不带 `/`。要写字符串字面量，匹配 `^[A-Za-z0-9_-]{1,64}$`，不能是内置命令的名字 |
| `description` | 必填，1 到 200 个字符，显示在菜单里 |
| `argumentHint` | 可选，1 到 64 个字符，比如 `<内容>`、`[name]`，显示在命令名后面 |

参数要写成只含这三个键的对象字面量，写法规则和对应的诊断见[静态规则](https://agent.minimaxi.com/docs/extension/events.md#static-rules)。运行时参数不合法，或者 `name` 不在预览时扫描到的命令里，报 `ARGUMENT_INVALID`。

注册之后，再用 `on('command.run', { command: '<命令名>' }, …)` 处理这个命令。`e.args`、返回值和运行时机见 [command.run](https://agent.minimaxi.com/docs/extension/events.md#command-run)。

### 在 session.start 里注册

* **命令只在注册它的会话和这次激活里有效。** 激活结束时命令随之移除（见下方），所以在 `session.start` 里注册，每个命令调用一次，不要放在循环里。两个会话列出的命令可以不同。
* **用 `try/catch` 包起来。** 名字可能已被内置命令、Skill 或其他插件占用，这时 `register` 会抛错，见下一节。
* **先恢复，再注册。** 有命令的插件在 `session.start` 运行前，最多等 3 秒读取用户的 Skill 列表。`command.run` 可能在 `session.start` 跑完之前就到达，所以如果 `session.start` 里要恢复数据（比如主题），先恢复再注册命令，免得恢复的旧值覆盖用户刚运行的命令所做的修改。
* **重复注册不花额度。** 再次注册完全相同的内容什么也不做；改了名字的大小写、`description` 或 `argumentHint`，会更新菜单里那一项。

撤下、停用、卸载、重新加载插件，以及删除会话，都会移除它注册的命令。重新加载后的新版本在自己的 `session.start` 里重新注册，这中间菜单里可能短暂缺少这些命令。

### 名字被占用时

| 码 | 什么时候 |
| - | - |
| `COMMAND_NAME_RESERVED` | 名字是内置命令，或者这次激活开始时有 Skill 用了这个名字：Skill 的运行名，或者 `/` 菜单里显示的名字（内置的 `mavis-` 开头的 Skill 在菜单里不显示这个前缀）。错误消息不说是哪个 Skill |
| `COMMAND_NAME_TAKEN` | 本会话里另一个插件先注册了这个名字，错误消息里写着是哪个插件 |

* 名字比较时不分大小写，`/Note` 和 `/note` 是同一个命令。你注册时的写法只决定菜单里怎么显示。
* 先注册的插件保住名字。没有等待队列，它离开之后，你要再注册一次，一般是在下一次 `session.start` 里。
* 检查的是这次激活开始时已有的 Skill，之后装上的 Skill 不会收回你已经注册的命令。
* 用户自己的 Skill 列表要到 `session.start` 才拿到，所以要在 `session.start` 里注册；更早注册（比如在绘制里）只对照内置命令和会话里的 Skill。用户 Skill 列表每次激活只读一次，最多等 3 秒；读不到或者来晚了，注册照常进行，`inspect` 里记一条 `EXTENSION_OBSERVE_FAILED`。

### 上限

| 限制 | 超出时 |
| - | - |
| 一个会话里所有插件的命令合计最多 32 个 | `register` 报 `COMMAND_LIMIT_REACHED` |
| 每次激活最多 64 次改动了命令的 `register` 调用 | `register` 报 `COMMAND_LIMIT_REACHED` |

完全相同的重复注册和被拒绝的注册不计数。

### 列出命令

`await ctx.command.list()` 返回本会话所有插件注册的命令，不包括内置命令。每项是 `{ pluginId, displayName?, name, description, argumentHint? }`，`displayName` 是插件的显示名。

### 用户怎么运行

* **菜单。** 插件命令列在内置命令和 Skill 后面，分在"插件命令"一组。每行显示 `/<命令名>`，有 `argumentHint` 时后面跟着它，右侧标着插件的显示名（没有显示名时用插件 id）。命令运行期间，这一行显示"运行中"。
* **从菜单里选中。** 没有 `argumentHint` 的命令选中后马上运行，`e.args` 是空字符串。有 `argumentHint` 的命令选中后，输入框里先填上 `/<命令名> `，用户补完参数再按回车。
* **直接输入。** 用户新输入的一行消息以 `/<命令名>` 开头时，按回车就会运行命令，任何输入模式下都一样，包括 Goal 模式。想把以命令名开头的文字发给模型，在 `/` 前面加一个词，或者再写一行。直接输入能运行的前提是没有同名的内置命令或 Skill；有同名的时，运行的是内置命令或 Skill。你注册之后才加上的同名 Skill 也一样，直接输入时它优先，但在菜单里选中你的那一项，运行的仍是你的命令。
* **只占一行。** 直接输入的命令只能写在一行里。草稿里有换行时，它会作为普通消息发给模型。
* **只认新消息。** 只有用户新输入的消息会运行命令。编辑之前的消息或排队中的消息时，菜单不列出插件命令，`/<命令名>` 会作为文字保存；预设提示词原样发送。草稿里有附件时，命令照样运行，附件留在草稿里，跟下一条消息一起发。
* **会话开始后才有。** 命令在 `session.start` 里注册，所以新对话发出第一条消息之后，菜单里才会列出插件命令。
* **发出后输入框就清空。** 用户发出命令后，命令文字就会从输入框清掉，无论结果如何都不会放回。只有参数过长（`COMMAND_ARGS_TOO_LONG`）在发出前被拒时，文字才留在输入框里。

### 用户看到的提示

命令运行后，`command.run` 返回的 `text` 以 toast 显示。没有结果时，用户看到下面的提示之一，`/note` 是实际的命令名：

| 提示 | 什么时候 |
| - | - |
| /note 不存在或已失效 | 运行的命令已经不在了 |
| /note 的参数过长 | `e.args` 超过 4096 个字符 |
| /note 没有运行：插件正忙，请稍后再试 | `COMMAND_BUSY`，本插件的操作队列满了 |
| /note 没有响应 | `COMMAND_UNHANDLED` |
| /note 运行出错 | `COMMAND_FAILED` |
| /note 暂时不可用：插件已暂停 | `COMMAND_PAUSED` |
| /note 暂时不可用：插件正在重新加载或已停用 | `COMMAND_RETIRED` |
| /note 超时，可能已经执行过 | `COMMAND_TIMEOUT` |
| /note 未能运行：该会话已不存在 | 会话已经被删除 |
| /note 未能运行，请重试 | 其他原因 |

各个码的含义见 [command.run](https://agent.minimaxi.com/docs/extension/events.md#command-run)。

这些是 MCode 统一的提示，说不出你的插件具体哪里不对，用户也拿不回输入框里的文字。所以能预料、能恢复的失败（比如参数不对、缺少前置条件），在 `command.run` 里用 `{ text }` 告诉用户怎么办，不要直接抛错。

### 示例：在状态条上记便签

`/note <内容>` 记一条便签，`/note-clear` 清空。状态条上显示最近 3 条。

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({
  notes: { default: [] as string[] },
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
import { Box, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // 命令在 session.start 里注册。名字可能已被内置命令、Skill 或其他插件占用，所以要 try/catch
  on('session.start', async (ctx, e) => {
    try {
      await ctx.command.register({
        name: 'note',
        description: '在状态条上记一条便签',
        argumentHint: '<内容>',
      });
    } catch (error) {
      console.warn(String(error));
    }
    try {
      await ctx.command.register({ name: 'note-clear', description: '清空状态条上的便签' });
    } catch (error) {
      console.warn(String(error));
    }
  });

  // matcher 必填，command 要写上面注册过的名字
  on('command.run', { command: 'note' }, async (ctx, e) => {
    // e.args 是用户在命令名后面输入的文字，已去掉首尾空白
    const text = e.args.slice(0, 80);
    if (text === '') return { text: '用法：/note <内容>' };
    // 只保留最近 3 条
    await ctx.state.update('notes', (notes) => [...notes, text].slice(-3));
    // 返回的 text 以 toast 显示给用户，不会发给模型
    return { text: `已记下：${text}` };
  });

  on('command.run', { command: 'note-clear' }, async (ctx, e) => {
    await ctx.state.set('notes', []);
    return { text: '便签已清空' };
  });

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
    const notes = ctx.state.get('notes');
    return (
      <Box direction="column" gap="1">
        {notes.length > 0 ? (
          <Text size="sm" tone="secondary" truncate>{`便签：${notes.join(' · ')}`}</Text>
        ) : undefined}
        {await next()}
      </Box>
    );
  });
};
```

## 设置主题

即将发布

插件可以给会话换上自己的主题：一张画在背景上的画面，加一套窗口配色。**背景**是主窗口里会话后面、所有面板下面的一层，插件主题生效时代替壁纸，在代码里对应的 Site 是 `backdrop`，详见[界面：背景](https://agent.minimaxi.com/docs/extension/interface.md#backdrop)。

```ts theme={null}
await ctx.theme.set({ backdrop, colors });
await ctx.theme.clear();
```

* **至少给一项。** `set` 要给 `backdrop` 和 `colors` 中的至少一个。参数为空，或者顶层、`backdrop`、`glass` 里有 MCode 不认识的字段，报 `ARGUMENT_INVALID`，消息里写着是哪个字段。出错时会话的主题保持原样。
* **每个会话只有一个主题。** `set` 整个替换当前主题，没写的字段就没有了。你第二次 `set` 会替换第一次的；另一个插件 `set`，会直接替换你的。主题不叠加，也不会恢复到之前的那个。
* **`clear` 清空本会话的主题。** 任何插件调用都会清空，不论主题是谁设置的。
* **在哪里都能调用。** 任何一次调用里都能用，包括绘制。如果当前主题是你设置的，再次 `set` 完全相同的参数什么也不做。
* 模块里写出 `ctx.theme.set`、`ctx.theme.clear`，它们才会进入 [`calls:`](#calls)。

### backdrop

`backdrop` 声明你要画背景。真正的画面由你的 `on('ui.render', { site: 'backdrop' }, …)` 画出来，可以用 `<Box>`、`<Text>`、`<Svg>`。

| 字段 | 说明 |
| - | - |
| `scene` | 必填，1 到 64 个字符。你给这个画面起的名字，绘制时从 `e.props.scene` 读回。一个插件可以有多个场景，按名字选画哪个 |
| `blur` | 可选，0 到 30，默认 0。给你画的这一层加模糊 |
| `dim` | 可选，0 到 100，默认 22。把你画的这一层压暗 |
| `glass` | 可选。回复行下面的阅读面：`{ blur?, tint?, opacity? }`，或者 `false` 表示不要阅读面 |

`glass` 的字段：

| 字段 | 说明 |
| - | - |
| `blur` | 0 到 30 像素，默认 8 |
| `tint` | 十六进制颜色，默认用面板颜色（`colors` 里写了 `surface-1` 时由它推导，否则由 `surface-0` 推导） |
| `opacity` | 0 到 1，默认用颜色自己的透明度 |

写 `glass: false` 时，回复行直接显示在画面上，能不能看清由你负责。

所有插件的背景层都会运行，不管主题是谁设置的。绘制里先看 `e.props.plugin` 和 `e.props.scene`，不是自己的主题就 `return next()`，否则会盖住别的插件的背景。`<Svg>` 的写法规则见[界面：背景](https://agent.minimaxi.com/docs/extension/interface.md#backdrop)。

### colors

`colors` 给出 2 到 7 个锚点颜色，MCode 根据它们推导出整套界面配色。

| 锚点 | 是否必填 |
| - | - |
| `surface-0` | 必填 |
| `text-primary` | 必填 |
| `surface-1` | 可选 |
| `text-secondary` | 可选 |
| `text-tertiary` | 可选 |
| `accent` | 可选 |
| `border` | 可选 |

颜色写十六进制：`#rgb`、`#rgba`、`#rrggbb` 或 `#rrggbbaa`。没写的锚点用 MCode 默认配色里的值，`accent` 用默认的蓝色，不会跟着你的 `surface` 走。

**对比度。** MCode 先按你写的原样测量文字锚点（`text-*`）在表面锚点（`surface-*`）上的对比度：

| 对比度 | 结果 |
| - | - |
| 有一对低于 3:1 | 整套配色被拒绝，`set` 抛 `THEME_PALETTE_REJECTED`。`message` 写明是哪个文字颜色、哪个表面颜色和它们的对比度，改这两个颜色中的一个 |
| 都不低于 3:1 | 配色被接受。低于 4.5:1 的文字颜色会被调深或调浅，尽量在它所在的表面上达到 4.5:1 |

每校正一个文字颜色、每有一个锚点用了默认值，`inspect` 里都会记一条 `THEME_PALETTE_ADJUSTED`，写明改了什么。

**生效后。** 你的配色代替用户主题包和壁纸的配色。主题生效期间，用户自己选的强调色和背景色不起作用；用户的字体、界面密度和对比度设置照常生效。窗口底色也换成纯色，颜色跟着 `surface-0`（写了 `surface-1` 时跟着 `surface-1`）。底色上面有壁纸、又没有画背景时，照片会透过半透明的面板显示出来，这时窗口可能会调整文字、图标、代码高亮、链接和强调色图标的颜色，保证看得清；面板和强调色填充按你给的颜色画。

**浅色和深色。** `colors` 可以是一组锚点，也可以按模式分开写成 `{ light, dark }`：

| 写法 | 效果 |
| - | - |
| `{ light, dark }` | 两种模式各用自己的配色。明暗仍按用户自己的设置：用户选的模式，或者主题包只有一种模式时它的锁定 |
| 一组锚点，或者只写 `light`、只写 `dark` | 单一模式：只有一套配色，主题生效期间主窗口的明暗也由它决定，不管用户怎么选。`surface-0`（写了 `surface-1` 时看 `surface-1`）是浅色，窗口就是浅色，是深色就是深色。其他窗口和系统的明暗不受影响；"设置 → 外观"里的明暗切换不可用，并说明明暗跟随插件 |

`{ light, dark }` 至少写一个。锚点和模式混着写、有不认识的键，或者写了空对象，报 `ARGUMENT_INVALID`。每种模式单独测量对比度，被拒绝时消息会写明是哪一种，比如 `theme.set colors.dark: …`。

### 保存主题

MCode 只在内存里保存主题，不写到磁盘，也不会自动恢复。要让主题在重新加载和 Runtime 重启后还在，自己用 [`ctx.store`](#store) 记下来，在 `session.start` 里重新 `set`。

撤下、停用或卸载插件后，它设置的主题会被移除，用户自己的壁纸和配色会恢复。

### 设置里显示什么

插件主题生效时，"设置 → 外观"里会说明当前外观由插件决定：

| 位置 | 显示 |
| - | - |
| "主题"一行，主题写了 `colors` 时 | "当前由插件 X 的主题接管配色，所选主题的明暗限制也不生效；在该插件里清除主题即可退出"（X 是插件名） |
| "页面配色"一行，主题写了 `colors` 时 | "颜色由 X 设置的主题决定。要自己调整，先在该插件里清除主题。"（X 是插件名），右侧显示"跟随插件主题" |
| 同一行，`colors` 没有同时写 `light` 和 `dark` 时 | 另外显示"插件主题生效期间，明暗外观跟随插件主题" |
| 壁纸设置，插件画了背景时 | "壁纸当前由插件 X 的背景替换"（X 是插件名）；拿不到插件名时显示"壁纸当前由插件背景替换" |

### 示例：夜空主题

状态条上放一个按钮，按下后换上夜空主题，再按一下恢复。选择保存在 `ctx.store` 里，下次激活时自动恢复。

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Svg } from '@minimax/mcode-plugin-extension/ui';

// 背景里画的夜空。只引用图里自己的元素（url(#sky)），不引用外部内容
const NIGHT_SVG = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0b1026"/>
      <stop offset="1" stop-color="#26315c"/>
    </linearGradient>
  </defs>
  <rect width="1600" height="900" fill="url(#sky)"/>
  <circle cx="1280" cy="180" r="70" fill="#f4f1d0" opacity="0.9"/>
  <circle cx="300" cy="120" r="2" fill="#ffffff"/>
  <circle cx="640" cy="260" r="1.5" fill="#ffffff"/>
  <circle cx="980" cy="90" r="2" fill="#ffffff"/>
</svg>`;

// 每个会话只有一个主题，set 会整个替换上一次的设置，所以每次都传完整的主题
const NIGHT_THEME = {
  backdrop: { scene: 'night', blur: 0, dim: 30, glass: { blur: 12, opacity: 0.7 } },
  colors: {
    light: { 'surface-0': '#f5f6fb', 'text-primary': '#1b2133', accent: '#4b5bd6' },
    dark: { 'surface-0': '#10142a', 'text-primary': '#e8eaf6', accent: '#8f9cff' },
  },
} as const;

export const register: Register = (on) => {
  // MCode 不保存主题。插件自己记在 ctx.store 里，每次激活时重新设置
  on('session.start', async (ctx, e) => {
    if ((await ctx.store.get('night')) === true) await ctx.theme.set(NIGHT_THEME);
  });

  // 所有插件的背景层都会运行，只画自己设置的场景，其他情况交给后面的层
  on('ui.render', { site: 'backdrop' }, async (ctx, e, next) => {
    if (e.props.plugin !== ctx.plugin.id || e.props.scene !== 'night') return next();
    return <Svg source={NIGHT_SVG} alt="" />;
  });

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
    const night = (await ctx.store.get('night')) === true;
    return (
      <Box direction="column" gap="1">
        <Button
          key="toggle-theme"
          label={night ? '恢复原来的外观' : '换上夜空主题'}
          icon="refresh"
          variant="plain"
          onPress={async () => {
            if (night) {
              await ctx.theme.clear();
              await ctx.store.delete('night');
            } else {
              try {
                await ctx.theme.set(NIGHT_THEME);
                await ctx.store.set('night', true);
              } catch (error) {
                // 颜色对比度不够时报 THEME_PALETTE_REJECTED，参数写错报 ARGUMENT_INVALID
                await ctx.ui.toast(String(error), { tone: 'danger' });
                return;
              }
            }
            // 写 ctx.store 不会自动重绘，按钮文字要手动刷新
            ctx.ui.invalidate();
          }}
        />
        {await next()}
      </Box>
    );
  });
};
```

## 读取会话信息

| 属性或方法 | 说明 |
| - | - |
| `ctx.session.id` | 本会话 id |
| `ctx.session.cwd` | 会话的工作目录 |
| `ctx.session.root` | 工作目录所在 git 仓库的根目录，不在仓库里时没有 |
| `ctx.session.model` | 下一轮对话会用的模型，格式 `provider/model` |
| `await ctx.session.usage()` | 读取上下文用量，见下表 |
| `ctx.plugin` | `{ id, version }`，当前运行的插件名和版本 |

`id`、`cwd`、`root`、`model` 是一次调用开始时的快照。`usage()` 在调用时读取，任何 Hook、绘制和回调都能用：

| 字段 | 说明 |
| - | - |
| `startedAt` | 会话创建时间，Unix 毫秒 |
| `context.window` | 上下文窗口大小（token），总是有。还没测量过时是模型的窗口大小 |
| `context.tokens` | 已用 token 数 |
| `context.percent` | 已用百分比，0 到 100，取整 |
| `context.breakdown` | 各部分用量，`{ kind, tokens }[]`，`kind` 如 `MESSAGES`、`TOOLS` |
| `rateLimits` | 目前总是空数组 |

`context` 是主 Agent 最近一次测量过的回复的上下文，和上下文用量指示器显示的数字一致。**缺少某个字段表示还没有测量，不表示为零**：新会话或者模型不报告用量时，`tokens`、`percent`、`breakdown` 都没有；用量为 0 时 `tokens` 和 `percent` 也没有。

```tsx theme={null}
// register 内的片段；需要从 '@minimax/mcode-plugin-extension/ui' 导入 Box、Tag、Text
on('session.measure', (ctx, e) => ctx.ui.invalidate());

on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
  const usage = await ctx.session.usage();
  const percent = usage.context.percent;
  // 还没测量过：不画任何东西，只保留其他插件的内容
  if (percent === undefined) return next();
  return (
    <Box direction="row" gap="2" align="center">
      <Text size="sm" tone="secondary">{`上下文 ${percent}%`}</Text>
      {percent >= 80 ? <Tag label="快满了" tone="warning" /> : undefined}
      {await next()}
    </Box>
  );
});
```

## 定时器

定时用 `ctx.clock`：

| 方法 | 说明 |
| - | - |
| `ctx.clock.now()` | MCode 主机的当前时间，Unix 毫秒 |
| `ctx.clock.after(ms, () => …)` | `ms` 毫秒后执行一次，返回 `{ dispose() }` |
| `ctx.clock.every(ms, () => …)` | 每隔 `ms` 毫秒执行一次，返回 `{ dispose() }` |

`ms` 最小 1000，更小会抛错。回调作为新的一次调用执行，直接用外层 Hook 的 `ctx`。调用 `dispose()` 取消定时器。

```tsx theme={null}
on('session.start', (ctx, e) => {
  // 每分钟重绘一次，更新状态条上显示的时间
  ctx.clock.every(60_000, () => ctx.ui.invalidate());
});
```

## 取消

`AbortController` 和 `AbortSignal` 是全局可用的。把 `signal` 传给支持取消的调用：

| 调用 | 中止后 |
| - | - |
| `ctx.mcp.call(server, tool, args, { signal })` | 立即抛 `CANCELLED`，同时中止 MCP 请求。传入已经中止的 `signal` 时不会调用工具，直接抛错 |
| `ctx.model.complete({ ..., signal })` | 立即返回 `reason: 'aborted'`，不抛错，同时中止模型请求。传入已经中止的 `signal` 时直接返回 `aborted`，不调用模型 |

一次调用结束时，它发起的模型请求也会被中止。

```tsx theme={null}
// 回调内的片段：draft 来自 await ctx.prompt.read()
const controller = new AbortController();
// 15 秒后取消
const timer = ctx.clock.after(15_000, () => controller.abort());
const reply = await ctx.model.complete({
  model: ctx.session.model,
  prompt: '用一句话总结：' + draft.text,
  signal: controller.signal,
});
timer.dispose();
```

## 下一步

> [card] [事件（Hook）](https://agent.minimaxi.com/docs/extension/events.md)
>
> 观察事件的触发时机和字段。

> [card] [界面：Site 与元素](https://agent.minimaxi.com/docs/extension/interface.md)
>
> 状态条、面板和元素。

> [card] [测试与排错](https://agent.minimaxi.com/docs/extension/testing.md)
>
> 用 fake 测试 MCP、模型、输入框和子 Agent。

> [card] [扩展参考](https://agent.minimaxi.com/docs/extension/reference.md)
>
> ctx 方法表和各项限制。
