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

# 桌宠

> 安装与使用 MiniMax Pet 桌宠，查看可见会话进度与待回答提醒，并用内置 Skill 创作或导入自定义桌宠图集。

**MiniMax Pet** 是 MiniMax 开源的轻量桌宠 Mini App。它汇总主窗口可见会话的任务状态、待回答提醒和最新回复，不用另开聊天；支持切到透明置顶的桌面悬浮窗、换桌宠外观，也能用随包的 `minimax-pet` Skill 制作和导入自定义图集。界面支持简体中文和 English。

* **开源仓库**：[MiniMax-AI/MiniMax-Code-MiniApps](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/minimax-ai/minimax-pet)（可编辑源码见同仓库 [`sources/minimax-ai/minimax-pet`](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/sources/minimax-ai/minimax-pet)，MIT 许可）
* **版本要求**：MiniMax Code **v3.1.6 及以上**；「打开对话」、跟随客户端主题与语言、从 Git 仓库导入需 **v3.1.11 及以上**

## 功能概览

> [card] [外观与切换](#appearance)
>
> 内置四款桌宠，支持动作预览，以及导入或删除自定义图集。

> [card] [任务提醒与打开对话](#tasks)
>
> 查看最近提醒、可见任务与 Markdown 最新回复；遇到待回答任务时一键切回对应对话。

> [card] [透明桌面悬浮窗](#desktop)
>
> 点击「放到桌面」弹出置顶透明悬浮窗，支持周边点击穿透、视线跟随与通知自动收起。

> [card] [一句话创作桌宠](#custom-pet)
>
> 用 `@minimax-pet` 让 Agent 生成、校验符合规格的精灵图集，直接导入使用。

## 安装与打开

> [tab] 插件市场
>
> 在 MiniMax Code 插件市场搜索 **MiniMax Pet**，安装并确认插件已启用。

> [tab] 从 Git 仓库导入（v3.1.11+）
>
> 在插件市场点击「创建 → 轻应用 → 从 Git 仓库导入」（v3.1.20 前显示为「Mini App」），填入包目录地址 `https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/minimax-ai/minimax-pet`，预览确认读取会话权限（`session:read`）后点击「导入」。

> [tab] 手动复制
>
> 将仓库中的 `plugins/minimax-ai/minimax-pet/` 完整复制到 `<dataDir>/plugins/minimax-pet/`（含隐藏的 `.minimax-plugin`，默认 `<dataDir>` 为 `~/.minimax`，不要带上外层 `minimax-ai` 目录），重启 MiniMax Code 并确认插件已启用。

启用后，从会话的 Mini App 列表打开 **MiniMax Pet**，或对 Agent 说「打开 MiniMax Pet」。点击面板右上角的 **「放到桌面」** 即可切换到桌面悬浮窗。

## 界面与日常使用

侧栏面板包含 **「外观」「任务」「设置」** 三个页签；在 MiniMax Code v3.1.11 及以上版本，界面明暗和默认语言会自动跟随客户端设置。

### 外观与内置桌宠

在「外观」页签可以预览动作、切换当前桌宠，或点击 **「导入宠物…」** 导入、删除自定义图集。内置四款桌宠（均采用 MIT 许可），其中 v2 规格包含 9 种动作与 16 向鼠标视线跟随：

| 桌宠名称 | 规格 | 说明 |
| - | - | - |
| **MiniMax Pet**（默认） | v2 | 薄荷色机器人 |
| **MiniMax Code 章鱼娘** | v2 | 粉发圆框眼镜、酒红触手的程序员章鱼娘 |
| **麦芽糖** | v2 | 珊瑚粉卷发 Q 版章鱼娘（由社区贡献者 Fectivnfy112357 创作），选中后展示角色自述 |
| **MMX 章鱼娘** | v1 | 橙发、白背心、棕格纹短裙 Q 版章鱼娘（由社区贡献者 antianqi 创作）；含 9 种动作，无视线跟随 |

### 任务与提醒

「任务」页签支持按 **「最近提醒」** 和 **「全部任务」** 筛选，展示可见会话的状态与按 Markdown 渲染的最新回复：

* **需要你回答**：会话等待你确认或回答问卷时，会标记「需要你回答」。
* **打开对话 / 去回答**（v3.1.11+）：点击任务详情里的「打开对话」（待回答时显示「去回答」），MiniMax Code 主窗口会直接切到该对话并来到前台。
* **静音与清除**：单条任务的「本次静音」和设置里的「清除本次完成提示」只影响桌宠当前显示，不会改动主窗口里的任务状态。

### 桌面悬浮窗

点击 **「放到桌面」** 后，桌宠切换为无边框、置顶的透明悬浮窗，周边透明区域会把点击穿透到底层窗口：

* **通知卡片**：任务完成或异常时在桌宠旁弹出紧凑卡片（最多预览 5 行），点击可展开阅读完整回复；开合卡片只显示或隐藏浮层，不会撑高或移动窗口。
* **快捷入口**：桌宠旁提供 **「任务」** 和 **「菜单」** 按钮。「菜单」中可查看全部任务、换宠物、调整大小，或点击 **「收回到面板」** 回到侧栏。

### 设置

* **桌面大小**：在「小」「中」「大」之间调整桌面悬浮窗里的宠物尺寸。
* **语言**：默认「跟随 MiniMax Code」，也可固定为「简体中文」或「English」（对话标题与回复保持原文）。
* **任务通知**：设置完成或异常卡片自动收起的秒数，默认 `10` 秒，填 `0` 则一直显示到手动关闭；「需要你回答」的卡片不会自动收起，鼠标悬停时暂停计时。
* **本次提醒 / 任务连接**：恢复已静音会话、清除完成提示，或在连接中断时点击「重新连接」。

## 创作与导入自定义桌宠

**1. 用 @minimax-pet 生成图集**

在对话中输入「`@minimax-pet` 帮我制作一只桌宠」，可以附上角色设定、配色或参考图。Agent 会按内置规范在工作区生成 `pet.json` 与 `spritesheet.png`，并自动运行校验脚本检查尺寸、透明背景与网格。

**2. 预览动作并导入**

打开 MiniMax Pet，进入 **「外观 → 导入宠物…」**，同时选择生成的 `pet.json` 和 `spritesheet.png`。在预览中确认 9 种动作无误后，点击 **「确认导入」**。

> [accordion] 手动制作参考：pet.json 与图集网格规范
>
> 自行绘制或拼装图集时，需在同一目录下准备 `pet.json` 和一张静态透明 PNG（建议不超过 8 MB，无边框、无网格间距，空白格保持完全透明）：
>
> ```json theme={null}
> {
>   "id": "my-mint-pet",
>   "displayName": "My Mint Pet",
>   "description": "A mint-colored companion.",
>   "spritesheetPath": "spritesheet.png",
>   "spriteVersionNumber": 2
> }
> ```
>
> * `id`：小写字母、数字、`.`、`_`、`-`（1–80 字符），不能与四款内置桌宠 ID（`minimax-original`、`minimax-tako`、`octopus-girl-v2`、`mmx-octopus`）重名。
> * `displayName`：1–80 字符；`description`：可选，最多 300 字符；`spritesheetPath`：同目录下的 `.png` 或 `.webp` 文件名；`spriteVersionNumber`：数字 `2`（推荐）或 `1`。
>
> | 规格版本 | 图像尺寸 | 网格（单格 192 × 208 px） | 内容 |
> | - | - | - | - |
> | **v2（推荐）** | **1536 × 2288 px** | 8 列 × 11 行 | Row 0–8 动作（57 帧）+ Row 9–10 视线方向（16 帧） |
> | **v1** | **1536 × 1872 px** | 8 列 × 9 行 | 仅 Row 0–8 动作（57 帧），无视线跟随 |
>
> * **Row 0–8（动作轨道）**：`0: idle`（6 帧）、`1: running-right`（8 帧）、`2: running-left`（8 帧）、`3: waving`（4 帧）、`4: jumping`（5 帧）、`5: failed`（8 帧）、`6: waiting`（6 帧）、`7: running`（6 帧，工作态）、`8: review`（6 帧，提醒查看结果）。
> * **Row 9–10（v2 视线方向）**：共 16 个静态注视姿态，Row 9 列 0 为 `0°`（正上），按顺时针每 `22.5°` 递增一格（Row 9 为 `0°–157.5°`，Row 10 为 `180°–337.5°`）。
>
> 完成后可运行随包脚本做本地校验（需 Node.js 22+）：`node "<skill-dir>/scripts/validate-art.mjs" "<output-dir>/pet.json"`。

## 权限与说明

* **权限范围**：桌宠只申请 `session:read`，用来查看可见会话的状态和最新回复。它不使用麦克风、摄像头或系统通知。你可随时到插件详情的[权限面板](https://agent.minimaxi.com/docs/miniapp/host/security.md)修改授权；首次打开时在桌宠页面上询问授权 即将发布。
* **提醒覆盖**：桌宠汇总最近可见会话，并实时捕捉打开桌宠后新出现的待回答提示；打开前已发出的提问，或同时有较多任务在运行时，可能不会逐条弹出提醒。
* **只读陪伴**：桌宠不会发起对话、写入聊天输入框、停止任务或代答问题；主窗口只在你点击「打开对话 / 去回答」时切换。偏好设置与导入的图集保存在插件独立数据目录中。
