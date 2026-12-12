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

# 测试与排错

> 为扩展写自动化测试，让 Agent 运行测试和 inspect，并按症状查出扩展不工作的原因。

本页讲三件事：怎么为扩展写测试，怎么让 Agent 运行测试、读取 `inspect` 的结果，以及扩展不按预期工作时按症状查原因。测试、预览和检查都由 Agent 调用 `extension` 工具完成，你用对话告诉 Agent 要做什么就行。

## 写测试

测试文件放在 `hooks/` 下，文件名以 `.test.tsx` 结尾，比如 `hooks/register.test.tsx`。扩展模块不会导入测试文件，测试文件只从 `@minimax/mcode-plugin-extension/testing` 导入测试工具，再从 `./register` 导入被测模块的 `register`。

一个测试的基本步骤是：

1. 用 `mount()` 在真实的扩展宿主里加载模块，画出指定的 Site。
2. 用 `find()` 在画出来的元素树里找元素，检查显示的内容。
3. 用 `press()` 像用户一样按按钮、输入文字或切换开关。
4. 检查 `site.state()`、`site.effects` 和 `site.diagnostics`。

测试在隔离的宿主里运行，会话、模型、MCP 服务器和输入框都由你传给 `mount()` 的 fake 扮演：模块需要宿主回答的地方都由 fake 回答，见[替宿主回答：fake](#fakes)。

本页会提到扩展的三个位置：

* **状态条**：会话输入框上方、输入框边框里的一条区域。所有插件共用这一条，每个插件在里面画一两行。在代码里对应的 Site 是 `above-prompt`。
* **面板**：会话右侧"侧边面板"里的一个标签页，和"文件""浏览器"这些标签页并列。在代码里对应的 Site 是 `pane`。
* **背景**：主窗口会话后面、所有面板下面的一层，主题生效时代替壁纸。在代码里对应的 Site 是 `backdrop`。

### 完整示例

下面的扩展在状态条上显示本会话调用了几次工具，按钮把这个数字填进输入框。输入框里已经有文字时，它不覆盖，改为弹出提示。

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // Agent（包括子 Agent）每调用一次工具，计数加一；ctx.state 变化后状态条会自动重绘
  on('tool.call', (ctx, e) => ctx.state.update('count', (count) => count + 1));

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => (
    <Box direction="column" gap="1">
      <Box direction="row" wrap gap="2" align="center">
        <Text size="sm" tone="secondary">{`本会话已调用工具 ${ctx.state.get('count')} 次`}</Text>
        {/* 按钮的 key 让重绘后才到达的点击仍能找到它 */}
        <Button
          key="fill-count"
          label="填入输入框"
          icon="edit"
          variant="plain"
          onPress={async () => {
            const result = await ctx.prompt.fill({
              text: `本会话已调用工具 ${ctx.state.get('count')} 次。`,
            });
            // 输入框里已有文字时 replace 不会覆盖，告诉用户原因
            if (!result.written && result.reason === 'draft') {
              await ctx.ui.toast('输入框里已有文字，没有填入', { tone: 'warning' });
            }
          }}
        />
      </Box>
      {await next()}
    </Box>
  ));
};
```

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({ count: { default: 0 } });

// 让编辑器知道 ctx.state 有哪些键、值是什么类型
declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.test.tsx theme={null}
import { expect, find, mount, press, test } from '@minimax/mcode-plugin-extension/testing';

import { register } from './register';

test('状态条显示计数，按钮把计数填进空输入框', async () => {
  // 观察事件的效果用 state 表示：直接给定 state，检查画出来的内容
  const site = await mount({ register, site: 'above-prompt', state: { count: 3 } });
  expect(find(site, { text: '本会话已调用工具 3 次' })).toBeDefined();

  await press(site, { label: '填入输入框' });

  // site.effects 记录了发给界面的副作用：这里只有一次填写
  expect(
    site.effects.map((effect) =>
      effect.type === 'prompt.fill' ? `${effect.mode}:${effect.text}` : effect.type,
    ),
  ).toEqual(['replace:本会话已调用工具 3 次。']);
  expect(site.diagnostics).toEqual([]);
});

test('输入框里已有文字时不覆盖，改为提示', async () => {
  // composer fake：草稿不为空时，replace 方式的填写不会写入
  const site = await mount({
    register,
    site: 'above-prompt',
    composer: { draft: '帮我看看这个报错' },
  });

  await press(site, { label: '填入输入框' });

  expect(site.effects.map((effect) => effect.type)).toEqual(['ui.toast']);
  expect(site.effects.map((effect) => (effect.type === 'ui.toast' ? effect.text : ''))).toEqual([
    '输入框里已有文字，没有填入',
  ]);
});
```

### 加载一个 Site：`mount`

| 写法 | 用途 |
| - | - |
| `mount({ register, site: 'above-prompt' })` | 画状态条，不需要 `id` |
| `mount({ register, site: 'above-prompt', mods: [otherRegister] })` 即将发布 | 画完整的两步状态条：先画每个插件自己的行，再经过 `above-prompt-list` 编排。`mods` 里的 `register` 作为其他插件一起加载，用来检查你的行和别的插件的行放在一起时的样子 |
| `mount({ register, site: 'above-prompt-list', props: { rows } })` 即将发布 | 只测编排：把给定的 `rows`（`{ plugin, tree }[]`）交给你的 `above-prompt-list` 层，检查筛选和重排的结果 |
| `mount({ register, site: 'pane', id: 'board' })` | 画 `id` 为 `board` 的面板 |
| `mount({ register, slot: 'pane', key: '<插件名>/board' })` | 同上，用完整的 key 指定面板 |
| `mount({ register, site: 'backdrop' })` | 画[背景](https://agent.minimaxi.com/docs/extension/interface.md#backdrop)，不需要 `id`。这种写法下 `e.props` 是空对象，按 `e.props.plugin`、`e.props.scene` 过滤的背景层会直接走 `next()` |
| `mount({ register, slot: 'backdrop', key: 'backdrop', props: { plugin: '<插件 id>', scene: 'night', revision: 1 } })` | 画背景，并指定 `e.props`。测试背景层画出的内容时用这种写法 |

加载面板时给出 `id` 或完整 key，两者都没有时 `mount` 会报错。`register` 必须是从 `./register` 导入的那个函数。

`mount` 会激活你的插件，所以 `session.start` Hook 会先运行一次（`e.cwd` 为 `'/workspace'`）。它做的事记录在 `site.effects` 里，比如在 `session.start` 里打开面板，会留下一条 `ui.open`。其他观察事件（`turn.start`、`tool.call` 等）的效果用 `state` 表示：给 `mount` 传一个 `state`，测试这个状态下画面显示什么。例外有两个：子 Agent 结束时的 `turn.complete` 用 [`completeAgent`](#agent-test) 触发，`command.run` 用 [`runCommand`](#command-test) 触发。

不传 `mods` 时，测试里你的插件是这个 Site 唯一的一层，`await next()` 什么也不返回。即将发布 `mods` 里的模块不经过校验：在那里能通过的写法，比如 `ctx.command.register` 的 `name` 不是字面量，放进自己的插件里会被 `test` 和 `preview` 拒绝。

`mount` 开始时会给参数拍一份快照：只复制对象自身的可枚举属性，getter 只取一次值，方法调用时 `this` 仍指向原对象。所以 fake 要用普通对象写，class 实例原型上的方法不会被复制。

### 找元素、按按钮

| API | 作用 |
| - | - |
| `find(site, query)` | 在当前画面里找第一个匹配的元素，找不到返回 `undefined` |
| `findAll(site, query)` | 找所有匹配的元素，比如 `findAll(site, { type: 'Button' })` |
| `site.tree()` | 当前画面的元素树，什么都没画时是 `[]` |
| `press(site, query)` | 对找到的元素执行回调，等重绘完成后返回 |
| `press(site, input, value)` | 对 `Input`：输入 `value` 再按回车。文字变了先调用 `onInput(value)`，再调用 `onSubmit(value)` |
| `waitFor(() => …, { timeoutMs? })` | 反复执行断言，直到通过 |
| `unmount(site)` | 结束这次加载 |

`query` 可以按 `key`、`label`、`text`（字符串或正则）或 `type` 查找，`press` 也接受 `find` 返回的节点。不同元素的 `press`：

* `Button` 调用 `onPress`；
* `Switch` 调用 `onChange`，不给 `value` 时取当前 `checked` 的反值；
* `Select` 调用 `onSelect`，必须给出选项的 `value`；
* `press` 用于以上三种元素，对其他元素调用会报错。

### 检查结果

| 读取 | 内容 |
| - | - |
| `site.state()` | 当前的 `ctx.state`，`mount` 时传的 `state` 会合并到 `defineState` 的默认值上 |
| `site.effects` | 扩展发给界面的副作用，按顺序排列，见下表 |
| `site.diagnostics` | 宿主和校验器对这个 Site 的诊断：`{ code, message, fix?, plugin? }` |

`site.effects` 里每一项都有 `type` 和 `plugin`，其余字段如下：

| `type` | 其他字段 | 来自 |
| - | - | - |
| `ui.toast` | `text` | `ctx.ui.toast` |
| `prompt.fill` | `text`、`mode`（`replace` 或 `append`） | 真正写入的 `ctx.prompt.fill` |
| `ui.open` | `id`、`title`、`focus?` | `ctx.ui.open` |
| `ui.close` | `id` | `ctx.ui.close` |
| `agent.spawn` | `spec`（传给 `spawn` 的参数） | `ctx.agent.spawn` |
| `theme.set` | `scene`（`backdrop.scene`，没写 `backdrop` 时为 `''`）、`colors?`（你写的锚点，颜色整理成小写的完整 hex，比如 `#FFF` 记为 `#ffffff`） | `ctx.theme.set` |
| `theme.clear` | 无 | `ctx.theme.clear` |

测试里的 `ctx.theme.set` 和真实宿主用同一套检查：参数不合法时抛 `ARGUMENT_INVALID`，文字和背景色对比度不够时抛 [`THEME_PALETTE_REJECTED`](https://agent.minimaxi.com/docs/extension/errors#runtime)，都不会留下 `theme.set` 记录。所以 `ctx.theme` 不需要 fake。命令的回复不是 `ctx.ui.toast`，不会出现在 `site.effects` 里，见[测试命令](#command-test)。

断言用 `expect(x)`，支持 `toBe`、`toEqual`、`toBeTruthy`、`toBeDefined`、`toContain`、`toMatch`，前面加 `.not` 表示相反。

### 替宿主回答：fake

| 传给 `mount` 的字段 | 回答哪个调用 | 不传时 |
| - | - | - |
| `mcp: (server, tool, args) => result` | `ctx.mcp.call`，返回 `{ content, isError? }` | 调用 `ctx.mcp.call` 的 Hook 会失败 |
| `composer: { draft?, suggest? }` | `ctx.prompt.read` 读到 `draft`；`replace` 方式的 `ctx.prompt.fill` 遇到非空 `draft` 返回 `reason: 'draft'`；`suggest(text)` 回答 `ctx.prompt.suggest` | 草稿为空，`suggest` 返回 `{ isShown: true }` |
| `usage: { startedAt, context, rateLimits }` | `ctx.session.usage()` | 窗口 200 000 token，尚未测量 |
| `model: (request) => result` | `ctx.model.complete` | 返回 `{ isAnswered: false, reason: 'model-unavailable' }` |
| `agent: { list?, spawn? }` | `ctx.agent.list` 和 `ctx.agent.spawn` | `list` 返回空数组，`spawn` 返回 `{ agentId: 'agent-1', model: 'test/model' }` |
| `clock: 'fake' \| 'real'` | `ctx.clock` 的定时器 | `'fake'`：只有 `await site.advance(ms)` 才会推进时间、触发定时器 |
| `state: { … }` | `ctx.state` 的初始值 | `defineState` 的默认值 |

例如，测试一个按上下文用量变色的状态条，可以这样传 `usage`：

```ts theme={null}
const site = await mount({
  register,
  site: 'above-prompt',
  usage: { startedAt: 0, context: { window: 200000, tokens: 170000, percent: 85 }, rateLimits: [] },
});
```

测试模型调用的失败分支，让 `model` 返回一个原因：

```ts theme={null}
model: async () => ({ isAnswered: false, reason: 'timeout' }),
```

`ctx.store` 在测试里是一份内存存储，`ctx.ui.invalidate` 照常重绘，都不需要 fake。

### 测试子 Agent

`completeAgent(site, { agentId, answer, reason? })` 模拟子 Agent 结束，向启动它的插件发出 `turn.complete`。`reason` 默认为 `'answer'`，它同时决定事件的 `status`。

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // 子 Agent 结束时，只有启动它的插件能收到 answer
  on('turn.complete', async (ctx, e) => {
    if (e.agentId === undefined || e.agentId !== ctx.state.get('agentId')) return;
    await ctx.state.set('summary', e.answer ?? '没有拿到回复');
  });

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => (
    <Box direction="column" gap="1">
      <Box direction="row" wrap gap="2" align="center">
        <Text size="sm" tone="secondary">{ctx.state.get('summary') || '还没有总结'}</Text>
        <Button
          key="summarize"
          label="总结改动"
          icon="search"
          variant="plain"
          onPress={async () => {
            const { agentId } = await ctx.agent.spawn({
              prompt: '用一句话总结当前工作区未提交的改动',
              agentType: 'explore',
            });
            await ctx.state.set('agentId', agentId);
          }}
        />
      </Box>
      {await next()}
    </Box>
  ));
};
```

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

```tsx hooks/register.test.tsx theme={null}
import {
  completeAgent,
  expect,
  find,
  mount,
  press,
  test,
  waitFor,
} from '@minimax/mcode-plugin-extension/testing';

import { register } from './register';

test('启动子 Agent，并在它结束后显示回复', async () => {
  // agent fake：替真实宿主回答 ctx.agent.spawn
  const site = await mount({
    register,
    site: 'above-prompt',
    agent: { spawn: () => ({ agentId: 'agent-7', model: 'test/model' }) },
  });

  await press(site, { label: '总结改动' });
  expect(site.effects.map((effect) => effect.type)).toEqual(['agent.spawn']);
  expect(site.state()).toEqual({ agentId: 'agent-7', summary: '' });

  // 模拟子 Agent 结束：触发启动者收到的 turn.complete
  await completeAgent(site, { agentId: 'agent-7', answer: '改了两个文件' });
  // waitFor 反复检查断言，直到重绘完成
  await waitFor(() => expect(find(site, { text: '改了两个文件' })).toBeDefined());
});
```

### 测试命令

即将发布

`runCommand(site, name, args?)` 像用户输入 `/<name> <args>` 那样运行一个命令，返回 `command.run` Hook 的回复 `{ text }`，也就是界面会显示的那句话。`args` 不传时为 `''`。`listCommands(site)` 返回 `ctx.command.list()` 会返回的列表。命令怎么注册和回复，见[添加 `/` 命令](https://agent.minimaxi.com/docs/extension/api#command)。

运行失败时，`runCommand` 以和用户看到的同一个码报错：

| 码 | 原因 |
| - | - |
| `COMMAND_UNHANDLED` | 没有 `command.run` Hook 回应这个命令，同时记在 `site.diagnostics` 里 |
| `COMMAND_FAILED` | `command.run` Hook 抛错、超时或进程重启，同时记在 `site.diagnostics` 里，旁边还有 Hook 自己的诊断 |
| `COMMAND_UNKNOWN` | 没有插件注册过这个名字 |
| `COMMAND_ARGS_TOO_LONG` | `args` 去掉首尾空白后超过 4096 个字符 |

测试里没有 Skill，所以只有内置命令的名字会被占用。

下面的扩展注册 `/todo` 命令，把参数记在状态条上：

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // 命令在 session.start 里注册；名字可能已被占用，所以包在 try/catch 里
  on('session.start', async (ctx) => {
    try {
      await ctx.command.register({
        name: 'todo',
        description: '记下一件待办，显示在状态条上',
        argumentHint: '[内容]',
      });
    } catch (error) {
      console.warn(String(error));
    }
  });

  // e.args 是命令名后面的文字，已去掉首尾空白
  on('command.run', { command: 'todo' }, async (ctx, e) => {
    if (e.args === '') return { text: '用法：/todo 要记下的事' };
    await ctx.state.set('todo', e.args);
    return { text: `已记下：${e.args}` };
  });

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => (
    <Box direction="column" gap="1">
      {ctx.state.get('todo') ? (
        <Text size="sm" tone="secondary">{`待办：${ctx.state.get('todo')}`}</Text>
      ) : undefined}
      {await next()}
    </Box>
  ));
};
```

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({ todo: { default: '' } });

declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.test.tsx theme={null}
import {
  expect,
  find,
  listCommands,
  mount,
  runCommand,
  test,
  waitFor,
} from '@minimax/mcode-plugin-extension/testing';

import { register } from './register';

test('/todo 记下待办，并显示在状态条上', async () => {
  // mount 会先运行 session.start，命令在这时注册
  const site = await mount({ register, site: 'above-prompt' });
  expect((await listCommands(site)).map((command) => command.name)).toEqual(['todo']);

  // 像用户输入 "/todo 更新发布说明" 那样运行命令，返回值是界面要显示的文字
  const answer = await runCommand(site, 'todo', '更新发布说明');
  expect(answer).toEqual({ text: '已记下：更新发布说明' });

  await waitFor(() => expect(find(site, { text: '待办：更新发布说明' })).toBeDefined());
  // 命令的回复由界面显示，不是 ctx.ui.toast，所以不在 effects 里
  expect(site.effects).toEqual([]);
  expect(site.diagnostics).toEqual([]);
});

test('没有参数时提示用法', async () => {
  const site = await mount({ register, site: 'above-prompt' });
  // args 不传时为空字符串，和在 / 菜单里直接选中命令一样
  expect(await runCommand(site, 'todo')).toEqual({ text: '用法：/todo 要记下的事' });
  expect(site.state()).toEqual({ todo: '' });
});
```

### 测试里常见的报错

| 报错 | 原因 |
| - | - |
| `ctx.mcp.call(<server>, <tool>): pass mount({ mcp }) to answer it` | 模块调用了 MCP，但 `mount` 没有传 `mcp` |
| `mount({ site: 'pane' }) requires id, or key '<pluginId>/<id>'` | 加载面板时没给 `id` |
| `No element matches …` | `press` 的查询条件没找到元素 |
| `<Text> cannot be pressed`、`<Button> has no onPress callback` | 按了不能按的元素，或按钮没有回调 |
| `press(<Select>) needs the option value` | 按 `Select` 时没给选项值 |
| `EXTENSION_HANDLE_STALE` | 按下时画面已经重绘，新画面里找不到唯一对应的控件，通常是控件和它的上级都没有 `key` |
| `TREE_INVALID`（在 `site.diagnostics` 里） | 画面里有这个 Site 不接受的元素或属性，比如状态条里放了 `<Input>`。真实界面会把这部分换成占位提示 |
| `EXTENSION_SVG_REFUSED`（在 `site.diagnostics` 里） | 背景上 `<Svg>` 的 `source` 没通过 SVG 检查（状态条和面板里的 `<Svg>` 只检查属性，不做这项检查），`message` 写明类别和具体内容，比如 `Svg refused: external-reference (@import)`。这一层的回复被拒绝，其他层照常绘制。写法见[背景](https://agent.minimaxi.com/docs/extension/interface.md#backdrop) |
| `EXTENSION_ROWS_INVALID`（在 `site.diagnostics` 里）即将发布 | `above-prompt-list` 层传给 `next` 的不是收到的那些行本身：改了某一行的内容、自己造了一行，或者同一行传了两次。这一层编排被跳过。见[状态条行编排](https://agent.minimaxi.com/docs/extension/interface.md#above-prompt-list) |
| `THEME_PALETTE_REJECTED` | `ctx.theme.set` 的 `colors` 里，有一个文字锚点（`text-*`）在同一组的表面锚点（`surface-*`）上对比度低于 3:1 |
| `COMMAND_UNHANDLED`、`COMMAND_FAILED`、`COMMAND_UNKNOWN` | `runCommand` 运行失败，见[测试命令](#command-test) |
| `test "…" timed out after 10000 ms` | 单个测试超过 10 秒 |

## 运行测试

对 Agent 说"运行扩展测试"，它会调用 `extension` 工具：

```json theme={null}
{ "action": "test", "pluginId": "tool-tally" }
```

`test` 分两步：

1. 先按 `preview` 的规则校验整个包。校验不通过时直接返回诊断（`status: 'invalid'`），不运行测试。
2. 校验通过后，在真实的扩展宿主里运行包里所有的测试文件，每个文件单独运行。结果按文件列出每个测试的 `passed` 或 `failed`、失败信息、诊断和日志，另外给出通过和失败的总数。测试文件本身编译失败时，这个文件的诊断会列出来，算作一次失败。

`test` 默认读取 `init` 返回的开发目录。也可以加 `sourcePath`（绝对路径）测试其他目录里的包。`sourcePath` 指向开发目录以外时，测试运行的是开发目录以外的代码，所以和 `preview` 一样会弹出授权卡片，用户同意后才运行。

> [!TIP]
>
> 在 `preview` 之前先让 `test` 全部通过且没有诊断，这样用户看到的第一个版本就能用。

### 类型检查

`test` 和 `preview` 把源码转译成 JavaScript 并做静态扫描，**类型检查要另外做**。类型写错时校验仍可能通过，问题到运行时才暴露，所以用下面任一办法检查类型：

* 在编辑器里打开开发目录。`init` 写入的 `.minimax-plugin/types/` 和根目录的 `tsconfig.json` 会让编辑器直接标出类型错误。
* 本机装有 TypeScript 时，在包目录运行：

```bash theme={null}
npx tsc -p .minimax-plugin/types
```

## 用 inspect 查看状态

扩展预览之后，用户按过按钮或对话跑过一轮，让 Agent 调用 `inspect`：

```json theme={null}
{ "action": "inspect", "pluginId": "tool-tally" }
```

返回结果分三部分。

### `source`：校验看到了什么

对开发目录做静态校验的结果，不会运行扩展代码。还没有 `init` 时没有这一部分。

| 字段 | 内容 |
| - | - |
| `entries` | 注册的 Site，比如状态条和各个面板 |
| `hooks` | 注册的事件 |
| `calls` | 代码里用到的 `ctx` 方法和 MCP 服务器，也就是 `calls:` 声明 |
| `state` | `defineState` 声明的键 |
| `diagnostics` | 当前源码的校验错误和警告 |

先看 `source.diagnostics`。这里有错误说明当前源码不能加载，下一轮结束时的自动重新加载也会被拒绝。安装前要告诉用户扩展会做什么，注册的 Site、事件和调用的服务器也从这里取。

### `preview`：当前会话运行的版本

本会话正在运行的预览版本。没有预览时没有这一部分。

| 字段 | 含义 |
| - | - |
| `stale` | `true` 表示文件在当前运行的版本之后改过。正常情况下这一轮结束时会自动重新加载 |
| `keptReload` | 最近一次在对话结束时重新加载失败，旧版本继续运行。`keptReload.diagnostics` 是失败的原因，`keptReload.at` 是时间（Unix 毫秒）。**重新加载失败只会在这里显示** |
| `editorTypesFinding` | `.minimax-plugin/types/` 没能刷新的原因。预览本身已经生效，修好这个目录后再 `preview` 一次 |
| `overlayFindings` | 这个版本里没能加入会话的 Skill 或 MCP 服务器 |

### `runtime`：运行时发生了什么

| 字段 | 内容 |
| - | - |
| `diagnostics` | 运行时诊断，按时间排列，每条是 `{ at, code, message, fix?, slot?, key? }`，`slot` 和 `key` 指出是哪个 Site |
| `console` | 扩展里 `console.log` 等输出的行：`{ at, level, text }` |
| `disabledHooks` | 因连续失败被停用的 Hook |
| `disabled` | `true` 表示整个插件在本会话被暂停 |
| `traces` | 最近几次绘制的记录，按层列出每个插件是否调用了 `next`、结果和耗时 |
| `sites` | 窗口没能画出、换成了占位的部分，按 Site 分组，见下文 |

排查时的顺序一般是：`source.diagnostics` → `preview.keptReload` → `runtime.diagnostics` → `runtime.console`。界面上出现占位时，再看 `runtime.sites`。

#### `runtime.sites`：窗口换成占位的部分

即将发布

`runtime.diagnostics` 记的是运行时（扩展进程这一侧）发现的问题。画面送到窗口后，窗口还会再检查一遍，不能画的部分换成占位。这些记录在 `runtime.sites` 里，每项是一个 Site：

```ts theme={null}
{ slot, key, fallbacks: [{ renderSeq, path, reason, detail? }] }
```

| 字段 | 含义 |
| - | - |
| `slot`、`key` | 哪个 Site，比如 `above-prompt`、`backdrop` 或某个面板 |
| `renderSeq` | 哪一次绘制，对应 `runtime.traces` 里同一个 `renderSeq` |
| `path` | 被换掉的子树在元素树里的位置，`''` 表示整棵树 |
| `reason` | 原因，比如 `invalid-props`、`unsupported-element`、`tree-limits`，`<Svg>` 的两种见[窗口拒绝的 SVG](https://agent.minimaxi.com/docs/extension/errors.md#svg-fallback) |
| `detail` | 具体是哪个属性或哪段内容，最多 200 个字符 |

只列出你的插件参与绘制的那几次。记录按时间排列，最新的在最后，每个 Site 最多保留 16 条。**修好之后旧记录不会清空**：拿最后一条的 `renderSeq` 和 `runtime.traces` 里这个 Site 最新一次绘制的 `renderSeq` 比，相同才说明问题还在。这些记录不计入暂停。

### 诊断的结构和修复流程

校验返回的诊断是：

```ts theme={null}
{ code, file, line, column, message, fix, level }
```

`file`、`line`、`column` 指出源码位置，`message` 说明问题，`fix` 是应该做的修改，`level` 是 `'error'` 或 `'warning'`。运行时诊断没有源码位置，用 `slot` 和 `key` 指出 Site。

修复流程只有一条：**按 `fix` 修改，然后重新运行同一个动作**。`test` 报的就再 `test`，`preview` 报的就再 `preview`。全部诊断码的含义和修法见[诊断码](https://agent.minimaxi.com/docs/extension/errors.md)。

`EXTENSION_PACKAGE_SKIPPED`、`EXTENSION_SHADOWING`、`COMMAND_RETIRED`、`COMMAND_ANSWER_INVALID` 和 `COMMAND_TEXT_TRUNCATED` 是警告，不阻止预览或当前动作；其他诊断都会阻止。

## 按症状排查

### 状态条不显示

| 现象 | 原因 | 怎么办 |
| - | - | - |
| 一直没出现过 | 本会话没有这个扩展的预览，或已经撤下 | 让 Agent `inspect`。没有 `preview` 部分就重新 `preview` |
| 改了代码之后没变化 | 重新加载失败，旧版本还在运行 | 看[修改没有加载](#reload-kept) |
| 某些情况下不显示 | 绘制返回了 `next()` 或空内容，比如上下文还没测量时直接 `return next()` | 检查绘制里的条件分支，用 `mount` 加对应的 `state` 或 `usage` 测试 |
| 显示"扩展的部分内容无法显示" | 画面里有这个 Site 不接受的元素或属性，或者超过了元素树的上限 | 状态条用 `<Box>`、`<Text>`、`<Button>`、`<Tag>`、`<Spinner>`、`<Progress>`、`<Link>`、`<Svg>` 这八种元素，其中 `<Progress>`、`<Link>`、`<Svg>` 即将发布；测试里会报 `TREE_INVALID`，预览后看 [`runtime.sites`](#runtime-sites) |
| 显示"已暂停 · 本会话" | 扩展被暂停 | 看[扩展被暂停](#paused) |
| 只看到其他插件的内容 | 你的 Hook 在 `next()` 之前失败，这一层被跳过：抛错（`thrown`）、同步代码超过 2 秒（`timeout`），或者自身耗时超过 10 秒（`EXTENSION_HOOK_EXPIRED`） | 看 `runtime.diagnostics`。慢的工作放到绘制之外：先画占位，拿到数据后调用 `ctx.ui.invalidate()` |
| 所有插件的内容一起消失 | 一次绘制超过 30 秒（`EXTENSION_RENDER_DEADLINE`），整条渲染链作废，整个 Site 回落到宿主默认视图 | 看 `runtime.diagnostics`。慢的 MCP 调用放到绘制之外：先画占位，拿到数据后调用 `ctx.ui.invalidate()` |
| 只看到另一个预览插件的内容，你的层没出现 | 那个预览插件排在你前面，并且没调用 `next`。渲染链里预览先于已安装插件，前面的层不调用 `next` 会挡住后面的层 | 看 `runtime.traces` 里哪一层 `calledNext` 为 `false` |

### 遮住了其他插件

**现象**：你的扩展出现后，其他插件的状态条或面板内容不见了。

**原因**：绘制没有调用 `next`。一个 Site 由多个插件分层绘制，`await next()` 返回排在你之后的层画的内容；不把它放进自己的元素树，后面的层就都被挡住了。校验会给出警告 [`EXTENSION_SHADOWING`](https://agent.minimaxi.com/docs/extension/errors#package)。

**怎么办**：在元素树里放一次 `await next()`，通常作为纵向 `Box` 的最后一个子元素；什么都不想加时 `return next()`。同一次调用里只能调用一次 `next`，调用两次会报 [`EXTENSION_NEXT_TWICE`](https://agent.minimaxi.com/docs/extension/errors#runtime)。见[渲染链](https://agent.minimaxi.com/docs/extension/interface.md#render-chain)。

即将发布 状态条改为分两步绘制后，每个插件的 `above-prompt` 各自画自己的一行，不会挡住别的插件，这里不写 `next` 也不再警告。`above-prompt-list`、`pane`、`backdrop` 这些渲染链上的 Site 仍然要用到 `next`，见[状态条行编排](https://agent.minimaxi.com/docs/extension/interface.md#above-prompt-list)。

### 修改没有加载

**现象**：改了文件，界面还是旧的。

**原因**：预览之后的修改只在**一轮对话结束时**重新加载，不会在文件保存时立即生效。如果新代码校验失败，重新加载会被拒绝，旧版本继续运行，界面上不会有任何提示。

**怎么办**：

1. 如果还在同一轮对话里，等这一轮结束。
2. 让 Agent `inspect`。`preview.stale` 为 `true` 说明文件比运行的版本新；`preview.keptReload` 存在说明重新加载被拒绝了。
3. 按 `keptReload.diagnostics` 里每条的 `fix` 修改，再让一轮对话结束，或直接重新 `preview`。

`register` 在加载时抛错会报 [`EXTENSION_REGISTER_FAILED`](https://agent.minimaxi.com/docs/extension/errors#runtime)，修好之前旧版本会继续运行。

### 扩展被暂停

**现象**：状态条或面板显示"已暂停 · 本会话"和一个"重试"按钮，下面写着原因：

| 界面上的原因 | 含义 |
| - | - |
| 连续 3 次出错或超时，已在本会话暂停 | 某个 Hook 连续 3 次抛错或超时（单次自身耗时超过 10 秒，或同步代码超过 2 秒） |
| 插件卡死、崩溃或加载失败，已在本会话暂停 | 扩展进程卡住、崩溃（死循环、内存不断增长），或者模块加载失败 |

提示里如果有"最近错误"一行，显示的是最后一次失败的错误信息。

**原因**：熔断器停用了这个 Hook 或整个插件，诊断码是 [`EXTENSION_DISABLED`](https://agent.minimaxi.com/docs/extension/errors#runtime)。暂停只影响当前会话。一个 Site 有多个插件时，被暂停的那层会被跳过，其他插件照常绘制；只有所有层都被暂停时才显示暂停提示。

**怎么办**：

1. 让 Agent `inspect`，看 `runtime.disabledHooks`、`runtime.disabled` 和 `runtime.diagnostics`，找到出错的 Hook。常见的诊断有 `thrown`（抛错）、`timeout`（同步代码超时）、[`EXTENSION_HOOK_EXPIRED`](https://agent.minimaxi.com/docs/extension/errors#runtime)（超过 10 秒）、[`EXTENSION_WORKER_CRASHED`](https://agent.minimaxi.com/docs/extension/errors#runtime)（进程重启）。
2. 修好代码后重新 `preview`，或者点界面上的"重试"。重试失败时会显示"重试未成功，请稍后再试"。

### 按钮按了没反应

| 原因 | 怎么确认 | 怎么办 |
| - | - | - |
| 点击到达时画面已经重绘，而新画面里找不到唯一对应的控件（按钮和它的上级都没有 `key`，或控件已经不在了），点击被丢弃（[`EXTENSION_HANDLE_STALE`](https://agent.minimaxi.com/docs/extension/errors#runtime)） | 界面上没有提示，`inspect` 里也没有记录；测试里 `press` 会以 `EXTENSION_HANDLE_STALE` 报错 | 给列表的每一行、回调会触发重绘的按钮、`Input`、`Select`、`Switch` 加 `key`。见 [key 的规则](https://agent.minimaxi.com/docs/extension/interface.md#keys) |
| 回调抛错或超时 | `runtime.diagnostics` 里记的是原始码，比如 `thrown`、`timeout`、`EXTENSION_HOOK_EXPIRED`；`EXTENSION_HOOK_FAILED` 只出现在返回给界面的结果和测试里 `press` 的报错中 | 按 `message` 修，`console` 里也可能有线索 |
| 回调自己声明了 `ctx` 参数，比如 `onPress={(ctx) => …}` | 运行时出错 | 回调写成 `onPress={() => …}`，直接使用外层 Hook 的 `ctx` |
| 这个插件的上一个 Hook 还没结束，点击在排队。最常见的是正在等待一张 MCP 授权卡片 | 授权卡片还在界面上，或者某个 Hook 运行得很慢 | 处理完卡片，或让 Hook 尽快结束。每个插件在一个会话里最多排 10 个按钮操作（含正在运行的那个） |
| 点得太快，排队的按钮操作达到 10 个 | 界面提示"操作过于频繁，请稍后再试"，诊断为 [`GESTURE_QUEUE_FULL`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 减少重复操作，或在处理中把按钮设为 `disabled` |
| 点击没能完成 | 界面提示"操作未完成，请重试" | 看 `runtime.diagnostics` |
| 按钮设了 `disabled`，或没有 `onPress` | 看代码 | 去掉 `disabled` 或补上回调 |

### 权限被拒或调用被取消

`ctx.mcp.call` 按 Agent 的权限规则判断：已有允许规则直接放行，有拒绝规则就拒绝，其他情况弹出授权卡片。卡片上的允许选项"仅本对话"只放行这一次调用，下次调用还会再问；不管怎么回复都不会保存权限规则。

| 诊断 | 原因 | 怎么办 |
| - | - | - |
| [`PERMISSION_DENIED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 权限规则拒绝，或用户拒绝、关闭了卡片，或停止了这一轮对话 | 不要自动重试。告诉用户这次调用需要什么，让用户重新决定 |
| [`CANCELLED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 你传的 `signal` 被中止，或者等待授权时预览被撤下、重新加载；在绘制里等待卡片时，绘制结束也会取消调用 | 扩展本身不用改，下一次调用可以再试 |
| [`PERMISSION_REQUIRED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 权限检查本身失败 | 重试，或请用户为这个服务器工具添加允许规则 |
| [`CALL_NOT_DECLARED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 运行时调用了 `calls:` 以外的方法或服务器，通常是动态写法让静态扫描没认出来 | 改成完整的 `ctx.<域>.<方法>(…)` 写法，服务器名用字面量，再 `preview` |

预览版本不继承已安装版本的允许规则，所以已安装版本不弹卡片、预览版本弹卡片是正常的。

### 调用频率超限

| 现象 | 原因 | 怎么办 |
| - | - | - |
| `ctx.mcp.call` 报 [`MCP_CALL_RATE_LIMITED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 每个插件每分钟最多调用 60 次 | 合并请求，或把结果缓存在 `ctx.state` 里 |
| 界面提示"操作过于频繁，请稍后再试" | 排队的按钮操作达到 10 个（`GESTURE_QUEUE_FULL`） | 减少快速重复的操作 |
| 观察事件少了几个 | 前一个 Hook 还没结束（最常见的是在等授权卡片），排队的观察事件达到 32 个，较新的被丢弃。`runtime.diagnostics` 里每丢一个记一条 [`GESTURE_QUEUE_FULL`](https://agent.minimaxi.com/docs/extension/errors#runtime)，`message` 写着哪个事件被丢弃 | 让观察事件的 Hook 尽快结束；需要授权的工具放在按钮回调这类用户触发的地方调用 |
| `ctx.agent.spawn` 报 [`AGENT_CONCURRENCY_LIMIT`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 本插件在本会话运行中的子 Agent 达到会话的子 Agent 上限 | 等收到某个子 Agent 的 `turn.complete` 再启动 |

### toast 提示不见了

**现象**：调用了 `ctx.ui.toast`，界面上没有提示，调用也没有报错。

**原因**：每个插件每分钟最多显示 6 条 toast，超出的直接丢弃，直到一分钟的窗口滚过去。每段连续丢弃开始时，`runtime.diagnostics` 会记录一条 [`toast.dropped`](https://agent.minimaxi.com/docs/extension/errors#runtime)。另外，超过 500 个字符的文字会被截断。

**怎么办**：只在用户需要知道结果时提示；持续变化的状态放在状态条里显示。

### `prompt.fill` 没写进去

`ctx.prompt.fill` 返回 `{ written: false, reason }` 时，按 `reason` 处理：

| `reason` | 原因 | 怎么办 |
| - | - | - |
| `draft` | 默认的 `replace` 方式只在输入框为空时写入，用户已经输入了文字 | 改用 `mode: 'append'` 追加到末尾，或提示用户 |
| `modal` | 界面上有打开的对话框 | 稍后再试 |
| `no-composer` | 当前没有可用的输入框 | 从之后的用户操作里再调用 |

即使返回 `written: true`，写入也是尽力而为：`replace` 和用户打字同时发生时，写入会被丢弃，保留用户的文字；写入的瞬间弹出对话框时，两种方式都会被丢弃。`ctx.prompt.fill` 只填写文字，发送由用户决定。

同样，`ctx.prompt.suggest` 返回 `isShown: false` 时看 `reason`（`draft-not-empty`、`turn-running`、`dismissed`、`no-turn`、`no-composer`），`ctx.prompt.read` 报 [`PROMPT_READ_UNAVAILABLE`](https://agent.minimaxi.com/docs/extension/errors#runtime) 表示 2 秒内没有输入框回应。见[往输入框里填文字](https://agent.minimaxi.com/docs/extension/api.md#prompt-fill)。

### 命令没出现在 `/` 菜单里

插件命令列在输入框 `/` 菜单里内置命令和 Skill 的后面，标着插件的显示名。没看到你的命令时：

| 原因 | 怎么确认 | 怎么办 |
| - | - | - |
| 没在 `session.start` 里注册。命令属于当前会话和注册它的那次激活，每次激活都要重新注册 | 看代码里 `ctx.command.register` 在哪里调用 | 在 `on('session.start', …)` 里调用 `ctx.command.register`，每个命令一次 |
| 名字已被占用：内置命令或 Skill 用了这个名字（[`COMMAND_NAME_RESERVED`](https://agent.minimaxi.com/docs/extension/errors#runtime)），或者另一个插件在本会话先注册了（[`COMMAND_NAME_TAKEN`](https://agent.minimaxi.com/docs/extension/errors#runtime)，`message` 写着是哪个插件） | `register` 会拒绝。包在 `try/catch` 里并 `console.warn` 时，看 `runtime.console`；没有捕获时，`runtime.diagnostics` 里是 `thrown` | 换一个名字，`command.run` 的 matcher 一起改。名字比较时不分大小写 |
| 名字不合规则，或者是内置命令的名字 | `test`、`preview` 报 [`EXTENSION_COMMAND_NAME_INVALID`](https://agent.minimaxi.com/docs/extension/errors#package) | 名字用 1 到 64 个字母、数字、`_` 或 `-`，不带 `/` |
| 超过注册上限 | `register` 拒绝，码为 [`COMMAND_LIMIT_REACHED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 每个会话最多 32 个插件命令，每次激活最多 64 次会改动命令的 `register`。每个命令在 `session.start` 里注册一次，不要放在循环或事件里 |
| 插件刚重新加载 | 新版本在自己的 `session.start` 里重新注册，菜单可能短暂缺少这些命令 | 稍等片刻再打开菜单 |
| 会话还没发出第一条消息 | 新对话页面在发出第一条消息后才有会话，`session.start` 这时才运行 | 发出第一条消息后再用 |
| 正在编辑之前的消息或排队中的消息 | 这时菜单不列命令，输入的 `/<name>` 按普通文字保存 | 在新消息里输入命令 |

输入 `/<name>` 运行的是同名的内置命令或 Skill 时，说明你注册之后又有 Skill 用了这个名字：输入时 Skill 优先，从菜单里选你的那一项仍然运行你的命令。

### 执行命令后提示没有响应或出错

用户运行命令后，界面用 toast 显示结果。出问题时显示的是下面这些提示（以命令 `/todo` 为例）：

| 界面提示 | 码 | 原因 | 怎么办 |
| - | - | - | - |
| /todo 没有响应 | [`COMMAND_UNHANDLED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 没有 `command.run` Hook 回应这个命令 | 加上 `on('command.run', { command: '<名字>' }, …)`，名字和 `ctx.command.register` 里的一致 |
| /todo 运行出错 | [`COMMAND_FAILED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | `command.run` Hook 抛错、超时或进程重启 | 看它前面那条 Hook 自己的诊断（`thrown`、`timeout`、`EXTENSION_HOOK_EXPIRED` 或 `EXTENSION_WORKER_CRASHED`）。能处理的错误在 Hook 里捕获，用 `{ text }` 回复 |
| /todo 超时，可能已经执行过 | [`COMMAND_TIMEOUT`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 15 秒内没有回复：命令排在本插件更早到达的按钮操作和命令后面，或者 Hook 本身太慢 | 让 Hook 尽快回复，慢的 `ctx.model.complete`、`ctx.mcp.call` 移出去。超时的 Hook 可能已经运行过，命令要能安全地运行两次 |
| /todo 暂时不可用：插件已暂停 | [`COMMAND_PAUSED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 熔断器暂停了这个 Hook | 修好导致暂停的错误，再 `preview`，见[扩展被暂停](#paused) |
| /todo 没有运行：插件正忙，请稍后再试 | `COMMAND_BUSY` | 按钮操作和命令共用的队列已满（10 个），`runtime.diagnostics` 里记为 `GESTURE_QUEUE_FULL` | 让按钮回调和 `command.run` Hook 尽快结束 |
| /todo 暂时不可用：插件正在重新加载或已停用 | [`COMMAND_RETIRED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 插件正在离开会话或被新版本替换 | 重新加载时不用改，新版本会在 `session.start` 里重新注册 |
| /todo 的参数过长 | `COMMAND_ARGS_TOO_LONG` | 参数去掉首尾空白后超过 4096 个字符 | 让用户缩短参数 |
| /todo 不存在或已失效 | `COMMAND_UNKNOWN` | 本会话没有插件注册这个名字 | 看[命令没出现在 `/` 菜单里](#command-missing) |

命令运行了但什么都没显示时，看 Hook 的返回值：返回空或 `{}` 不显示；返回值不是 `{ text }`（多了别的键，或 `text` 不是字符串）也不显示，并记一条 [`COMMAND_ANSWER_INVALID`](https://agent.minimaxi.com/docs/extension/errors#runtime)。超过 500 个字符的回复会被截断，记一条 [`COMMAND_TEXT_TRUNCATED`](https://agent.minimaxi.com/docs/extension/errors#runtime)。

### 背景没有显示

没有看到你画的背景时：

| 原因 | 怎么确认 | 怎么办 |
| - | - | - |
| 当前会话没有设置主题，或者设置时没有 `backdrop` | 背景只在会话有插件主题时绘制，没有主题时显示用户自己的壁纸 | 调用 `ctx.theme.set({ backdrop: { scene: '…' } })`。主题只保存在内存里，宿主不会恢复，所以把它存进 `ctx.store`，在 `session.start` 里再设置一次。见[设置主题](https://agent.minimaxi.com/docs/extension/api.md#theme) |
| 主题被换掉了 | 每个会话只有一个主题，另一个插件的 `ctx.theme.set` 会整个替换你的；撤下、停用、卸载插件也会去掉它设置的主题 | 需要时重新设置 |
| `scene` 没对上 | 所有插件的背景层都会运行，层里按 `e.props.plugin` 和 `e.props.scene` 判断是不是自己的主题；判断的 `scene` 和 `ctx.theme.set` 里写的不一致时，只会 `return next()` | 让两处的 `scene` 完全一致，`plugin` 和 `ctx.plugin.id` 比较 |
| `<Svg>` 被拒绝 | 测试里 `site.diagnostics` 有 [`EXTENSION_SVG_REFUSED`](https://agent.minimaxi.com/docs/extension/errors#runtime)；预览后它出现在 `runtime.diagnostics` 里。窗口拒绝的记在 [`runtime.sites`](#runtime-sites)，原因是 `invalid-svg` 或 `unsafe-svg` | 按 `message` 改 `source`：只引用图里自己的元素（`#id`、`url(#id)`），不嵌入位图、HTML 和字体。`width`、`height` 不超过 4096，`source` 不超过 131 072 个字符。完整写法见[背景](https://agent.minimaxi.com/docs/extension/interface.md#backdrop) |
| 所有背景层都被暂停 | 背景回到壁纸，不显示暂停提示 | 看[扩展被暂停](#paused) |

`<Svg>` 被拒绝不算失败，不会让 Hook 暂停；改好 `source` 后，下一次绘制就会画出来。

### 设置主题报错

| 报错 | 原因 | 怎么办 |
| - | - | - |
| [`THEME_PALETTE_REJECTED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 按你写的颜色计算（还没做任何修正），有一个文字锚点在同一组的表面锚点上对比度低于 3:1。`message` 写明是哪两个颜色、比值多少；按明暗模式分开写时还写明是哪个模式，比如 `theme.set colors.dark: …` | 改 `message` 点名的两个颜色之一，提高对比度 |
| `ARGUMENT_INVALID` | 参数不合法：一个字段都没给、有宿主不认识的字段、`scene` 为空或超过 64 个字符、数值超出范围、颜色不是 hex、锚点少于 2 个或缺少 `surface-0` / `text-primary`、`light` / `dark` 和锚点混写 | 按 `message` 修改，取值范围见[扩展参考](https://agent.minimaxi.com/docs/extension/reference.md#limits) |
| [`THEME_PALETTE_ADJUSTED`](https://agent.minimaxi.com/docs/extension/errors#other-codes)（不是报错） | 主题已经生效，但宿主修正了部分颜色：某个文字颜色被调深或调浅，尽量达到 4.5:1；或者某个没写的锚点用了宿主默认值 | 想保留自己的颜色，就把文字颜色和它所在的表面色之间的对比度调到 4.5:1 以上，再 `preview`。写着用了宿主默认值的那条，说明对应的锚点没写，在 `colors` 里补上它 |

被拒绝时主题保持原样；只有 `ctx.theme.clear()` 会去掉主题。

### 其他情况

| 现象 | 原因 | 怎么办 |
| - | - | - |
| 面板显示"已在另一视图打开" | 这个 Site 已经在另一个视图里打开（[`VIEW_LEASE_HELD`](https://agent.minimaxi.com/docs/extension/errors#runtime)） | 关掉另一个视图，再重新打开这个 |
| 面板显示"`<插件名>` 还没有内容" | 打开的面板没有任何层画出内容 | 检查对应 `id` 的 `ui.render` 是否返回了内容 |
| 报 [`INVOCATION_SETTLED`](https://agent.minimaxi.com/docs/extension/errors#runtime) | 在回调结束后才调用 `ctx`，比如没有 `await` 的 Promise 里，或者模块顶层 | 把工作放在回调的 `await` 链里 |
| `console` 输出少了 | 每个插件每分钟最多记录 200 行，超出的丢弃，并记录一条 `console.dropped` | 减少日志 |

## 下一步

> [card] [诊断码](https://agent.minimaxi.com/docs/extension/errors.md)
>
> 每个诊断码的含义和修法。

> [card] [扩展参考](https://agent.minimaxi.com/docs/extension/reference.md)
>
> 事件、ctx 方法、元素和限制的速查表。

> [card] [界面：Site 与元素](https://agent.minimaxi.com/docs/extension/interface.md)
>
> 渲染链、key 和重绘规则。

> [card] [扩展 API](https://agent.minimaxi.com/docs/extension/api.md)
>
> 各个 ctx 方法的用法和返回值。
