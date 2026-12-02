# Claude Code 源码解析大纲

> 深入 Claude Code 内部，聚焦其 **Harness Engineering**——围绕 LLM 构建的运行时基础设施，拆解启动引导、对话循环、工具编排、权限控制、多 Agent 协作等核心工程架构。

## 引言：一份意外泄露的 Harness Engineering 教材

2026 年，AI 圈有一个越来越热的概念：**Harness Engineering**。

这个词的意思是——AI Agent 好不好用，不只取决于模型多强，更取决于你围绕模型搭建的那套「笼具」（harness）有多好。模型是一匹野马，能力惊人但不可预测；harness 是缰绳、马鞍和马蹄铁，把原始力量变成可控的生产力。它包括工具调用、约束规则、反馈循环、安全机制、记忆系统……所有让 AI 从「Demo 很惊艳」变成「生产环境能交付」的工程系统。

这个概念之所以重要，是因为行业正在经历一次认知转变：**模型能力的天花板在升高，但落地质量的瓶颈不在模型本身，而在模型之外的工程层。** 同样是 Claude Opus，裸调 API 和用 Claude Code 的体验天差地别。差距不在智商，在笼具。

---

## 1902 个文件里的秘密

2026 年 3 月 31 日，Claude Code 的源码意外泄露。1902 个文件，51.2 万行 TS 核心代码。

大多数人看到的是一个好用的 AI 编程助手。我翻完源码后发现的，是一份关于 harness engineering 的绝佳教材。

Claude Code 好用，我的判断是：**60% 靠 Opus 模型本身的能力，40% 靠围绕模型搭建的工程系统。** 这 40% 就是 harness——而且是我见过的、设计最精细的 harness 之一。

它包括什么？

**一套精心拼装的 System Prompt。** 不是一段固定文本，而是根据运行模式、用户配置、项目上下文、可用工具动态组装的结构化指令集。光 system prompt 的构建逻辑就涉及十几个模块，最终拼出的 prompt 可以超过数万 token。这套 prompt 是 Claude Code 行为一致性的基石——它定义了 AI 应该如何思考、何时该问、何时该做、何时该停。

**一个用第二 AI 做安全审查的四层权限系统。** 用户敲下回车，工具调用请求先过信任边界检查，再过规则匹配引擎，然后送给一个独立的分类器模型（不是主对话模型）做恶意意图检测，最后才弹出人工确认框。四层防线，任何一层拦截都会阻止执行。这不是「加个确认弹窗」的安全，是纵深防御。

**一个只记偏好不记代码的记忆系统。** LLM 天生无状态，每次对话都是白纸。Claude Code 用四层记忆栈解决这个问题：静态的 CLAUDE.md 规则文件、自动提取的持久记忆（MEMORY.md）、会话内的滚动摘要、团队共享的同步记忆。关键设计决策是——记忆系统只存储偏好、约定和决策，不存储代码内容。这让记忆体积可控，也避免了过时代码污染未来决策。

**一套 9 段式结构化上下文压缩。** 上下文窗口是 LLM 最硬的物理约束。当对话超过 token 预算的 80%，Claude Code 不是简单地截断历史，而是启动一个精心设计的压缩流程：保留 system prompt 和最近消息，对中间的历史消息按 9 个维度提取摘要——环境信息、代码变更、工具调用结果、用户偏好、关键决策……压缩后的摘要替换原始消息，对话可以无限延续而不丢失关键上下文。

**一个像真实公司一样运转的多 Agent 协作框架。** 主 Agent 是 coordinator，可以派生子代理（subagent）并行处理任务。每个子代理有独立的对话上下文、独立的工具权限、独立的 token 预算，但共享文件系统和 MCP 连接。子代理之间可以通过 SendMessage 通信，coordinator 可以随时查看进度、终止任务。更值得注意的是，源码中已经出现了四种不同类型的 Task 实现——LocalShellTask（后台 Shell）、LocalAgentTask（本地子代理）、RemoteAgentTask（远程代理）、InProcessTeammateTask（进程内队友）——这意味着 Claude Code 的 Agent 架构不只是「主从派发」，而是在为更复杂的分布式协作做准备。这不是玩具级的 multi-agent，是带状态隔离、资源管控和故障处理的生产级编排。

---

## 这份教材适合谁

这个系列不是 Claude Code 的用户手册——官方文档已经做得很好了。

这是一份**面向 AI 工程师的架构解析**。如果你正在做以下任何一件事，这些设计思路都可以直接借鉴：

- **搭建 AI Agent 产品**：如何设计工具系统、权限模型、记忆机制
- **优化 LLM 应用体验**：如何管理上下文窗口、构建 system prompt、处理流式响应
- **构建开发者工具**：如何做 CLI 的两阶段启动、终端 UI 渲染、IDE 集成
- **理解 harness engineering**：一个 51 万行代码库中反复出现的工程模式和架构决策

每一章聚焦一个子系统，从「它解决什么问题」开始，到源码级的实现细节结束。你不需要按顺序阅读——每章都是自包含的，可以直接跳到你感兴趣的部分。

---

## 全书结构

全书共 20 章，按主题分为五个部分：

**第一部分：核心骨架（第 1-3 章）**
启动引导、对话循环、工具系统——Claude Code 的三根支柱。理解了这三章，你就理解了一个 AI Agent 的基本运转方式。

**第二部分：安全与控制（第 4-5 章）**
权限系统和多 Agent 协作——如何在赋予 LLM 强大能力的同时保持控制权，如何从单线程对话扩展到多代理并发。

**第三部分：扩展机制（第 6-11 章）**
MCP 集成、Hooks、状态管理、命令系统、插件、Skills——让 Claude Code 从一个固定工具变成一个可扩展平台的所有机制。

**第四部分：基础设施（第 12-17 章）**
终端 UI、API 网络层、记忆系统、配置系统、IDE 集成、遥测——支撑上层功能的底层工程。

**第五部分：前沿与总结（第 18-20 章）**
高级特性（Plan 模式、Worktree、Swarm）、SDK 编程接口、以及贯穿全书的工程模式复盘。

---

## 教程结构

| 章节 | 难度 | 说明 |
| ---- | ---- | ---- |
| [一、启动与引导](chapter-01-bootstrap.md) | ⭐ | 用户敲下 `claude` 后发生了什么？两阶段启动如何在毫秒级完成 CLI 分发，又如何延迟加载整个运行时 |
| [二、核心对话循环](chapter-02-query-loop.md) | ⭐⭐ | Claude Code 的心脏——一个请求如何变成代码修改？拆解 User → API → Tool → Result 的完整循环 |
| [三、工具系统](chapter-03-tool-system.md) | ⭐⭐ | LLM 不只是聊天，它能读写文件、执行命令、搜索代码——30+ 工具背后的注册、发现与并发执行机制 |
| [四、权限与安全系统](chapter-04-permission-security.md) | ⭐⭐ | 给 LLM 执行权限，如何不翻车？三种权限模式、沙箱隔离、分类器 + 规则 + 人工确认的多层防线 |
| [五、Agent 与多任务系统](chapter-05-agent-task-system.md) | ⭐⭐⭐ | 从单线程对话到多 Agent 并发——子代理如何派生、状态如何隔离、Coordinator 如何调度分工 |
| [六、MCP 集成](chapter-06-mcp-integration.md) | ⭐⭐ | 想让 Claude Code 调用 GitHub API、查数据库、连 Slack？MCP 协议如何将万物变成 LLM 可调用的工具 |
| [七、Hooks 系统](chapter-07-hooks.md) | ⭐⭐ | "每次执行 Bash 前自动检查"——用户自动化钩子与 React Hooks 的双重机制如何协同工作 |
| [八、状态管理](chapter-08-state-management.md) | ⭐⭐ | 一个终端应用管理着对话消息、后台任务、权限配置、MCP 连接……全局状态树如何设计才不会失控 |
| [九、命令系统](chapter-09-command-system.md) | ⭐⭐ | 80+ 斜杠命令从哪来？如何注册、发现、执行，又如何通过 feature flag 按需加载 |
| [十、插件系统](chapter-10-plugin-system.md) | ⭐⭐ | 第三方如何扩展 Claude Code？插件架构、DXT 格式、安全隔离策略的完整设计 |
| [十一、Skills 系统](chapter-11-skills-system.md) | ⭐⭐ | 预打包的专业工作流——从 PDF 处理到前端设计，Skill 如何让 Claude Code 在垂直领域更专业 |
| [十二、终端 UI 渲染](chapter-12-terminal-ui.md) | ⭐⭐ | 用 React 写终端应用？Ink 引擎如何在 TTY 中实现富交互——权限弹窗、Diff 高亮、虚拟滚动 |
| [十三、API 服务层](chapter-13-api-networking.md) | ⭐⭐ | 流式响应如何解析？请求失败如何重试？Prompt Cache 如何省钱？与 Anthropic API 通信的全部细节 |
| [十四、记忆与上下文持久化](chapter-14-memory-context-persistence.md) | ⭐⭐ | Claude Code 如何跨会话记住你的偏好？CLAUDE.md、自动记忆、团队记忆同步的完整机制 |
| [十五、设置与配置系统](chapter-15-settings-configuration.md) | ⭐⭐ | 全局设置、用户设置、项目设置、企业管控——四层配置如何合并，Feature Flags 如何灰度发布 |
| [十六、IDE 集成与 Bridge 模式](chapter-16-ide-integration-bridge.md) | ⭐⭐⭐ | Claude Code 不只是 CLI——它如何通过 Bridge 协议与 VS Code 双向通信，实现选区同步、Diff 预览 |
| [十七、遥测与分析](chapter-17-telemetry-analytics.md) | ⭐⭐ | 在尊重隐私的前提下收集使用数据——事件日志、诊断追踪、Opt-out 机制的工程实现 |
| [十八、高级特性](chapter-18-advanced-features.md) | ⭐⭐⭐ | Plan 模式、Worktree 隔离、语音输入、Swarm 多代理、Computer Use——那些让 Claude Code 与众不同的能力 |
| [十九、SDK 与编程接口](chapter-19-sdk-programmatic-api.md) | ⭐⭐⭐ | 把 Claude Code 当库用——SDK 入口、非交互式会话、HTTP Server 模式的编程式调用 |
| [二十、工程实践与架构模式](chapter-20-engineering-patterns.md) | ⭐⭐⭐ | 贯穿 51 万行代码的架构智慧——延迟加载、注册表模式、最小权限、分层错误处理等设计模式复盘 |

---

## 章节概要

### [一、启动与引导](chapter-01-bootstrap.md) ⭐

> 解决的问题：一个功能复杂的 CLI 工具如何做到启动不卡顿？如何在毫秒级完成快速路径分发，同时延迟加载重量级运行时？

- 1.1 架构总览
- 1.2 Stage 1: Bootstrap 层（entrypoints/cli.tsx）
- 1.3 编译期特性门控：`feature()` 与死代码消除
- 1.4 Stage 2: 完整 CLI 入口（main.tsx）
- 1.5 init()：核心初始化序列
- 1.6 main() 函数：从 init 到 REPL 的完整链路
- 1.7 延迟预取：首屏渲染后的后台预热
- 1.8 Bootstrap 状态：全局单例的集中管理
- 1.9 启动性能剖析：profileCheckpoint 体系
- 1.10 Early Input Capture：不丢失用户的第一次按键
- 1.11 总结：启动架构的设计哲学

### [二、核心对话循环](chapter-02-query-loop.md) ⭐⭐

> 解决的问题：LLM 的单次 API 调用如何变成持续的"对话-执行-反馈"循环？上下文窗口有限，长对话如何不丢失关键信息？

- 2.1 架构总览：两层对话引擎
- 2.2 queryLoop：核心执行循环
- 2.3 单次 API 调用编排
- 2.4 并发工具执行策略
- 2.5 System Prompt 构建
- 2.6 Token 预算与上下文窗口管理
- 2.7 上下文压缩（Compact）
- 2.8 循环终止与错误恢复
- 2.9 Stop Hooks 与循环后处理
- 2.10 QueryEngine：会话层编排
- 2.11 消息类型系统

### [三、工具系统](chapter-03-tool-system.md) ⭐⭐

> 解决的问题：如何让 LLM 从"只会聊天"变成"能读写文件、执行命令、搜索代码"？30+ 工具如何统一管理，又如何安全地并发执行？

- 3.1 架构总览
- 3.2 Tool 接口与类型体系
- 3.3 工具注册与发现
- 3.4 工具执行流程深度剖析
- 3.5 BashTool 深度解析
- 3.6 FileEditTool 深度解析
- 3.7 AgentTool 与子代理工具过滤
- 3.8 设计哲学总结
- 3.9 关键源码索引

### [四、权限与安全系统](chapter-04-permission-security.md) ⭐⭐

> 解决的问题：LLM 拥有执行 Shell 命令和修改文件的能力，如何确保用户始终拥有控制权？如何在"自动化效率"和"安全可控"之间找到平衡？

- 4.1 架构总览：纵深防御体系
- 4.2 权限模式（Permission Modes）
- 4.3 权限规则系统
- 4.4 权限检查流程：从工具调用到最终决策
- 4.5 信任边界（Trust Boundary）
- 4.6 Auto 模式与 YOLO 分类器
- 4.7 Denial Tracking：连续拒绝的熔断机制
- 4.8 沙箱机制（Sandbox）
- 4.9 文件系统安全：路径验证
- 4.10 企业管理设置（MDM & Policy）
- 4.11 总结：安全设计的核心原则

### [五、Agent 与多任务系统](chapter-05-agent-task-system.md) ⭐⭐⭐

> 解决的问题：单个 Agent 处理复杂任务力不从心，如何派生子代理并行工作？多个 Agent 之间如何隔离状态、共享基础设施、协调分工？

- 5.1 架构总览
- 5.2 Task 抽象：统一的并发执行单元
- 5.3 Task 基础设施：注册、输出、通知、驱逐
- 5.4 AgentTool：子代理派生的核心引擎
- 5.5 Agent 的生命周期：从派生到完成
- 5.6 LocalShellTask：后台 Shell 任务
- 5.7 SendMessageTool：Agent 间通信
- 5.8 Coordinator 模式：多 Agent 协调器
- 5.9 Agent Swarms：团队协作系统
- 5.10 任务输出与停止：TaskOutputTool 与 TaskStopTool
- 5.11 全章回顾：从简单到复杂的演进路径

### [六、MCP 集成](chapter-06-mcp-integration.md) ⭐⭐

> 解决的问题：Claude Code 不可能内置所有工具，如何通过标准化协议让外部服务（GitHub、数据库、Slack 等）无缝接入 LLM 工具链？

- 6.1 架构总览
- 6.2 配置与发现：连接哪些 Server？
- 6.3 连接管理：多传输层 + 生命周期状态机
- 6.4 工具桥接：从 MCP Tool 到 LLM 可用的内置工具
- 6.5 System Prompt 注入：MCP 指令如何进入 LLM 上下文
- 6.6 认证：OAuth、XAA 与 Elicitation
- 6.7 企业安全策略：Allowlist、Denylist 与审批
- 6.8 完整数据流：从配置到工具调用
- 6.9 总结：MCP 集成的设计哲学

### [七、Hooks 系统](chapter-07-hooks.md) ⭐⭐

> 解决的问题："Hook"在 Claude Code 中有双重含义——用户如何通过配置实现"每次执行前自动检查"的自动化？React Hooks 又如何驱动 UI 与生命周期？

- 7.1 架构总览
- 7.2 用户 Hooks：配置与类型体系
- 7.3 Hook 执行引擎：从事件到结果的完整链路
- 7.4 工具权限 Hooks：四路竞争的决策机制
- 7.5 Stop Hooks：对话结束时的验证与反馈循环
- 7.6 Session Hooks 与 Hook 来源隔离
- 7.7 HTTP Hooks 与 SSRF 防护
- 7.8 React Hooks 一览：UI 与生命周期的驱动力
- 7.9 Hook 配置来源与策略控制
- 7.10 总结：Hook 系统的设计哲学

### [八、状态管理](chapter-08-state-management.md) ⭐⭐

> 解决的问题：对话消息、后台任务、权限配置、MCP 连接、UI 状态……一个终端应用如何管理如此复杂的全局状态而不失控？

- 8.1 架构总览
- 8.2 Store：34 行代码的状态引擎
- 8.3 AppState：全局状态树的类型设计
- 8.4 React 集成层：AppState.tsx
- 8.5 onChangeAppState：副作用的集中枢纽
- 8.6 Bootstrap State：进程级全局单例
- 8.7 状态选择器与派生状态
- 8.8 子代理的状态隔离
- 8.9 会话持久化
- 8.10 总结：状态管理的设计哲学

### [九、命令系统](chapter-09-command-system.md) ⭐⭐

> 解决的问题：80+ 斜杠命令如何做到按需加载而不拖慢启动？命令如何注册、发现、解析参数并执行？

- 9.1 架构总览
- 9.2 Command 接口定义：一个类型如何统一三种执行模式
- 9.3 命令注册表：七种来源的聚合与门控
- 9.4 命令分类全景：80+ 命令的功能图谱
- 9.5 命令执行流程：从用户按下 Enter 到命令完成
- 9.6 命令发现与自动补全：让用户找到正确的命令
- 9.7 设计决策总结与 Trade-off 分析
- 9.8 关键源码文件索引

### [十、插件系统](chapter-10-plugin-system.md) ⭐⭐

> 解决的问题：第三方开发者如何扩展 Claude Code 的能力？插件如何加载、隔离、热重载，又如何确保不破坏宿主安全？

- 10.1 架构总览
- 10.2 插件类型系统与标识符
- 10.3 插件发现与加载
- 10.4 依赖解析与安全边界
- 10.5 插件组件加载：从磁盘文件到运行时能力
- 10.6 内置插件与 DXT 格式
- 10.7 插件生命周期管理
- 10.8 企业安全策略与 Marketplace 管控
- 10.9 数据流总览与设计哲学

### [十一、Skills 系统](chapter-11-skills-system.md) ⭐⭐

> 解决的问题：通用 Agent 在垂直领域（PDF 处理、前端设计、API 开发）表现平平，如何通过预打包的 prompt + 工具组合让它变成领域专家？

- 11.1 架构总览
- 11.2 Skill 的本质：一个带元数据的 Prompt
- 11.3 四种 Skill 来源：从编译时到运行时的完整光谱
- 11.4 Skill 的发现机制：两层索引
- 11.5 Skill 的执行流程：从触发到注入
- 11.6 动态发现与条件激活
- 11.7 Bundled Skills 案例分析
- 11.8 完整数据流总结
- 11.9 设计决策总结与反思

### [十二、终端 UI 渲染](chapter-12-terminal-ui.md) ⭐⭐

> 解决的问题：如何在终端这个"原始"环境中实现权限弹窗、Diff 高亮、代码着色、虚拟滚动等富交互体验？React + Ink 如何驱动 TTY 渲染？

- 12.1 架构总览
- 12.2 渲染管线：从 React 树到终端像素
- 12.3 屏幕与页面系统：从 main.tsx 到 REPL
- 12.4 全屏布局与滚动系统
- 12.5 事件系统：从原始字节到结构化交互
- 12.6 核心 UI 组件：消息渲染与虚拟化
- 12.7 输入组件：从按键到文本编辑
- 12.8 样式与主题系统：终端中的设计语言
- 12.9 Spinner 与动画系统
- 12.10 终端兼容性与自愈机制
- 12.11 总结：终端 UI 的工程哲学

### [十三、API 服务层](chapter-13-api-networking.md) ⭐⭐

> 解决的问题：与 Anthropic API 的通信远不止发个请求——流式响应如何实时解析？网络抖动如何优雅重试？Prompt Cache 如何节省 token 开销？

- 13.1 架构总览
- 13.2 客户端工厂：四种后端，一个接口
- 13.3 重试与降级：不只是"再试一次"
- 13.4 流式响应处理：从 SSE 事件到 AssistantMessage
- 13.5 错误分类与恢复：20+ 种错误的精确识别
- 13.6 Prompt Cache 优化：检测隐式的 Cache 失效
- 13.7 成本追踪与速率限制
- 13.8 认证系统：六种认证方式的统一管理
- 13.9 上游代理与企业网络：穿越公司防火墙
- 13.10 API 日志与可观测性
- 13.11 请求构建：从对话状态到 API 参数
- 13.12 总结：API 服务层的设计哲学

### [十四、记忆与上下文持久化](chapter-14-memory-context-persistence.md) ⭐⭐

> 解决的问题：每次新会话都要重新介绍项目背景？Claude Code 如何跨会话积累知识——记住你的编码偏好、项目约定和团队规范？

- 14.1 架构总览：记忆栈
- 14.2 CLAUDE.md 系统：静态规则层
- 14.3 Auto Memory：让 AI 自己学会记住
- 14.4 Session Memory：会话内的滚动摘要
- 14.5 Team Memory：跨用户的记忆同步
- 14.6 端到端数据流：记忆如何流经整个系统
- 14.7 设计哲学与 Trade-off 总结
- 14.8 Memory 命令与 UI：用户的记忆管理界面
- 14.9 MagicDocs：自动维护的活文档

### [十五、设置与配置系统](chapter-15-settings-configuration.md) ⭐⭐

> 解决的问题：全局默认、用户偏好、项目约定、企业管控——四层配置来源如何合并？Feature Flags 如何实现灰度发布和运行时切换？

- 15.1 架构总览
- 15.2 Settings 系统：多层合并的核心机制
- 15.3 Settings Schema 与验证
- 15.4 Config 系统：内部应用状态
- 15.5 Settings 缓存与变更检测
- 15.6 环境变量的两阶段应用：信任边界的体现
- 15.7 MDM 设置：操作系统级的企业管控
- 15.8 远程管控设置：API 下发的企业策略
- 15.9 Feature Flags：GrowthBook 动态配置
- 15.10 数据流总览：从启动到运行时的完整链路
- 15.11 设计决策总结与 Trade-off 分析
- 15.12 关键源码文件索引

### [十六、IDE 集成与 Bridge 模式](chapter-16-ide-integration-bridge.md) ⭐⭐⭐

> 解决的问题：Claude Code 不只是终端工具——它如何与 VS Code 等 IDE 双向通信，实现选区同步、Diff 预览、诊断信息获取？

- 16.1 架构总览
- 16.2 IDE 集成层：把 IDE 变成一个 MCP Server
- 16.3 Bridge 层：让 claude.ai 远程操控本地开发环境
- 16.4 CLI 传输层：可插拔的网络协议栈
- 16.5 LSP 集成：让 CLI 也能拥有代码智能
- 16.6 `claude remote-control`：独立 Bridge 服务器模式
- 16.7 Chrome 集成：浏览器自动化
- 16.8 设计决策总结与 Trade-off 分析
- 16.9 关键源码索引

### [十七、遥测与分析](chapter-17-telemetry-analytics.md) ⭐⭐

> 解决的问题：如何在充分尊重用户隐私的前提下收集产品使用数据？事件日志、诊断追踪、Opt-out 机制如何工程化落地？

- 17.1 架构总览
- 17.2 Analytics 入口与 Sink 模式
- 17.3 Datadog 后端：实时运维监控
- 17.4 1P 事件日志：产品分析的核心管道
- 17.5 GrowthBook：Feature Flag 与实验平台
- 17.6 隐私控制体系
- 17.7 OpenTelemetry：企业级可观测性
- 17.8 生命周期管理：初始化与优雅关闭
- 17.9 数据流全景：一个事件的完整旅程
- 17.10 总结：遥测系统的设计哲学

### [十八、高级特性](chapter-18-advanced-features.md) ⭐⭐⭐

> 解决的问题：Plan 模式如何让 LLM "先想后做"？Worktree 如何实现零风险的代码实验？语音输入、Swarm 协作、Computer Use 等前沿能力如何实现？

- 18.1 Plan Mode：先想清楚再动手
- 18.2 Worktree 隔离：让并行工作互不干扰
- 18.3 Cron 调度：让 Claude Code 自己醒来
- 18.4 语音输入：用说的比用打的快
- 18.5 后台会话：长任务不应阻塞用户
- 18.6 Teleport：本地与远程的无缝切换
- 18.7 Swarm：多代理协作
- 18.8 Computer Use：让 Claude 操作你的屏幕
- 18.9 特性间的组合与协同

### [十九、SDK 与编程接口](chapter-19-sdk-programmatic-api.md) ⭐⭐⭐

> 解决的问题：不想用 CLI 交互，想把 Claude Code 嵌入自己的工具链？SDK 入口、非交互式会话、HTTP Server 模式如何满足编程式调用需求？

- 19.1 架构总览
- 19.2 类型定义层：Schema-First 的 API 契约
- 19.3 QueryEngine：无头会话引擎
- 19.4 传输层：StructuredIO 与控制协议
- 19.5 runHeadless：非交互式运行时编排器
- 19.6 SDK MCP 工具：进程内自定义工具
- 19.7 端到端数据流：一次 SDK 调用的完整旅程
- 19.8 V2 Session API：持久化多轮会话
- 19.9 设计全景：SDK 架构的 Trade-off
- 19.10 小结

### [二十、工程实践与架构模式](chapter-20-engineering-patterns.md) ⭐⭐⭐

> 解决的问题：51 万行 TypeScript 代码库中反复出现的架构智慧——延迟加载、注册表模式、Zod 运行时校验、最小权限、分层错误处理……这些模式为何被选择，又如何协同工作？

- 20.1 缓存与记忆化模式（Caching & Memoization）
- 20.2 注册表与可扩展性模式（Registry & Extensibility）
- 20.3 并发与取消模式（Concurrency & Cancellation）
- 20.4 类型安全模式（Type Safety）
- 20.5 循环依赖处理模式（Circular Dependency Resolution）
- 20.6 错误处理模式（Error Handling）
- 20.7 安全设计模式（Security by Design）
- 20.8 性能优化模式（Performance Optimization）
- 20.9 总结：架构模式的统一视角
---

## 难度说明

- ⭐ 入门级：了解 Claude Code 基本架构即可阅读
- ⭐⭐ 中级：需要 TypeScript / React 基础
- ⭐⭐⭐ 高级：涉及分布式系统、编译优化等深层设计

---

## 源码目录速览

```text
src/
├── entrypoints/     # 入口点（CLI、SDK）
├── main.tsx         # 主应用入口
├── QueryEngine.ts   # 对话循环引擎
├── Tool.ts / tools/ # 工具系统（30+）
├── Task.ts / tasks/ # 任务系统（Agent、Shell）
├── commands/        # 斜杠命令（80+）
├── services/        # 服务层（API、MCP、压缩、分析）
├── hooks/           # React Hooks
├── components/      # Ink 终端 UI 组件
├── plugins/         # 插件系统
├── skills/          # Skills 系统
├── state/           # 全局状态管理
├── bridge/          # IDE Bridge 通信
├── ink/             # Ink 渲染引擎定制
├── utils/           # 工具函数库（30+）
└── ...
```

---

## 官方资源

- [Claude Code 官方文档](https://code.claude.com/docs/zh-CN/overview)
- [Claude Code GitHub](https://github.com/anthropics/claude-code)
- [Anthropic 官方博客](https://www.anthropic.com/blog)

---

## 一点说明

本系列基于 Claude Code 泄露源码的静态分析。源码版本为 2026 年 3 月 31 日泄露的快照，后续版本可能已有变化。文中的架构判断和设计意图分析，是基于代码结构和注释的推断，不代表 Anthropic 官方观点。

代码引用均标注了文件路径和行号，方便对照阅读。为了可读性，部分代码片段做了简化，省略了错误处理和边界情况。
