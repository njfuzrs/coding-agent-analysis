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

# 快速开始

> 打开 Bunny 后认识主界面三大区域，三步完成第一件事并查看汇报与交付文件。

打开 Bunny 后，按下面三步即可完成第一件事。

## 认识主界面

进入 Bunny 后，页面分为三个主要区域：

* **左侧主对话**：统一交代需求、确认关键操作和查看汇报。
* **输入框上方任务状态条**：有任务需要批准、回答或处理中断时，集中在这里提醒。
* 右侧「**我的事项**」：按事项归档进展和交付文件；右上角齿轮可打开 Bunny 设置，统一管理定时任务、模型搭配、布局、远程连接和插件。

![图 2：Bunny 主界面核心区域](https://mintcdn.com/agent-cn/tha_h8QvdIWa8uJ3/images/bunny/fig2-bunny-workspace.png?fit=max\&auto=format\&n=tha_h8QvdIWa8uJ3\&q=85\&s=aee1b920097436ff1d7714a933407650)

图 2：Bunny 主界面核心区域

## 交代第一件事

首次进入时，可以直接点选输入框上方的开场卡片（如「内容创作」「新闻简报」），按需修改后发出，或直接点「连接飞书 / 微信」绑定手机；也可以直接在输入框里写清任务需求，例如：

> 帮我调研本周 AI 开源框架的主要更新，附官方来源链接，输出一份一页中文简报。

## 继续安排与查看结果

发出需求后，主对话会出现对应的任务卡片，右侧「我的事项」也会自动归入该事项并显示运行状态，说明任务已经开始推进。无需停在页面等待，可以马上在主对话继续交代下一件事。

任务完成后，Bunny 会先把结果核对一遍，再把主要结论和生成的文件发回主对话，同时归档到右侧对应事项的「资料」页。点击卡片就能预览；需要修改时，直接在主对话回复说明即可。

## 下一步

* 同时跟进多个代码或文档项目，查看[多事项推进与长对话](https://agent.minimaxi.com/docs/bunny/multi-item-and-long-chats.md)。
* 设定定期自动执行或在手机上远程协作，查看[定时任务与远程协作](https://agent.minimaxi.com/docs/bunny/schedules-and-remote.md)。
* 调整默认模型搭配，查看[模型搭配与额度](https://agent.minimaxi.com/docs/bunny/models-and-quota.md)。
