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

# 记忆机制

> MiniMax Code 通过记忆沉淀你的偏好、项目约定和长期经验。

记忆让 Agent 能在后续任务中参考你的偏好、工作习惯和项目经验，减少重复说明。在桌面端，你可以管理这台电脑上的记忆，也可以为单次会话单独设置是否使用已有记忆、是否参与后续记忆生成。

![个性化设置中的记忆管理](https://mintcdn.com/agent-cn/Ju0RTrTtHAbDym7K/images/code/memory-settings.png?fit=max\&auto=format\&n=Ju0RTrTtHAbDym7K\&q=85\&s=a9fcc6916d7973d20bf034d4b2906b78)

## 主动记忆

MiniMax Code 会在任务过程中主动识别对后续工作有长期价值的信息，例如沟通偏好、工作习惯、项目约定，以及解决问题的经验。后续处理相关任务时，Agent 会按需调用这些记忆，减少重复说明和反复纠正。

## 管理记忆开关

打开 **设置 → 个性化**，在记忆区域调整以下选项：

| 选项 | 作用 |
| - | - |
| 记忆 | 允许 MiniMax Code 使用已保存的记忆。 |
| 主动记忆 | 允许 Agent 主动识别并保存值得长期保留的偏好和可复用经验。 |

关闭记忆后，主动记忆开关不可调整，会话中的记忆设置入口也会隐藏。关闭开关不会删除已保存的记忆。

## 查看和编辑记忆摘要

**1. 打开记忆摘要**

在 **设置 → 个性化 → 记忆摘要** 中点击管理。

**2. 检查长期记忆**

查看已整理的长期记忆和更新时间，确认内容是否仍然准确。

**3. 编辑并保存**

直接修改摘要内容后点击保存。需要清空摘要时，可以在更多菜单中选择删除记忆并确认。

你也可以打开摘要右上角的更多菜单，选择在会话中创建，在新任务中让 Agent 帮你调整记忆文件。

## 单次会话设置

在输入框输入 `/memory`，可以打开本次会话的记忆设置：

| 选项 | 作用 |
| - | - |
| 使用记忆 | 允许本次会话参考已有记忆。请在对话开始前设置，开始后无法更改。 |
| 生成记忆 | 允许 MiniMax Code 日后生成新记忆时使用这次聊天，可在会话中调整。 |

这两个选项分别控制「参考过去的记忆」和「让这次聊天参与以后的记忆生成」。如果希望一次会话独立进行，可以在开始前同时关闭它们。

## 会记住什么

* 沟通偏好和输出格式
* 常用项目规则
* 调试经验和工作流
* 对某个 Agent 或项目长期有效的信息

## 不适合写入记忆的内容

* 一次性任务状态
* 临时日志
* 敏感密钥
* 已经过期的实现细节

> [!NOTE]
>
> 记忆的目标是提升长期协作质量，而不是替代项目文档或保存敏感信息。
