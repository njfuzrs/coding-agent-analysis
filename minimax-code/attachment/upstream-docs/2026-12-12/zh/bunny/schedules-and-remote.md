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

# 定时任务与远程协作

> 将重复工作交给定时任务自动执行，连接微信或飞书在手机上随时协作，并按需开启电脑操控。

除了在桌面端手动安排任务，还可以把重复工作交给定时任务自动运行，或通过微信、飞书在手机上随时交代与查看结果。

## 定时任务与自动化

日报汇总、主题简报、定期日志巡检等重复工作，适合交由 Bunny 按计划执行：

1. 先在主对话手动跑通一次，确认输出格式符合预期。
2. 确认结果满意后，直接在主对话告诉 Bunny 执行频率、读取范围和需要确认的动作，发出后它会自动建好定时任务。
3. 到点时会自动唤醒本机主对话，运行时保持电脑唤醒且客户端打开即可。

例如在主对话直接发送：

> 每天早上 8:30 汇总前一天的新增报错日志，按模块整理待修清单，发到主对话。

所有定时任务均以「Bunny · 」开头，可在 **Bunny 设置 → 通用 → 定时任务** 中查看、启停或删除；如需调整执行时间，直接在主对话告诉 Bunny 即可。

## 连接微信或飞书协作

在 **Bunny 设置 → 远程** 按页面引导完成绑定后，保持电脑唤醒且桌面端运行，即可在手机上随时给 Bunny 发需求。国内支持微信与飞书，海外支持 Telegram 与 Lark。

* **私聊直接发需求**：在绑定的个人私聊里就能安排任务；
* **结果自动回传**：从微信或飞书发起的任务，结论和确认请求会自动推回原私聊。

**飞书机器人说明**

* **与普通会话分开绑定**：Bunny 在 **Bunny 设置 → 远程** 绑定，普通会话在桌面端左侧 **接入 IM** 绑定。
* **消息各自独立**：发给 Bunny 机器人的消息会进入 Bunny 主对话，仅限创建者本人私聊使用；发给普通会话机器人的消息会进入对应的普通会话，两边互不串流。
* **长任务额外提醒**：可在飞书连接设置中开启「任务额外提醒」，任务运行超过 3 分钟时会在话题下自动发一次提醒。

![Bunny 设置中的定时任务管理与微信 / 飞书远程连接](https://mintcdn.com/agent-cn/tha_h8QvdIWa8uJ3/images/bunny/fig4-schedules-remote.png?fit=max\&auto=format\&n=tha_h8QvdIWa8uJ3\&q=85\&s=3114242e320df28407c1b25d2c225244)

Bunny 设置中的定时任务管理与微信 / 飞书远程连接

## 按需开启电脑操控

先在 MiniMax Code 插件市场安装「电脑操控」插件。需要任务操作本机桌面软件时，在桌面端输入框输入 **`@`** 选择「电脑操控」，或在微信、飞书私聊里输入 **`@computer-use`**，写明目标软件和要做的事即可。

## 下一步

* 选择合适的模型搭配，查看[模型搭配与额度](https://agent.minimaxi.com/docs/bunny/models-and-quota.md)。
* 了解安全确认规则与常见问题，查看[安全确认与常见问题](https://agent.minimaxi.com/docs/bunny/security-and-faq.md)。
