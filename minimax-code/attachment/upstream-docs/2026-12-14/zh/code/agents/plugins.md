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

# 插件市场

> 在 MiniMax Code 中安装和使用领域插件。

插件市场把不同领域的专业能力接入 MiniMax Code。你可以按任务需要安装插件，让 Agent 在金融数据、企业信息、法律检索、知识整理和 Office 文件处理等场景中调用更专业的工具。

![插件市场](https://mintcdn.com/agent-cn/Rw0Vjs6loIDRtT9a/images/code/plugin-marketplace.png?fit=max\&auto=format\&n=Rw0Vjs6loIDRtT9a\&q=85\&s=18b91ed93d31aa7158e61ebce6089e5e)

## 首批插件

首批插件包括恒生付费金融数据库、企查查、EverMe、北大法宝和 Office 三件套等。不同插件面向不同任务：

* 金融数据查询与分析
* 企业信息检索
* 法律资料搜索
* 知识整理和长期沉淀
* Office 文档、表格和演示文件处理

最近也新增了 WPS 金山文档、企业微信等办公场景插件，方便把文档协作和企业沟通能力接入 MiniMax Code。

## Red Skill 搜索

MiniMax Code 还支持 Red Skill 搜索，你可以直接搜索小红书上的热门 Skill，并按页面引导复刻常见社媒作品或内容模板。

## 插件包含哪些能力

一个插件可以只包含一种能力，也可以组合多种能力。常见能力包括：

| 能力 | 适用场景 | 接入方式 |
| - | - | - |
| Skill | 为 Agent 提供领域知识、操作流程和使用指导 | 在插件包中放入 `skills/<skill-name>/SKILL.md` |
| MCP | 提供本地或远程 MCP 工具，且不需要 MiniMax 代管用户授权 | 在插件包中放入并引用 `*.mcp.json` |
| 应用 | 需要用户连接账号、OAuth 授权、凭据刷新或断开连接 | 先联系 MiniMax 完成 Connector 接入，再由 MiniMax 确认 provider |
| [扩展](https://agent.minimaxi.com/docs/code/agents/extensions.md) | 在输入框上方加状态条、在侧边加面板，并跟着对话做出反应 | 让 Agent 在本地制作，或安装包含扩展的官方插件 |

> [!WARNING]
>
> 不要把 OAuth、access token、refresh token、client secret、API key 或用户凭据写入插件包。需要用户身份或账号授权的能力，应优先按应用 / Connector 接入。

## 使用方式

**1. 打开插件市场**

从 MiniMax Code 的插件入口进入市场，浏览推荐插件或按关键词搜索。

**2. 查看插件详情**

进入插件详情页，确认插件能力、适用场景和是否需要授权或订阅。

**3. 安装并连接**

按页面引导完成安装。需要账号、密钥或第三方授权的插件，请在确认来源和权限后连接。

**4. 在任务中使用**

在对话中说明要调用的能力，Agent 会在需要时选择合适插件完成查询、处理或生成。

> [!NOTE]
>
> 插件能力、费用和数据来源以插件详情页和对应服务方规则为准。

## 开发者提交插件

开发者可以通过 ZIP 包或公开 GitHub 仓库提交插件。GitHub 来源可以指定 branch、tag、commit 或插件子目录；ZIP 根目录或 GitHub 指定目录需要直接包含 `.minimax-plugin/plugin.json`。

> [card] [Plugin 提交表单](https://vrfi1sk8a0.feishu.cn/share/base/form/shrcnbnpeor3z72fUkeHzrOE7vb)
>
> 提交新插件或更新已有插件。

> [card] [Plugin 上架状态查询](https://vrfi1sk8a0.feishu.cn/share/base/form/shrcncjiq3QJqP0IYEFOytcEqrh)
>
> 使用原提交飞书账号、submission\_id 与提交邮箱查询进度。

插件提交时可以选择启用端：

* 桌面端：MiniMax Code
* 云端：MiniMax Code
* 两端同时启用

启用端与目标区域（CN / US）是两个独立维度，由 Marketplace catalog 管理，不写入插件包内的 `plugin.json`。

标准目录示例：

```text theme={null}
acme-research/
  .minimax-plugin/
    plugin.json
  icon.png
  research.mcp.json
  skills/
    literature-review/
      SKILL.md
```

`plugin.json` 是插件入口。未使用的能力也应保留为空数组：

```json theme={null}
{
  "schemaVersion": 1,
  "name": "acme-research",
  "displayName": "Acme 研究助手",
  "version": "1.0.0",
  "description": "检索研究资料并生成结构化综述。",
  "author": "Acme",
  "icon": "icon.png",
  "category": "Science & Healthcare",
  "exampleQueries": [
    "检索近期研究并总结主要结论",
    "根据这些资料生成一份文献综述"
  ],
  "apps": [],
  "mcpServers": ["research.mcp.json"],
  "skills": ["skills/literature-review/SKILL.md"]
}
```

提交前建议确认：

* 包内至少包含一种能力，并且所有应用、MCP、Skill 文件都被 `plugin.json` 引用。
* `name` 使用小写机器名，包内内容变化时提升 `version`。
* 图标、名称、描述、分类和示例 query 使用正式内容。
* Skill frontmatter 完整，MCP endpoint 或命令已完成基础验证。
* 包内没有密钥、个人数据、安装脚本、symlink、平台专属 native binary 或依赖 executable bit 的文件。

完整的 Manifest 字段规格、包体大小限制、提交流程、常见驳回原因和提交前自查清单，见 [插件开发与上架指南](https://agent.minimaxi.com/docs/code/agents/plugin-submission.md)。
