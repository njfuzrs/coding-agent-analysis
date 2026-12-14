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

# 界面外观

> 调整 MiniMax Code 的明暗模式、主题风格、界面密度、字体和页面配色。

在「设置 → 外观」中，可以调整 MiniMax Code 的显示方式。主题、密度和字体等设置会应用到整个桌面端界面。

![外观设置页面，包含明暗模式、主题风格和壁纸](https://mintcdn.com/agent-cn/umh5PknLTCWWt1a5/images/code/appearance-settings.png?fit=max\&auto=format\&n=umh5PknLTCWWt1a5\&q=85\&s=11fcda20553db248dac7866040712766)

## 明暗模式

可以选择浅色、深色或跟随系统。该选项独立于主题风格，对所有主题都生效。

## 主题风格

提供默认、石墨灰、暖陶等主题配色，用于设定界面的整体观感。

## 壁纸

除主题配色外，还可以为界面添加自己的图片作为壁纸，并微调显示效果。壁纸与主题设置在同一页，添加后会在下方展开构图、模糊、压暗和饱和度等调节项。

* 图片需至少 1024×576 像素，支持 PNG、JPEG、WebP 和 AVIF，文件不超过 20 MB
* 可以调整构图、模糊、压暗和饱和度，适配当前窗口比例
* 开启自动配色后，强调色、前景色和背景色由壁纸自动匹配；关闭自动配色后，可以分别设置浅色和深色模式的页面配色

> [!NOTE]
>
> 使用壁纸时可以开启增强可读性，避免正文与背景对比不足。

## 页面偏好

* **界面密度**：统一调整控件高度、列表间距和页面留白，可选紧凑、舒适或宽松
* **对话最大宽度**：控制聊天内容和输入框的列宽，可选标准或平铺
* **页面对比度**：调整描边、悬停和控件层级的视觉强度

## 高级自定义

* **UI 字体与字重**：调整桌面界面的基础字体和字号，不影响代码和内嵌内容
* **代码字体与字重**：调整代码片段、文件查看器、差异视图和终端的字体与字号
* **页面配色**：分别为浅色和深色模式覆盖强调色、背景与前景

页面偏好和高级自定义都可以恢复默认。
