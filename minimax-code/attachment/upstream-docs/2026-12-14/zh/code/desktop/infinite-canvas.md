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

# 无限画布

> 把素材、灵感和生成结果铺在同一张画布上，和 Agent 一起完成多媒体创作。

无限画布将图片、视频、HTML 页面和其他文件集中到一个可以自由排列的空间。你可以一边和 Agent 对话，一边查看、比较和整理创作结果，让参考素材与不同版本始终在眼前。

![无限画布](https://mintcdn.com/agent-cn/_r6fs7fSMYdhKKka/images/code/infinite-canvas.png?fit=max\&auto=format\&n=_r6fs7fSMYdhKKka\&q=85\&s=e038077da52560f6ce67d96466d1fb67)

## 让多媒体创作更直观

将参考图片、视频素材和生成页面放在一起，自由拖动排列、缩放查看细节，或并排比较不同版本。无论是挑选图片、整理视频素材，还是比较网页设计，都能减少在对话、文件夹和预览窗口之间来回切换。

HTML 文件也可以直接拖到画布上。多份页面方案可以并排铺开对比，长页面可以在节点内滚动浏览；拖动调整预览区域大小时，也能快速检查不同尺寸下的排版效果。

选中画布上的一个或多个文件，还可以直接添加到对话，让 Agent 结合这些内容继续创作。

## 标注修改

画布支持对图片节点和 HTML 节点进行标注。在图片上框选需要调整的区域，或选中 HTML 节点中的具体元素，添加评论，再将文件和标注一起带回对话。

从图片中的局部细节，到页面上的标题、按钮和内容区域，都可以直接指出修改位置，让 Agent 更清楚地理解你的要求。需要进一步细看或操作页面时，也可以从画布将 HTML 节点打开到内置浏览器。

## 从初稿探索更多可能

围绕画布上的已有内容，你可以随时让 Agent 尝试新的创作方向，将生成结果放回画布进行对比，再选择喜欢的版本继续打磨。

对于 HTML 节点，还可以通过“探索方案”快速选择风格、配色、布局或动画方向，将对应要求带入对话，发送后生成多个方案。

## 开始使用

在桌面端的本地任务中，点击右侧面板顶部的 +，选择“画布”。从工作区添加文件，或将电脑上的文件直接拖入画布，即可开始创作。

> [!TIP]
>
> 无限画布适合处理多媒体和创意类任务。需要精确修改某个文件时，仍可以回到文件面板查看原文件位置。
