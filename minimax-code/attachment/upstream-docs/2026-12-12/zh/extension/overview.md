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

# 扩展概览

> 扩展是什么、能做什么、怎么工作、在哪里运行，以及它能接触到哪些内容。

这一页写给想自己写扩展的开发者，介绍扩展的基本概念和工作方式。如果只想让 Agent 帮你做一个，看[插件扩展](https://agent.minimaxi.com/docs/code/agents/extensions.md)。各项能力的发布状态见[能力与进展](https://agent.minimaxi.com/docs/extension/progress.md)。

## 扩展是什么

扩展（全名"插件扩展"）是插件里的一段 TypeScript 程序。它可以在状态条里画一两行，在会话的侧边面板里加一个自己的面板，给会话换上自己的背景和配色，往输入框的 `/` 菜单里加命令，并在对话中发生事件时做出反应，比如一轮对话结束、Agent 调用了工具。

* **状态条**：会话输入框上方、输入框边框里的一条区域。所有插件共用这一条，每个插件在里面画一两行。在代码里对应的 Site 是 `above-prompt`。
* **面板**：会话右侧"侧边面板"里的一个标签页，和"文件""浏览器"这些标签页并列。在代码里对应的 Site 是 `pane`。
* **背景** 即将发布：主窗口会话后面、所有面板下面的一层，插件主题生效时代替壁纸。在代码里对应的 Site 是 `backdrop`。

扩展的入口是插件里的一个模块文件 `hooks/register.tsx`。它导出一个 `register` 函数，在里面用 `on(...)` 登记处理函数。

几个术语：

| 术语 | 含义 |
| - | - |
| Hook | 本组文档里的 Hook 指扩展代码里用 `on(...)` 注册的处理函数；`hooks.json` 里按事件执行命令的那套功能叫命令 Hook，不在本组文档范围内 |
| Site | 扩展显示内容的位置，共三个：`above-prompt`（状态条）、`pane`（面板）和 `backdrop`（背景）。另有 `above-prompt-list` 即将发布，用来跨插件编排状态条里的各行 |
| 渲染链 | 同一个 Site 由多个插件分层绘制，每个插件是其中一层 |

> [!NOTE]
>
> 这里说的扩展和用量设置里的"模型接入扩展"（"我的扩展"）无关，也不是 Chrome 浏览器扩展。

## 扩展能做什么

* 在状态条里画一两行（`above-prompt`）。
* 在侧边面板里加一个自己的面板（`pane`）。
* 即将发布 给会话设置主题：在背景上画 SVG 图（`backdrop`），并用几个锚点颜色生成整套配色（`ctx.theme`）。
* 即将发布 往输入框的 `/` 菜单里加命令（`ctx.command`）。用户从菜单选中没有参数提示的命令，或输入 `/命令 参数` 后按回车，命令立即执行，结果以提示显示，不会发给模型。
* 观察事件：会话开始、一轮对话开始和结束、工具调用和结果、上下文用量变化、用户关闭面板。
* 调用插件自带的或已配置的 MCP 工具（`ctx.mcp.call`），通过它们读写文件、访问网络。
* 保存状态：本会话状态（`ctx.state`）和跨会话数据（`ctx.store`）。
* 往输入框里填文字、给出灰色建议、读取草稿（`ctx.prompt`）。发送仍由用户决定。
* 调用模型做一次推理（`ctx.model.complete`）。
* 启动后台子 Agent（`ctx.agent.spawn`）。
* 读取上下文用量（`ctx.session.usage()`）。
* 弹 toast 提示（`ctx.ui.toast`），用 `ctx.clock` 设置定时器。

观察事件在对话旁边运行：Hook 不需要返回值，运行慢或出错时，这一轮对话照常进行。

## 扩展怎么工作

### 文件结构

扩展放在一个普通的插件包里：

```text theme={null}
tool-counter/
├── .minimax-plugin/plugin.json   # "hooks": ["hooks/hooks.json"]，name 就是插件名
├── .minimax-plugin/types/        # 编辑器用的类型文件，由宿主生成，不要改
├── hooks/hooks.json              # { "modules": ["./register.tsx"] }
├── hooks/register.tsx            # 扩展模块：export const register: Register = (on) => { … }
├── hooks/state.ts                # defineState({ … })，声明本会话状态
├── hooks/*.test.tsx              # 测试，模块里不能导入它们
├── <server>.mcp.json             # 可选：插件自带的 MCP 服务器，要列在 manifest 的 mcpServers 里
├── tsconfig.json                 # 你的，只继承 ./.minimax-plugin/types/tsconfig.json
└── icon.png
```

* `plugin.json` 用 `"hooks": ["hooks/hooks.json"]` 指向 `hooks.json`。
* `hooks.json` 的 `modules` 只能有一项：`"./register.tsx"`。
* 包里不放 `package.json`，也不装依赖。模块只从包里的文件和 `@minimax/mcode-plugin-extension`（以及 `/ui`、`/jsx-runtime`、`/jsx-dev-runtime`；测试还可以导入 `/testing`）导入。

### 一个最小的扩展

下面是 Agent 用 `extension` 工具 `init` 时生成的模板，这里写成了 JSX，界面文字换成了中文。它在状态条上显示点击次数，点按钮时计数加一、弹一条 toast，并往输入框里填一段文字。

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({ count: { default: 0 } });

// 让编辑器知道 ctx.state 有哪些键、各是什么类型。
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

// register 只运行一次，用来登记 Hook。
export const register: Register = (on) => {
  // 在输入框上方的状态条里画一行。
  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => (
    <Box direction="column" gap="1">
      <Box direction="row" gap="2" align="center">
        <Text size="sm">{`已点击 ${ctx.state.get('count')} 次`}</Text>
        <Button
          key="counter"
          label="计数"
          icon="plus"
          onPress={async () => {
            // 写 ctx.state 后，状态条自动重绘。
            await ctx.state.set('count', ctx.state.get('count') + 1);
            await ctx.ui.toast(`已点击 ${ctx.state.get('count')} 次`);
            await ctx.prompt.fill({ text: '计数：' });
          }}
        />
      </Box>
      {/* next() 返回渲染链中排在后面的插件画的内容。 */}
      {await next()}
    </Box>
  ));
};
```

### `register(on)`

`register` 在扩展加载时运行一次。`on()` 只能在它的顶层调用，不能放在 `if`、循环、回调里，也不能放在 `await` 之后。matcher（如 `{ site: 'above-prompt' }`）必须写成对象字面量，值是字符串字面量。这些规则由静态校验检查，详见[事件](https://agent.minimaxi.com/docs/extension/events.md)。

Hook 有两类：

* `ui.render`：宿主需要画某个 Site 时调用，返回一棵元素树。
* 观察事件：`session.start`、`turn.start`、`turn.complete`、`tool.call`、`tool.result`、`session.measure`、`ui.close`。

只有 Hook 能拿到 `ctx`。按钮的 `onPress` 这类回调只拿到自己的值，通过闭包使用外层 Hook 的 `ctx`。`ctx` 要完整书写（`ctx.state.set(...)`），不能解构或换个名字。

### 渲染链和 `next()`

状态条每个会话只有一条，所有画 `above-prompt` 的插件共用它；面板也一样，所有匹配这个面板的插件都参与绘制。每个插件是渲染链上的一层，`await next()` 返回排在你后面的那些层画的内容。

所以要把 `await next()` 放进你的元素树里，通常作为纵向 `Box` 的最后一个子元素。漏掉它，后面的插件就画不出来，会触发诊断 `EXTENSION_SHADOWING`。

即将发布 状态条改为分两步绘制：每个插件的 `above-prompt` 各自画自己的一行，互相独立；跨插件的筛选和排序交给 `above-prompt-list`，渲染链作用在这些行上。`above-prompt` 里保留 `await next()` 仍然兼容。详见[状态条行编排](https://agent.minimaxi.com/docs/extension/interface.md#above-prompt-list)。

宿主会保存绘制结果。只有绘制时读过的 `ctx.state` 键发生变化，或者调用了 `ctx.ui.invalidate()`，才会重绘。详见[界面：Site 与元素](https://agent.minimaxi.com/docs/extension/interface.md)。

## 在哪里运行

扩展在 MiniMax Code 桌面端本地会话的主窗口里运行。开发、预览和安装后的效果都在这里查看：状态条显示在输入框上方，面板显示在右侧的侧边面板里。

## 和其他能力怎么选

| 能力 | 是什么 | 什么时候用 |
| - | - | - |
| 扩展 | 插件里的 TypeScript 模块，用 MiniMax Code 原生组件画状态条和侧边面板，观察对话事件 | 需要轻量的状态条、侧边面板，或者在一轮对话结束、调用工具时自动做点什么 |
| [Mini App](https://agent.minimaxi.com/docs/code/agents/mini-apps.md) | 拥有完整前端和后端的应用，在侧边打开 | 需要自己设计界面、完整的前后端 |
| [Skill](https://agent.minimaxi.com/docs/code/agents/skills) | 给 Agent 看的领域知识和操作说明 | 想让 Agent 按某种方法做事 |
| [MCP](https://agent.minimaxi.com/docs/code/agents/mcp.md) | 给 Agent（和扩展）用的工具 | 想让 Agent 能调用外部系统或本机命令；扩展也通过它拿数据 |
| 命令 Hook | `hooks.json` 里按事件执行的命令 | 本组文档不涉及 |

扩展和 MCP 经常一起用：插件里放一个 MCP 服务器负责读写数据，扩展用 `ctx.mcp.call` 调它，再把结果画在状态条或面板上。

## 扩展能接触到什么

> [!WARNING]
>
> 扩展以你的身份运行。只安装和预览你信任的扩展。

| 内容 | 说明 |
| - | - |
| 对话内容 | 观察事件带有你的提问（`turn.start` 的 `prompt`）、工具调用的完整输入（`tool.call` 的 `input`）和输出（`tool.result` 的 `output`），不截断、不脱敏。思考过程不会出现；Agent 的回答中，扩展只能拿到它自己启动的子 Agent 的回答 |
| MCP 工具 | `ctx.mcp.call` 按现有权限规则处理：已有允许规则就直接调用，有拒绝规则就失败。需要询问时弹出标准授权卡片，标明是哪个插件发起的。卡片上的允许选项"仅本对话"只放行这一次调用，下次调用还会再问；不管怎么回复都不会保存权限规则。预览中的扩展不继承已安装版本的允许规则 |
| 调用模型 | `ctx.model.complete` 不弹确认，使用会话的账号和额度 |
| 后台子 Agent | `ctx.agent.spawn` 不弹确认。子 Agent 自己调用工具时，仍按常规规则询问；它出现在工作区面板的 Subagents 列表里 |
| 插件自带的 MCP 服务器 | 列在 `mcpServers` 里的服务器会作为本机进程启动，和其他已安装插件的服务器一样 |
| 输入框 | 可以往草稿里填文字（不会替你发送）、给出建议；代码里写了 `ctx.prompt.read()` 才能读草稿（预览时自动登记到 `calls:`） |
| 文件、网络、系统 | 扩展通过 MCP 工具读写文件、访问网络和运行本机命令，这些调用按上面 MCP 工具的权限规则处理 |
| 外观 | `ctx.theme.set` 不弹确认。插件画的背景代替用户的壁纸，插件给的配色（`colors`）代替用户的颜色设置，字体、密度和对比度仍按用户的设置；插件清除主题或者被撤下、停用、卸载后，外观恢复原样 |
| `/` 命令 | `ctx.command.register` 不弹确认。命令的参数是用户输入的文本，插件转给模型或 MCP 工具之前应当先检查 |

预览扩展本身也要授权：Agent 第一次在会话里 `preview` 时会弹授权卡片，你可以只允许本对话，也可以始终允许。

## 怎么获得一个扩展

* **让 Agent 写**：用一句话描述需求，Agent 会写代码、预览，你满意后再安装。见[插件扩展](https://agent.minimaxi.com/docs/code/agents/extensions.md)。
* **自己写**：在编辑器里写代码，通过 Agent 测试、预览和安装。见[自己写一个扩展](https://agent.minimaxi.com/docs/extension/quickstart.md)。
* **安装官方插件**：插件市场里的官方插件也可以包含扩展，安装后在所有本地会话生效。

## 版本

本组文档对应扩展 API `0.1.0`。插件包里 `.minimax-plugin/types/` 的类型文件与文档不一致时，以类型文件为准。

## 下一步

> [card] [自己写一个扩展](https://agent.minimaxi.com/docs/extension/quickstart.md)
>
> 从 init 到安装，做一个显示工具调用次数的状态条。

> [card] [界面：Site 与元素](https://agent.minimaxi.com/docs/extension/interface.md)
>
> 状态条和面板的规则，可用的元素。

> [card] [事件（Hook）](https://agent.minimaxi.com/docs/extension/events.md)
>
> `ui.render` 和各个观察事件。

> [card] [扩展 API](https://agent.minimaxi.com/docs/extension/api.md)
>
> 状态、MCP、输入框、模型和子 Agent。
