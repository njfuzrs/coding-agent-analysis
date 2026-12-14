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

# 代码审查

> 使用内置代码审查指令审查本地代码变更。

MiniMax Code 内置代码审查指令（Code Review），可针对当前工作区的本地代码变更执行一键审查。Agent 会理解 Diff，并从正确性、安全性和可维护性等维度检查潜在问题。

## 适合什么场景

* 提交代码前做一次自动初审
* 检查本地 Diff 是否存在明显正确性问题
* 关注安全、兼容性、可维护性或边界条件
* 让独立会话专门负责审查，减少当前开发任务的上下文干扰

## 使用方式

**1. 准备本地变更**

在工作区完成代码修改，让变更面板或 Git Diff 中存在可审查的变更。

**2. 触发代码审查指令**

使用内置代码审查指令，或直接要求 MiniMax Code 审查当前本地变更。你可以选择审查全部未提交改动，也可以只审查 Agent 上一轮新产生的修改。

**3. 补充审查要求**

可补充自己的检查重点，例如安全、性能、兼容性、测试覆盖或特定模块风险。

**4. 处理审查结果**

审查意见会尽量定位到具体代码行。发现问题后，可直接打开对应原文件继续修改；确认无误的文件可以标记为已查看。

## 查看与过滤变更

代码审查时可以在不同 Diff 范围之间切换：

* 全部未提交改动
* Agent 上一轮产生的修改
* 已查看与未查看文件

Diff 展示偏好会在不同项目和任务间保留，后续审查不需要反复调整。

> [!TIP]
>
> 代码审查（Code Review）适合作为提交前的自动初审。关键变更仍建议结合测试结果和人工判断一起验收。
