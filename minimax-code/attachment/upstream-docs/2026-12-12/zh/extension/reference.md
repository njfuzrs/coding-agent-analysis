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

# 扩展参考

> 扩展的包结构、extension 工具、事件、ctx 方法、Site、元素和限制速查表。

各项能力的发布状态见[能力与进展](https://agent.minimaxi.com/docs/extension/progress.md)。

本页用表格列出扩展的全部接口，每项链接到讲解它的页面。API 版本为 `0.1.0`。

> [!NOTE]
>
> 完整的接口见类型文件：`init` 会把类型声明写进开发目录的 `.minimax-plugin/types/`，每次 `preview` 都会刷新。本页和类型文件不一致时，以类型文件为准。

## 包结构

```text theme={null}
<开发目录>/
├── .minimax-plugin/plugin.json   # "hooks": ["hooks/hooks.json"]；name 等于 pluginId
├── .minimax-plugin/types/        # 宿主维护的编辑器类型，不计入包内容
├── hooks/hooks.json              # { "modules": ["./register.tsx"] }
├── hooks/register.tsx            # export const register: Register = (on) => { … }
├── hooks/state.ts                # defineState({ … })
├── hooks/*.test.tsx              # 测试，模块不会导入
├── <服务器>.mcp.json             # 可选：插件自带的 MCP 服务器
├── tsconfig.json                 # 你自己的，只需要继承 ./.minimax-plugin/types/tsconfig.json
└── icon.png
```

| 文件 | 必需 | 内容 |
| - | - | - |
| `.minimax-plugin/plugin.json` | 是 | 插件 manifest。扩展需要 `"hooks": ["hooks/hooks.json"]`；`name` 必须等于 `pluginId`，否则报 `EXTENSION_NAME_MISMATCH`。其他必需字段：`schemaVersion: 1`、`version`、`description`、`author`、`icon`、`category`、`exampleQueries`、`apps`、`mcpServers`、`skills` |
| `hooks/hooks.json` | 是 | 只写 `{ "modules": ["./register.tsx"] }` 这一项 |
| `hooks/register.tsx` | 是 | 扩展模块，唯一入口，导出 `register`。见[注册 Hook](https://agent.minimaxi.com/docs/extension/events.md#register) |
| `hooks/state.ts` | 用到 `ctx.state` 时 | `defineState({ … })`，由模块 `export { state } from './state'` 重新导出。见[保存状态](https://agent.minimaxi.com/docs/extension/api.md#state) |
| `hooks/*.test.tsx` | 否 | 测试。见[写测试](https://agent.minimaxi.com/docs/extension/testing.md#write-tests) |
| `<服务器>.mcp.json` | 否 | 插件自带的 MCP 服务器，要在 manifest 的 `mcpServers` 里列出，服务器文件放在包里。见[调用 MCP 工具](https://agent.minimaxi.com/docs/extension/api.md#mcp-call) |
| `.minimax-plugin/types/` | 否 | `init` 写入、`preview` 刷新的类型文件，由宿主维护；安装时不复制 |
| `tsconfig.json` | 否 | 归你管理，宿主不读取 |

包里只需要上面这些文件；模块只能导入包内文件和 `@minimax/mcode-plugin-extension`（导入其他模块会报 `EXTENSION_IMPORT_FORBIDDEN`）。

### 可以导入的模块

| 模块说明符 | 谁能导入 | 内容 |
| - | - | - |
| `@minimax/mcode-plugin-extension` | 模块和测试 | `Register`、`defineState` 等类型和函数 |
| `@minimax/mcode-plugin-extension/ui` | 模块和测试 | 元素：`Box`、`Text`、`Markdown`、`Code`、`Tag`、`Button`、`Input`、`Select`、`Switch`、`Spinner`、`Progress`、`Link`、`Svg` |
| `@minimax/mcode-plugin-extension/jsx-runtime`、`/jsx-dev-runtime` | 模块和测试 | JSX 运行时，`.tsx` 自动使用，一般不用手写 |
| `@minimax/mcode-plugin-extension/testing` | 只有测试 | 测试工具 |
| 包内的相对路径 | 模块和测试 | 比如 `./state` |

其他导入都会报 `EXTENSION_IMPORT_FORBIDDEN`：包外的路径、裸模块名、`node:`、`data:`、绝对路径，以及从 `.minimax-plugin/types/`、根目录 `tsconfig.json`、`dist/`、`node_modules/` 做的值导入。JSX 由宿主配置，文件头不写 JSX pragma。

## extension 工具

开发流程通过 Agent 调用 `extension` 工具完成，见[自己写一个扩展](https://agent.minimaxi.com/docs/extension/quickstart.md)。

| 动作 | 参数 | 作用 |
| - | - | - |
| `init` | `pluginId`、`title?` | 写入模板包，返回开发目录 `packagePath`；包已存在时只刷新编辑器类型。`title` 只有 `init` 接受，用作模板按钮的文字和草稿前缀 |
| `test` | `pluginId`、`sourcePath?` | 按 `preview` 的规则校验，再在真实扩展宿主里运行全部测试。见[运行测试](https://agent.minimaxi.com/docs/extension/testing.md#run-tests) |
| `preview` | `pluginId`、`sourcePath?` | 需要用户授权；校验并把包加载到当前会话 |
| `inspect` | `pluginId` | 返回 `source`（校验摘要）、`preview`（运行中的版本）和 `runtime`（诊断、console 输出）。见[用 inspect 查看状态](https://agent.minimaxi.com/docs/extension/testing.md#inspect) |
| `withdraw` | `pluginId` | 撤下本会话的预览，文件和存储的数据保留 |

* `pluginId` 是插件名：以小写字母开头，由小写字母和数字组成，中间可以用单个 `-`、`_` 或 `.` 连接（如 `sprint-board`），最长 80 个字符。
* `sourcePath` 是绝对路径，让 `test` 和 `preview` 读取其他目录里的包。默认读取 `init` 返回的开发目录。`sourcePath` 指向开发目录以外时，`test` 也会像 `preview` 一样弹出授权卡片。

## 事件

`on(event, matcher?, hook)` 只能在 `register` 顶层调用，matcher 用字面量。见[事件（Hook）](https://agent.minimaxi.com/docs/extension/events.md#register)和[静态规则](https://agent.minimaxi.com/docs/extension/events.md#static-rules)。

| 事件 | 何时触发 | matcher 字段 | `e` 的主要字段 |
| - | - | - | - |
| [`ui.render`](https://agent.minimaxi.com/docs/extension/interface#sites) | 宿主需要画某个 Site 时 | `site`（必填）：`'above-prompt'`、`'pane'` 或 `'backdrop'`，还有 `'above-prompt-list'` 即将发布；`id`（只用于 `pane`，可选） | 状态条：`{ site: 'above-prompt' }`；面板：`{ site: 'pane', id }`；背景：`{ site: 'backdrop', props: { plugin, scene, revision } }`；状态条各行的编排 即将发布：`{ site: 'above-prompt-list', props: { rows } }`。Hook 还收到 `next` |
| [`session.start`](https://agent.minimaxi.com/docs/extension/events#session-start) | 插件每次在会话里激活时触发一次，包括会话中途安装、重新加载和 Runtime 重启后 | 无 | `cwd` |
| [`turn.start`](https://agent.minimaxi.com/docs/extension/events#turn-events) | 一轮对话开始 | 无 | `startedAt`、`prompt?: { text, attachments? }` |
| [`turn.complete`](https://agent.minimaxi.com/docs/extension/events#turn-events) | 一轮对话结束（主 Agent 或子 Agent） | 无 | `status`（`completed` / `aborted` / `error`）、`durationMs`、`usage?`；自己启动的子 Agent 还有 `answer?`、`answerTruncated?`、`reason?` |
| [`tool.call`](https://agent.minimaxi.com/docs/extension/events#tool-events) | Agent 调用工具时 | `tool?`、`server?` | `toolCallId`、`toolName`、`server?`、`startedAt`、`input?` |
| [`tool.result`](https://agent.minimaxi.com/docs/extension/events#tool-events) | 工具调用有结果时 | `tool?`、`server?` | `toolCallId`、`toolName`、`status`（`ok` / `error` / `denied`）、`durationMs`、`output?: { text?, result? }` |
| [`session.measure`](https://agent.minimaxi.com/docs/extension/events#session-measure) | 主 Agent 一轮结束后，上下文用量和上次发送的不同时 | 无 | `sessionId`、`context`、`rateLimits`、`changed` |
| [`ui.close`](https://agent.minimaxi.com/docs/extension/events#ui-close) | 用户关闭了你的面板标签页 | `id?` | `sessionId`、`id` |
| [`command.run`](https://agent.minimaxi.com/docs/extension/events#command-run) | 用户运行了你注册的 `/` 命令 | `command`（必填，本模块注册的命令名，不分大小写） | `sessionId`、`command`、`args`（命令名后面的文字，去掉首尾空白）。Hook 返回 `{ text }` 或不返回 |

`turn.*` 和 `tool.*` 事件带 `sessionId`、`turnId` 和 `agentId`（主 Agent 没有 `agentId`）；`session.measure`、`ui.close` 和 `command.run` 只有 `sessionId`，没有 `turnId` 和 `agentId`；`session.start` 只有 `cwd`。`command.run` 和按钮操作一样立即运行，不等这一轮对话，也不排在观察事件后面。观察事件用来读取对话里发生的事，见[观察事件](https://agent.minimaxi.com/docs/extension/events.md#observe-events)。

## ctx 方法

`ctx` 由 Hook 接收，回调使用外层 Hook 的 `ctx`。调用时写成完整的 `ctx.<域>.<方法>(…)`。

| 方法 | 作用 | 主要参数和返回 | 限制 |
| - | - | - | - |
| [`ctx.state.get(key)`](https://agent.minimaxi.com/docs/extension/api#state) | 读本会话的状态 | 返回值 | 绘制读过的键变化时自动重绘 |
| [`ctx.state.set(key, value)`、`update(key, fn)`](https://agent.minimaxi.com/docs/extension/api#state) | 写本会话的状态 | `Promise<void>` | 在回调、`ctx.clock` 回调或观察事件里写，绘制里写会报 `STATE_WRITE_IN_RENDER`；最多 256 个键；单个值 64 KB，每个会话共 1 MB |
| [`ctx.store.get / set / delete / keys`](https://agent.minimaxi.com/docs/extension/api#store) | 读写跨会话保存的数据 | JSON 值 | 键匹配 `^[A-Za-z0-9._-]{1,128}$`；单个值 256 KB，每个插件共 8 MB；写入后需要 `ctx.ui.invalidate()` 才重绘 |
| [`ctx.store.onDidChange(listener)`](https://agent.minimaxi.com/docs/extension/api#store) | 监听存储变化 | 回调收到 `{ key, value }`，返回 `{ dispose() }` | |
| [`ctx.mcp.call(server, tool, args?, { signal? })`](https://agent.minimaxi.com/docs/extension/api#mcp-call) | 调用 MCP 工具 | 返回 `{ content, isError? }` | `server` 用字面量；每插件每分钟 60 次；可能弹授权卡片 |
| [`ctx.ui.toast(text, { tone? })`](https://agent.minimaxi.com/docs/extension/api#ui) | 显示 toast 提示 | `tone`：`secondary`、`success`、`warning`、`danger` | 每插件每分钟 6 条，超过 500 字符截断 |
| [`ctx.ui.invalidate()`](https://agent.minimaxi.com/docs/extension/interface#redraw) | 请求重绘 | 无返回 | |
| [`ctx.ui.open({ id, title, focus? })`](https://agent.minimaxi.com/docs/extension/api#ui) | 打开或更新面板标签页 | `Promise<void>` | `id` 不超过 200 字符；每插件每会话最多 16 个面板 |
| [`ctx.ui.close(id)`](https://agent.minimaxi.com/docs/extension/api#ui) | 关闭面板 | `Promise<void>` | 关闭未打开的面板什么也不做 |
| [`ctx.prompt.fill({ text, mode? })`](https://agent.minimaxi.com/docs/extension/api#prompt-fill) | 往输入框写草稿，不发送 | `{ written: true }` 或 `{ written: false, reason }`，`reason`：`draft`、`modal`、`no-composer` | `mode`：`replace`（默认，只写空输入框）或 `append` |
| [`ctx.prompt.suggest({ text })`](https://agent.minimaxi.com/docs/extension/api#prompt-suggest) | 在输入框显示灰色建议 | `{ isShown: true }` 或 `{ isShown: false, reason }`，`reason`：`draft-not-empty`、`turn-running`、`dismissed`、`no-turn`、`no-composer` | 一行文字，去掉空白后非空，最长 120 个字符 |
| [`ctx.prompt.read()`](https://agent.minimaxi.com/docs/extension/api#prompt-read) | 读输入框草稿 | `{ text }` | 需要在 `calls:` 里；2 秒内无回应报 `PROMPT_READ_UNAVAILABLE` |
| [`ctx.model.complete({ model, prompt, system?, maxTokens?, timeoutMs?, signal? })`](https://agent.minimaxi.com/docs/extension/api#model-complete) | 调用一次模型，不带对话历史和工具 | `{ isAnswered: true, text, usage? }` 或 `{ isAnswered: false, reason, usage? }`，`reason`：`empty-reply`、`timeout`、`aborted`、`model-unavailable`、`provider-error` | `model` 必填，格式 `provider/model`；不弹确认 |
| [`ctx.agent.spawn({ prompt, description?, agentType?, model? })`](https://agent.minimaxi.com/docs/extension/api#agent-spawn) | 启动后台子 Agent | 立即返回 `{ agentId, model }` | 不弹确认；同时运行数受会话子 Agent 上限限制 |
| [`ctx.agent.list()`](https://agent.minimaxi.com/docs/extension/api#agent-spawn) | 列出本会话的子 Agent | `AgentInfo[]`：`id`、`description`、`type`、`status` 等 | |
| [`ctx.session.id / cwd / root / model`](https://agent.minimaxi.com/docs/extension/api#session) | 会话信息 | 字符串；`root` 在 git 仓库外缺省 | 调用开始时的快照 |
| [`ctx.session.usage()`](https://agent.minimaxi.com/docs/extension/api#session) | 读上下文用量 | `{ startedAt, context: { window, tokens?, percent?, breakdown? }, rateLimits }` | 字段缺省表示尚未测量，不是 0 |
| [`ctx.clock.after(ms, fn)`、`every(ms, fn)`](https://agent.minimaxi.com/docs/extension/api#clock) | 定时器 | 返回 `{ dispose() }` | `ms` 至少 1000 |
| [`ctx.clock.now()`](https://agent.minimaxi.com/docs/extension/api#clock) | 宿主当前时间 | Unix 毫秒 | |
| [`ctx.plugin`](https://agent.minimaxi.com/docs/extension/api#session) | 当前运行的插件 | `{ id, version }` | |
| [`ctx.command.register({ name, description, argumentHint? })`](https://agent.minimaxi.com/docs/extension/api#command) | 在输入框的 `/` 菜单里加一个命令 | 返回 `{ command }` | 在 `session.start` 里调用，包在 `try/catch` 里；参数写成对象字面量，`name` 用字面量；名字被占用时拒绝（`COMMAND_NAME_RESERVED`、`COMMAND_NAME_TAKEN`）。限制见[限制](#limits)表的命令几行 |
| [`ctx.command.list()`](https://agent.minimaxi.com/docs/extension/api#command) | 列出本会话的插件命令 | `{ pluginId, displayName?, name, description, argumentHint? }[]` | 不含内置命令 |
| [`ctx.theme.set({ backdrop?, colors? })`](https://agent.minimaxi.com/docs/extension/api#theme) | 设置本会话的插件主题：背景和配色 | `Promise<void>` | 至少给一个字段；整体替换当前主题，每个会话只有一个主题；只保存在内存里。颜色对比度不够时报 `THEME_PALETTE_REJECTED`，参数不合法报 `ARGUMENT_INVALID`。取值见[限制](#limits)表的主题几行 |
| [`ctx.theme.clear()`](https://agent.minimaxi.com/docs/extension/api#theme) | 去掉本会话的插件主题 | `Promise<void>` | |

`ctx.mcp.call` 和 `ctx.model.complete` 接受 `signal` 取消，见[取消调用](https://agent.minimaxi.com/docs/extension/api.md#cancel)。

## Site

| Site | 位置 | 接受的元素 | 说明 |
| - | - | - | - |
| [`above-prompt`](https://agent.minimaxi.com/docs/extension/interface#above-prompt) | **状态条**：会话输入框上方、输入框边框里的一条区域。所有插件共用这一条，每个插件在里面画一两行 | `Box`、`Text`、`Button`、`Tag`、`Spinner`，以及 `Progress`、`Link`、`Svg` 即将发布 | 每个会话一条，所有插件分层绘制；高度约 12 行，超出后在内部滚动。即将发布 改为分两步绘制后，每个插件只画自己的一行，返回 `undefined` 就不画 |
| [`above-prompt-list`](https://agent.minimaxi.com/docs/extension/interface#above-prompt-list) 即将发布 | **状态条各行的编排**：和状态条是同一条，在每个插件的行画好之后运行 | 和 `above-prompt` 一样 | 每个会话一条，所有插件分层绘制。`e.props.rows` 是各插件画好的行（`{ plugin, tree }[]`），筛选或重排后原样传给 `next(e)`；改动、新造或重复传入某一行会报 `EXTENSION_ROWS_INVALID` |
| [`pane`](https://agent.minimaxi.com/docs/extension/interface#pane) | **面板**：会话右侧"侧边面板"里的一个标签页，和"文件""浏览器"这些标签页并列 | 全部 13 种元素（含 `Svg`） | 由 `ctx.ui.open` 打开，每个面板用 `id` 区分 |
| [`backdrop`](https://agent.minimaxi.com/docs/extension/interface#backdrop) | **背景**：主窗口会话后面、所有面板下面的一层，主题生效时代替壁纸 | `Box`、`Text`、`Svg` | 每个会话一个，所有插件分层绘制；只在会话有插件主题（`ctx.theme.set({ backdrop })`）时绘制。每一层都会运行，按 `e.props.plugin` 和 `e.props.scene` 只画自己的主题，其余 `return next()`；不接收点击和输入 |

三个 Site 都通过[渲染链](https://agent.minimaxi.com/docs/extension/interface.md#render-chain)绘制，画面里要保留 `await next()`。即将发布 状态条改为分两步绘制后，`above-prompt` 只画本插件自己的一行，渲染链改在 `above-prompt-list` 上运行；`above-prompt-list`、`pane`、`backdrop` 的绘制里仍然要用到 `next`。

## 元素

元素用 JSX 书写，比如 `<Text size="lg" weight="semibold">标题</Text>`、`<Button variant="plain" icon="refresh" label="刷新" onPress={…} />`。所有元素都可以写 `key` 属性（如 `key="counter"`），见 [key 的规则](https://agent.minimaxi.com/docs/extension/interface.md#keys)。详细说明见[元素](https://agent.minimaxi.com/docs/extension/interface.md#elements)。

| 元素 | 能用在 | 主要属性 |
| - | - | - |
| `<Box>` | 状态条、面板、背景 | `direction`（`row` / `column`）、`gap`、`padding`、`paddingX`、`paddingY`、`align`、`justify`、`wrap`、`grow`、`shrink`、`width`、`scrollX`、`border`、`radius`、`background`、`hover: { background?, display?: 'show' \| 'hide' }`、`scope`（悬停分组名）、子元素 |
| `<Text>` | 状态条、面板、背景 | `size`、`weight`、`tone`、`background`、`truncate`、`maxLines`、`mono`、`tabular`、子元素（文字） |
| `<Tag>` | 状态条、面板 | `label`、`tone` |
| `<Button>` | 状态条、面板 | `label`、`icon`、`tone`、`size`、`variant`（`default` / `plain`）、`role`（`'dismiss'`）即将发布、`disabled`、`onPress={() => …}` |
| `<Spinner>` | 状态条、面板 | `label` |
| `<Progress>` | 状态条、面板 | `label`（必填）、`value`、`max`、`valueText`、`tone` |
| `<Link>` | 状态条、面板 | `href`（必填）、`label`、`size`、子元素（文字） |
| `<Markdown>` | 面板 | `text`、`dim` |
| `<Code>` | 面板 | `source`、`language`、`wrap` |
| `<Input>` | 面板 | `value`、`placeholder`、`label`、`rows`、`submitLabel`、`onInput={(value) => …}`、`onSubmit={(value) => …}` |
| `<Select>` | 面板 | `value`、`options: { value, label }[]`、`label`、`onSelect={(value) => …}` |
| `<Switch>` | 面板 | `checked`、`label`、`onChange={(checked) => …}` |
| `<Svg>` | 背景、状态条、面板 即将发布 | `source`（必填，SVG 源码）、`alt`、`width`、`height`；没有子元素 |

部分属性的作用：

| 属性 | 作用 |
| - | - |
| `<Box width="50%">` | 占父元素宽度的百分比 |
| `<Box shrink={false}>` | 一行放不下时保持自己的大小 |
| `<Box scrollX>` | 内容比自己宽时，这个 `Box` 可以横向滚动 |
| `<Box paddingX="2" paddingY="1">` | 单独设置横向或纵向的内边距，覆盖 `padding` |
| `<Text mono>` | 等宽字体，字号不变 |
| `<Text tabular>` | 数字等宽，适合要对齐或原地变化的数字 |
| `<Text maxLines={2}>` | 超过这么多行后截断，优先于 `truncate` |
| `<Markdown dim>` | 正文（包括引用、列表符号、表头和行内代码）用次要色调，代码块保持原来的颜色 |
| `<Code wrap>` | 固定这段代码是否自动换行，并隐藏换行开关；不写时跟随用户自己的设置 |
| `<Input rows={4}>` | 2 行以上是固定高度的多行输入框，内部滚动；有 `onSubmit` 时 `Enter`、`Cmd+Enter`、`Ctrl+Enter` 提交，`Shift+Enter` 换行 |
| `<Input submitLabel="发送">` | 有 `onSubmit` 时显示一个提交按钮，按下和按 `Enter` 一样 |
| `<Progress label="同步" value={0.4} />` | 有 `value` 时画进度条和数字；没有 `value` 时画成进行中的任务（转圈加文字） |
| `<Button role="dismiss" label="关闭">` | 即将发布 画成所在行末尾一个紧凑的 `×` 按钮，`label` 是读屏软件读出的名字；`onPress` 照常运行，在里面改 `ctx.state` 就能隐藏这一行 |
| `<Link href="https://…">文档</Link>` | 显示子元素文字，没有时显示 `label`，再没有时显示地址。点击后按用户设置的链接打开方式处理，`Cmd` / `Ctrl` 点击用系统浏览器打开 |
| `<Svg source={…} alt="" />` | 把 SVG 当作图片画出来，`<style>`、CSS 动画和 SMIL 动画都能用。在背景上，用户开启减少动态效果时去掉动画 |

属性的取值：

| 取值 | 可选值 |
| - | - |
| 间距（`gap`、`padding`） | `1`、`1.5`、`2`、`3`、`4`、`5`、`6` |
| 字号（`size`） | `xs`、`sm`、`base`、`lg` |
| 字重（`weight`） | `default`、`medium`、`semibold` |
| 色调（`tone`、`background`） | `primary`、`secondary`、`tertiary`、`accent`、`danger`、`success`、`warning` |
| 颜色（`<Text>` 的 `tone` 和 `background`、`<Box>` 的 `background`、`<Progress>` 的 `tone`） | 上面的色调，或者 hex 颜色：`#rgb`、`#rgba`、`#rrggbb`、`#rrggbbaa`。色调跟随明暗主题，hex 颜色在两种模式下都按原样绘制。`<Box>` 的 `hover.background`、`<Button>` 和 `<Tag>` 的 `tone` 只接受色调 |
| 宽度（`<Box>` 的 `width`） | 整数百分比，`"1%"` 到 `"100%"` |
| 行数（`<Text>` 的 `maxLines`） | 整数，1 到 100 |
| 行数（`<Input>` 的 `rows`） | 整数，1 到 12，默认 1 |
| `<Input>` 的 `submitLabel` | 不能为空白，最多 64 个字符；只在有 `onSubmit` 时显示 |
| `<Progress>` 的 `label`、`valueText` | `label` 不能为空白，最多 256 个字符；`valueText` 最多 256 个字符，比如 `"412 / 900"` |
| `<Progress>` 的 `value`、`max` | `max` 默认 1，所以 `value: 0.4` 是 40%。`value` 和 `max` 都是有限数且 `max` 大于 0 时画进度条；不写 `valueText` 时显示整数百分比，只有正好在两端时才显示 0% 或 100%（小于 0 显示 0%，大于 `max` 显示 100%），中间的值显示 1% 到 99%。`value` 不写、为 `NaN` 或无穷大，或者 `max` 小于等于 0 时，画成进行中的任务 |
| `<Link>` 的 `href` | 最多 2048 个字符。只有 `https:` 地址，或者任意端口的 `http://localhost`，并且不带用户名和密码时才能打开；其他地址显示为普通文字，不报错。`<Markdown>` 里的链接按同一条规则判断 |
| 圆角（`radius`） | `sm`、`md`、`lg`、`full` |
| 对齐（`align`） | `start`、`center`、`end`、`stretch` |
| 分布（`justify`） | `start`、`center`、`end`、`between` |

哪些取值搭配起来画得好，见[设计规则](https://agent.minimaxi.com/docs/extension/interface.md#design-rules)。按钮图标共 33 个，见[图标](https://agent.minimaxi.com/docs/extension/interface.md#icons)。`<Svg>` 的写法和取值见[背景](https://agent.minimaxi.com/docs/extension/interface.md#backdrop)和下面的[限制](#limits)。

## 测试 API

测试文件从 `@minimax/mcode-plugin-extension/testing` 导入下面这些函数。见[写测试](https://agent.minimaxi.com/docs/extension/testing.md#write-tests)。

| API | 作用 | 见 |
| - | - | - |
| `test(name, fn)` | 定义一个测试，单个测试最多 10 秒 | [写测试](https://agent.minimaxi.com/docs/extension/testing.md#write-tests) |
| `mount(options)` | 在真实的扩展宿主里加载模块，画出一个 Site，返回 `site` | [加载一个 Site](https://agent.minimaxi.com/docs/extension/testing.md#mount) |
| `find(site, query)`、`findAll(site, query)` | 找第一个或所有匹配的元素，返回 `{ node, path }` | [找元素、按按钮](https://agent.minimaxi.com/docs/extension/testing.md#find-press) |
| `press(site, target?, value?)` | 对元素执行回调，等重绘完成后返回 | [找元素、按按钮](https://agent.minimaxi.com/docs/extension/testing.md#find-press) |
| `waitFor(assertion, { timeoutMs? })` | 反复执行断言，直到通过 | [找元素、按按钮](https://agent.minimaxi.com/docs/extension/testing.md#find-press) |
| `unmount(site)` | 结束这次加载 | [找元素、按按钮](https://agent.minimaxi.com/docs/extension/testing.md#find-press) |
| `completeAgent(site, { agentId, answer, reason? })` | 模拟子 Agent 结束，发出 `turn.complete` | [测试子 Agent](https://agent.minimaxi.com/docs/extension/testing.md#agent-test) |
| `runCommand(site, name, args?)` | 像用户输入 `/<name> <args>` 那样运行命令，返回回复 `{ text }`；失败时以 `COMMAND_UNHANDLED`、`COMMAND_FAILED`、`COMMAND_UNKNOWN` 等码报错 | [测试命令](https://agent.minimaxi.com/docs/extension/testing.md#command-test) |
| `listCommands(site)` | 返回 `ctx.command.list()` 会返回的列表 | [测试命令](https://agent.minimaxi.com/docs/extension/testing.md#command-test) |
| `expect(actual)` | 断言：`toBe`、`toEqual`、`toBeTruthy`、`toBeDefined`、`toContain`、`toMatch`，加 `.not` 取反 | [检查结果](https://agent.minimaxi.com/docs/extension/testing.md#results) |
| `site.slot`、`site.key` | 加载的 Site（`slot`）和它的完整 key | [加载一个 Site](https://agent.minimaxi.com/docs/extension/testing.md#mount) |
| `site.tree()` | 当前画面的元素树 | [找元素、按按钮](https://agent.minimaxi.com/docs/extension/testing.md#find-press) |
| `site.state()`、`site.effects`、`site.diagnostics` | 当前的 `ctx.state`、发给界面的副作用（包括 `theme.set`、`theme.clear`）、诊断 | [检查结果](https://agent.minimaxi.com/docs/extension/testing.md#results) |
| `site.advance(ms)` | 推进 fake 时钟，触发到期的定时器 | [替宿主回答：fake](https://agent.minimaxi.com/docs/extension/testing.md#fakes) |

## 限制

| 项目 | 限制 |
| - | - |
| 一次 Hook、点击或观察事件调用的自身耗时 | 10 秒（`EXTENSION_HOOK_EXPIRED`）；同步代码 2 秒（`timeout`） |
| 一次绘制的总时长 | 30 秒（`EXTENSION_RENDER_DEADLINE`） |
| 连续失败多少次后暂停 | 3 次（`EXTENSION_DISABLED`），只影响当前会话 |
| `ctx.clock` 间隔 | 至少 1000 毫秒 |
| `ctx.ui.toast` | 每插件每分钟 6 条（`toast.dropped`）；文字超过 500 字符截断 |
| `ctx.mcp.call` | 每插件每分钟 60 次（`MCP_CALL_RATE_LIMITED`） |
| 排队的按钮操作和命令 / 观察事件 | 每个会话里的每个插件各一个队列，10 个 / 32 个（含正在运行的那个）。按钮操作和命令共用前一个队列。前一个 Hook 没结束，后面的就排队；超出时最新的按钮操作被拒绝（`GESTURE_QUEUE_FULL`，界面提示用户稍后再试），最新的命令以 `COMMAND_BUSY` 被拒绝；最新的观察事件被丢弃，`inspect.runtime.diagnostics` 记一条 `GESTURE_QUEUE_FULL` |
| 每个插件在一个会话里打开的面板 | 16 个，再打开报 `ARGUMENT_INVALID` |
| 面板 `id` / 标题 | `id` 不超过 200 字符；标题超过 200 字符截断 |
| 状态条高度 | 约 12 行，超出后在内部纵向滚动 |
| 状态条设计预算（建议） | 每个插件 1 行，最多 2 行；最多 3 个按钮；短列表最多 3 项 |
| 元素树 | 最多 5000 个节点，深度 24 层，200 KB，单段文字 10 000 字符 |
| `ctx.prompt.suggest` | 一行文字，去掉空白后非空，最长 120 个字符（空白也算），否则报 `ARGUMENT_INVALID` |
| `ctx.prompt.fill` | 文字最多 100 000 字符 |
| `ctx.prompt.read`、`suggest` 等待输入框 | 2 秒 |
| `ctx.model.complete` | `maxTokens` 默认 1024，不超过模型的输出上限（最多 64000）；`timeoutMs` 没有默认值，最大 2147483647 |
| `ctx.agent.spawn` | `description` 最多 50 字符；同时运行的子 Agent 数不超过会话的子 Agent 上限（`AGENT_CONCURRENCY_LIMIT`） |
| 子 Agent 的 `answer` | 最多 32 KB，超出截断并带 `answerTruncated: true`；`turn.complete` 最多可能延迟 10 秒到达 |
| `ctx.state` | 最多 256 个键；键由字母、数字和 `_ $ . -` 组成，1 到 128 个字符；单个值 64 KB，每个会话共 1 MB，超出报 `ARGUMENT_INVALID` |
| `ctx.store` | 单个值 256 KB，每个插件共 8 MB。超限时 `ctx.store.set` 抛 `EXTENSION_SERVICE_FAILED`，`message` 说明超出的上限 |
| `ctx.store` 的键 | 匹配 `^[A-Za-z0-9._-]{1,128}$`，且不是 `.` 或 `..`。不合法时扩展收到 `EXTENSION_SERVICE_FAILED` |
| `console` 输出 | 每插件每分钟 200 行（`console.dropped`） |
| 命令名（`ctx.command.register` 的 `name`） | 字符串字面量，匹配 `^[A-Za-z0-9_-]{1,64}$`，不带 `/`，比较时不分大小写；不能是内置命令（`advisor`、`btw`、`clear`、`cloud`、`compact`、`fork`、`goal`、`mcp`、`memory`、`new`、`new-bunny`、`plan`、`review`、`sidechat`、`turn-to-session`），也不能和 Skill 或先注册的插件命令重名。`test` 和 `preview` 校验时，不合规则或用了内置命令名报 `EXTENSION_COMMAND_NAME_INVALID`；运行时 `register` 发现和内置命令或 Skill 重名报 `COMMAND_NAME_RESERVED`，和其他插件的命令重名报 `COMMAND_NAME_TAKEN` |
| 命令的 `description` / `argumentHint` | 1 到 200 个字符 / 1 到 64 个字符，超出时拒绝（`ARGUMENT_INVALID`），不截断 |
| 命令数量 | 每个会话最多 32 个插件命令；每次激活最多 64 次会改动命令的 `register`，重复注册同样的内容和被拒绝的注册不计数。超出任一上限时 `register` 报 `COMMAND_LIMIT_REACHED` |
| 命令的 `args`（`e.args`） | 去掉首尾空白后最多 4096 个字符，测试里的 `runCommand` 也一样（`COMMAND_ARGS_TOO_LONG`） |
| `command.run` 回复的 `text` | 最多 500 个字符，超出截断（`COMMAND_TEXT_TRUNCATED`）；不计入 `ctx.ui.toast` 的次数 |
| 一次命令的等待时间 | 15 秒，包括排队（`COMMAND_TIMEOUT`） |
| `<Svg>` 的 `source` | 不能为空白，最多 131 072 个字符（按 JS 的 `String.length` 计算）；元素树 200 KB 的上限也把它算在内 |
| `<Svg>` 的 `width`、`height` | CSS 像素，有限数，大于 0，最大 4096。不写时：在背景上，这个方向填满所在区域；在状态条和面板里，按图本身的大小显示，不写 `width` 时宽度贴合内容 |
| 背景上的一张 `<Svg>` 图 | 最多 5000 个节点（元素和文字，加上每个 `<use>` 复制出的元素）；一个 `marker` 最多 16 个元素，`marker` 里不能再有 `marker`；`<use>` 不能指向另一个 `<use>` 或包含 `<use>` 的元素（`EXTENSION_SVG_REFUSED`） |
| 主题的 `backdrop` | `scene`：1 到 64 个字符，必填；`blur`：0 到 30，默认 0；`dim`：0 到 100，默认 22 |
| 主题的 `backdrop.glass` | `{ blur?, tint?, opacity? }` 或 `false`（不要回复区下面的阅读底板）。`blur`：0 到 30 像素，默认 8；`tint`：hex 颜色，默认面板色；`opacity`：0 到 1，默认取颜色自带的透明度 |
| 主题的 `colors` | 一组锚点，或者按模式分开的 `{ light?, dark? }`（至少一个）。每组 2 到 7 个锚点：`surface-0`、`text-primary` 必填，`surface-1`、`text-secondary`、`text-tertiary`、`accent`、`border` 可选。颜色是 hex：`#rgb`、`#rgba`、`#rrggbb`、`#rrggbbaa`。锚点和模式混写、未知的键、空对象都报 `ARGUMENT_INVALID` |
| 主题的对比度 | 按你写的颜色计算，文字锚点在同一组的表面锚点上低于 3:1 时整组拒绝（`THEME_PALETTE_REJECTED`）；3:1 以上时接受，低于 4.5:1 的文字颜色会被调深或调浅，尽量达到 4.5:1，并记一条 `THEME_PALETTE_ADJUSTED` |
| 单个测试 | 10 秒 |

## 下一步

> [card] [诊断码](https://agent.minimaxi.com/docs/extension/errors.md)
>
> 每个诊断码的含义和修法。

> [card] [自己写一个扩展](https://agent.minimaxi.com/docs/extension/quickstart.md)
>
> 从 init 到安装的完整流程。

> [card] [测试与排错](https://agent.minimaxi.com/docs/extension/testing.md)
>
> 写测试、读 inspect、按症状排查。
