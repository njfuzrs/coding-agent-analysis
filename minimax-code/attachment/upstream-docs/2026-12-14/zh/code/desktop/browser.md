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

# 内置浏览器

> 在 MiniMax Code 右侧面板打开网页、预览 HTML 产物并辅助调试。

内置浏览器让 Agent 可以围绕当前任务查看网页、打开本地产物、理解页面内容并进行调试。它适合前端开发、网页检查、资料浏览和交付预览。

![内置 Browser 面板](https://mintcdn.com/agent-cn/BK6oKQ5dsiqXZ-jT/images/code/browser-panel.png?fit=max\&auto=format\&n=BK6oKQ5dsiqXZ-jT\&q=85\&s=c13d82e3c93e0abbeb4f1eb1fd111f5b)

## Browser Use 更新

* Browser Use 2.0 新增多 Tab 支持，Agent 可以在同一个任务中打开、保留并切换多个网页。处理搜索结果、详情页、登录后页面或多来源资料时，不需要反复覆盖当前页面。
* 内置 Browser 新增移动端预览模式，便于检查不同屏幕尺寸下的显示效果
* Agent 操作网页时会显示可视光标和移动轨迹，执行过程更直观
* 普通网页和本地开发页面可以分别选择使用内置 Browser 或系统默认浏览器，偏好会自动保存

## 可以做什么

* 打开网页或本地 HTML 产物
* 预览 Agent 生成的页面
* 检查页面状态并辅助定位问题
* 在同一个任务里完成代码修改和页面验证
* 在同一任务中保留多个网页，并按需要切换 Tab

## 使用方式

在 Coding 模式下，可以从右侧面板或工具入口打开 Browser。你也可以直接告诉 Agent：“打开右侧浏览器查看这个页面”。

> [!TIP]
>
> 当你提到“当前浏览器”“右侧浏览器”或“内置浏览器”时，Agent 会优先围绕当前任务的 Browser 面板工作。

需要在你自己已登录的 Google Chrome 里完成网页任务时，请使用 [Chrome 浏览器扩展](https://agent.minimaxi.com/docs/code/desktop/chrome-extension.md)。
