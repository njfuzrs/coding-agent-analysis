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

# 安全确认与常见问题

> 了解 Bunny 四档授权模式与三类必确认安全底线，快速排查排队、思考耗时与远程通知等常见问题。

在 Bunny 中推进工作时，涉及外部影响或不可逆的关键操作默认会先征得同意，账号与敏感信息由本人亲自操作；事项资料与对话记录默认保存在本机，遇到排队或汇报异常可按下方步骤快速排查。

## 权限确认与安全底线

在主对话输入框左下角可切换 4 档授权模式（跟随全局、主动询问、智能授权、始终授权），统一作用于主对话与派发任务。授权模式用于控制文件读写、终端命令等常规工具调用的确认方式；切为「始终授权」后，常规工具调用会跳过权限确认弹窗。

推进工作时，Bunny 会按需查阅相关事项资料与上下文。遇到以下三类高影响操作时，前两类在执行前会先征求确认，第三类涉及账号凭据与付款，由本人亲自完成：

1. **代码与对外发布**：合并代码、推送分支、对外发消息或公开部署。
2. **删除与项目外改动**：删除文件或数据，或改动当前项目目录以外的内容。
3. **账号与敏感信息**：登录账号、输入验证码、密码、密钥和付款，都需要本人亲自操作。

## 本地存储与数据管理

Bunny 的对话记录、事项资料与个人偏好均保存在本机。可随时在桌面端 **设置** 中管理存储空间与数据偏好。具体的数据处理与留存规则，以[《MiniMax Code 隐私政策》](https://code.minimax.cn/doc/zh/privacy-policy.html)为准。

## 常见问题

| 现象 | 常见原因 | 处理方式 |
| - | - | - |
| 一直显示排队中或久无回复 | 正在检查上一轮结果，或已达到 20 项同时运行的上限 | 在右侧「我的事项」点开非紧急任务点击停止，或直接在主对话让 Bunny 暂停；超过 2 分钟没有回应时检查网络后重发。 |
| 长时间处于思考中 | 推理强度偏高，或单次安排的范围太大 | 点进任务查看进展；如果一直没有推进，停止后调低推理强度，或把需求拆小重新安排。 |
| 任务迟迟没有在主对话汇报 | 停在等待确认的步骤，或在任务对话里直接追加了新要求 | 查看输入框上方任务状态条有无待处理提醒；需要汇总时，在主对话点名该任务即可。 |
| 微信或飞书未收到结果或附件 | 从桌面端发起、电脑休眠，或文件较多、体积较大 | 确认从个人私聊发起且电脑在线；文件较多或体积较大时，回桌面端对应事项的「资料」页查看。 |

## 提交问题反馈

排查后仍未解决，可以点击 Bunny 页面右下角的 **「？」** 图标提交反馈。

![Bunny 页面右下角「？」问题反馈入口与问题反馈弹窗](https://mintcdn.com/agent-cn/tha_h8QvdIWa8uJ3/images/bunny/fig7-feedback-entry.png?fit=max\&auto=format\&n=tha_h8QvdIWa8uJ3\&q=85\&s=f2f1000e246a65bd37322caf10051762)

Bunny 页面右下角「？」问题反馈入口与问题反馈弹窗
