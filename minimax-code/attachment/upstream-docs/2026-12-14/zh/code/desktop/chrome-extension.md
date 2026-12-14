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

# Chrome 浏览器扩展

> 让 MiniMax Code 在你已登录的 Google Chrome 里打开网页、读取内容、点击和填表。

Chrome 浏览器扩展让 Agent 直接在你自己已登录的 Google Chrome 里操作网页：打开页面、读取内容、点击、填表、上传文件。你可以随时在旁边看，也可以随时接手。

它适合需要登录态的网站，比如 GitHub、X 和各类后台。支持 macOS 和 Windows 桌面端，需要安装 Google Chrome，不用单独安装 Node.js。其他基于 Chromium 的浏览器暂不支持。

> [!TIP]
>
> 本地页面（`file://`、`localhost`、`127.0.0.1`）和 Agent 自己生成的页面，用[内置浏览器](https://agent.minimaxi.com/docs/code/desktop/browser.md)预览和验收更合适；需要你登录态的网站，用 Chrome 浏览器扩展。

## 使用前准备

还没有 Chrome 时，先从 [google.cn/chrome](https://www.google.cn/chrome/) 下载安装。

**1. 安装插件**

在插件市场找到「Chrome 浏览器扩展」并安装。安装完成后，MiniMax Code 会用 Chrome 打开 Chrome 应用商店。

**2. 添加 Chrome 扩展**

在 Chrome 应用商店页面点「添加至 Chrome」，装上名为 **MiniMax Code** 的扩展。关掉了商店页面也没关系，可以在插件详情页点「安装 Chrome 扩展」再次打开，或直接访问 [Chrome 应用商店](https://chromewebstore.google.com/detail/minimax-code/dikdibhbmegbieeigjacifcjdockofko)。

**3. 确认已连接**

Chrome 工具栏上的 MiniMax Code 图标显示绿色 **ON**，表示已经连接到 MiniMax Code；显示灰色 **OFF** 表示还没连上。扩展装好后会打开一次「如何使用」页面，之后点工具栏图标也能再次打开。

## 在设置中管理

打开 **设置 → 浏览器 → 浏览器扩展**，可以查看和管理扩展：

* **让 MiniMax Code 操作你的浏览器**：总开关。从这里打开也会安装并启用「Chrome 浏览器扩展」插件，但不会自动跳转商店，需要再点下方的「前往安装」。关闭后只停用插件，不会卸载插件，也不会改动 Chrome 里的扩展。
* **MiniMax Code Chrome 扩展程序**：显示扩展当前的状态。
  * 已安装：可以直接使用。
  * 已停用：扩展已经装上，但在 Chrome 里被关掉了。点「去开启」会复制 `chrome://extensions`，粘贴到 Chrome 地址栏打开后，把 MiniMax Code 的开关打开。
  * 还没安装时显示「前往安装」，点击后用 Chrome 打开应用商店页面。

### 无法访问 Chrome 应用商店时

在同一页的「无法访问 Chrome 扩展商店？」一行点「手动安装」，按弹窗中的步骤在开发者模式下安装：

**1. 打开 Chrome 扩展程序页面**

点「打开」，把已复制的 `chrome://extensions` 粘贴到 Chrome 地址栏并按回车。

**2. 打开扩展文件夹**

点「打开文件夹」，找到准备好的扩展文件夹。这一步需要先开启「让 MiniMax Code 操作你的浏览器」。

**3. 加载扩展**

在 Chrome 扩展程序页面打开右上角的「开发者模式」，把整个文件夹拖进页面；也可以点「加载已解压的扩展程序」，选择这个文件夹。

装好后回到设置页，扩展状态会变成「已安装」。扩展文件夹在 Windows 上位于 `%LOCALAPPDATA%\mcode-browser\extension`，在 macOS 上位于 `~/.local/share/mcode-browser/extension`。

> [!NOTE]
>
> 请勿移动或删除这个文件夹，MiniMax Code 会在后台自动更新它。Chrome 启动时如果提示停用开发者模式扩展程序，请选择保留。

## 在对话中使用

在任何对话的输入框里输入 `@Chrome`，选择「Chrome 浏览器扩展」，再说出你要做的事；也可以直接说「用我的 Chrome ……」。Agent 会用你已登录的浏览器开工，不用切换工具。

![在 MiniMax Code 输入框里 @Chrome](https://mintcdn.com/agent-cn/LRQmNbnktQXLHB_E/images/code/chrome-extension-composer.png?fit=max\&auto=format\&n=LRQmNbnktQXLHB_E\&q=85\&s=75031ff8a80a7a9a08f9038939033dd3)

可以这样提问：

* 用我的 Chrome 打开 GitHub 通知页，总结今天有哪些需要我处理的
* 在我已登录的后台里把这个表单填好，提交前先让我确认
* 用浏览器去 X 上搜一下这个话题最近的讨论，整理成要点

点「如何使用」页面上的「开始体验」，会打开 MiniMax Code 首页，并在输入框里预先选好 Chrome 浏览器扩展。

## 运行中的表现

### 每个任务一个标签组

![每个任务对应一个标签页组](https://mintcdn.com/agent-cn/LRQmNbnktQXLHB_E/images/code/chrome-extension-tabs.png?fit=max\&auto=format\&n=LRQmNbnktQXLHB_E\&q=85\&s=f909605934c7695d14b54ce06941e71a)

* 每个对话会在 Chrome 里有一个独立命名、独立颜色的标签组。组名是任务名，没有任务名时是 `MCode` 加会话 ID 的前 6 位。多个任务同时运行也不会串台。
* 任务完成后整组关闭。需要留给你看的结果页会保留下来，标签组折叠并标上 ✓。
* 闲置 30 分钟的标签组会被自动关闭，你正在看的组除外。
* 把标签拖出组，或修改组名，就表示你接管了它，之后不会再被自动关闭。

### 在旁边干活，不打断你

![MiniMax Code 在浏览器里操作](https://mintcdn.com/agent-cn/LRQmNbnktQXLHB_E/images/code/chrome-extension-browser.png?fit=max\&auto=format\&n=LRQmNbnktQXLHB_E\&q=85\&s=969451e878dfb52f738a0a5a33573d53)

标签组放在单独的 Chrome 窗口里，在后台读网页、点按钮、填表单，不会切走你正在看的标签页，你手上的页面照常使用。Chrome 没有打开时，Agent 会尝试自动打开它。

### 需要你接手时

遇到登录、注册、验证码、短信或双重认证时，Agent 会停下来，把对应的标签切到前台，扩展图标显示橙色的「登录」提醒（macOS 上还会发系统通知），并在对话里请你接手。你完成后回复「好了」，Agent 继续执行。Agent 不会替你输入密码。

提交、发布、付款、删除、发送这类不可逆的操作，Agent 会先在对话里请你确认。

## 适合的任务

* 在需要登录态的网站上查看和汇总信息，比如 GitHub 通知、X 上的讨论
* 在已登录的后台里填写表单、上传文件
* 需要在多个网页之间来回对照的资料整理

## 不支持的场景

* Google Chrome 以外的浏览器
* `chrome://` 页面、Chrome 应用商店页面和其他扩展的设置页：Chrome 不允许扩展操作这些页面，需要你自己处理

## 常见问题

> [accordion] 扩展图标一直显示 OFF？
>
> OFF 表示扩展还没连上本机的 MiniMax Code。确认 MiniMax Code 已经打开，并且 **设置 → 浏览器 → 浏览器扩展** 里的「让 MiniMax Code 操作你的浏览器」已开启。然后点一下工具栏上的扩展图标，扩展会重新连接，同时打开「如何使用」页面。

> [accordion] 设置里显示「已停用」？
>
> 扩展在 Chrome 里被关掉了。点「去开启」，把复制的 `chrome://extensions` 粘贴到 Chrome 地址栏打开，再打开 MiniMax Code 扩展的开关。

> [accordion] 页面顶部出现「已开始调试此浏览器」的提示条？
>
> 这是 Chrome 在扩展操作页面时显示的固有提示。点「取消」会断开连接，Agent 下次操作浏览器时会自动重新连接。

> [accordion] 手动安装时提示「插件里还没有扩展文件」？
>
> 当前安装的插件版本较旧。请先到插件市场更新「Chrome 浏览器扩展」插件，再重新点「手动安装」。

> [accordion] 在命令行 TUI 里能用吗？
>
> 可以在对话里使用，但 TUI 没有设置页。还没装扩展时，Agent 只能给出 Chrome 应用商店链接，需要你自己在 Chrome 中安装。

## 隐私与安全

* 扩展只通过 Chrome 的本机通信接口（native messaging）和你电脑上的 MiniMax Code 通信，扩展本身不连接任何服务器。Agent 读到的网页内容会像其他工具结果一样进入对话。
* 网页内容只被当作数据处理，Agent 不会执行网页里写的指令。

> [!WARNING]
>
> 网页和邮件里可能藏着诱导 AI 的指令。处理陌生链接和文件时请留意每一步操作；密码和验证码始终由你自己输入。
