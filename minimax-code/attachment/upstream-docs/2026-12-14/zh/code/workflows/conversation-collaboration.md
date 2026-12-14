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

# 对话协作

> 在对话中直接引用、评论和评价 Agent 回复。

MiniMax Code 支持直接在 Agent 回复和支持的文件预览里做引用、评论和反馈，适合在长对话中针对具体内容继续追问或修正。

## 划词评论

* 选中 Agent 回复中的文字、代码或表格内容
* 为选中的内容添加引用和评论
* 可以同时标注多处内容
* 下一条指令发送时，会把这些标注一起带上

## 回复反馈

* 可以对每条 Agent 回复单独点赞或点踩
* 需要时补充原因，帮助后续定位问题和改进回答

## 适合什么场景

* 想直接指出“上面哪一句”需要修改
* 想对某段代码、表格或结论补充上下文
* 想在长对话中保留明确的纠错痕迹
