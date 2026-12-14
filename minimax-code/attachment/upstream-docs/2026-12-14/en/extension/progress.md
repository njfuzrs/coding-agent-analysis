---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://agent.minimax.io/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://agent.minimax.io/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Capabilities and progress

> See the status of each plugin extension capability by area: released or coming soon.

Status as of November 30, 2026. "Released" means available in a production release; see each capability's description for its minimum version. "Coming soon" previews capabilities that will be available in a future release; features and release dates depend on the shipped release.

* Released Available in the current release
* Coming soon Shipping in an upcoming release; the interface is final only once released

## Get and build

| Capability | Status | Description |
| - | - | - |
| [Have the Agent build an extension](https://agent.minimax.io/docs/code/agents/extensions.md) | Released | Since v3.1.18. Describe what you want with `/extension-creator`; the Agent writes the extension and previews it in the current conversation, and installs it for every conversation once you're happy with it |
| [Official plugin marketplace](https://agent.minimax.io/docs/code/agents/extensions.md) | Released | Since v3.1.18. Official plugins can contain extensions, which work in every local conversation once installed |
| [Write your own](https://agent.minimax.io/docs/extension/quickstart.md) | Released | Since v3.1.18. Generate a template, test, preview, check diagnostics, and install through the Agent's `extension` tool |
| [Automated tests](https://agent.minimax.io/docs/extension/testing.md#write-tests) | Released | Since v3.1.18. `hooks/*.test.tsx` uses `@minimax/mcode-plugin-extension/testing` to load a site, press buttons, and check results |

## Interface

| Capability | Status | Description |
| - | - | - |
| [Status band](https://agent.minimax.io/docs/extension/interface.md#above-prompt) | Released | Since v3.1.18. The strip above the message box, shared by all plugins |
| [Status band row arrangement](https://agent.minimax.io/docs/extension/interface.md#above-prompt-list) | Coming soon | Each plugin's `above-prompt` draws its own row without affecting the others; `above-prompt-list` can filter and reorder those rows across plugins |
| [Panel](https://agent.minimax.io/docs/extension/interface.md#pane) | Released | Since v3.1.18. A tab in the conversation's side panel, opened and closed by the extension |
| [Basic elements](https://agent.minimax.io/docs/extension/interface.md#elements) | Released | Since v3.1.18. `<Box>`, `<Text>`, `<Markdown>`, `<Code>`, `<Tag>`, `<Button>`, `<Input>`, `<Select>`, `<Switch>`, `<Spinner>` |
| [`<Progress>` and `<Link>`](https://agent.minimax.io/docs/extension/interface#progress) | Coming soon | A progress bar and a link, usable in the status band and in panels; links in Markdown become clickable too |
| [Colors and new props](https://agent.minimax.io/docs/extension/interface.md#colors) | Coming soon | Data colors can be hex; `<Box>`, `<Text>`, `<Code>`, and `<Input>` gain props such as `width`, `maxLines`, `wrap`, and multi-line input; `<Button>` gains `role="dismiss"`, drawn as a close control at the end of the row |
| [Backdrop and `<Svg>`](https://agent.minimax.io/docs/extension/interface#backdrop) | Coming soon | The backdrop behind the conversation, where an extension draws with `<Svg>`; `<Svg>` also works in the status band and in panels |

## Events

| Capability | Status | Description |
| - | - | - |
| [Observe events](https://agent.minimax.io/docs/extension/events.md#observe-events) | Released | Since v3.1.18. Session start, turn start and end, tool calls and results, context usage changes, and the user closing a panel |
| [`command.run`](https://agent.minimax.io/docs/extension/events#command-run) | Coming soon | Fires when the user runs a `/` command the plugin registered |

## Extension API

| Capability | Status | Description |
| - | - | - |
| [Keep state](https://agent.minimax.io/docs/extension/api.md#state) | Released | Since v3.1.18. `ctx.state` keeps per-session state, `ctx.store` keeps data across sessions |
| [Call MCP tools](https://agent.minimax.io/docs/extension/api.md#mcp-call) | Released | Since v3.1.18. `ctx.mcp.call` calls the plugin's own or configured MCP tools under the user's permission rules |
| [Message box](https://agent.minimax.io/docs/extension/api.md#prompt-fill) | Released | Since v3.1.18. Fill text into the message box, offer a grey suggestion, or read the draft; the user decides whether to send |
| [Call a model](https://agent.minimax.io/docs/extension/api.md#model-complete) | Released | Since v3.1.18. `ctx.model.complete` runs one inference |
| [Background subagents](https://agent.minimax.io/docs/extension/api.md#agent-spawn) | Released | Since v3.1.18. `ctx.agent.spawn` starts a subagent in the background, and its result goes only to this plugin |
| [Slash commands](https://agent.minimax.io/docs/extension/api.md#command) | Coming soon | `ctx.command.register` adds commands to the `/` menu in the message box; they run without going through the model |
| [Themes](https://agent.minimax.io/docs/extension/api.md#theme) | Coming soon | `ctx.theme.set` gives the conversation a backdrop and a palette |
