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

# 模型搭配指南

> 5 张卡片看懂 M4 与 Flash 模型（M3.1 Flash、DeepSeek V4.1 Flash）的分工原则、场景选型、升级阶梯、顾问把关与省额度方法。

想清楚交给 **M4**，动手交给 **Flash 模型**，再用推理等级细调每一步。这 5 张卡片梳理了在 MiniMax Code 里的模型搭配方法，帮你用同样的 M Plan 额度完成更多任务。

> [!NOTE]
>
> 文中的 **Flash 模型**指 **M3.1 Flash** 与 **DeepSeek V4.1 Flash**（模型选择器中显示为 `M3.1-Flash` 与 `DeepSeek-Flash`）。M Plan 所有付费档位均可使用 M4 与这两款 Flash 模型，其中 M4 与 DeepSeek V4.1 Flash 不设 5 小时限额、仅消耗周额度。顾问、侧边对话与压缩模型设置适用于桌面端的本地会话；完整图文说明与交接示例见 [M Plan 模型搭配指南](https://platform.minimax.cn/docs/m-plan/model-pairing-guide)。

## 分工与选型

> [card] 01 · 想清楚交给 M4，动手交给 Flash 模型
>
> 搭配只调两个旋钮：模型决定能力上限，推理等级决定这一步投入多少思考。M4 负责定方案与提交前审查，Flash 模型负责摸底调查与编码实现；主会话使用 M4 时，设为 `Auto` 的内置子 Agent 会自动改用 M3.1 Flash 执行。

> [card] 02 · 什么活配什么档，对号入座
>
> 方案取舍、疑难 Bug 定位和新会话审查交给 M4（`high` / `max`）；按定稿方案实现、查调用方与定时批量任务交给 Flash 模型（`low` ～ `high`）。高频固定角色可在侧边栏「Agent 团队」新建自定义 Agent 并绑定专属模型。

## 升级与省额度

> [card] 03 · 效果不够时，先升推理再换模型
>
> 从日常起点 `Flash · medium` 出发：结果不够细先调高推理等级到 `high` / `max`，关键节点请 M4 顾问把关，仍反复返工再换 M4。跑长线目标时可用 M4 起草标准、切 Flash 推进，并用 `/goal budget=50K` 设好预算上限。

> [card] [04 · Flash 埋头干活，M4 关键节点把关](https://agent.minimaxi.com/docs/code/agents/advisor.md)
>
> 在设置中打开「顾问」开关，并在输入框模型菜单的「顾问」行选择 M4。不用切换主模型、不打断主会话缓存，就能在设计权衡、连续修错或收尾复核时拿到 M4 的审阅建议。

> [card] 05 · 少来回切，多交接，守住缓存
>
> 缓存跟「模型 + 推理等级」绑定，在原会话里来回切会反复触发整段历史重算。长对话换主模型时先整理结论开新会话交接；临时找 M4 讨论敲 `/` 选「侧边对话」；在 设置 → 通用 把「压缩模型」设为 Flash 模型，省下缓存过期时的摘要成本。

## 相关文档

> [card] [顾问](https://agent.minimaxi.com/docs/code/agents/advisor.md)
>
> 主模型推进，关键节点把完整对话交给顾问模型审阅并拿回建议。

> [card] [代码审查](https://agent.minimaxi.com/docs/code/workflows/code-review.md)
>
> 在干净的新会话里审查本地未提交改动，避免开发会话「自己审自己」。

> [card] [目标（Goal）](https://agent.minimaxi.com/docs/code/desktop/goal.md)
>
> 设置完成标准与额度预算，让多轮长任务围绕目标持续推进。

> [card] [自定义 Agent](https://agent.minimaxi.com/docs/code/agents/custom-agents.md)
>
> 为调查、补测试、架构评审等固定角色绑定专属模型与行为指令。

> [card] [使用技巧](https://agent.minimaxi.com/docs/code/get-started/tips.md)
>
> 10 秒学会计划、立即发送、侧边对话、压缩、复制会话等桌面端操作。

> [card] [M Plan 与积分](https://agent.minimaxi.com/docs/code/account/usage.md)
>
> 查看当前订阅套餐、可用模型、积分余额和剩余用量额度。
