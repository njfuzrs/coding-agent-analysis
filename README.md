# coding-agent-analysis

Coding Agent 源码解析系列——聚焦 **Harness Engineering**：围绕 LLM 搭建的运行时基础设施，包括工具调用、权限控制、上下文管理、多 Agent 协作等工程系统。

## 目录结构

```
coding-agent-analysis/
├── claude-code/    # Claude Code 源码解析（21 章 + 大纲）
└── ...             # 后续每个 agent 各自独立一个目录
```

## 已收录

### Claude Code

基于泄露的 1902 个源文件、51.2 万行 TypeScript 代码的完整架构解析，每章自包含，可独立阅读。

- [本目录 README / 全书大纲](claude-code/README.md)
- [引言：一份意外泄露的 Harness Engineering 教材](claude-code/chapter-00-introduction.md)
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
