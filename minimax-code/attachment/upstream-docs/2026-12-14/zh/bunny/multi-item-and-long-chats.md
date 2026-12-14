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

# 多事项推进与长对话

> 在主对话集中处理待办提醒、中途调整任务、用事项管理工作，并长期延续同一条主对话。

同时推进多个项目时，可以在主对话集中处理待办提醒、随时调整任务，并长期延续同一条对话。

## 跟进进度与中途调整

有任务需要决定时，输入框上方会出现 **任务状态条**，点开就能直接处理「等你批准」「等你回答」或中断提醒。要查看全部进行中和已完成的任务，打开右侧 **我的事项** 即可，点进事项的「资料」页能随时找回文件。

需要中途调整任务时，按场景处理：

| 需求 | 操作 | 结果 |
| - | - | - |
| 补充修改 | 引用原任务卡片或点名任务名，写清修改点 | 优先在原任务上继续修改 |
| 暂时停止 | 在主对话让 Bunny 暂停，或点进任务对话点击停止 | 保留进度，随时恢复 |
| 取消任务 | 在右侧任务菜单点击「取消任务」 | 取消任务，不再继续 |
| 换任务接手 | 告诉 Bunny 换一个新任务继续 | 关闭原任务，新任务继承原事项推进 |

## 用事项管理工作

在 Bunny 里，工作按**事项**组织，用来承接一件事的目标、进度、上下文与交付文件；当工作需要读写本机代码或文件时，事项可以直接关联 MiniMax Code 中已有的**项目**（本地文件夹）。日常事务可以直接用事项推进；同一个项目下可以并行多个事项，彼此的进展与文件互不混淆；跨仓库的工作也可以在同一个事项里关联多个项目。

管理事项有两种方式：默认交给 Bunny 自动打理，需要精确控制范围和约束时再手动接管。随时可以在右侧「我的事项」新建事项、关联项目，或修改名称、目标与简报；手动调整的内容优先级最高，后续任务会自动按最新设置执行。

* **默认交给 Bunny 自动聚合**：无论是随手交代的小事，还是跨周推进的长期工作，平时直接开口即可，Bunny 会自动归入已有事项或新建事项，不需要先搭结构。
* **需要划定范围或固定规矩时手动设置**：希望明确绑定特定本地项目（以便沿用项目规则，如 AGENTS.md）、拆清上下文边界，或把输出格式、口径与约束固定写进事项简报时，在右侧手动创建或编辑即可，写过一次后后续任务会自动沿用，无需重复交代。

![我的事项展开态与事项「资料」交付文件列表](https://mintcdn.com/agent-cn/tha_h8QvdIWa8uJ3/images/bunny/fig3-items-materials.png?fit=max\&auto=format\&n=tha_h8QvdIWa8uJ3\&q=85\&s=32c7a3badbd30fdb4eaad2664226ec56)

我的事项展开态与事项「资料」交付文件列表

## 长期使用同一个主对话

所有新工作都可以直接在同一个主对话里继续。每项派发任务都在独立上下文中执行，不同事项互不干扰，也不会因为主对话变长而重复消耗无关历史。对话变长时，系统会自动整理较早的聊天记录，不会丢失事项进展、个人习惯和已生成的文件。隔几天回来，直接提事项名称就能接着聊。

在特殊情况下，如果遇到了上下文相关问题需要换一个干净起点时，直接输入 **`/new-bunny`**。这只会清空当前对话的历史记录，所有事项、历史任务和文件都会保留。

## 下一步

* 设定定时任务或在手机上跟进，查看[定时任务与远程协作](https://agent.minimaxi.com/docs/bunny/schedules-and-remote.md)。
* 调整默认模型搭配，查看[模型搭配与额度](https://agent.minimaxi.com/docs/bunny/models-and-quota.md)。
