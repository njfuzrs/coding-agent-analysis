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

# H3 Max 视频生成

> 在 MiniMax Code 中，用文字和参考素材创作带声音的视频。

MiniMax Code 已接入 H3 与 H3 Max。你可以直接描述想要的画面，也可以提供参考素材，让 Agent 帮你整理创意、完善提示词并生成视频。从讨论脚本、确定镜头到查看结果，都可以在同一段对话中完成。

![H3 Max 视频生成](https://mintcdn.com/agent-cn/cj7jzGSAKDCgIfHC/images/code/h3-max.png?fit=max\&auto=format\&n=cj7jzGSAKDCgIfHC\&q=85\&s=9bc8d5d2ad46c896537490ef7d407a01)

## 可以做什么

* **文字生成视频**：描述画面中的主体、动作、场景和镜头变化，将想法制作成视频。
* **图片生成视频**：提供图片，并说明希望画面如何运动，让静态内容动起来。
* **多种素材联合参考**：使用 H3 时，可以结合图片、视频和音频，说明需要保留的人物、动作、视觉风格或声音特征。
* **声音与画面同步生成**：在描述画面的同时说明对白、音乐或环境音需求，生成带声音的视频。
* **继续调整创作方向**：查看结果后，在对话中补充修改要求，调整提示词或参考素材，再次生成。

## 如何选择模型

| 模型 | 适合的创作需求 |
| - | - |
| **H3** | 希望结合图片、视频、音频等多种素材，细化人物、动作、镜头和声音要求。 |
| **H3 Max** | 希望快速看到结果，通过文字或图片生成视频，并反复尝试不同的创作方向。 |

## 使用方式

**1. 说明创作需求**

在对话中告诉 Agent 你想生成视频，并通过视频生成插件指定使用 H3 或 H3 Max。说明视频要表达什么，以及画面、动作和声音方面的要求；也可以先让 Agent 帮你整理脚本和镜头安排。

**2. 添加参考素材**

需要参考已有内容时，上传对应素材，并说明每份素材的用途。使用 H3 的多素材参考能力时，尽量说清楚哪些人物、动作、风格或声音需要保留，哪些部分需要重新创作。

**3. 确定视频设置**

说明希望的视频时长、画面比例和清晰度，使用所选模型支持的设置。开始生成前，确认提示词和参考素材符合本次需求。

**4. 确认结果**

生成完成后，播放视频，检查画面、动作、文字和声音。需要调整时，在当前对话中指出具体内容，让 Agent 根据新的要求继续生成。

## AI 水印

生成图片时，可以选择关闭 AI 水印。之后也可以在「设置 → 通用 → AI 水印」中调整水印开关。默认水印样式也会尽量减少对生成画面的干扰。

## 使用须知

* H3 和 H3 Max 的可用范围随订阅套餐而定：部分 M Plan 档位可直接使用 H3，其余情况按积分计费，具体以产品内展示为准。
* 不同模型支持的参考素材、时长和清晰度选项有所不同，以当前可用设置为准。
* 使用 H3 的参考音频时，需要同时提供图片或视频，不能仅上传音频作为参考输入。
* 若视频中包含重要文字、人物对白或品牌信息，建议在使用前逐项检查生成结果。
