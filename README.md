# coding-agent-analysis

Coding Agent 源码解析系列——聚焦 **Harness Engineering**：围绕 LLM 搭建的运行时基础设施，包括工具调用、权限控制、上下文管理、多 Agent 协作等工程系统。

## 目录结构

```
coding-agent-analysis/
├── README.md              # 本文件：系列索引
├── _outline/              # 研究框架（下划线标识非对象目录）
│   ├── README.md          # 总纲：三层结构、判据归属与索引
│   ├── 术语.md            # 术语基线（全系列公用）
│   ├── 章节/              # 章节层：14 章，一章一文件
│   ├── 形态/              # 形态层：按交付结构改问
│   └── 专题/              # 专题层：成本、安全与隐私
├── claude-code/           # 研究对象：Claude Code（20 章，模块教程体）
└── kimi-code/             # 研究成果：Kimi Code（3 章，一章一文件）
    └── attachment/          # 附件：脚本、官方文档镜像、GitHub 生态截面
```

顶层有三类东西：索引、研究框架（`_outline/`）、被研究对象（各项目目录）。框架不含任何项目的实现取值；各项目目录只放自己的调研成果，按大纲章节组织。对象专用的非成果资产（脚本、原始材料、活数据截面）收在对象目录下的 `attachment/`，不混入成果。**协作面数据（issue / PR / review 等）先拉取落盘、再计算**：按查询日分目录、不覆盖，章内数字须能从落盘文件离线复算；只给查询命令、不给落盘文件不算复现（规则见 [CLAUDE.md](CLAUDE.md) 第 4 条，流程见 [_outline/README.md](_outline/README.md) 判据 6）。新增一个 agent 时，`_outline/` 不动，只加一个项目目录（支承资产放其 `attachment/`）。

各项目的目录体例可以不同：`claude-code/` 是早期按实现模块组织的教程体（20 章）；`kimi-code/` 按大纲章节组织，采用**一章一文件、章内节块**，章号节号与大纲锚点对齐，详见 [kimi-code/README.md](kimi-code/README.md) 的「目录约定」。

## 研究大纲

- [_outline/README.md](_outline/README.md) —— 总纲：三层结构、跨章判据归属，以及章节、形态、专题索引
- [_outline/术语.md](_outline/术语.md) —— 术语基线：全系列公用的命名约定，大纲各章与各项目文档共用
- [_outline/章节/](_outline/章节/) —— 14 章问题框架，一章一文件，从「整体概况」到「可观测性」
- [_outline/形态/](_outline/形态/) —— 形态层：终端、桌面应用、编辑器插件、派生的浏览器界面、被外部拉起的独立进程
- [_outline/专题/](_outline/专题/) —— 专题层：成本管控、安全与隐私

## 已收录

### Kimi Code

Moonshot AI 的编码 agent 产品。官方分发形态覆盖桌面端、终端与编辑器插件，另有终端内置的浏览器界面；IDE 侧只有编辑器插件与通过协议被动接入的第三方编辑器，没有自研独立 IDE。

- [本目录索引](kimi-code/README.md) —— 覆盖矩阵与目录约定
- [研究基线](kimi-code/00-基线.md) —— 快照、闸门判定、不可得项（跨章引用前先读）
- [第一章：整体概况](kimi-code/01-整体概况.md) —— 全覆盖（6/6 节）
- [第二章：代码仓库分析](kimi-code/02-代码仓库分析.md) —— 全覆盖
- [第三章：代码规模分析](kimi-code/03-代码规模分析.md) —— 全覆盖
- [附件](kimi-code/attachment/) —— 脚本与官方文档镜像（非成果）

### Claude Code

基于泄露的 1902 个源文件、51.2 万行 TypeScript 代码的完整架构解析，每章自包含，可独立阅读。

- [本目录 README / 全书大纲](claude-code/README.md)
- [第一章：启动与引导](claude-code/chapter-01-bootstrap.md)
- [第二章：核心对话循环](claude-code/chapter-02-query-loop.md)
- [第三章：工具系统](claude-code/chapter-03-tool-system.md)
- [第四章：权限与安全系统](claude-code/chapter-04-permission-security.md)
- [第五章：Agent 与多任务系统](claude-code/chapter-05-agent-task-system.md)
- [第六章：MCP 集成](claude-code/chapter-06-mcp-integration.md)
- [第七章：Hooks 系统](claude-code/chapter-07-hooks.md)
- [第八章：状态管理](claude-code/chapter-08-state-management.md)
- [第九章：命令系统](claude-code/chapter-09-command-system.md)
- [第十章：插件系统](claude-code/chapter-10-plugin-system.md)
- [第十一章：Skills 系统](claude-code/chapter-11-skills-system.md)
- [第十二章：终端 UI 渲染](claude-code/chapter-12-terminal-ui.md)
- [第十三章：API 服务层](claude-code/chapter-13-api-networking.md)
- [第十四章：记忆与上下文持久化](claude-code/chapter-14-memory-context-persistence.md)
- [第十五章：设置与配置系统](claude-code/chapter-15-settings-configuration.md)
- [第十六章：IDE 集成与 Bridge 模式](claude-code/chapter-16-ide-integration-bridge.md)
- [第十七章：遥测与分析](claude-code/chapter-17-telemetry-analytics.md)
- [第十八章：高级特性](claude-code/chapter-18-advanced-features.md)
- [第十九章：SDK 与编程接口](claude-code/chapter-19-sdk-programmatic-api.md)
- [第二十章：工程实践与架构模式](claude-code/chapter-20-engineering-patterns.md)
