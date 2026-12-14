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

# 自己写一个扩展

> 从 init 到安装，写一个在状态条上显示工具调用次数的扩展。

这一页带你从零写一个扩展：在状态条里显示本会话 Agent 调用了几次工具，再加一个按钮，把这个次数填进输入框。代码在编辑器里写，初始化、测试、预览和安装都交给 Agent 完成。

扩展能显示内容的地方有两个：

* **状态条**：会话输入框上方、输入框边框里的一条区域。所有插件共用这一条，每个插件在里面画一两行。在代码里对应的 Site 是 `above-prompt`。本页的示例画在这里。
* **面板**：会话右侧"侧边面板"里的一个标签页，和"文件""浏览器"这些标签页并列。在代码里对应的 Site 是 `pane`。

## 开始之前

开发扩展要通过 Agent 的 `extension` 工具完成。这个工具有 5 个动作：

| 动作 | 作用 |
| - | - |
| `init` | 生成模板包，返回开发目录；目录已存在时只刷新类型文件 |
| `test` | 按预览时的规则校验包，再在真实的扩展宿主里运行 `hooks/*.test.tsx` |
| `preview` | 校验包并加载到当前会话。需要你授权 |
| `inspect` | 查看校验结果、当前预览的版本和运行时诊断 |
| `withdraw` | 撤下当前会话里的预览，文件保留 |

校验和测试都由 Agent 运行，每一步你只要对它说一句话。

你需要：

* MiniMax Code Desktop，在**主窗口的本地会话**里操作。见[在哪里运行](https://agent.minimaxi.com/docs/extension/overview.md#where-it-runs)。
* 一个支持 TypeScript 的编辑器，用来获得类型提示。

## 生成模板

对 Agent 说（用 `/extension-creator` 开头，Agent 会按扩展的开发流程来做）：

```text theme={null}
/extension-creator 用 extension 工具 init 一个叫 tool-counter 的扩展，代码我自己写
```

插件名用小写字母开头，只含小写字母、数字，以及单个 `-`、`_` 或 `.` 连接，最长 80 个字符。

Agent 会返回开发目录 `packagePath`，位置是：

```text theme={null}
<dataDir>/v2/plugin-dev/extensions/<会话 ID>/tool-counter/
```

每个会话有自己的开发目录。`init` 生成的文件：

```text theme={null}
tool-counter/
├── .minimax-plugin/plugin.json   # name 是 tool-counter，"hooks": ["hooks/hooks.json"]
├── .minimax-plugin/types/        # 编辑器用的类型文件
├── hooks/hooks.json              # { "modules": ["./register.tsx"] }
├── hooks/register.tsx            # 模板：一个计数按钮
├── hooks/state.ts
├── hooks/register.test.tsx       # 模板的测试
├── tsconfig.json                 # 只继承 ./.minimax-plugin/types/tsconfig.json
└── icon.png
```

> [!WARNING]
>
> `.minimax-plugin/types/` 由宿主管理，每次 `preview` 都会刷新，也不算包的一部分。不要改里面的文件。根目录的 `tsconfig.json` 是你的，宿主不读它。

模板本身就能运行，内容见[一个最小的扩展](https://agent.minimaxi.com/docs/extension/overview.md#minimal-example)。

## 写代码

在编辑器里打开开发目录。有了 `.minimax-plugin/types/`，编辑器就能给出类型提示和报错。下面替换其中两个文件。

先声明本会话的状态：一个从 0 开始的计数。

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

// 本会话里主 Agent 调用工具的次数，每个会话从 0 开始。
export const state = defineState({ toolCalls: { default: 0 } });

// 让编辑器知道 ctx.state 有哪些键、各是什么类型。
declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

再写扩展模块：一个 `tool.call` 观察事件负责计数，一个 `ui.render` 负责画状态条。

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // 观察事件：Agent 每调用一次工具就运行一次。它在对话旁边运行，不会拖慢对话。
  on('tool.call', async (ctx, e) => {
    // 子 Agent 的工具调用也会到这里（带 agentId），这里只数主 Agent 的。
    if (e.agentId !== undefined) return;
    // 绘制读过 toolCalls，写入后状态条会自动重绘。
    await ctx.state.update('toolCalls', (count) => count + 1);
  });

  // 状态条：输入框上方的一行。
  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => (
    <Box direction="column" gap="1">
      <Box direction="row" wrap gap="2" align="center">
        <Text size="sm" tone="secondary">{`本会话调用了 ${ctx.state.get('toolCalls')} 次工具`}</Text>
        {/* 次数变化会重绘状态条；有 key，重绘后按钮仍能收到点击。 */}
        <Button
          key="fill-count"
          label="填入输入框"
          icon="edit"
          variant="plain"
          onPress={async () => {
            const result = await ctx.prompt.fill({
              text: `本会话到目前为止调用了 ${ctx.state.get('toolCalls')} 次工具。`,
            });
            if (result.written) return;
            // 没写进去时，reason 说明原因。
            if (result.reason === 'draft') {
              await ctx.ui.toast('输入框里已有内容，没有覆盖', { tone: 'warning' });
            } else if (result.reason === 'modal') {
              await ctx.ui.toast('请先关闭当前对话框', { tone: 'warning' });
            } else {
              await ctx.ui.toast('没有找到输入框', { tone: 'warning' });
            }
          }}
        />
      </Box>
      {/* 保留排在后面的插件画的内容，不能漏。 */}
      {await next()}
    </Box>
  ));
};
```

几个要点：

* **计数放在 `ctx.state`**。它是本会话的状态，每个会话各有一份。不要用模块顶层变量存会话数据，顶层变量被所有会话共用。
* **观察事件不需要手动重绘**。绘制读过 `toolCalls`，Hook 写入后宿主会重绘状态条。
* **`ctx.prompt.fill` 不会替你发送**。默认的 `replace` 模式只在输入框为空时写入；已有内容时不动它，返回 `{ written: false, reason: 'draft' }`。另外两个 `reason` 是 `modal`（有对话框开着）和 `no-composer`（没有输入框应答）。想接在已有内容后面，传 `mode: 'append'`。
* **按钮的 `onPress` 通过闭包用外层 Hook 的 `ctx`**。`ctx` 要完整书写，不要解构。
* **`await next()` 不能漏**，否则排在后面的插件画不出来（`EXTENSION_SHADOWING`）。

> [!NOTE]
>
> 预览只转译代码并做静态检查，不做类型检查。类型错误要在编辑器里看；装了 TypeScript 的话，也可以在开发目录里自己运行 `npx tsc -p .minimax-plugin/types`。

### 顺手写个测试

`test` 会运行 `hooks/` 下所有的 `*.test.tsx`。模板自带的 `hooks/register.test.tsx` 检查的是模板按钮，换了代码就会失败，用下面的内容替换它：

```tsx hooks/register.test.tsx theme={null}
import { expect, find, mount, press, test } from '@minimax/mcode-plugin-extension/testing';

import { register } from './register';

test('显示调用次数，点按钮把次数填进空输入框', async () => {
  // state 会覆盖 defineState 里的默认值。
  const site = await mount({ register, site: 'above-prompt', state: { toolCalls: 3 } });
  expect(find(site, { text: '本会话调用了 3 次工具' })).toBeDefined();

  await press(site, { label: '填入输入框' });

  expect(
    site.effects.map((effect) => (effect.type === 'prompt.fill' ? effect.text : effect.type)),
  ).toEqual(['本会话到目前为止调用了 3 次工具。']);
});

test('输入框里已有内容时不覆盖，并提示用户', async () => {
  // composer.draft 模拟用户已经写了一半的草稿。
  const site = await mount({
    register,
    site: 'above-prompt',
    composer: { draft: '我还没写完' },
  });

  await press(site, { label: '填入输入框' });

  expect(
    site.effects.map((effect) => (effect.type === 'ui.toast' ? effect.text : effect.type)),
  ).toEqual(['输入框里已有内容，没有覆盖']);
});
```

测试用 `state` 直接给出计数，检查状态条显示的内容和按钮的效果。更多写法见[测试与排错](https://agent.minimaxi.com/docs/extension/testing.md)。

## 测试

对 Agent 说：

```text theme={null}
用 extension 工具 test 一下 tool-counter
```

`test` 先按预览时的规则校验包，再运行所有测试。有失败用例或诊断时，按诊断里的 `fix` 改代码，再让 Agent 测一次，直到全部通过。诊断码的含义见[诊断码](https://agent.minimaxi.com/docs/extension/errors.md)。

## 预览

对 Agent 说：

```text theme={null}
用 extension 工具 preview tool-counter
```

第一次预览会弹出授权卡片：

* **仅本对话**：本会话之后的预览（包括其他插件）不再询问。
* **始终允许**：所有会话的预览都不再询问。

如果你拒绝，本对话会记下一条拒绝规则，之后本对话里的预览都会被直接拒绝，Agent 也不会再尝试。想继续预览，就开一个新对话再让 Agent 预览。

允许后扩展立即加载到当前会话，只在这个会话生效。

## 试用

让 Agent 做点需要调用工具的事，比如"看看当前目录下有哪些文件"。这一轮里每调用一次工具，状态条上的次数就加一。

点"填入输入框"，次数会出现在输入框里。输入框里已有文字时，会弹出"输入框里已有内容，没有覆盖"。

## 修改

预览生效后，改动会在**一轮对话结束时**自动、静默地重新加载，包括新加的 MCP 服务器，不会再次询问。文件改动不会在一轮对话中途生效。

* 让 Agent 改代码：这一轮结束时自动加载。
* 自己在编辑器里改了文件：发一条消息，等这一轮结束；或者让 Agent 再 `preview` 一次。

本会话的状态在重新加载后保留，计数不会清零。

## 查看诊断

扩展没按预期工作时，对 Agent 说：

```text theme={null}
用 extension 工具 inspect tool-counter，看看有什么诊断
```

`inspect` 返回三部分：

| 部分 | 内容 |
| - | - |
| `source` | 校验看到的内容，包括登记的观察事件、`calls:` 用到的 MCP 服务器 |
| `preview` | 当前生效的版本。`stale` 表示文件在这之后改过；`keptReload` 表示一次重新加载被拒绝，修改没有生效，要先修好它的诊断；`editorTypesFinding` 表示 `.minimax-plugin/types/` 没能刷新 |
| `runtime` | 运行时诊断、`console` 输出、被停用的 Hook |

一个 Hook 连续 3 次出错或超时，会在本会话里暂停。如果暂停的是绘制函数，并且同一位置没有其他插件在正常绘制，状态条会显示"已暂停 · 本会话"和"重试"。观察事件的 Hook 暂停时界面上没有提示：比如这个示例里的 `tool.call` 暂停后，计数只是不再增加，要用 `inspect` 查看 `runtime` 里被停用的 Hook。修好后再预览一次。按症状排查见[测试与排错](https://agent.minimaxi.com/docs/extension/testing.md)。

## 安装

预览只在当前会话生效。想让扩展在所有会话运行，对 Agent 说：

```text theme={null}
把 tool-counter 安装到所有会话
```

安装就是把开发目录复制到 `<dataDir>/plugins/tool-counter/`，不包括 `.minimax-plugin/types/`。复制前，Agent 会用一条消息告诉你扩展会添加什么：它画的 Site、`calls:` 里的 MCP 服务器、会作为进程启动的自带 MCP 服务器命令、登记的观察事件。

安装后扩展在所有本地会话运行。当前会话的预览和安装版本一致后，预览让位给安装版本。已安装的扩展和其他插件一样，在插件管理里停用或卸载。

> [!NOTE]
>
> 安装意味着你信任这个包，包括之后对已安装副本的修改。日常开发请在开发目录里改，通过预览验证后再安装。

## 撤下预览

不想再看到预览时，对 Agent 说：

```text theme={null}
用 extension 工具 withdraw tool-counter
```

状态条和面板立即消失，模块卸载，自带的 MCP 服务器停止。文件和保存的数据都还在，之后再 `preview` 就能恢复。`withdraw` 只管预览；已安装的扩展要去插件管理里停用或卸载。

## 预览其他目录里的包

`test` 和 `preview` 默认读取 `init` 返回的开发目录。要预览别处的包，比如从别人那里拿到的目录，可以让 Agent 传 `sourcePath`（绝对路径）：

```text theme={null}
用 extension 工具 test tool-counter，sourcePath 是 /Users/me/projects/tool-counter
```

这个目录里的代码不是在本会话写的，所以：

* `test` 会单独弹出授权卡片，询问是否运行这个目录里的代码。允许后，本会话不再询问任何扩展测试。
* `preview` 和平常一样需要授权。

Agent 只会在开发目录里写文件，不会改 `sourcePath` 指向的目录。

## 下一步

> [card] [界面：Site 与元素](https://agent.minimaxi.com/docs/extension/interface.md)
>
> 状态条的高度限制、面板的打开和关闭、可用的元素。

> [card] [事件（Hook）](https://agent.minimaxi.com/docs/extension/events.md)
>
> `tool.call`、`turn.complete` 等事件里都有什么。

> [card] [扩展 API](https://agent.minimaxi.com/docs/extension/api.md)
>
> 往输入框里填文字、调用 MCP、调用模型。

> [card] [测试与排错](https://agent.minimaxi.com/docs/extension/testing.md)
>
> 测试 API 和按症状排查。
