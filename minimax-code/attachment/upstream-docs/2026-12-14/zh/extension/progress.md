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

# 能力与进展

> 按模块查看插件扩展各项能力的状态：已发布、即将发布。

状态截至 2026 年 11 月 30 日。「已发布」表示正式版已提供，最低版本要求见对应说明；「即将发布」为功能预告，具体功能和上线时间以正式发布版本为准。

* 已发布 正式版可用
* 即将发布 将随后续版本发布，接口以发布版本为准

## 获取与开发

| 能力 | 状态 | 说明 |
| - | - | - |
| [让 Agent 制作扩展](https://agent.minimaxi.com/docs/code/agents/extensions.md) | 已发布 | v3.1.18 起，用 `/extension-creator` 描述需求，Agent 写好扩展并在当前会话预览，满意后安装到所有会话 |
| [官方插件市场](https://agent.minimaxi.com/docs/code/agents/extensions.md) | 已发布 | v3.1.18 起，官方插件可以包含扩展，安装后在所有本地会话生效 |
| [自己写扩展](https://agent.minimaxi.com/docs/extension/quickstart.md) | 已发布 | v3.1.18 起，通过 Agent 的 `extension` 工具生成模板、测试、预览、查看诊断和安装 |
| [自动化测试](https://agent.minimaxi.com/docs/extension/testing.md#write-tests) | 已发布 | v3.1.18 起，`hooks/*.test.tsx` 用 `@minimax/mcode-plugin-extension/testing` 加载 Site、按按钮、检查结果 |

## 界面

| 能力 | 状态 | 说明 |
| - | - | - |
| [状态条](https://agent.minimaxi.com/docs/extension/interface.md#above-prompt) | 已发布 | v3.1.18 起，会话输入框上方的一条区域，所有插件共用 |
| [状态条行编排](https://agent.minimaxi.com/docs/extension/interface.md#above-prompt-list) | 即将发布 | 每个插件的 `above-prompt` 各画自己的一行，互不影响；`above-prompt-list` 可以跨插件筛选、重排这些行 |
| [面板](https://agent.minimaxi.com/docs/extension/interface.md#pane) | 已发布 | v3.1.18 起，会话侧边面板里的标签页，由扩展打开和关闭 |
| [基础元素](https://agent.minimaxi.com/docs/extension/interface.md#elements) | 已发布 | v3.1.18 起，`<Box>`、`<Text>`、`<Markdown>`、`<Code>`、`<Tag>`、`<Button>`、`<Input>`、`<Select>`、`<Switch>`、`<Spinner>` |
| [`<Progress>` 和 `<Link>`](https://agent.minimaxi.com/docs/extension/interface#progress) | 即将发布 | 进度条和链接，状态条和面板都能用；Markdown 里的链接也可以点击 |
| [颜色和新属性](https://agent.minimaxi.com/docs/extension/interface.md#colors) | 即将发布 | 数据类颜色可以写 hex；`<Box>`、`<Text>`、`<Code>`、`<Input>` 新增 `width`、`maxLines`、`wrap`、多行输入等属性；`<Button>` 新增 `role="dismiss"`，画成行尾的关闭按钮 |
| [背景和 `<Svg>`](https://agent.minimaxi.com/docs/extension/interface#backdrop) | 即将发布 | 会话后面的背景层，扩展用 `<Svg>` 在上面作画；`<Svg>` 在状态条和面板里也能用 |

## 事件

| 能力 | 状态 | 说明 |
| - | - | - |
| [观察事件](https://agent.minimaxi.com/docs/extension/events.md#observe-events) | 已发布 | v3.1.18 起，会话开始、一轮对话开始和结束、工具调用和结果、上下文用量变化、用户关闭面板 |
| [`command.run`](https://agent.minimaxi.com/docs/extension/events#command-run) | 即将发布 | 用户运行插件注册的 `/` 命令时触发 |

## 扩展 API

| 能力 | 状态 | 说明 |
| - | - | - |
| [保存状态](https://agent.minimaxi.com/docs/extension/api.md#state) | 已发布 | v3.1.18 起，`ctx.state` 保存本会话状态，`ctx.store` 保存跨会话数据 |
| [调用 MCP 工具](https://agent.minimaxi.com/docs/extension/api.md#mcp-call) | 已发布 | v3.1.18 起，`ctx.mcp.call` 按用户的权限规则调用插件自带或已配置的 MCP 工具 |
| [输入框](https://agent.minimaxi.com/docs/extension/api.md#prompt-fill) | 已发布 | v3.1.18 起，往输入框填文字、给出灰色建议、读取草稿，发送由用户决定 |
| [调用模型](https://agent.minimaxi.com/docs/extension/api.md#model-complete) | 已发布 | v3.1.18 起，`ctx.model.complete` 做一次推理 |
| [后台子 Agent](https://agent.minimaxi.com/docs/extension/api.md#agent-spawn) | 已发布 | v3.1.18 起，`ctx.agent.spawn` 在后台启动子 Agent，结果只发给本插件 |
| [`/` 命令](https://agent.minimaxi.com/docs/extension/api#command) | 即将发布 | `ctx.command.register` 往输入框的 `/` 菜单里加命令，运行时不经过模型 |
| [主题](https://agent.minimaxi.com/docs/extension/api.md#theme) | 即将发布 | `ctx.theme.set` 给会话设置背景和配色 |
