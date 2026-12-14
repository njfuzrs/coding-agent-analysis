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

# 模型搭配与额度

> 了解 Bunny 助手模型与任务模型的消耗结构，选择合适的模型预设档位并高效节省额度。

Bunny 由「Bunny 助手模型」和「任务模型」配合完成工作。选好预设档位，可以在结果质量与额度消耗之间保持平衡。

## 主对话与任务怎么配模型

在百余项工程与知识工作的多任务并行评测中，我们对比了不同「Bunny 助手模型 × 任务模型」组合的消耗分布与交付质量。

结果显示，在多任务集中执行的场景下，约九成消耗集中在查资料、读写文件和生成产物的 **任务模型** 上，主对话的 **Bunny 助手模型** 仅占约一成；在日常使用中，视对话讨论与执行轻重不同，任务模型通常也承担约七成至九成消耗，而主对话助手只占少数额度，却直接决定需求理解、任务拆解与最终把关的上限。

因此，建议将能力最强的 **MiniMax M4** 留给 **Bunny 助手模型**，将速度快、消耗省的 **Flash 模型**（如 **DeepSeek V4.1 Flash** 或 **MiniMax M3.1 Flash**）交给 **任务模型**。这种搭配既能稳住交付质量，又能大幅压低并行消耗。

日常多事项使用推荐的「均衡」档即可；遇到高度耦合或对单次上限要求很高的复杂工程，再切换到全 MiniMax M4 的「极致」档。

![图 3：主对话与任务的模型搭配](https://mintcdn.com/agent-cn/h92MXcs3wcGQXiim/images/bunny/fig5-model-pairing.png?fit=max\&auto=format\&n=h92MXcs3wcGQXiim\&q=85\&s=38a3ddc3af79bb9f3173ef00554bcab1)

图 3：主对话与任务的模型搭配

## 选择模型预设档位

在 **Bunny 设置 → 通用 → 模型** 可切换预设档位，或进入「自定义」分别选择模型、推理强度，以及自行接入的第三方模型。日常多事项并行直接使用 **均衡** 档即可。

| 档位 | 模型组合（助手 / 任务） | 适用场景 | 消耗 |
| - | - | - | - |
| **快速** | MiniMax M3.1 Flash（中） / MiniMax M3.1 Flash（中） | 轻量任务与常规资料整理 | 低 |
| **均衡** | MiniMax M4（中） / MiniMax M3.1 Flash（高） | 日常多事项并行 | 中 |
| **极致** | MiniMax M4（高） / MiniMax M4（高） | 复杂架构重构与深度分析 | 高 |
| **自定义** | 自由配置模型与推理强度 | 切换 DeepSeek V4.1 Flash、第三方模型或特定偏好 | 按配置 |

在推荐的「均衡」档位下，Bunny 助手使用中等推理强度保证响应及时，任务模型使用高推理强度保证结果质量，适合日常多事项并行。处理视觉页面设计、复杂代码重构或对单次执行上限要求很高的任务时，建议切换至「极致」档，或在「自定义」中指定 **DeepSeek V4.1 Flash** 或更强的任务模型。

调整模型或推理强度后，会对后续新派发的任务生效，已在运行的任务继续沿用原配置；如需结合自有 API 或第三方模型分摊额度，可在「自定义」中单独指定。

![Bunny 设置 → 通用 → 模型：默认「均衡」档与 4 档预设切换](https://mintcdn.com/agent-cn/tha_h8QvdIWa8uJ3/images/bunny/fig6-model-presets.png?fit=max\&auto=format\&n=tha_h8QvdIWa8uJ3\&q=85\&s=505c85bdd2ced09f37c47287831bac26)

Bunny 设置 → 通用 → 模型：默认「均衡」档与 4 档预设切换

## 如何更省额度

* **按任务难度选档位**：日常多事项并行用推荐的「均衡」档，常规轻量整理选「快速」档，复杂深度任务再开「极致」档。
* **简单任务调低推理强度**：在「自定义」中适当调低任务模型的推理强度，既能更快出结果，也能减少消耗。
* **减少从头重跑**：安排任务时尽量一次说清目标与格式；需要微调时直接引用原任务继续改，不用从头重派。

## 下一步

* 查看安全确认规则与常见问题，前往[安全确认与常见问题](https://agent.minimaxi.com/docs/bunny/security-and-faq.md)。
