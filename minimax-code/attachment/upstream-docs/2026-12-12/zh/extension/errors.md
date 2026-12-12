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

# 诊断码

> 扩展在校验、预览和运行时报出的诊断码，每个码的含义和修法，以及界面上可能出现的提示文案。

各项能力的发布状态见[能力与进展](https://agent.minimaxi.com/docs/extension/progress.md)。

本页按"包与校验 / 预览 / 运行时"三组列出扩展的全部诊断码，写明含义和怎么修。最后一节列出用户在界面上可能看到的提示文案。怎么读取诊断、按症状排查，见[测试与排错](https://agent.minimaxi.com/docs/extension/testing.md#inspect)。

## 诊断的形状

校验返回的诊断是：

```ts theme={null}
{ code, file, line, column, message, fix, level }
```

| 字段 | 含义 |
| - | - |
| `code` | 下面各表里的诊断码 |
| `file`、`line`、`column` | 出问题的源码位置，可能缺省 |
| `message` | 问题说明，可能附带具体内容，比如出错的导入或 esbuild 的报错 |
| `fix` | 应该做的修改 |
| `level` | `'error'` 或 `'warning'`。`EXTENSION_PACKAGE_SKIPPED`、`EXTENSION_SHADOWING`、`COMMAND_RETIRED`、`COMMAND_ANSWER_INVALID` 和 `COMMAND_TEXT_TRUNCATED` 是 `'warning'` |

`inspect.runtime.diagnostics` 里的运行时诊断是 `{ at, code, message, fix?, slot?, key? }`：没有源码位置，也没有 `level`，用 `slot` 和 `key` 指出是哪个 Site，`at` 是时间（Unix 毫秒）。测试里的 `site.diagnostics` 是 `{ code, message, fix?, plugin? }`。

修复流程：**按 `fix` 修改，然后重新运行同一个动作**（`test`、`preview` 等）。

> [!NOTE]
>
> `EXTENSION_PACKAGE_SKIPPED`、`EXTENSION_SHADOWING`、`COMMAND_RETIRED`、`COMMAND_ANSWER_INVALID` 和 `COMMAND_TEXT_TRUNCATED` 是警告，不阻止预览或当前动作。其他诊断码都会阻止当前动作。

## 包与校验

`init`、`test`、`preview` 返回，也出现在 `inspect.source.diagnostics` 里。这一组都由静态检查在运行扩展代码之前发现。

| 诊断码 | 含义 | 怎么修 |
| - | - | - |
| `HOOK_MODULES_INVALID` | `hooks/hooks.json` 里的 `modules` 缺失、列了不止一个路径、后缀不对，或者指向的文件不存在 | 把 `modules` 写成一个相对路径，后缀为 `.js .mjs .cjs .jsx .ts .mts .cts .tsx` 之一，并确认文件存在。扩展包应写 `{ "modules": ["./register.tsx"] }` |
| `HOOK_MODULE_EXPORT_INVALID` | 模块没有导出 `register` 函数 | 在模块里导出 `register`，比如 `export const register: Register = (on) => { … }` |
| `HOOK_MODULES_UNSUPPORTED_FORMAT` | `.codex-plugin` 格式的包声明了 `modules` | 从 `.codex-plugin` 包里去掉 `modules`，或改用 `.minimax-plugin` 格式 |
| `MODS_NOT_SUPPORTED_YET` | 当前阶段不从兼容格式的插件包加载扩展 | 改用 `.minimax-plugin` 格式，按扩展的写法重写模块 |
| `EXTENSION_PACKAGE_INVALID` | 包校验失败：manifest，或者它声明的 `*.mcp.json`、Skill、Agent 有错 | 按 `message` 里的读取错误修改 `.minimax-plugin/plugin.json` 或它声明的文件。manifest 必须有 `schemaVersion: 1`、`name`、`version`、`description`、`author`、`icon`、`category`、`exampleQueries`、`apps`、`mcpServers`、`skills` |
| `EXTENSION_NAME_MISMATCH` | manifest 的 `name` 和 `pluginId` 不一致 | 把 `.minimax-plugin/plugin.json` 的 `name` 改成 `pluginId`，或者用 manifest 里的名字调用 `preview` |
| `EXTENSION_PACKAGE_SKIPPED`（警告） | 包里有一项声明被跳过，其余部分正常加载 | 按 `message` 里的代码修改对应文件；不需要的话从 manifest 里删掉这项声明 |
| `EXTENSION_EVENT_UNSUPPORTED` | 事件不是 `ui.render`、`command.run`，也不是观察事件 | 状态条用 `on('ui.render', { site: 'above-prompt' }, hook)`，面板用 `on('ui.render', { site: 'pane', id: '<字面量>' }, hook)`，背景用 `on('ui.render', { site: 'backdrop' }, hook)`，编排状态条各行用 `on('ui.render', { site: 'above-prompt-list' }, hook)` 即将发布；`/` 命令用 `on('command.run', { command: '<字面量>' }, hook)`；观察事件有 `session.start`、`turn.start`、`turn.complete`、`tool.call`、`tool.result`、`session.measure`、`ui.close` |
| `EXTENSION_MATCHER_INVALID` | matcher 不是值全为字符串字面量的对象字面量、写了不存在的 Site 或字段，或者 `command.run` 的 matcher 写了本模块没有注册的命令 | 把 `on()` 的第二个参数写成对象字面量，值用字符串字面量，比如 `{ site: 'above-prompt' }`、`{ site: 'above-prompt-list' }` 即将发布、`{ site: 'pane', id: 'board' }` 或 `{ command: 'todo' }`；`command.run` 的 matcher 写本模块传给 `ctx.command.register` 的那个命令名 |
| `EXTENSION_DUPLICATE_ENTRY` | 两个 `ui.render` 用了同一个 Site 或同一个面板 `id` | 状态条只注册一个 `ui.render`（所有内容放进一个 `Box`），`above-prompt-list` 即将发布 和每个面板 `id` 也只注册一个 |
| `EXTENSION_REGISTER_SHAPE_INVALID` | `on()` 不在 `register` 函数体的顶层；或者传给 `on()` 的 Hook 既不是内联函数，也不是本模块顶层声明的函数 | 把 `on()` 移到 `register` 顶层：不放在条件、循环和回调里，也不放在任何 `await` 之后。Hook 直接写在 `on()` 里，或者引用模块顶层声明的函数 |
| `EXTENSION_CALL_SHAPE_INVALID` | `ctx` 调用没有完整书写、`ctx.mcp.call` 的服务器名不是字面量，或者传给 `ctx.command.register` 的不是普通对象字面量、`name` 不是字面量 | 写成完整的 `ctx.<域>.<方法>(…)`，不解构、不起别名、不把 `ctx` 传给其他函数；`ctx.mcp.call` 的第一个参数用字符串字面量；`ctx.command.register` 传一个只含 `name`、`description`、`argumentHint` 的对象字面量，`name` 用字符串字面量，不用展开、计算属性名、getter、setter 或方法 |
| `EXTENSION_COMMAND_NAME_INVALID` | `ctx.command.register` 的命令名不合规则，或者是内置命令的名字 | 名字用 1 到 64 个字母、数字、`_` 或 `-`，不用 `compact`、`goal` 这类内置命令的名字（完整列表见[扩展参考](https://agent.minimaxi.com/docs/extension/reference.md#limits)）；`command.run` 的 matcher 一起改名 |
| `EXTENSION_STATE_SHAPE_INVALID` | `defineState` 的参数不是字面量 | `defineState` 的键和默认值都用字面量，并放在模块顶层 |
| `EXTENSION_IMPORT_FORBIDDEN` | 导入了包外的文件或不允许的模块；文件头的 JSX pragma 和宿主设置冲突；或者从不计入包内容的路径（`.minimax-plugin/types/`、根目录 `tsconfig.json`、`dist/`、`node_modules/`）做了值导入 | 只导入 `@minimax/mcode-plugin-extension`、`/ui`、`/jsx-runtime`、`/jsx-dev-runtime`（测试还可以导入 `/testing`）和包内相对路径；去掉裸模块名、`node:`、`data:` 和绝对路径；删掉文件头的 `@jsx`、`@jsxImportSource`、`@jsxRuntime` 注释；对这些排除路径里的文件用 `import type`，或把文件移出这些路径 |
| `EXTENSION_COMPILE_FAILED` | esbuild 编译失败 | 按 `message` 里的 esbuild 报错修改源码 |
| `EXTENSION_RENDER_SIDE_EFFECT` | 绘制函数里能静态看到 `ctx.state.set` 或 `ctx.state.update` | 把 `ctx.state.set` / `ctx.state.update` 移到交互回调、`ctx.clock` 回调或观察事件里 |
| `EXTENSION_SHADOWING`（警告） | 某个 Site 的 Hook 从不引用 `next`，会挡住这个 Site 上排在它之后的所有层 | 在画面里放 `await next()`（什么都不加时 `return next()`），保留其他插件的层。确实要挡住时可以忽略这个警告。即将发布 状态条改为分两步绘制后，`above-prompt` 只画本插件自己的一行，不写 `next` 也不再警告；`above-prompt-list`、`pane`、`backdrop` 仍然要用到 `next` |

## 预览

`preview`、`withdraw` 返回。

| 诊断码 | 含义 | 怎么修 |
| - | - | - |
| `EXTENSION_PREVIEW_NOT_ACTIVE` | 本会话没有这个插件的预览 | 用 `inspect` 确认插件名。预览已经撤下或从未生效时，不需要 `withdraw`。已安装的扩展在插件管理里停用或卸载 |
| `EXTENSION_NAME_RESERVED` | 预览的插件名和一个官方插件重名 | 给预览插件换个名字；预览不能替换官方插件 |
| `EXTENSION_CANDIDATE_DRIFTED` | 生效之前，候选版本已经和本会话的记录对不上：更新的预览或重新加载绑定了另一个版本，执行了 `withdraw`，或者文件快照变了 | 重新 `preview`；不要对同一个插件同时发起多个预览 |

## 运行时

出现在 `inspect.runtime.diagnostics` 和测试的 `site.diagnostics` 里，或者作为 `ctx` 调用的错误码抛出。

| 诊断码 | 含义 | 怎么修 |
| - | - | - |
| `EXTENSION_ENTRY_MISMATCH` | 加载时实际执行的 `on()` 和校验记录的不一致 | 让运行时的 `on()` 事件名和 matcher 与校验记录一致；重新 `preview` 刷新记录 |
| `EXTENSION_REGISTER_FAILED` | 加载时 `register(on)` 抛错 | 按 `message` 修好模块顶层或 `register` 里的错误，再 `preview`。修好之前旧版本继续运行 |
| `CALL_NOT_DECLARED` | 运行时调用了 `calls:` 以外的方法或服务器 | 只调用 `calls:` 里列出的方法和服务器。需要新的调用时，改代码后重新 `preview`，`calls:` 会按代码重新生成 |
| `INVOCATION_SETTLED` | 回调已经结束后才调用 `ctx`，或者在模块顶层调用 | 把工作放在回调的 `await` 链里；不用 `setTimeout`，不留没有 `await` 的 Promise |
| `ACTIVATION_RETIRED` | 一个已经退役的激活（Activation）的回调被触发，比如重新加载之前留下的定时器 | 重新 `preview`，或者等已安装的版本加载完成 |
| `EXTENSION_DISABLED` | 熔断器停用了这个插件或 Hook（连续 3 次失败，或插件卡死、崩溃、加载失败） | 修好触发熔断的 Hook 后重新 `preview`，或者请用户点暂停提示上的"重试" |
| `PERMISSION_REQUIRED` | 权限检查本身失败，没能完成判断 | 重试，或请用户为这个服务器工具添加允许规则 |
| `PERMISSION_DENIED` | 调用被权限规则拒绝，或者用户在授权卡片上拒绝、关闭了卡片，或停止了这一轮对话 | 不要自动重试。告诉用户这次调用需要什么，让用户重新决定 |
| `CANCELLED` | 调用被取消：调用方中止了 `signal`，或者等待授权时预览被撤下或重新加载 | 扩展本身不用改，下一次调用可以再试 |
| `AGENT_CONCURRENCY_LIMIT` | 本插件在本会话运行中的子 Agent 太多 | 等收到某个自己的 `agentId` 的 `turn.complete` 后再启动 |
| `AGENT_UNKNOWN_TYPE` | `agentType` 不是本会话可用的 Agent | 不写 `agentType`（默认 `worker`），只读调查用 `explore`，或者用内置或插件提供的 Agent 名 |
| `AGENT_START_FAILED` | 子 Agent 没能启动 | 按 `message` 里的原因处理；确认 `model` 是本会话可用的 `provider/model`，之后从新的调用里再启动 |
| `ARGUMENT_INVALID` | `ctx` 调用的参数不合法 | 按 [扩展 API](https://agent.minimaxi.com/docs/extension/api.md) 里的参数形状和取值上限修改 |
| `PROMPT_READ_UNAVAILABLE` | 输入框没有及时回应（2 秒内） | 当前会话没有可见的输入框；从之后的用户操作里再读 |
| `MCP_SERVER_AMBIGUOUS` | 本插件没有同名服务器，而这个名字匹配到不止一个服务器（用户配置的或其他插件的） | 其他插件的服务器写全名：`'<插件名>/<声明名>'` |
| `MCP_CALL_RATE_LIMITED` | `ctx.mcp.call` 超过每个插件每分钟 60 次 | 降低调用频率：合并请求，或把结果缓存在 `ctx.state` 里 |
| `GESTURE_QUEUE_FULL` | 这个插件在本会话的按钮操作队列已满（10 个），新的操作被拒绝；或观察事件队列已满（32 个），新的观察事件被丢弃 | 减少快速重复的操作，让 Hook 尽快结束；按钮操作被拒时界面已经提示用户稍后再试 |
| `STATE_WRITE_IN_RENDER` | 绘制过程中写了 `ctx.state` | 把 `ctx.state.set` 移到交互回调、`ctx.clock` 回调或观察事件里 |
| `EXTENSION_CORE_PROPS_INVALID` | 传给 `next(e')` 的属性不符合这个 Site 的定义 | 只改 Site 允许的字段，类型保持不变。一般情况下直接调用 `next()`，不传参数 |
| `VIEW_LEASE_HELD` | 这个 Site 已经在另一个视图里打开 | 关掉另一个视图，再重新打开这个 |
| `EXTENSION_NEXT_TWICE` | 同一次 Hook 调用里第二次调用了 `next` | 每个 Hook 只调用一次 `next`；多块内容合进同一棵元素树 |
| `EXTENSION_ROWS_INVALID` 即将发布 | `above-prompt-list` 层传给 `next(e)` 的行不是收到的那些行本身：改了某一行的内容、自己造了一行，或者同一行传了两次。这一层编排被跳过 | 只从 `e.props.rows` 里筛选或重排，把行对象原样传给 `next({ ...e, props: { ...e.props, rows } })`。要改某一行的内容，改画这一行的那个插件的 `above-prompt`。见[状态条行编排](https://agent.minimaxi.com/docs/extension/interface.md#above-prompt-list) |
| `COMMAND_NAME_RESERVED` | `ctx.command.register` 用了内置命令的名字，或者用了激活开始时某个 Skill 对应的名字：Skill 的运行时名字，或 `/` 菜单里显示的名字。报错不说明是哪个 Skill | 换一个命令名，`command.run` 的 matcher 一起改；插件没有这个命令也能用时，在 `session.start` 里捕获这个错误 |
| `COMMAND_NAME_TAKEN` | `ctx.command.register` 用的名字已经被本会话里的另一个插件先注册了，`message` 写着是哪个插件 | 换一个命令名，或者在 `session.start` 里捕获错误，不用这个命令。先注册的插件离开会话之前一直占着这个名字 |
| `COMMAND_LIMIT_REACHED` | `ctx.command.register` 超过上限：每个会话 32 个命令，或每次激活 64 次会改动命令的 `register` | 每个命令在 `session.start` 里用字面量名字注册一次，不要放在循环或每个事件里 |
| `COMMAND_PAUSED` | 用户运行的命令对应的 `command.run` Hook 已被熔断器暂停，界面已提示用户插件已暂停 | 修好导致暂停的错误（它前面的 `thrown`、`timeout` 或 `EXTENSION_HOOK_EXPIRED` 诊断），再 `preview` |
| `COMMAND_RETIRED`（警告） | 用户运行命令时，插件正在离开会话或被新版本替换；界面已提示用户命令暂时不可用 | 如果是重新加载，不用改：新版本会在 `session.start` 里重新注册命令 |
| `COMMAND_ANSWER_INVALID`（警告） | `command.run` Hook 返回的既不是 `{ text }` 也不是空，比如多了 `text` 以外的键，或者 `text` 不是字符串；界面什么都不显示 | 从 `command.run` Hook 返回只含字符串 `text` 的 `{ text }`，或者什么都不返回 |
| `COMMAND_TIMEOUT` | 命令 15 秒内没有回复：它排在本插件更早到达的按钮操作和命令后面，或者 Hook 太慢；界面已提示用户超时 | 超时只结束等待：已经在运行的 Hook 会运行到结束（包括它在等的授权卡片），在这之前一直占着队列的位置。Hook 可能已经运行过，所以重试不一定安全。让按钮回调和 `command.run` Hook 尽快结束，把慢的 `ctx.model.complete`、`ctx.mcp.call` 移出去；能在 `ctx.clock.after` 回调里完成的工作，先回复再做 |
| `COMMAND_UNHANDLED` | 用户运行的插件命令没有 `command.run` Hook 回应：没有哪个 Hook 的 matcher 写了这个命令名 | 用 `on('command.run', { command: '<名字>' }, (ctx, e) => ({ text }))` 注册处理函数，名字和传给 `ctx.command.register` 的字面量一致；回应不了的命令就不要注册 |
| `COMMAND_FAILED` | 用户运行命令时，对应的 `command.run` Hook 抛错、超时或进程重启，界面已提示用户运行出错 | 按它前面那条 Hook 自己的诊断（`thrown`、`timeout`、`EXTENSION_HOOK_EXPIRED` 或 `EXTENSION_WORKER_CRASHED`）修好错误；能恢复的错误在 Hook 里捕获，用 `{ text }` 回复 |
| `COMMAND_TEXT_TRUNCATED`（警告） | `command.run` Hook 的回复超过 500 个字符，用户只看到前 500 个 | 用一句短话回复。回复以 toast 显示，最多 500 个字符；长内容放在 `ctx.state` 里，或放在命令打开的面板里 |
| `THEME_PALETTE_REJECTED` | 主题颜色按你写的原样看不清：在宿主修正之前，有一个文字锚点在同一组的表面锚点上对比度低于 3:1。`message` 写明是哪两个颜色、比值多少；按明暗模式分开写时还写明是哪个模式 | 提高 `text-primary` 和 `surface-0`（或 `message` 点名的其他文字、表面锚点）之间的对比度。需要修正的幅度太大，改完就不是你设计的配色了，所以宿主不替你修，要你自己改锚点 |
| `EXTENSION_SVG_REFUSED` | 背景上 `<Svg>` 的 `source` 没通过 SVG 检查，这一层的回复被拒绝。状态条和面板里的 `<Svg>` 只检查属性，不做这项检查。`message` 是 `Svg refused: <类别> (<内容>)`，比如 `Svg refused: external-reference (@import)` 或 `Svg refused: element (a)`。其他层照常绘制；拒绝不算失败，不会让 Hook 暂停 | 从 `source` 里去掉 `message` 点名的内容：只引用同一张图里的 `#id` 和 `url(#id)`，不嵌入位图、HTML 和字体，写普通的、格式正确的标记，不用转义、XML 五个命名实体以外的字符引用、DOCTYPE 和 CDATA。类别 `element`、`attribute`、`value` 指不属于标准绘图 SVG 的内容；`too-many-nodes` 指节点超过一张图或一个 `marker` 的上限，或 `marker` 里套了 `marker`；`nested-use` 指一个 `<use>` 引用到了另一个 `<use>`。写法见[背景](https://agent.minimaxi.com/docs/extension/interface.md#backdrop) |
| `EXTENSION_HANDLE_STALE` | 点击、输入、选择等操作到达时，画面已经重绘，新画面里找不到唯一对应的控件，操作被丢弃。宿主按元素类型、回调和 `key` 链（控件自身和每一级上级的 `key`，上级没有 `key` 时用它在父元素里的序号）在最新画面里找同一个控件，正好找到一个才送达。控件和它的上级都没有 `key`、控件已经不在了、匹配到不止一个，或者插件已经重新加载，都会触发。这种丢弃不计入暂停，界面上没有提示，`inspect` 里也不记录；测试里 `press` 会以这个码报错 | 给列表的每一行、回调会触发重绘的控件（`Button`、`Input`、`Select`、`Switch`）加 `key`，同级的 `key` 不重复；或者在最新画面里重新找到元素再操作。见 [key 的规则](https://agent.minimaxi.com/docs/extension/interface.md#keys) |
| `thrown` | Hook 抛错，`message` 里是错误信息 | 按 `message` 修好错误，再运行 `test` 或 `preview` |
| `timeout` | 同步代码超过 2 秒 | 去掉 Hook 里的忙循环和长时间的同步计算 |
| `EXTENSION_HOOK_EXPIRED` | Hook 自身耗时超过 10 秒 | 绘制时少取数据，把结果缓存在 `ctx.state` 里，或者把慢的工作移到回调里 |
| `EXTENSION_WORKER_CRASHED` | 扩展进程重启了（死循环或内存不断增长） | 检查 Hook 里有没有无限循环或不断增长的内存 |
| `toast.dropped` | 每分钟超过 6 条 toast，超出的被丢弃，直到一分钟的窗口滚过去。每段连续丢弃各记一条 | 减少提示，持续变化的状态放在状态条里 |
| `console.<level>` | 扩展的一行 `console` 输出，在 `inspect.runtime.console` 里 | 不是错误，用来调试 |

### 其他可能看到的码

下面这些码不在类型声明的诊断码列表里，由宿主或测试工具报出。出现在诊断里的码都带有 `fix`。`COMMAND_BUSY`、`COMMAND_UNKNOWN` 和 `COMMAND_ARGS_TOO_LONG` 不会出现在诊断里，只作为测试里 `runCommand` 的报错码和界面提示出现；`COMMAND_BUSY` 在诊断里记为 `GESTURE_QUEUE_FULL`。

| 码 | 含义 | 怎么修 |
| - | - | - |
| `EXTENSION_RENDER_DEADLINE` | 一次绘制超过 30 秒还没完成 | 不要在绘制里等待慢的 MCP 调用；先画占位，拿到数据后用 `ctx.ui.invalidate()` 刷新 |
| `EXTENSION_HOOK_FAILED` | 回调抛错或超时 | 按 `message` 修好错误，再运行测试 |
| `aborted` | Hook 被中止 | 在 Hook 里 `await` 每个 `ctx` 调用，不要让它们脱离 Hook 运行 |
| `EXTENSION_HANDLE_FORGED` | 返回了不是本模块创建的回调 | 只返回本模块创建的回调，或者 `next()` 返回的内容 |
| `EXTENSION_REQUEST_INVALID` | 请求不合法，比如会话信息不可用，或 `site`、`slot`、`key`、matcher 字段对不上 | 按 `message` 检查对应字段 |
| `EXTENSION_SERVICE_FAILED` | 宿主服务拒绝了一次 `ctx` 调用。存储超限（`ctx.store.set` 的单个值超过 256 KB，或插件的存储总量超过 8 MB）、写了未声明的 `ctx.state` 键、不合法的 store 键、找不到 MCP 服务器、MCP 调用失败，都以这个码出现，具体原因在 `message` 里。没有捕获时，`inspect` 里记为 `thrown` | 检查 `message` 里点名的 `ctx` 调用的参数 |
| `TREE_INVALID` | 元素树里有这个 Site 不接受的元素或属性（只在测试里报出） | 只返回目录里的元素，属性用规定的取值。真实界面会把不合法的部分换成占位提示 |
| `console.dropped` | `console` 输出超过每个插件每分钟 200 行，超出的被丢弃 | 减少日志 |
| `EXTENSION_OBSERVE_FAILED` | 宿主没能读出一个观察事件的内容，这个事件没有送达 | 不需要处理 |
| `EXTENSION_BREAKER_RESET` | 用户点了暂停提示上的"重试"，本会话的暂停状态已清除 | 不需要处理 |
| `THEME_PALETTE_ADJUSTED` | 主题颜色已经生效，但做了修正：某个锚点用了宿主默认值，或者某个文字颜色被调深或调浅，尽量达到 4.5:1。`inspect` 会保留这条记录 | 想保留自己的颜色，就在 `colors` 里把文字颜色设成在它所在的表面色上能达到 4.5:1，再 `preview`。某一行写着用了宿主默认值，说明那个锚点没写 |
| `COMMAND_BUSY` | 按钮操作和命令共用的队列已满（10 个），这次命令没有运行，Hook 没有被调用。`runtime.diagnostics` 里记的是 `GESTURE_QUEUE_FULL` | 让按钮回调和 `command.run` Hook 尽快结束；界面已提示用户稍后再试 |
| `COMMAND_UNKNOWN` | 本会话没有插件注册这个命令名。测试里 `runCommand` 用了没注册的名字时也报这个码 | 确认 `ctx.command.register` 在 `session.start` 里成功运行，名字和运行时用的一致 |
| `COMMAND_ARGS_TOO_LONG` | 命令的参数去掉首尾空白后超过 4096 个字符，测试里的 `runCommand` 也检查 | 缩短参数 |

## 界面上的提示文案

用户在界面上可能看到下面这些文字。它们不是诊断码，但能帮你判断发生了什么。

### 暂停提示

扩展被暂停时，状态条或面板显示一块提示：

| 文案 | 什么时候出现 |
| - | - |
| 已暂停 · 本会话 | 标题。扩展在当前会话被暂停（`EXTENSION_DISABLED`），其他会话不受影响 |
| 连续 3 次出错或超时，已在本会话暂停 | 某个 Hook 连续 3 次失败 |
| 插件卡死、崩溃或加载失败，已在本会话暂停 | 整个插件出问题 |
| 最近错误：… | 最后一次失败的错误信息 |
| 重试 | 按钮，点了会尝试恢复 |
| 重试未成功，请稍后再试 | 点"重试"后仍然失败 |

一个 Site 有多个插件时，只有所有层都被暂停，才显示这块提示。

### 其他提示

| 文案 | 什么时候出现 | 相关诊断码 |
| - | - | - |
| 操作过于频繁，请稍后再试 | 排队的按钮操作达到 10 个，新的点击被拒绝 | `GESTURE_QUEUE_FULL` |
| 操作未完成，请重试 | 点击等操作因其他原因被拒绝 | 看 `inspect.runtime.diagnostics` |
| 扩展的部分内容无法显示 | 画面里有这个 Site 不接受的元素或属性，或超过了元素树上限，这部分被换成占位提示 | 测试里为 `TREE_INVALID`；预览后记在 `inspect.runtime.sites` 里，见[窗口拒绝的 SVG](#svg-fallback) |
| 已在另一视图打开 | 这个 Site 已经在另一个视图里打开 | `VIEW_LEASE_HELD` |
| `<插件名>` 还没有内容 | 面板打开了，但没有任何层画出内容 | 无 |

### 命令提示

用户运行插件命令后，界面用 toast 显示结果。下面的 `todo` 换成实际的命令名：

| 文案 | 什么时候出现 | 相关诊断码 |
| - | - | - |
| 插件命令 | `/` 菜单里插件命令那一组的标题 | 无 |
| 运行中 | 命令还在运行，显示在菜单里这一项旁边 | 无 |
| /todo 没有响应 | 没有 `command.run` Hook 回应这个命令 | `COMMAND_UNHANDLED` |
| /todo 运行出错 | `command.run` Hook 抛错、超时或进程重启 | `COMMAND_FAILED` |
| /todo 超时，可能已经执行过 | 15 秒内没有回复 | `COMMAND_TIMEOUT` |
| /todo 暂时不可用：插件已暂停 | Hook 被熔断器暂停 | `COMMAND_PAUSED` |
| /todo 暂时不可用：插件正在重新加载或已停用 | 插件正在离开会话或被替换 | `COMMAND_RETIRED` |
| /todo 没有运行：插件正忙，请稍后再试 | 按钮操作和命令的队列已满 | `COMMAND_BUSY` |
| /todo 的参数过长 | 参数超过 4096 个字符 | `COMMAND_ARGS_TOO_LONG` |
| /todo 不存在或已失效 | 本会话没有插件注册这个命令 | `COMMAND_UNKNOWN` |
| /todo 未能运行：该会话已不存在 | 运行时会话已经不在了 | `SESSION_NOT_FOUND` |
| /todo 未能运行，请重试 | 其他原因导致命令没能运行 | 看 `inspect.runtime.diagnostics` |

命令正常回复时，toast 显示的就是 `command.run` 返回的 `text`。

### 窗口拒绝的 SVG

画面送到窗口后，窗口会再检查一遍，不能画的部分换成占位，原因记在 `inspect.runtime.sites` 的 `reason` 里（见 [`runtime.sites`](https://agent.minimaxi.com/docs/extension/testing#runtime-sites)）。和 `<Svg>` 有关的有两种：`invalid-svg` 在所有 Site 上都会检查，`unsafe-svg` 只在背景上检查。

| `reason` | 含义 | 怎么修 |
| - | - | - |
| `invalid-svg` | `<Svg>` 的属性不合规定：有未知属性、带了子元素、`source` 为空白或超过 131 072 个字符、`width` / `height` 超出范围。**整棵元素树**都被换掉，不只是这张图。测试里报 `TREE_INVALID`，并写明是哪个属性 | 只用 `source`、`alt`、`width`、`height`，`width`、`height` 是大于 0、不超过 4096 的数 |
| `unsafe-svg` | 背景上 `<Svg>` 的 `source` 没通过 SVG 检查，只换掉这张图。状态条和面板里的 `<Svg>` 不做这项检查。运行时会先用同一套规则检查，通常已经报了 `EXTENSION_SVG_REFUSED` | 按 `EXTENSION_SVG_REFUSED` 的修法改 `source` |

`detail` 写明具体是哪个属性或哪段内容。

## 下一步

> [card] [测试与排错](https://agent.minimaxi.com/docs/extension/testing.md#troubleshoot)
>
> 按症状查原因。

> [card] [扩展参考](https://agent.minimaxi.com/docs/extension/reference.md)
>
> 事件、ctx 方法、元素和限制的速查表。
