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

# 界面：Site 与元素

> 扩展能在哪里显示、怎么用元素画出状态条和面板、什么时候重绘，以及要遵守的设计规则。

各项能力的发布状态见[能力与进展](https://agent.minimaxi.com/docs/extension/progress.md)。

扩展通过 `ui.render` 在三个 Site 上画界面：状态条、面板和背景。这页讲这三个 Site 的规则、多个插件怎么一起画、可用的元素和属性、按钮与输入的回调、什么时候重绘，以及要画得好看该遵守的设计规则。

> [!NOTE]
>
> 查某个属性或限制时，可以直接看[扩展参考](https://agent.minimaxi.com/docs/extension/reference.md)。`.minimax-plugin/types/` 里的类型文件与本页不一致时，以类型文件为准。

## 三个 Site

Site 是扩展能显示的位置。在 `ui.render` 的 matcher 里写 Site 名，宿主决定这个 Site 接受哪些元素。扩展可以画在三个 Site 上：

* **状态条**：会话输入框上方、输入框边框里的一条区域。所有插件共用这一条，每个插件在里面画一两行。在代码里对应的 Site 是 `above-prompt`。
* **面板**：会话右侧"侧边面板"里的一个标签页，和"文件""浏览器"这些标签页并列。在代码里对应的 Site 是 `pane`。
* **背景**：主窗口会话后面、所有面板下面的一层，插件主题生效时代替壁纸。在代码里对应的 Site 是 `backdrop`。

| `site` | 在窗口里的位置 | 能放什么 | 适合做什么 |
| - | - | - | - |
| `above-prompt`（状态条） | 会话输入框上方的一条，在输入框边框内 | `<Box>`、`<Text>`、`<Button>`、`<Tag>`、`<Spinner>`，以及 `<Progress>`、`<Link>`、`<Svg>` 即将发布 | 会话的状态和快捷操作：上下文用量、进度、很短的列表、打开面板的按钮 |
| `above-prompt-list`（状态条各行的编排）即将发布 | 和状态条是同一条，在每个插件的行画好之后运行 | 和 `above-prompt` 一样；通常不画新内容，只在 `next(e)` 里传入筛选或重排后的 `e.props.rows` | 跨插件筛选或重排状态条的行，比如 `/` 命令在自己的行里展开内容期间，隐藏其他插件的行 |
| `pane`（面板） | 侧边面板里你自己的标签页，和"文件""浏览器"并列 | 全部 13 种元素，占满面板高度，可以滚动 | 看板、日志、表单这类需要空间、要一直开在对话旁边的内容 |
| `backdrop`（背景） | 主窗口会话后面、所有面板下面，代替壁纸 | `<Box>`、`<Text>`、`<Svg>` | 主题的画面：一幅场景、一种花纹、会动的天空 |

三个 Site 共同的规则：

* 每个插件对每个 Site 只能注册一个 `ui.render`。对 `pane`，是每个 `id` 一个，外加最多一个不带 `id` 的。重复注册会报 `EXTENSION_DUPLICATE_ENTRY`。
* `site` 和 `id` 必须写字符串字面量。
* 三个 Site 都通过同一条[渲染链](#render-chain)绘制，规则完全一样。即将发布 状态条改为分两步绘制后，`above-prompt` 只画本插件自己的一行，渲染链改在 `above-prompt-list` 上运行，见[状态条行编排](#above-prompt-list)。

### 状态条 `above-prompt`

状态条是会话输入框上方、输入框边框里的一条区域，在用户草稿的上面。所有插件共用这一条，每个插件在里面画一两行。

```tsx theme={null}
on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => drawing);
```

* **每个会话只有一条。** 每个插件是其中一层，按[渲染链](#render-chain)的顺序叠在一起。`e` 固定是 `{ site: 'above-prompt' }`。
* **状态条可以用 `<Box>`、`<Text>`、`<Button>`、`<Tag>`、`<Spinner>`，以及 `<Progress>`、`<Link>`、`<Svg>`** 即将发布。其他元素会被替换成一个占位，测试会报 `TREE_INVALID`。表单和长文字放到面板里，在状态条上放一个打开面板的按钮。
* **高度上限约 12 行正文**，总是在整行处截断。内容少时只占自己的高度；超过上限就在内部滚动，滚动条隐藏。
* **宽度跟着输入框。** 太宽的内容会被直接截掉，所以标签要短；一行可能放不下时，用 `<Box wrap>` 让它换行。
* **行尾的关闭按钮。** 即将发布 `<Button key="dismiss" role="dismiss" label="关闭" onPress={…} />` 画成这一行末尾一个紧凑的 `×` 按钮，`label` 是读屏软件读出的名字。`onPress` 照常运行：在里面改 `ctx.state`，下一次绘制时就不再画这一行。
* **焦点留在输入框。** 点状态条上的按钮时，焦点和光标仍然在输入框里。
* **和草稿分开。** 状态条的内容不属于草稿，`ctx.prompt.read()` 只读到用户写的草稿。
* 元素数量、嵌套深度和文字长度的上限按整条状态条计算（见[树的大小限制](#tree-limits)）。

完整示例见[示例：上下文用量状态条](#example-band)和[示例：带进度条和链接的发布清单](#example-progress)。

#### 编排各插件的行：above-prompt-list

即将发布

状态条改为分两步绘制：

1. **`above-prompt` 画本插件自己的一行。** 每个插件的 `above-prompt` 各自运行，互不影响，返回 `undefined` 就不画这一行。这里的 `next()` 是空的，所以已有代码里的 `await next()` 保留着也没问题。某一行校验不通过，或者叠上去会超出状态条的上限时，只去掉这一行，其他插件的行照常显示。
2. **`above-prompt-list` 编排画好的各行。** 它收到的 `e` 是 `{ site: 'above-prompt-list', props: { rows } }`，`e.props.rows` 的类型是 `readonly { plugin: string; tree: RenderTree }[]`，按渲染链的顺序排列。从中筛选或重排，再把这些行原样传给 `next({ ...e, props: { ...e.props, rows } })`。没有插件编排时，各行按顺序竖着叠起来。

`above-prompt-list` 走[渲染链](#render-chain)，规则和其他 Site 一样，绘制里也要用到 `next`。传给 `next` 的必须是收到的那些行本身：改了行的内容、自己造一行，或者把同一行传两次，都会报 `EXTENSION_ROWS_INVALID`，这一层编排被跳过。

下面的例子里，插件用 `/` 命令在自己的 `above-prompt` 行里展开内容，并把开关记在 state 的 `open` 里。内容展开期间，状态条只留这个插件的行：

```tsx theme={null}
on('ui.render', { site: 'above-prompt-list' }, async (ctx, e, next) => {
  if (!ctx.state.get('open')) return next();
  const mine = e.props.rows.filter((row) => row.plugin === ctx.plugin.id);
  // 自己的行已经被排在前面的插件筛掉时，mine 是空的：原样交给后面
  return mine.length > 0 ? next({ ...e, props: { ...e.props, rows: mine } }) : next();
});
```

`mine.length > 0` 这个判断不要省。你的行没画出来，或者排在前面的插件已经把它筛掉时，`mine` 是空的，这时 `return next()`，不要传一个空列表下去。

### 面板 `pane`

面板是会话右侧"侧边面板"里的一个标签页，和"文件""浏览器"这些标签页并列。每个面板由插件自己打开，用 `id` 区分。

注册绘制函数和打开标签页是两件事：

```tsx theme={null}
// 注册面板 board 的绘制函数。只注册不会显示任何东西
on('ui.render', { site: 'pane', id: 'board' }, async (ctx, e, next) => page);

// 打开：在本会话的侧边面板里加一个标签页
await ctx.ui.open({ id: 'board', title: '看板', focus: true });

// 关闭：移除这个标签页，关闭一个没打开的面板什么也不做
await ctx.ui.close('board');
```

* `id` 是你给面板起的名字，非空字符串，最多 200 个字符。`title` 是标签页上显示的文字。
* 对已经打开的 `id` 再调用 `ctx.ui.open`，只会更新标题，不会多出一个标签页，所以可以放心重复打开。
* `ctx.ui.close` 可以在任何回调里调用。
* 参数不合法时，`open` 和 `close` 都会以 `ARGUMENT_INVALID` 拒绝。

#### 焦点

`focus: true` 会切到这个标签页并展开侧边面板。但在下面三种情况下 `focus` 不生效，只会加上标签页：

* 有对话框开着；
* 用户正在输入框里打字；
* 窗口在后台。

按需打开的面板，通常在用户按下按钮时打开。想让面板一开始就在，就在 `session.start` 里用固定的 `id` 打开，不带 `focus`。

> [!WARNING]
>
> 不要在不是由用户操作触发的 Hook 里请求 `focus`，比如 `session.start`、`turn.complete`、`tool.result` 或定时器回调。否则面板会在用户没做任何事的时候突然跳出来。

#### 用户关闭标签页

用户点标签页上的关闭时，你的 `ui.close` Hook 会运行：

```tsx theme={null}
on('ui.close', { id: 'board' }, (ctx, e) => ctx.ui.toast('看板已关闭'));
```

`e` 是 `{ sessionId, id }`，没有 `turnId` 和 `agentId`。只有打开这个标签页的插件会收到。你自己调用 `ctx.ui.close` 不会触发它。matcher 里的 `id` 可以省略，省略时你的任何面板被关闭都会触发。

#### 面板的生命周期

* **标签页归打开它的插件所有。** 由它打开和关闭，用户关闭时也只通知它。这个插件没在运行（比如被暂停）时，标签页显示暂停占位。
* **每个插件在一个会话里最多开 16 个面板。** 开第 17 个会以 `ARGUMENT_INVALID` 拒绝。
* **运行时记住会话里开着的标签页。** 窗口在下一次订阅或获取快照时（打开会话、回到会话、重新加载或重连）同步：补上缺的标签页但不切过去，去掉期间被关闭的。用户在一个窗口里关闭标签页后，其他窗口要等下一次同步才会关掉它。
* **重新加载期间显示暂停占位**，加载回来后重新绘制。撤下扩展会移除它的所有标签页。
* **运行时重启后，在 `session.start` 里重新打开。** 重启会清空标签页，`session.start` 会再次运行，所以需要一开始就在的面板，要在这里用固定 `id`、不带 `focus` 重新打开。

#### 面板里能放什么

* 全部 13 种元素都可以。页面占满面板，内容多时可以滚动。
* 只在这个标签页被选中时绘制。选了别的标签页后，面板不会保留；用户切回来时按 state 重新绘制，没存进 state 的输入框内容会丢失。在内置浏览器里打开的 `<Link>` 会切到浏览器标签页，效果一样。
* 没有任何层画出东西时，标签页显示一个空状态。

完整示例见[示例：带加载、空、错误状态的看板面板](#example-pane)。

### 背景 `backdrop`

即将发布

背景是主窗口会话后面、所有面板下面的一层，插件主题生效时代替用户的壁纸和渐变。会话有插件主题时才显示。主题用 `ctx.theme.set({ backdrop: { scene } })` 设置，写法见[设置主题](https://agent.minimaxi.com/docs/extension/api.md#theme)。没有插件主题，或者主题被清除、设置它的插件被撤下之后，用户自己的壁纸会回来。

```tsx theme={null}
on('ui.render', { site: 'backdrop' }, async (ctx, e, next) => drawing);
```

* **每个会话只有一个背景。** 每个插件是其中一层，按[渲染链](#render-chain)的顺序排列。`e` 是 `{ site: 'backdrop', props }`，`e.props` 是会话当前的主题：

  | 字段 | 类型 | 说明 |
  | - | - | - |
  | `plugin` | `string` | 设置当前主题的插件 id |
  | `scene` | `string` | 那个插件给画面起的名字，就是 `ctx.theme.set` 里的 `backdrop.scene` |
  | `revision` | `number` | 主题的版本号。每次改变主题的 `set` 和每次 `clear` 都会增加，和当前主题完全相同的 `set` 不增加 |

* **每一层只画自己的 scene，其余交给 `next()`。** 会话有插件主题时，所有插件的背景层都会运行，不管主题是谁设置的。背景不归哪个插件所有，所以先看 `e.props.plugin` 是不是 `ctx.plugin.id`，再看 `e.props.scene`，不是自己的就 `return next()`，否则会盖住别的插件的主题。一个插件可以有好几个 scene，按 `e.props.scene` 选画哪一个。

  ```tsx theme={null}
  on('ui.render', { site: 'backdrop' }, async (ctx, e, next) => {
    if (e.props.plugin !== ctx.plugin.id || e.props.scene !== 'rain') return next();
    return <Svg source={RAIN_SVG} />;
  });
  ```

* **背景可以用 `<Box>`、`<Text>`、`<Svg>`。** 画面用 [`<Svg>`](#svg)。背景在用户操作的所有界面下面，不接收鼠标事件，所以里面只放画面和说明文字。

* **阅读面（`glass`）。** 背景显示时，窗口会在回复行下面垫一层阅读面，对话不会直接压在画面上。默认是面板颜色（主题 `colors` 里写了 `surface-1` 时由它推导，否则由 `surface-0` 推导），用这个颜色自己的透明度，桌面端再加 8 px 模糊。要改它，用 `ctx.theme.set` 里的 `backdrop.glass`：写 `{ blur?, tint?, opacity? }`，没写的字段保持默认；写 `false` 时不画阅读面，回复行直接显示在画面上，能不能看清由你负责。文字颜色按主题自己的 surface 颜色校正，不会按 `tint`、较低的 `opacity` 或画面校正。

* **减少动态效果时画静止版。** 系统设置里开启了减少动态效果时，宿主画同一份 SVG 的静止版：去掉 SMIL 元素和 `<mpath>`、所有 `animation*` 和 `transition*` 声明，以及 `@keyframes` 块。所以静止时的样子要写在基础样式里，不要只写在关键帧里。动画写在 SVG 里，不要用 `ctx.clock` 一帧一帧地重绘。

* **全部层都暂停时不显示占位。** 这时和没有主题一样：不画任何层，壁纸保持原样，也不显示带"重试"的暂停占位。背景上宁可留着壁纸，也不盖一层提示。

* 主题变化时背景会重绘。

完整示例见[示例：夜空背景](#example-backdrop)。

## 渲染链

一个 Site 不归某个插件独占。matcher 命中这个 Site 的每个插件都是其中一层，按顺序排列：

1. 先是当前会话里预览的插件，再按加载顺序排其他插件；
2. 排在前面的层在最外面。

每一层的绘制函数都会收到 `next`。`await next()` 返回排在你后面的所有层画出的内容，最后一层的 `next()` 什么都不画。你要做的就是把它放进自己的树里，通常作为一个纵向 `Box` 的最后一个子元素：

```tsx hooks/register.tsx theme={null}
on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => (
  <Box direction="column" gap="1">
    <Text size="sm" tone="secondary">
      我的状态
    </Text>
    {/* 后面的插件画的内容 */}
    {await next()}
  </Box>
));
```

规则：

* **漏掉 `next` 会挡住后面所有插件。** 绘制函数完全不引用 `next`，校验会报 `EXTENSION_SHADOWING` 警告。它不阻止预览，但几乎总是错的。
* **`return next()` 表示自己什么都不加**，只把后面的层原样交出去。适合"现在没东西可显示"的情况。
* **一次绘制只能调用一次 `next`**，第二次会报 `EXTENSION_NEXT_TWICE`。
* **抛错的层会被跳过。** 在 `next()` 之前抛错，这一层被跳过，其他层照常绘制；在 `next()` 之后抛错，保留后面各层画的内容。
* **持续失败的层会被暂停。** 连续失败的层在当前会话里暂停并被跳过，其他层照常绘制。只有当一个 Site 上所有层都被暂停时，才显示带"重试"的暂停占位；背景例外，见[背景](#backdrop)。
* **包装别人的按钮，按下去还是别人处理。** 你把后面插件画的按钮放进自己的 `<Box>` 里，按下时运行的仍然是那个插件的回调。你自己创建的元素才归你。
* `e` 和 Site 的属性由宿主固定，每一层都画在宿主指定的 Site 或面板上。

面板也走同一条链。任何插件的 `{ site: 'pane', id: 'board' }` 都是 `board` 面板的一层（`id` 只是一个字符串，不和插件绑定），不带 `id` 的 `{ site: 'pane' }` 是每个面板的一层。打开面板的插件自己画的页面也只是其中一层，所以页面里同样要放 `await next()`。想给别的插件的面板加一节内容，就匹配它的 `id`，同样保留 `await next()`。`e.id` 始终是面板的 `id`。

背景也走同一条链，但每一层只画会话主题指定的那个画面，其他情况 `return next()`，见[背景](#backdrop)。

## 元素

元素从 `@minimax/mcode-plugin-extension/ui` 导入，写成 JSX：

```tsx theme={null}
import { Box, Text } from '@minimax/mcode-plugin-extension/ui';

<Box direction="row" gap="2">
  <Text size="sm">你好</Text>
</Box>;
```

宿主用自己的组件绘制每个元素，所以属性只接受下面的取值名（token），像素和样式都由宿主决定。颜色也用取值名，少数属性还能写 hex 颜色，见[颜色](#colors)。值为 `undefined`、`null` 或布尔值的子元素不会被绘制，可以用 `{cond ? <Tag label="…" /> : undefined}` 控制显隐。

| 元素 | 作用 | 用在哪里 |
| - | - | - |
| `<Box>` | 布局容器，横排或竖排其他元素 | 状态条、面板、背景 |
| `<Text>` | 一段文字 | 状态条、面板、背景 |
| `<Tag>` | 小标签，表示状态或分类 | 状态条、面板 |
| `<Button>` | 按钮 | 状态条、面板 |
| `<Spinner>` | 加载中的转圈 | 状态条、面板 |
| `<Progress>` | 进度条，或者带文字的转圈 | 状态条、面板 |
| `<Link>` | 打开网页的链接 | 状态条、面板 |
| `<Markdown>` | 渲染一段 Markdown | 面板 |
| `<Code>` | 代码块 | 面板 |
| `<Input>` | 输入框，单行或多行 | 面板 |
| `<Select>` | 下拉选择 | 面板 |
| `<Switch>` | 开关 | 面板 |
| `<Svg>` | 一幅 SVG 画面 | 背景、状态条、面板 即将发布 |

所有元素都可以带 `key`（字符串或数字，最多 256 个字符），用法见[`key` 的规则](#keys)。

### 取值名

| 类别 | 可选值 |
| - | - |
| 间距（`padding`、`gap`） | `1`、`1.5`、`2`、`3`、`4`、`5`、`6`（字符串） |
| 字号（`size`） | `xs`、`sm`、`base`、`lg` |
| 字重（`weight`） | `default`、`medium`、`semibold` |
| 色调（`tone`、`background`） | `primary`、`secondary`、`tertiary`、`accent`、`danger`、`success`、`warning`。部分属性也能写 hex 颜色，见[颜色](#colors) |
| 圆角（`radius`） | `sm`、`md`、`lg`、`full` |

有些取值虽然合法，但画出来和名字不符，见[不要用](#never-use)。

### 颜色

即将发布

`<Text>` 的 `tone` 和 `background`、`<Box>` 的 `background`、`<Progress>` 的 `tone` 可以写色调取值名，也可以写 hex 颜色：`#rgb`、`#rgba`、`#rrggbb` 或 `#rrggbbaa`。色调取值名跟随浅色和深色主题变化；hex 颜色在两种主题下都按原样绘制。其他颜色属性只接受色调取值名：`<Box>` 的 `hover.background`、`<Button>` 的 `tone`、`<Tag>` 的 `tone`。

hex 颜色只用于数据，见[设计规则](#tokens)。

### Box

布局容器，只负责排列子元素，不带回调。

| 属性 | 类型 | 说明 |
| - | - | - |
| `direction` | `'row'` \| `'column'` | 横排或竖排 |
| `gap` | 间距 | 子元素之间的间距 |
| `padding` | 间距 | 内边距 |
| `paddingX` | 间距 | 左右内边距，覆盖 `padding` 在这个方向上的值 |
| `paddingY` | 间距 | 上下内边距，覆盖 `padding` 在这个方向上的值 |
| `align` | `'start'` \| `'center'` \| `'end'` \| `'stretch'` | 交叉轴对齐 |
| `justify` | `'start'` \| `'center'` \| `'end'` \| `'between'` | 主轴对齐，`between` 把子元素推到两端 |
| `wrap` | `boolean` | 放不下时换行 |
| `grow` | `boolean` | 占满剩余空间 |
| `width` | `string`，如 `"50%"` | 占父元素宽度的百分比，整数，`"1%"` 到 `"100%"` |
| `shrink` | `boolean` | 设为 `false` 时，这一行空间不够也保持自己的尺寸 |
| `scrollX` | `boolean` | 内容比这个 `Box` 宽时，让它横向滚动 |
| `border` | `boolean` | 画一圈细边框 |
| `radius` | 圆角 | 圆角大小 |
| `background` | 色调或 hex 颜色 | 背景色 |
| `hover` | `{ background?, display? }` | 鼠标悬停时的样式。`background` 是悬停时的背景色；`display: 'show'` 表示只在悬停时显示，`'hide'` 表示悬停时隐藏（隐藏时仍占位置） |
| `scope` | `string` | 悬停分组名。带 `scope` 的 `Box` 被悬停时，它里面带 `hover` 的 `Box` 一起按悬停处理，常用来让一行里的按钮只在悬停这一行时出现 |
| `children` | 元素 | 子元素 |

### Text

| 属性 | 类型 | 说明 |
| - | - | - |
| `size` | 字号 | 默认 `base` |
| `weight` | 字重 | 默认 `default` |
| `tone` | 色调或 hex 颜色 | 文字颜色，默认 `primary` |
| `background` | 色调或 hex 颜色 | 文字的背景色 |
| `truncate` | `boolean` | 一行显示不下时截断加省略号；不设时自动换行 |
| `maxLines` | `number` | 最多显示几行，1 到 100 的整数，超出的部分截掉。和 `truncate` 同时设置时以 `maxLines` 为准 |
| `mono` | `boolean` | 用等宽字体，字号不变 |
| `tabular` | `boolean` | 数字等宽，适合要上下对齐或原地变化的数字 |
| `children` | 字符串、数字 | 文字内容 |

直接写在 `<Box>` 里的字符串，按默认样式的 `<Text>` 绘制。

### Markdown

用在面板里。

| 属性 | 类型 | 说明 |
| - | - | - |
| `text` | `string`，必填 | Markdown 文本 |
| `dim` | `boolean` | 正文用 `secondary` 色调绘制，引用、列表符号、表头和行内代码也一样；代码块保留自己的颜色 |

Markdown 里的链接（行内链接、引用式链接和直接写出的地址）在地址符合 [`<Link>` 的地址规则](#link)时可以点击，点击效果和 `<Link>` 一样；不符合时只显示为普通文字。

### Code

用在面板里。面板很窄，每行尽量短，或者用 `wrap` 让长行换行。

| 属性 | 类型 | 说明 |
| - | - | - |
| `source` | `string`，必填 | 代码内容 |
| `language` | `string` | 语言名，用于语法高亮，例如 `ts` |
| `wrap` | `boolean` | 不设时，长行按用户自己的换行设置处理，代码块上显示换行开关；设为 `true` 或 `false` 时固定这个代码块换不换行，并隐藏开关 |

### Tag

| 属性 | 类型 | 说明 |
| - | - | - |
| `label` | `string`，必填 | 标签文字 |
| `tone` | 色调 | `success`、`accent`、`warning`、`danger` 表示状态；不设表示中性标签 |

### Button

| 属性 | 类型 | 说明 |
| - | - | - |
| `label` | `string`，必填 | 按钮文字，也是读屏软件读出的名字 |
| `onPress` | `() => …` | 按下时运行，见[按钮和输入](#callbacks)。没有 `onPress` 的按钮显示为不可用 |
| `variant` | `'default'` \| `'plain'` | 默认 `default`，有填充；`plain` 没有背景，看起来像带图标的文字 |
| `tone` | 色调 | `variant` 为 `default` 时的颜色，默认显示为 `secondary` |
| `icon` | 图标名 | 见[图标](#icons)。未知的图标名不绘制 |
| `size` | 字号 | 默认 `sm` |
| `disabled` | `boolean` | 设为 `true` 时不可用 |
| `role` | `'dismiss'` | 即将发布 画成所在行末尾一个紧凑的 `×` 图标按钮，`label` 是读屏软件读出的名字。`onPress` 照常运行，在里面改 `ctx.state` 就能隐藏这一行 |

### Input

用在面板里。输入框，默认单行，`rows` 设为 2 或以上时是多行。

| 属性 | 类型 | 说明 |
| - | - | - |
| `label` | `string` | 输入框上方的说明文字 |
| `placeholder` | `string` | 空白时显示的提示文字 |
| `value` | `string` | 输入框的值。输入框没有焦点时，每次重绘都显示 `value`，不写等于空；提交成功后也会替换，常用来在提交后清空。要在重绘和切换标签页后留住用户输入的内容，在 `onInput` 里把它存进 state，再作为 `value` 传回来；把这个 state 设为 `""` 就能清空 |
| `rows` | `number` | 行数，1 到 12 的整数，默认 1。2 或以上时是固定高度的多行输入框，内容多时在里面滚动，不能拖动改变大小 |
| `submitLabel` | `string` | 提交按钮的文字，不能为空，最多 64 个字符。只在有 `onSubmit` 时显示：单行时在输入框右边，多行时在下面。按它和按回车提交的效果一样 |
| `onInput` | `(value: string) => …` | 输入时运行，最多每帧一次 |
| `onSubmit` | `(value: string) => …` | 提交时运行，收到的是用户输入的原文，不去掉首尾空白，保留换行。输入法正在组词时的回车不算提交 |

`onInput` 和 `onSubmit` 都没有时，输入框显示为不可用。

回车的规则：

* 单行输入框：回车提交。
* 多行输入框，有 `onSubmit`：回车、`Cmd+Enter` 和 `Ctrl+Enter` 提交，`Shift+Enter` 换行。
* 多行输入框，没有 `onSubmit`：回车换行。
* 重绘把 `rows` 从大于 1 改成 1 时，如果用户正在写，草稿里的换行会被去掉。从 1 行改成多行时，文字和焦点都保留。

### Select

用在面板里。

| 属性 | 类型 | 说明 |
| - | - | - |
| `options` | `{ value: string; label: string }[]`，必填 | 选项 |
| `value` | `string` | 当前选中的值 |
| `label` | `string` | 读屏软件读出的名字。下拉框本身不显示这段文字，需要说明时在旁边放一个 `<Text>` |
| `onSelect` | `(value: string) => …` | 选中时运行。没有时下拉框显示为不可用 |

### Switch

用在面板里。

| 属性 | 类型 | 说明 |
| - | - | - |
| `checked` | `boolean`，必填 | 是否打开 |
| `label` | `string` | 开关旁边显示的文字 |
| `onChange` | `(checked: boolean) => …` | 切换时运行。没有时开关显示为不可用（变淡） |

### Spinner

| 属性 | 类型 | 说明 |
| - | - | - |
| `label` | `string` | 转圈旁边显示的文字，例如"正在加载…" |

### Progress

即将发布

显示一项任务的进度。知道做到哪里时画进度条，不知道时画转圈。

| 属性 | 类型 | 说明 |
| - | - | - |
| `label` | `string`，必填 | 任务名，不能为空，最多 256 个字符 |
| `value` | `number` | 当前进度 |
| `max` | `number` | 总量，默认 1，所以 `value={0.4}` 就是 40% |
| `valueText` | `string` | 代替百分比显示的文字，最多 256 个字符，例如 `"412 / 900"` |
| `tone` | 色调或 hex 颜色 | 进度条的颜色 |

* **画进度条**：`value` 是有限数，`max` 是大于 0 的有限数时，画进度条和一个数字。数字是 `valueText`；没有 `valueText` 时是整数百分比。只有正好在两端时才显示 0% 或 100%（小于 0 显示 0%，大于 `max` 显示 100%），中间的值都显示 1% 到 99%。
* **画转圈**：没有 `value` 时，按进行中的任务绘制：一个转圈和 `label`，有 `valueText` 时也显示。`value` 或 `max` 是 `NaN` 或无穷大，或 `max` 小于等于 0 时也这样画。不写 `max` 时按 1 处理，写了不合法的值则不会。
* 在状态条里占一行；在面板里，`label` 和数字在同一行，进度条在下面。数字太长时截断加省略号。

### Link

即将发布

打开一个网页地址。

| 属性 | 类型 | 说明 |
| - | - | - |
| `href` | `string`，必填 | 地址，最多 2048 个字符 |
| `label` | `string` | 没有子元素时显示的文字，最多 256 个字符 |
| `size` | 字号 | 默认是正文字号 |
| `children` | 字符串、数字 | 链接文字 |

* 显示的文字按顺序取：子元素的文字、`label`、地址本身。
* **地址规则**：`href` 是 `https:` 地址，或者 `http://localhost`（端口不限），并且不带用户名和密码时，链接可以点击。其他地址只显示为普通文字，不报错，也没有诊断。
* 点击时和点对话里的链接一样，按用户的链接打开设置处理（默认在应用内浏览器打开，也可以设成系统浏览器）。按住 Cmd 或 Ctrl 点击时用系统浏览器打开。

### Svg

即将发布

一幅 SVG 画面。背景、状态条和面板都接受 `<Svg>`，但背景和另外两处的显示方式、检查规则不一样，见[怎么显示](#svg-display)和[写法规则](#svg-rules)。

| 属性 | 类型 | 说明 |
| - | - | - |
| `source` | `string`，必填 | SVG 标记。不能为空，最多 131072 个字符（按 JS 的 `String.length`，即 UTF-16 码元计） |
| `alt` | `string` | 读屏软件读出的名字，最多 256 个字符，在状态条和面板里生效；背景整体对读屏软件隐藏。不写表示画面只是装饰 |
| `width` | `number` | 画面框的宽度，单位是 CSS 像素，大于 0、最多 4096 的有限数。不写时，在背景上占满这个方向；在状态条和面板里按画面自己的尺寸显示，宽度贴合内容（`fit-content`） |
| `height` | `number` | 画面框的高度，取值范围和 `width` 一样 |

`<Svg>` 只带这四个属性，不带子元素，`source` 和尺寸要在上表的范围内。不满足时，宿主拒绝整棵树，不只是这幅画，测试会报 `TREE_INVALID` 并指出是哪个属性。树的 200 KB 上限也算上 SVG 标记，所以一棵树里最多放一幅接近上限的画。

#### 怎么显示

* **作为图片显示**（一个 `data:` 地址的 `<img>`）。它是一份独立的文档，不运行脚本，不加载任何东西，也碰不到页面。所以 SVG 里的 id、class 和 `<style>` 规则只在它自己里面生效，页面上的 CSS 自定义属性在里面也读不到。
* **可以动。** `<style>` 里可以写 CSS 动画、过渡和 `@keyframes`，也可以用 SMIL：`<animate>`、`<animateTransform>`、`<animateMotion>`、`<set>`。
* **跟随应用的颜色。** `currentColor` 是宿主的主文字颜色；`prefers-color-scheme`、`light-dark()` 和系统颜色跟随应用的浅色或深色模式。你没写时，宿主会在根元素上加 `color` 属性，并在根元素的 `style` 开头加上 `color-scheme`。
* **在背景上铺满并裁切。** 根元素写 `xmlns="http://www.w3.org/2000/svg"`、`viewBox` 和 `preserveAspectRatio`（要铺满就用 `xMidYMid slice`），宽高写 `width="100%" height="100%"` 或者不写。图片铺满自己的框，超出的部分裁掉（`object-fit: cover`）。窗口大小变化时会重画，但动画不会从头开始；SVG 里的 `@media (max-width: …)` 按框的显示尺寸判断。没有 `viewBox` 的根元素按自己的尺寸画，同样裁切。系统设置里开启了减少动态效果时，背景画静止版，见[背景](#backdrop)。
* **在状态条和面板里按自己的尺寸显示。** `above-prompt`、`above-prompt-list` 和 `pane` 里的 `<Svg>` 不铺满窗口，在单独的 `<img>` 里按画面的自然尺寸显示，不写 `width` 时宽度贴合内容（`fit-content`）。所以要在 `<Svg>` 或 SVG 的根元素 `<svg>` 上写明 `width` 和 `height`，不要只写 `viewBox`，放在横排的 `<Box direction="row">` 里时尤其如此。这里的动画不会因为减少动态效果而去掉。
* 浏览器加载不了的图片只隐藏它自己。

#### 写法规则

下面的检查只用在背景上。在状态条和面板（`above-prompt`、`above-prompt-list`、`pane`）里，只检查 `<Svg>` 自己的属性（见上面的属性表，不满足时整棵树被拒绝：窗口记为 `invalid-svg`，测试报 `TREE_INVALID`）和整棵树 200 KB 的上限。所以那里标准的 SVG 元素都能用，也可以嵌入 `data:` 位图，比如 `<image href="data:image/webp;base64,…">`。

在背景上，`source` 要经过两道检查，用的是同一套规则，所以 `test` 通过的画，窗口也能画。

1. **运行时检查 Hook 返回的文本**，`test` 里也一样。有一处不符合规则，整幅画都被拒绝，报 `EXTENSION_SVG_REFUSED`，消息里写着类别和具体内容，比如 `Svg refused: script-vector (foreignObject)`、`Svg refused: element (a)`。`test` 在 Site 的 `diagnostics` 里报告；预览后，等 Site 画过一次，就能在 `inspect` 的 `runtime.diagnostics` 里看到。其他层照常绘制，只是没有你这一层。被拒绝不算失败：重复多少次都不会暂停你的 Hook，改好 `source` 后，下一次绘制就会显示。
2. **窗口绘制前按白名单再检查一次。** 不通过时，这幅画显示为占位（"扩展的部分内容无法显示"），原因记为 `unsafe-svg`。[`inspect`](https://agent.minimaxi.com/docs/extension/testing#inspect) 的 `runtime.sites` 按 Site 列出窗口没能绘制的内容、原因和细节。条目按时间排列，最新的在最后，修好之后也还在，所以要拿它的 `renderSeq` 和这个 Site 最新一次绘制记录对比。

在背景上按下面的规则写，就能通过检查：

* **只用标准的绘图元素。** 根元素是一个 SVG 命名空间的 `<svg>`。元素从这些里面选，名字区分大小写：
  * 图形和文字：`circle`、`ellipse`、`line`、`path`、`polygon`、`polyline`、`rect`、`text`、`textPath`、`tspan`
  * 结构：`svg`、`g`、`defs`、`symbol`、`use`、`title`、`desc`、`style`
  * 绘制效果：`linearGradient`、`radialGradient`、`stop`、`pattern`、`mask`、`clipPath`、`marker`、`filter`
  * 滤镜：`feBlend`、`feColorMatrix`、`feComponentTransfer`、`feComposite`、`feConvolveMatrix`、`feDisplacementMap`、`feDropShadow`、`feFlood`、`feFuncA`、`feFuncB`、`feFuncG`、`feFuncR`、`feGaussianBlur`、`feMerge`、`feMergeNode`、`feMorphology`、`feOffset`、`feTurbulence`
  * 动画：`animate`、`animateMotion`、`animateTransform`、`set`、`mpath`
* **只引用图里自己的元素。** `href`（或 `xlink:href`）只写 `#id`，`url()` 只写 `url(#id)`。
* **所有内容都画在图里。** 文字用系统已安装的字体。不写 `data:` 地址和 base64 内容，不用 `@import`、`@font-face`、`image-set()`、`cross-fade()`、`src()` 和 `<?xml-stylesheet`，不放位图（`image`、`feImage`）和 HTML（`foreignObject`）。
* **只写绘图，不写脚本。** 不放 `<script>`，属性名不以 `on` 开头（比如 `onload`）。
* **属性只用 SVG 和 XLink 的。** 命名空间只声明这两个；XLink 只用 `xlink:href`；`xml:space` 和 `xml:lang` 可以用。
* **CSS 用常见的函数和规则。** 颜色、数学、变换、渐变、滤镜和缓动函数都可以用。at-rule 用这些：`@keyframes`（也可以写 `@-webkit-keyframes`）、`@media`（包括 `prefers-reduced-motion`）、`@supports`、`@container`、`@layer`、`@scope`、`@property`、`@starting-style`、`@counter-style`、`@page`、`@position-try`、`@view-transition`、`@charset`。`attr()` 这类其他函数不能用。
* **动画不改 `href` 和 `style`。** 改 `href` 的动画在运行时检查中被拒绝（`EXTENSION_SVG_REFUSED`），改 `style` 的动画在窗口检查中被拒绝，整幅画显示为占位。改 `media` 的动画、改根元素自己 `width` 或 `height` 的动画，以及 `<metadata>`，窗口只会去掉这一部分，画的其余部分照常显示。
* **不藏东西。** `<style>` 和标签里不写反斜杠；字符引用只用 `&amp;`、`&lt;`、`&gt;`、`&quot;`、`&apos;`；不含控制字符和不成对的代理字符；不写 DOCTYPE、实体声明、CDATA 和 `<?…?>`（文件开头的 UTF-8 XML 声明可以，绘图工具导出的就是这样）；`<style>` 里只放 CSS，不放元素或 XML 注释，并且写结束标签；属性值都加引号，值里不含 `<` 和 `>`。
* **写格式良好的 XML。** 标签都闭合并且配对，前缀都声明过，`&` 写成 `&amp;`，文字里的 `<` 写成 `&lt;`，同一个属性只写一次。
* **控制规模。** 最多 5000 个节点（元素和文字，再加上每个 `<use>` 克隆出来的元素）。`<use>` 不指向另一个 `<use>`，也不指向包含 `<use>` 的元素。一个 `marker` 里最多 16 个元素（算上其中 `<use>` 克隆的），`marker` 里不再放 `marker`。宿主不监控画面播放的快慢，所以用这些上限控制开销。
* **注释里也照样检查。** 标签之间的普通 XML 注释（不含 `<` 和 `--`）和闭合的 CSS 注释可以写，但注释和 `<text>` 里出现 `href` 或 `data:` 同样会被拒绝。

### 树的大小限制

一次绘制返回的整棵树有以下上限：

| 项目 | 上限 |
| - | - |
| 节点数（元素和字符串都算） | 5000 |
| 嵌套深度 | 24 |
| 序列化后的大小 | 200 KB |
| 单个字符串长度（文字、`Markdown.text`、`Code.source` 及下面没有单列的字符串属性） | 10000 个字符 |
| `Svg.source` 长度 | 131072 个字符，单独计算，但仍计入上面的 200 KB |
| `Link.href` 长度 | 2048 个字符 |
| `key`、`Code.language`、`Box.scope`、`Progress.label`、`Progress.valueText`、`Link.label`、`Svg.alt` 长度 | 256 个字符 |
| `Input.submitLabel` 长度 | 64 个字符 |

## 按钮和输入

只有 Hook 能拿到 `ctx`，写作 `(ctx, e)` 或 `(ctx, e, next)`。元素的回调只收到自己的值，要用 `ctx` 时，直接用外层 Hook 的 `ctx`：

| 回调 | 写法 |
| - | - |
| `Button.onPress` | `() => …` |
| `Input.onInput`（输入时）、`Input.onSubmit`（回车或按提交按钮） | `(value: string) => …` |
| `Select.onSelect` | `(value: string) => …` |
| `Switch.onChange` | `(checked: boolean) => …` |

* **每次回调都是独立的一次调用（Invocation）。** 回调里用的虽然是绘制时的 `ctx`，但身份和权限都按"这次按下"来算，不按绘制。所以回调里可以写 `ctx.state`、调用 `ctx.mcp.call`、弹 toast 提示、往输入框里填文字。
* **回调直接用外层的 `ctx`。** 写成 `onPress={(ctx) => …}`、自己声明 `ctx` 参数的回调拿不到 `ctx`，运行时会失败。
* 回调和 Hook 共用 10 秒执行时间预算和连续 3 次失败就暂停的规则，见[事件](https://agent.minimaxi.com/docs/extension/events.md)。

```tsx hooks/register.tsx theme={null}
on('ui.render', { site: 'pane', id: 'search' }, async (ctx, e, next) => (
  <Box direction="column" gap="2">
    {/* onSubmit 只收到输入的值，ctx 用的是外层 Hook 的 */}
    <Input key="query" placeholder="问题编号" onSubmit={(value) => ctx.state.set('query', value)} />
    <Text>{`正在搜索 ${ctx.state.get('query') ?? '-'}`}</Text>
    {await next()}
  </Box>
));
```

### `key` 的规则

绘制结果更新后，用户在旧画面上的按下、输入或提交，宿主只能靠 `key` 找到新画面里对应的控件。它按"元素类型、回调属性名（如 `onPress`、`onSubmit`）、`key` 链"去找：`key` 链由控件自己的 `key` 和每一层祖先的 `key` 组成，没有 `key` 的祖先用它在父元素里的位置代替。只有恰好找到一个匹配的控件时才会送达。

* **自己和所有祖先都没有 `key` 的控件永远匹配不上。** 重绘之后迟到的按下会被忽略（`EXTENSION_HANDLE_STALE`），哪怕它看起来一点没变。已经消失的控件也一样。
* **列表的每一行都要有 `key`**，用稳定的 id，不要用下标。行有了 `key`，行里的按钮就不用再写。
* **会让画面重绘的控件要有 `key`**：`<Input>`、`<Select>`、`<Switch>`，以及回调会触发重绘的 `<Button>`。这样下一次按键、提交或按下还能送到它。
* **同级元素的 `key` 不能重复。**
* **含义变了就换 `key`。** 有 `key` 的控件即使文字变了，身份也不变。比如"删除"变成"确认删除"、"开始"变成"停止"，如果两者用同一个 `key`，用户对旧按钮的第二次迟到点击就会执行新的含义。每种含义用不同的 `key`。

下面是一个面板里的待办列表：输入框有 `key`，每一行用待办的 id 做 `key`，"删除"和"确认删除"用不同的 `key`。

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({
  todos: { default: [] as { id: string; text: string; done: boolean }[] },
  confirming: { default: '' },
});

declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Input, Switch, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  on('ui.render', { site: 'pane', id: 'todo' }, async (ctx, e, next) => (
    <Box direction="column" gap="4">
      <Text size="lg" weight="semibold">
        待办
      </Text>
      <Box direction="column" border radius="md" padding="4" gap="3">
        {/* 输入框要有 key，否则重绘后的提交找不到它 */}
        <Input
          key="new-todo"
          label="新待办"
          placeholder="写好后按回车"
          onSubmit={(value) =>
            ctx.state.update('todos', (todos) => [
              ...todos,
              { id: String(ctx.clock.now()), text: value, done: false },
            ])
          }
        />
        {ctx.state.get('todos').map((todo) => (
          // 每一行用稳定的 id 做 key，行里的控件就不用再写 key
          <Box key={todo.id} direction="row" align="center" justify="between" gap="2">
            <Switch
              checked={todo.done}
              label={todo.text}
              onChange={(checked) =>
                ctx.state.update('todos', (todos) =>
                  todos.map((t) => (t.id === todo.id ? { ...t, done: checked } : t)),
                )
              }
            />
            {ctx.state.get('confirming') === todo.id ? (
              // 含义变了，换一个 key：迟到的第一次点击不会被当成"确认删除"
              <Button
                key="confirm-delete"
                label="确认删除"
                tone="danger"
                onPress={async () => {
                  await ctx.state.update('todos', (todos) => todos.filter((t) => t.id !== todo.id));
                  await ctx.state.set('confirming', '');
                }}
              />
            ) : (
              <Button
                key="delete"
                label="删除"
                icon="trash"
                variant="plain"
                onPress={() => ctx.state.set('confirming', todo.id)}
              />
            )}
          </Box>
        ))}
      </Box>
      {await next()}
    </Box>
  ));
};
```

这个例子只注册了面板的绘制函数。要让它显示出来，还需要在某处调用 `ctx.ui.open({ id: 'todo', title: '待办' })`，比如状态条上的一个按钮。

## 重绘

宿主会保存上一次的绘制结果，普通的界面刷新直接复用它。只有下面几种情况才会重新运行你的绘制函数：

* 状态条、标签页或背景被显示出来时；
* 绘制时读取过的 `ctx.state` 的某个 key 变化时（例如在 `onPress` 里 `ctx.state.set`）；
* 调用 `ctx.ui.invalidate()` 之后；
* 会话的主题变化时（只影响背景）。

宿主不跟踪 `ctx.store` 的读取，所以写入 `ctx.store` 后，要让画面跟着更新，就自己调用 `ctx.ui.invalidate()`。观察 Hook 发现了新情况（比如 `session.measure` 报告用量变了），也调用 `ctx.ui.invalidate()`。

```tsx theme={null}
// 每次用量变化都重画状态条
on('session.measure', (ctx, e) => ctx.ui.invalidate());
```

**绘制函数应该只读。** 在里面读 `ctx.state`（以及 `await` 读 `ctx.store`），不要写：

* 写在绘制函数体里、校验时就能看出来的 `ctx.state.set` / `ctx.state.update`，会报 `EXTENSION_RENDER_SIDE_EFFECT`，阻止预览；
* 运行时在绘制过程中写 `ctx.state`，会报 `STATE_WRITE_IN_RENDER`。

把写入挪到按钮回调、定时器回调或观察事件里。绘制函数还要快：它和其他 Hook 一样受执行时间预算约束。

## 设计规则

所有元素都由宿主用自己的组件绘制，像素由宿主决定；颜色也用取值名，只有少数用于数据的 hex 颜色例外。即便这样，画面仍然可能很难看：有的取值画出来和另一个一样，有的什么都看不出来，状态条挤满了会把输入框往下推。下面这些是规则，不是建议。

### 不要用

下面这些取值和写法能通过校验，但宿主不会按你预想的样子画出来。

| 不要写 | 用户看到的 | 改成 |
| - | - | - |
| `<Button variant="plain" tone="…">`，任何 `tone` | 所有色调都画成同样的主文字颜色 | `<Button variant="plain">`，不写 `tone` |
| `<Button tone="success">` / `tone="warning"` | 中性灰色按钮，和 `secondary` 一样 | `tone="secondary"`，状态用 `<Tag>` 表示 |
| `<Button tone="tertiary">` | 没有背景的按钮 | `<Button variant="plain" icon="…">` |
| `<Button size="xs">` | 和 `sm` 一样大 | `size="sm"`（默认值） |
| 不在单行状态条里的 `<Button label="" icon="…">` | 一块很宽的灰色 | `<Button variant="plain" icon="…" label="…">`，带图标和文字 |
| `<Tag tone="primary">`、`tone="secondary"`、`tone="tertiary"` | 三种一模一样的灰色标签 | 不写 `tone`，作为中性标签 |
| `<Box radius="lg">` | 和 `md` 一样的圆角 | `radius="md"` |
| `<Box background="primary">` | 页面底色，看不出背景 | `background="secondary"`，或 `<Box border>` |
| 没有 `onChange` 的 `<Switch>` | 变淡、不可用的开关 | 只读的开关状态用 `<Tag>` 表示 |
| 用 hex 颜色的 `tone` 或 `background` 表示状态 | 固定的颜色，不跟随深色主题 | 用带状态 `tone` 的 `<Tag>` |
| `<Link>` 指向 `localhost` 以外的 `http://` 地址 | 普通文字，点了没反应 | 改用 `https:` 地址 |

### Tokens

* **字号**：面板正文用 `base`；次要信息和状态条里的所有文字用 `sm`；`xs` 只用于时间、计数这类元数据；`lg` 只用于面板页面标题。
* **字重**：页面标题用 `semibold`，分组标题或要强调的名字用 `medium`，其他都用 `default`。
* **文字色调**：内容用 `primary`，说明和提示用 `secondary`，`tertiary` 只用于占位或不可用的文字，`accent` 表示用户可以操作的东西。`danger`、`success`、`warning` 表示状态，不用来装饰。
* **状态用 `<Tag>`**：`success` 完成或通过，`accent` 运行中，`warning` 需要注意，`danger` 失败。不要给 `<Text>` 上色来表示状态。不带 `tone` 的 `<Tag>` 是中性标签（分支、计数、分类）。
* **`<Spinner>`** 只在真的有工作在进行时显示，工作结束就换成 `<Tag>` 或去掉。不要在静止的状态条里留一个转圈。
* **`<Progress>`** 用在知道做到哪里的时候：写 `value` 和 `max`，需要时用 `valueText`（比如 `"412 / 900"`）代替百分比。不写 `value` 时它就是一个带文字的转圈。和 `<Spinner>` 一样，工作结束就换成 `<Tag>` 或去掉。
* **hex 颜色只用于数据**：标签自己的颜色、图表的一个系列、每个分类一根条。它们在浅色和深色主题下看起来一样，所以要选在两种主题下都看得清的颜色。状态仍然用 `<Tag>`，其他颜色都用取值名。
* **链接**：单独的一个地址用 `<Link>`（比如一行里的"打开 PR"）；句子里的链接写成 `<Markdown>` 链接，因为 `<Text>` 里只能放字符串。不符合[地址规则](#link)的地址只显示为普通文字，所以要写 `https:` 地址。
* **`<Svg>`** 在背景上是画面，不是内容：一个场景，少量路径，不放位图。背景上的标记要经过[写法规则](#svg-rules)检查，所以只用图形、渐变、滤镜、`<text>` 和 `<style>`。被拒绝的画不会显示：运行时拒绝时这一层直接缺席，窗口拒绝时显示占位。减少动态效果时背景的动画会被去掉，所以静止时也要好看。在状态条和面板里，`<Svg>` 只检查属性，标准 SVG 元素和嵌入的 `data:` 位图都能用；它按自己的尺寸显示，所以写明 `width` 和 `height`。
* **圆角**：卡片或分组用 `md`，小的行或小标签用 `sm`，胶囊形用 `full`。
* **按钮**：普通操作用 `secondary`（默认）；面板页面的唯一主操作用 `primary`；破坏性操作用 `danger`；轻量或重复的操作用 `<Button variant="plain" icon="…">`；即将发布 关闭状态条某一行或行内展开内容的行尾 `×` 按钮用 `role="dismiss"`，写上给读屏软件的 `label`，在 `onPress` 里改 `ctx.state` 来隐藏。`plain` 按钮一定要有 `icon`，否则看起来就是普通文字。

### 状态条预算

状态条在输入框里、用户草稿上面，所有插件共用，每个插件都要让自己那一层尽量小。

* **一行是常态，每个插件最多两行。** 更多内容放到面板里，在状态条上加一个打开面板的按钮。
* **`<Progress>` 自己占一行**，这一行算在两行里。
* **一行的结构**：名字或状态文字，然后是 `<Tag>`，然后是按钮，放在一个 `<Box direction="row" wrap gap="2" align="center">` 里。
* **只用 `sm` 字号。** 插件名或主题名可以用 `weight="medium"`，其他文字用 `tone="secondary"`。
* **`<Link>` 也写 `size="sm"`**，不写时链接按正文字号绘制。
* **最多三个按钮**：最多一个 `secondary` 按钮做主操作，其他用 `<Button variant="plain" icon="…">`。状态条里的按钮只用 `secondary` 和 `plain`，`primary`、`accent`、`danger` 这类填充色按钮比输入框还抢眼。
* **短列表最多三项**，每项有稳定的 `key`。两行的预算优先：三个独立的行放不下，要么少显示几项，要么把列表移到面板里。
* **`{await next()}` 放在最后一个子元素**，让后面的插件照常绘制。

### 面板骨架

按需打开的面板由用户操作打开，通常是按下状态条上的一个按钮。一开始就要在的面板，在 `session.start` 里用固定 `id`、不带 `focus` 调用 `ctx.ui.open({ id, title })`：标签页出现但不抢注意力，按 `id` 重复打开也不会多出标签页。

面板页面有固定的骨架：

1. 标题：`<Text size="lg" weight="semibold">`。
2. 一行说明，可选：`<Text size="sm" tone="secondary">`。
3. 分组，分组之间 `gap="4"`。一个分组是 `<Box direction="column" border radius="md" padding="4" gap="3">`，开头是分组标题 `<Text size="sm" weight="medium">`。
4. 最后是 `{await next()}`。

```tsx theme={null}
<Box direction="column" gap="4">
  <Text size="lg" weight="semibold">团队看板</Text>
  <Text size="sm" tone="secondary">同步笔记，准备今天的站会。</Text>
  <Box direction="column" border radius="md" padding="4" gap="3">
    <Text size="sm" weight="medium">看板记录</Text>
    {/* 分组内容 */}
  </Box>
  {await next()}
</Box>
```

其他规则：

* **列表行**：`<Box direction="row" align="center" justify="between" padding="2" radius="sm" hover={{ background: 'secondary' }}>`，左边是文字，右边是 `<Tag>` 或 `plain` 按钮。可能很长的行用 `<Text truncate>`，想显示几行预览就用 `maxLines`；按列对齐的数字用 `tabular`。
* **每页最多一个 `primary` 按钮**；破坏性操作用 `danger`；其他用 `secondary` 或 `plain`。
* **表单**：`<Input>` 带 `label`，超过一行的文字用 `rows`（有 `onSubmit` 时回车会提交，所以在 `placeholder` 里写明 `Shift+Enter` 换行）；`<Switch>` 带 `label` 和 `onChange`；`<Select>` 每行一个，带说明它选什么的 `label`。
* **代码**：每行尽量短，或者写 `<Code wrap>`。面板很窄，不换行的长行要用户横向滚动才能看到。

### 加载、空、错误三种状态

依赖数据的面板要实现加载、空、错误三种状态，并且每次只画当前状态对应的那一种。数据就绪时显示内容，不要把三种状态都摆在内容旁边。

| 状态 | 画什么 |
| - | - |
| 加载中 | `<Spinner label="正在加载…" />` |
| 空 | 一句 `<Text tone="secondary">`，加一个引导下一步的按钮 |
| 错误 | `<Tag label="失败" tone="danger" />`，一句简短的原因，加一个"重试"按钮 |

### 发布前检查清单

* 没有用到"不要用"里的任何写法。
* 状态条：最多两行、最多三个按钮、只用 `sm` 字号、按钮只用 `secondary` 和 `plain`。
* 每个状态都用 `<Tag>` 表示；工作结束后没有残留的 `<Spinner>` 或进度条。
* hex 颜色只用于数据（标签颜色、图表系列），不用来表示状态。
* 每个 `plain` 按钮都有 `icon`。
* 面板：有标题、有分组，实现了加载、空、错误三种状态。
* 每个绘制函数都包含 `await next()`（或 `return next()`）。

## 图标

`<Button>` 的 `icon` 从下面这些名字里选。写了不在列表里的名字，图标不会绘制。也可以用 `@minimax/mcode-plugin-extension/ui` 导出的 `Icon` 对象（如 `Icon.refresh`）和 `ICON_NAMES` 数组获得这些名字。

| 图标名 | | | |
| - | - | - | - |
| `plus` | `minus` | `check` | `close` |
| `search` | `refresh` | `settings` | `edit` |
| `trash` | `copy` | `link` | `external-link` |
| `file` | `folder` | `code` | `terminal` |
| `play` | `stop` | `kanban` | `list` |
| `info` | `warning` | `error` | `star` |
| `user` | `clock` | `calendar` | `bug` |
| `branch` | `plugin` | `chevron-right` | `chevron-down` |
| `more` | | | |

选能说明这个操作的图标：同步用 `refresh`，在外部打开用 `external-link`，看板用 `kanban`。

## 示例：上下文用量状态条

在状态条上显示本会话的上下文用量，超过 80% 时加一个"即将压缩"标签。它用 `session.measure` 在用量变化时重绘，用 `ctx.session.usage()` 读取数字；还没测量过时 `return next()`，自己什么都不加。

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Tag, Text } from '@minimax/mcode-plugin-extension/ui';

export const register: Register = (on) => {
  // 主 Agent 一轮结束、用量有变化时触发：让状态条重新绘制
  on('session.measure', (ctx, e) => ctx.ui.invalidate());

  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
    const { context } = await ctx.session.usage();
    // 还没测量过：自己什么都不加，只保留后面插件画的内容
    if (context.percent === undefined) return next();
    return (
      <Box direction="column" gap="1">
        <Box direction="row" wrap gap="2" align="center">
          <Text size="sm" tone="secondary">{`上下文 ${context.percent}%`}</Text>
          {/* 超过 80% 时加一个提醒标签；undefined 的子元素不会被绘制 */}
          {context.percent >= 80 ? <Tag label="即将压缩" tone="warning" /> : undefined}
        </Box>
        {/* 后面插件画的内容，放在最后 */}
        {await next()}
      </Box>
    );
  });
};
```

这个模块不保存状态，不需要 `hooks/state.ts`。

## 示例：带进度条和链接的发布清单

即将发布

在状态条上跟踪一份四步的发布清单。没做完时，第一行是进度条，第二行是"完成一步"按钮和发布说明的链接；做完后进度条换成"已完成"标签。整个插件最多占两行。

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({
  done: { default: 0 },
});

declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Box, Button, Link, Progress, Tag, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

const STEPS = 4;

export const register: Register = (on) => {
  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => {
    const done = ctx.state.get('done');
    return (
      <Box direction="column" gap="1">
        {done < STEPS ? (
          // 知道做到第几步：用 Progress，它自己占一行
          <Progress label="发布清单" value={done} max={STEPS} valueText={`${done} / ${STEPS}`} />
        ) : undefined}
        <Box direction="row" wrap gap="2" align="center">
          {done < STEPS ? (
            <Button
              key="next-step"
              label="完成一步"
              onPress={() => ctx.state.update('done', (n) => n + 1)}
            />
          ) : (
            // 工作结束，进度条换成 Tag
            <>
              <Text size="sm" weight="medium">
                发布清单
              </Text>
              <Tag label="已完成" tone="success" />
            </>
          )}
          {/* 状态条里的 Link 也用 sm 字号；地址写 https: */}
          <Link href="https://example.com/release-notes" size="sm">
            发布说明
          </Link>
        </Box>
        {await next()}
      </Box>
    );
  });
};
```

## 示例：带加载、空、错误状态的看板面板

状态条上放一个"打开看板"按钮，按下后打开 `board` 面板并切过去。面板里调用插件自带的 `notes` MCP 服务器同步数据，按加载、空、错误、有数据四种状态分别绘制。

> [!NOTE]
>
> 这个示例调用 `ctx.mcp.call('notes', 'sync', …)`，插件包里需要自带一个名为 `notes` 的 MCP 服务器，并在 manifest 的 `mcpServers` 里声明，写法见[调用 MCP](https://agent.minimaxi.com/docs/extension/api.md#mcp-call)。调用按权限规则处理；需要确认时，卡片上的允许选项"仅本对话"只放行这一次调用，下次调用还会再问；不管怎么回复都不会保存权限规则。

```ts hooks/state.ts theme={null}
import { defineState } from '@minimax/mcode-plugin-extension';

export const state = defineState({
  board: { default: { status: 'empty', text: '', reason: '' } },
});

declare module '@minimax/mcode-plugin-extension' {
  interface ExtensionStateRegistry {
    readonly spec: typeof state.spec;
  }
}
```

```tsx hooks/register.tsx theme={null}
import type { Register, RenderTree } from '@minimax/mcode-plugin-extension';
import { Box, Button, Spinner, Tag, Text } from '@minimax/mcode-plugin-extension/ui';

export { state } from './state';

export const register: Register = (on) => {
  // 插件在会话里生效时运行。重新加载后 state 还在，但上一次没跑完的同步已经中断，改成错误状态
  on('session.start', async (ctx, e) => {
    if (ctx.state.get('board').status === 'loading') {
      await ctx.state.set('board', {
        status: 'error',
        text: '',
        reason: '上次同步被中断，请重试。',
      });
    }
  });

  on('ui.render', { site: 'pane', id: 'board' }, async (ctx, e, next) => {
    // 读取 board 后，它一变化面板就会重绘
    const board = ctx.state.get('board');

    // 按钮回调：在按下时的那次调用里运行，可以写 state、调用 MCP
    const sync = async () => {
      await ctx.state.set('board', { status: 'loading', text: '', reason: '' });
      try {
        const result = await ctx.mcp.call('notes', 'sync', { scope: 'board' });
        const text = result.content
          .map((part) =>
            part.type === 'text' && typeof part.text === 'string' ? part.text.trim() : '',
          )
          .filter(Boolean)
          .join('\n');
        if (result.isError) throw new Error(text || '同步失败。');
        await ctx.state.set('board', { status: text ? 'ready' : 'empty', text, reason: '' });
        await ctx.ui.toast('看板已同步');
      } catch (error) {
        await ctx.state.set('board', {
          status: 'error',
          text: '',
          reason: (error instanceof Error ? error.message : String(error)) || '同步失败。',
        });
      }
    };

    // 加载、错误、有数据、空：每次只画当前状态对应的一种
    let content: RenderTree;
    if (board.status === 'loading') {
      content = <Spinner label="正在加载…" />;
    } else if (board.status === 'error') {
      content = (
        <>
          <Tag label="失败" tone="danger" />
          <Text size="base">{board.reason}</Text>
          <Button key="retry" label="重试" icon="refresh" onPress={sync} />
        </>
      );
    } else if (board.status === 'ready') {
      content = (
        <>
          <Tag label="已同步" tone="success" />
          <Text size="base">{board.text}</Text>
          <Button key="sync" label="再同步一次" icon="refresh" variant="plain" onPress={sync} />
        </>
      );
    } else {
      content = (
        <>
          <Text size="base" tone="secondary">
            还没有看板记录。同步一次看看有没有更新。
          </Text>
          <Button key="sync" label="同步看板" icon="refresh" onPress={sync} />
        </>
      );
    }

    // 面板骨架：标题、一行说明、分组，最后是 await next()
    return (
      <Box direction="column" gap="4">
        <Text size="lg" weight="semibold">
          团队看板
        </Text>
        <Text size="sm" tone="secondary">
          同步笔记，准备今天的站会。
        </Text>
        <Box direction="column" border radius="md" padding="4" gap="3">
          <Text size="sm" weight="medium">
            看板记录
          </Text>
          {content}
        </Box>
        <Box direction="column" border radius="md" padding="4" gap="3">
          <Text size="sm" weight="medium">
            站会
          </Text>
          <Button
            key="write-standup"
            label="写站会发言"
            icon="calendar"
            variant="plain"
            onPress={async () => {
              await ctx.prompt.fill({ text: '根据我昨天以来的提交，写一段站会发言。' });
            }}
          />
        </Box>
        {await next()}
      </Box>
    );
  });

  // 状态条上放一个按钮，用户按下时打开面板并切过去
  on('ui.render', { site: 'above-prompt' }, async (ctx, e, next) => (
    <Box direction="column" gap="1">
      <Box direction="row" wrap gap="2" align="center">
        <Button
          key="open-board"
          label="打开看板"
          icon="kanban"
          onPress={() => ctx.ui.open({ id: 'board', title: '看板', focus: true })}
        />
      </Box>
      {await next()}
    </Box>
  ));

  // 用户点了标签页上的关闭
  on('ui.close', { id: 'board' }, (ctx, e) => ctx.ui.toast('看板已关闭'));
};
```

几个要点：

* `sync` 定义在绘制函数里，但只作为按钮的 `onPress` 使用，在按下时运行，所以里面写 `ctx.state` 不算在绘制中写入。
* 面板的 `focus: true` 写在按钮回调里，是用户操作触发的。想让面板一开始就在，在 `session.start` 里加 `await ctx.ui.open({ id: 'board', title: '看板' })`，不带 `focus`。
* 两处绘制函数最后都有 `await next()`，其他插件仍然可以往状态条和这个面板里加内容。

## 示例：夜空背景

即将发布

会话开始时设置一个名为 `night` 的主题，背景层画一片夜空：渐变的天空、三颗会闪的星和一个月亮。星星的静止样子（`opacity: 0.8`）写在基础样式里，减少动态效果、动画被去掉时也好看。

```tsx hooks/register.tsx theme={null}
import type { Register } from '@minimax/mcode-plugin-extension';
import { Svg } from '@minimax/mcode-plugin-extension/ui';

// 夜空：渐变、三颗会闪的星和一个月亮。静止时星星停在 opacity 0.8
const NIGHT_SVG = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 160 90" preserveAspectRatio="xMidYMid slice" width="100%" height="100%">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0b1026"/>
      <stop offset="1" stop-color="#2b3a67"/>
    </linearGradient>
  </defs>
  <style>
    .star { fill: #ffffff; opacity: 0.8; animation: twinkle 3s ease-in-out infinite; }
    .late { animation-delay: 1.5s; }
    @keyframes twinkle { 50% { opacity: 0.2; } }
  </style>
  <rect width="160" height="90" fill="url(#sky)"/>
  <circle class="star" cx="30" cy="20" r="1"/>
  <circle class="star late" cx="90" cy="12" r="1.2"/>
  <circle class="star" cx="140" cy="40" r="0.8"/>
  <circle cx="120" cy="22" r="8" fill="#f5f3ce"/>
</svg>`;

export const register: Register = (on) => {
  // 主题只保存在内存里：每次会话开始都重新设置
  on('session.start', async (ctx, e) => {
    await ctx.theme.set({ backdrop: { scene: 'night' } });
  });

  on('ui.render', { site: 'backdrop' }, async (ctx, e, next) => {
    // 每个插件的背景层都会运行：不是自己的 scene，原样交给后面的层
    if (e.props.plugin !== ctx.plugin.id || e.props.scene !== 'night') return next();
    return <Svg source={NIGHT_SVG} />;
  });
};
```

几个要点：

* SVG 只引用自己的渐变（`url(#sky)`），没有外部内容，能通过[写法规则](#svg-rules)。
* 背景整体对读屏软件隐藏，所以没写 `alt`。
* 一个会话只有一个主题，别的插件后来调用 `ctx.theme.set` 会替换掉这个主题。这时 `e.props.plugin` 不再是你的插件，背景层走 `return next()`。主题的其他字段（`colors`，以及 `backdrop` 里的 `blur`、`dim`、`glass`）见[设置主题](https://agent.minimaxi.com/docs/extension/api.md#theme)。
* 这个模块不保存状态，不需要 `hooks/state.ts`。

## 下一步

> [card] [事件（Hook）](https://agent.minimaxi.com/docs/extension/events.md)
>
> `ui.render` 和观察事件的写法、触发时机和出错规则。

> [card] [扩展 API](https://agent.minimaxi.com/docs/extension/api.md)
>
> 保存状态、调用 MCP、打开面板、往输入框里填文字、设置主题。

> [card] [测试与排错](https://agent.minimaxi.com/docs/extension/testing.md)
>
> 用 `mount`、`find`、`press` 测试状态条和面板。

> [card] [诊断码](https://agent.minimaxi.com/docs/extension/errors.md)
>
> `EXTENSION_SHADOWING`、`TREE_INVALID` 等诊断的含义和修法。
