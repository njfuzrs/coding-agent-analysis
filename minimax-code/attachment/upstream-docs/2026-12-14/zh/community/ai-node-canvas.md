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

# 节点画布

> 把每一步摊在一张画布上：一个节点是一次真实的模型运行，一根线是一条数据通路。生图、生视频、写提示词、剪素材，都在这一张画布上。

> [!NOTE]
>
> 节点画布（AI Node Canvas）是 MiniMax Code 社区贡献的 MiniApp 插件，由 antianqi 开发维护，1.22.9 已合并进官方 MiniApps 仓库：[MiniMax-AI/MiniMax-Code-MiniApps](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/antianqi/ai-node-canvas)。本文描述的就是这一版。感谢 antianqi 为 MiniMax Code 社区做出的贡献！

把每一步摊在一张画布上：一个节点 = 一次真实的模型运行，一根线 = 一条数据通路。生图、生视频、写提示词、剪素材，都在这一张画布上。

## 每一步都可见

片子出来了却不对 —— 是提示词的问题、参考图的问题，还是这一步模型就这样？在对话里，这只留下一句「再试一次」，中间过程看不见。

节点画布把每一步摊在画布上：这一格谁产的、接到哪、错在哪，一眼就有。

![同一张画布上跑完的一条线：出图 → 多角度 → 写分镜 → 分离音轨 → 成片，10 个节点、8 条连线](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/01-overview.jpg?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=bb398910a646d8a559e93144aa4ceb44)

* \*\*一个节点 = 一次真实的模型运行。\*\*点一下就跑，跑完的结果就长在原来那张卡上 —— 不会旁边再冒一张卡出来。
* \*\*一根线 = 一条数据通路。\*\*上游的产物被当作参考材料注入下游的提示词，不用手动下载再上传。
* \*\*跑到一半失败，前面的结果原地还在。\*\*每个节点的产物就是画布上的那张卡，只重跑断掉的那一条。
* \*\*改哪一格，就只重跑那一条。\*\*提示词、模型、画幅、参考图都长在节点上 —— 换个参数不用从头再来一遍，也不用保证复现出上次的效果。

### 节点和线上跑的是四种数据

节点有两个维度：角色（输入 / 生成）和数据（文本 / 图片 / 视频 / 音频）。输入节点带四种之一，生成节点产出四种之一；结果节点是工具或一次跑完留下的，分组是框住其他卡片的画框。连线上流动的数据只有文本、图片、视频、音频四种 —— 风格预设和展开后的提示词都是文本，不是独立类型。

模型不归插件管：每一次运行都走宿主 Agent，也就是你正在用的那套 MiniMax 模型。不用配 API key、不用存凭据，插件自己也不发模型请求。

## 所有生成和素材都在这里

一个软件出图，另一个软件出视频，提示词写在聊天记录里，剪素材还得再切一个工具 —— 素材来回传三遍，每传一次都可能丢掉上下文，出了事也不知道是哪一环弄丢的。

这些都在同一张画布上：这里写提示词，这里生图，这里生视频，这里剪素材。

| 要做的事 | 在画布上的哪 | 怎么做到 |
| - | - | - |
| 写提示词 | 提示词增强节点 | 写一句粗话，选一个格式模板，它跑一轮文本，按那个格式重写成模型看得懂的提示词 |
| 生图 | 图片节点 | 节点上选模型、画幅和清晰度，点「生成」，结果就落在这张卡上 |
| 生视频 | 视频节点 | H3 的五种形状：文生视频 / 首帧 / 首尾帧 / 末帧 / 全参考 |
| 生音频 | 音频节点 | 把文字读成语音，或者生成一段配乐 |
| 剪素材 | 节点上的工具条 | 剪辑、抽帧、分离音频、抠图、放大 —— 点一个跑一个，结果变成画布上的新节点 |
| 拆别人的配方 | 文本节点 | 视频生文 / 图生文：把看到的片子和图读回成能复现的提示词 |

### 写提示词：格式模板替你补全

| 格式 | 它按什么补全 |
| - | - |
| 电商主图 | 主体 + 材质细节 + 场景光线 + 构图视角 + 画质 |
| 短视频分镜 | 时间码 + 景别 + 运镜 + 动作 + 情绪 + 音效 |
| 人物写真 | 外貌 + 服装 + 姿态表情 + 光线 + 背景 + 镜头画质 |
| 产品质感 | 材质结构 + 使用场景 + 光影 + 微距细节 + 背景 |
| 社媒封面 | 主标题 + 视觉主体 + 配色 + 留白排版 + 平台尺寸 |

节点上还有 4 个风格预设：商品主图、S+ 详情、社媒封面、人像写真。

7 个工作流模板已经内置：图片复刻、视频模仿，以及 H3 的五种形状。铺模板不花钱 —— 铺完是骨架，跑起来才花钱。

### 生图：默认 4K，16 张参考图

图片是画布里跑得最多的一环，图片模型是 MiniMax-H3-Image：节点什么都不填，出图就是 4K，画幅跟着提示词走；图生图一次能带 16 张参考图 —— 同一主体的多角度、多机位，一次请求就够。

不指定比例时画面跟着提示词走，想指定也有 6 种固定画幅：1:1 / 16:9 / 9:16 / 4:3 / 3:4 / 21:9。

可选模型：MiniMax-H3-Image、MiniMax-H3、MiniMax-H3-Max、MiniMax-Hailuo-2.3、Matrix 语音合成、Matrix 音乐生成。模型覆盖跟着 M Plan 走：Go 档含图片与音频模型，Explore / Build 起还含 H3 视频模型；图片和视频只受周额度限制，不占 5 小时窗口 —— 同一个订阅，不用单独按量买。

### 剪素材：工具条就挂在节点上

选中一个节点，点一个工具跑一个，结果变成画布上的新节点。工具按「谁来跑」分三类 —— 只有第三类消耗额度。

![选中一个图片节点，工具条就挂在它上面](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/02-toolbar.jpg?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=5f30910ce033319c37685c34237db98d)

| 谁来跑 | 工具 | 代价 |
| - | - | - |
| 本机跑的 | 抽帧 / 宫格抽帧 / 剪辑 / 视频剪裁 / 自动分段 / 音画分离 / 分离音频 / 合并视频 / 字幕擦除 / 视频去水印 / 背景移除 / 音频剪辑 / 智能抠图 / 变清晰 | 不花钱，但需要本机装好 ffmpeg |
| 页面里画的 | 宫格切分 / 剪裁 | 不花钱，不碰模型 |
| 走厂商的 | 多角度 / 打光 / AI 抠图 / AI 放大 / 视频拆解 / 爆款分析 | 消耗额度 |

![点一下「智能抠图」：白底图直接变透明底，产出的新节点自动接在上游后面](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/03-smart-cutout.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=169c4645138052d3d9c9b46c3ea2b4fd)

AI 抠图和 AI 放大是厂商自己的工具：AI 抠图把主体从非纯色背景里分出来、输出透明 PNG，AI 放大用 2× 超分模型把糊图变清晰。AI 放大有硬限制 —— 长边 ≤2048、短边 ≥256、体积 ≤10MB，超限的图在请求发出去之前就被拒下，不会白花钱。

多角度和打光会让 Agent 在图片上跑：一次多角度就是多次运行，面板会先告诉你这次要跑几次。

### 拿到素材之后

跑出来的图和片子不是终点。这一段补齐的是「拿到素材之后」：剪、听、拆、抠，都在画布上直接做，不用先导出去再导回来。

![视频卡的剪辑：下面一排是从文件里抽出来的帧，两端可以拖，范围永远落在素材里](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/04-video-trim.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=01a6ea792e52089a79b9a18a06f0d1bf)

![音频卡的剪辑：真实的波形，下面一条走带带播放键、时间读数与下载](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/05-audio-trim.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=ee386625380ed35c3d80affaf59d122b)

![分离音频：视频卡上的工具，产出的是一张自己的音频卡 —— 走带、波形都在它自己身上](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/06-split-audio.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=10354cae4bd03795c5035b2d1c6c3dca)

## 一个真实案例：从一句话到一条耳机宣传片

下面这条线是在同一张画布上真跑完的 —— 从「一个苹果蓝牙耳机的产品主图」这句粗话，到一条约 4.5 秒的 768P 成片，中间每一步都摊在画布上。

| 节点 | 连线 | 厂商运行 | 本机工具 |
| - | - | - | - |
| 10 | 8 | 7 | 2 |

**01 一句话 → 一条 8K 主图提示词**

提示词增强节点里写「一个苹果蓝牙耳机的产品主图」，格式选「电商主图」，模型跑一轮文本，按商品主体 / 材质细节 / 场景光线 / 构图视角 / 画质描述五段补全。

![提示词增强节点：一句话 +「电商主图」格式](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/07-prompt-enhance.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=42abf2c32af487d3e363cc2f19b9d6d3)

**02 出主图 → 三个角度**

图片节点拿那条提示词出图（MiniMax-H3-Image · 16:9 · 2720×1536）；再点节点上的「多角度」，正面、左前 45°、右前 45° 各跑一次，三张图分叉挂在主图下面。

![点「多角度」，一个角度跑一次，出三张](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/08-multi-angle.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=d2c1cf273e055db6098cd159bfc4a335)

**03 一张锚图 → 六段式分镜**

引用「多角度 · 右前 45°」那张，格式选「H3 全参考六段」，模型 MiniMax-M3：主体定义 / 摘要 / 参考保留分析 / 逐镜头描述 / 环境音 / 配乐 —— 5 个镜头，时间码到 00:08.600。

![六段式分镜，不是散文](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/09-storyboard.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=da14f59c2da4e346681fa2972f98c9fd)

**04 视频 → 分离音频 → 裁到 10 秒**

上传一段 63 秒的素材视频，点「分离音频」出一条音轨卡；再拖两端裁出 0:10，变成 10 秒的音频卡，接去视频节点当参考音轨。

![点「分离音频」：音轨自己成一张卡（1:03）](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/10-split-audio-clip.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=f0c82202e9c0e786db65c099c93e5ab7)

![拖两端裁一刀：1:03 的音轨变成 0:10](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/11-audio-trim-10s.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=cdfbe3fa1a290e21389245dd89c712fd)

**05 参考图 + 分镜 + 音轨 → 成片**

三样一起喂给 MiniMax-H3（16:9 · 768P · 4s），出来约 4.5 秒 · 1344×768 · 24fps 的成片，自带音轨。

![出片后节点自带「分离音频 / 剪辑」，接着能往下接](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/12-final-video-node.png?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=328d2a0759b5e7d5de9a3c5e3cbd148a)

![成片首帧](https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/13-final-frame.jpg?fit=max\&auto=format\&n=EhA1zjD6dVjBfT52\&q=85\&s=a7c7340de001c1e0e42482e6c16caaac)

成片原文件在这里，是上面那张画布上视频节点的产物，没有再剪过：

<video src="https://mintcdn.com/agent-cn/EhA1zjD6dVjBfT52/images/community/ai-node-canvas/earphone-promo.mp4?fit=max&auto=format&n=EhA1zjD6dVjBfT52&q=85&s=0c325752fde73b47538fe808c8463086" controls playsInline>
  节点画布产出：耳机宣传片成片
</video>

## 适合做什么

| 场景 | 说明 |
| - | - |
| 出图 / 出片 | 多步生成要反复调提示词、换参考图、试画幅。每一步摊在画布上，改哪一格就只重跑哪一格。 |
| 商品素材流水线 | 主图 → 多角度 → 分镜 → 音轨 → 成片，一条链在同一张画布上跑完。 |
| 拆解别人的配方 | 视频接「视频生文」、图片接「图生文」，把看到的好东西读回成能复现的提示词。 |
| 素材二次加工 | 剪辑、抽帧、分离音频、抠图、放大都在画布上做，产物直接当下一环的输入。 |
| 让 Agent 一起干活 | 画布自带 9 个 MCP 工具，Agent 能自己加节点、连线、套模板、发起运行。 |

## 安装

### 从官方插件市场装

1. 在 MiniMax Code 的插件管理里搜索「节点画布」（AI Node Canvas）。
2. 安装并启用，重启客户端。
3. 对 Agent 说「打开节点画布」，或者从插件列表里点开。

1.22.9 已于 2026-11-12 合并进官方仓库，商店条目同步后即为这一版。本机若还停在旧版本（比如 0.86.0），在插件管理里更新一次；想自己指定版本或改代码，走下面的源码安装。

### 从源码装

```text theme={null}
Repository: ai-node-canvas/
Install to: <dataDir>/plugins/ai-node-canvas/
Manifest:   <dataDir>/plugins/ai-node-canvas/.minimax-plugin/plugin.json
```

1. 取仓库：[MiniMax-AI/MiniMax-Code-MiniApps](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/antianqi/ai-node-canvas) 里的 `plugins/antianqi/ai-node-canvas` 目录（main 分支当前就是 1.22.9）。
2. 把整个 `ai-node-canvas` 目录（含隐藏的 `.minimax-plugin`）拷进 MiniMax Code 数据目录下的 `plugins/ai-node-canvas/`。默认数据目录是 `~/.minimax`，所以落在 `~/.minimax/plugins/ai-node-canvas/`。
3. 重启 MiniMax Code，确认插件已识别并启用，再让 Agent 打开「节点画布」。

## 第一次上手

1. 在空白画布上右键，加一个「输入」节点；双击空白处直接放一个图片节点。
2. 选「文本」，用分类模板填一条 —— 它会作为文本流到下游所有节点。
3. 选中一个节点：提示词和参数行在卡下方展开，工具条在卡上方浮现。写提示词、选模型和参数，点「生成」—— 结果直接落在这张卡上。
4. 提示词里打 `@`，可以引用上游节点的产物。
5. 拖节点右边的小圆点到另一个节点上，就连上了。

从这一步开始，写提示词、生图、生视频、剪素材都在这一个窗口里完成，不用切出去找别的软件。

快捷键：

| 按键 | 作用 |
| - | - |
| Ctrl+Z / Ctrl+Shift+Z / Ctrl+Y | 撤销 / 重做 |
| Ctrl+C / Ctrl+V | 复制 / 粘贴选中的节点 |
| Delete / Backspace | 删除选中的节点 |
| Shift + 拖拽 | 框选 |
| Shift + 点击 | 把一个节点加进 / 移出选中 |
| Esc | 依次关闭 @ 菜单 → 参数面板 → 右键菜单 → 取消选中 |

## Agent 也能在这张图上干活

MiniApp 本身就能声明 MCP 端点，这个画布就带了，宿主把它当内置能力挂上，不是外挂脚本。9 个工具：

| 工具 | 干什么 |
| - | - |
| `canvas_list` | 列画布 |
| `canvas_read` | 读画布 |
| `canvas_add_node` | 加节点 |
| `canvas_connect` | 连线 |
| `canvas_update_node` | 改参数 |
| `canvas_list_templates` | 读模板 |
| `canvas_apply_template` | 套模板 |
| `canvas_remove_node` | 删节点 |
| `canvas_run` | 发起运行 |

存储永远由页面写：Agent 的改动是以动作交给页面执行，不是它自己去改文件。你在页面上拖线，它在画布上接着搭，两边看的是同一份。

## 花不花钱

* 铺模板不花钱，跑起来才花钱。
* 本机工具（剪辑、抽帧、分离音频、智能抠图等）和页面里画的工具（宫格切分、剪裁）都不调用模型。
* 真正发起模型运行、或走厂商工具（多角度、打光、视频拆解、爆款分析、AI 抠图、AI 放大）的那一步才消耗额度。
* 模型覆盖跟着 M Plan 走：图片和视频只受周额度限制，不占 5 小时窗口 —— 同一个订阅，不用单独按量买。

## 数据与访问

* 连接器只用于媒体生成：图片、视频、语音、音乐，以及把视频读回来看。
* AI 抠图和 AI 放大是厂商自己的工具，图会传到厂商那边处理 —— 只在你点「应用」的那一刻发出去，别的原因不会传。
* 本包只读自己的页面资源，不读宿主的任何文件。
* 写的都是插件自己的数据目录：画布文档在 `canvases/`，工作文件在 `work/`，生成结果在 `assets/`，你带进来的文件在 `uploads/`。
* 只有你在节点或素材库上点「保存」时，才会往你的 Downloads 拷一份文件，页面会告诉你落在哪。

## 已知限制

* 需要支持 MiniApp 和 Agent 回合的桌面端客户端。网页端能不能开取决于应用自身的响应式适配，目前以桌面端为准。
* 本机的 14 个媒体工具需要机器上装好 ffmpeg 和 ffprobe。没有的话，按钮会禁用并说明缺了什么；其余部分照常可用。
* 参考产品的六个图片工具故意没做：拼图（要好几张图，不是一张）、海报（排版出来太糙）、去水印（得先手动画一个框）、服装换色（连背景一起偏色）、无损改尺寸（要填数字，剪裁干的是同一件事）、证件照（只适配证件照）。
* AI 放大的限制写在界面上：长边 ≤2048、短边 ≥256、体积 ≤10MB。

## 常见问题

**这是网页 Demo 吗？**

不是。它是 MiniMax Code 的 MiniApp 插件：自带客户端界面、托管运行时和模型连接器，装上就是 mcode 里的一个原生应用，不是外挂脚本，也不是让 Agent 去猜你的文件在哪。

**跑一次要花钱吗？**

铺模板不花钱，跑起来才花钱。本机工具和页面里画的工具都不调用模型；真正发起模型运行或走厂商工具的那一步才消耗额度。

**Agent 会不会改坏我的画布？**

存储永远由页面写。Agent 的改动是以动作的形式交给页面执行，不是它自己去改文件。

**手机上能用吗？**

节点画布是桌面端的 MiniApp。网页端能不能打开取决于应用自身的响应式适配和所需能力，目前以桌面端为准。

**我的数据和文件在哪？**

画布文档、素材、生成结果都写在插件自己的数据目录里，不写宿主目录以外的任何位置。只有你点「保存 / 保存到本地」时，才会往 Downloads 拷一份文件。

**同一个节点能连续跑吗？**

不能。单个节点不允许同时跑两次，但不同节点可以并行 —— 多个运行同时在飞，各自带进度日志，各自能取消。

**中途失败会不会把前面的结果弄丢？**

不会。每个节点的产物就是画布上的那张卡，只重跑断掉的那一条，前面的结果原地还在。

## 速查

| 项目 | 值 |
| - | - |
| 名字 | 节点画布 · AI Node Canvas |
| 类型 | MiniMax Code 原生 MiniApp 插件 |
| 作者 | antianqi |
| 当前版本 | 1.22.9（2026-11-12 合并进官方仓库） |
| 仓库 | [MiniMax-AI/MiniMax-Code-MiniApps](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/antianqi/ai-node-canvas)（官方仓库，插件目录 `plugins/antianqi/ai-node-canvas`） |
| 安装目录 | `~/.minimax/plugins/ai-node-canvas/` |
| 打开方式 | 对 Agent 说「打开节点画布」 |
| 数据目录 | `~/.minimax`（可用 `MINIMAX_DATA_DIR` 指定） |
| MCP 工具 | 9 个 |
| 工作流模板 | 7 个 |
| 本机工具 | 14 个（需要 ffmpeg） |
| 走厂商的工具 | 6 个（消耗额度） |
| 源码与反馈 | [MiniMax-Code-MiniApps Issues](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/issues) |

问题和建议欢迎提到仓库的 Issues。
