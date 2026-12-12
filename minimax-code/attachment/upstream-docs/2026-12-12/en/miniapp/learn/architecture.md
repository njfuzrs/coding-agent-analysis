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

# Architecture overview

> What a Mini App is made of, how its parts talk to each other, and one full call from start to finish.

## Scope

* **Package format:** a regular MiniMax Plugin package plus a `miniapp.json` declaration; see [Package and manifests](https://agent.minimax.io/docs/miniapp/authors/package.md).
* **Host runtime:** the part of the MiniMax Code desktop app that publishes, starts, authenticates, and cleans up Mini Apps; see [Running and updating](https://agent.minimax.io/docs/miniapp/host/lifecycle.md).
* **Host APIs:** `start(context)`, `context.agent`, `context.session`, `context.connector`, and `context.tool` on the Node side, and `window.miniapp` on the page; `capabilities.has(name)` detects per-surface host interface support.
* **Creator Skill**: /miniapp-creator, which guides the Agent through verifying data, writing, publishing, and checking an app; see [Build with the Agent](https://agent.minimax.io/docs/miniapp/authors/quickstart.md).

> [!NOTE]
>
> Mini Apps define only the runtime environment and the host APIs. The plugin decides which tech stack the page uses and how business data is stored, and the host doesn't isolate the plugin at the operating-system level; see [Security model](https://agent.minimax.io/docs/miniapp/host/security.md).

## Core concepts

### Participants

* **The host:** the MiniMax Code desktop app. It validates and publishes the package, starts the Node process, assigns the port, issues the credential, shows the page in the session panel, and grants Agent and Connector capabilities as declared in the manifest.
* **The Mini App page:** a web page running in the host's built-in browser, shown in a session panel tab or popped out into its own window. Business data goes through its Node service, while host capabilities use the injected page APIs.
* **The Mini App Node service:** the plugin's backend. Each plugin has one process listening on a local port assigned by the host, and it owns business logic, data, and managed MCP tools. Even a single HTML page is served by it.
* **The Agent:** the Agent in a session calls the Mini App's tools through the host MCP client, and the Mini App can start Agent sessions of its own through the Agent API.

![Mini App architecture](https://mintcdn.com/agent-en/QpsXzP9upHoVqnKr/images/miniapp/architecture-en.svg?fit=max\&auto=format\&n=QpsXzP9upHoVqnKr\&q=85\&s=55d27477f57f77123bb81e725514a07c)

The page, the Agent, and host services talk to the Mini App's Node process over a local port or IPC; the host manages credentials.

**For example:** when you `@`-mention the Stocks Mini App in a session, the host starts a Node process for it and opens its page in the panel. When you open it later in another session, the host doesn't start another process; both pages talk to the same service and the same data. See [Mini Apps and sessions](https://agent.minimax.io/docs/miniapp/sessions.md).

### Layers

* **Presentation (the page):** HTML, CSS, and JavaScript for filters, tables, charts, and interaction. The page holds no credentials.
* **Application (the Node service):** data aggregation, business rules, and persistence. Page APIs and Agent tools reuse the same business services, so people and the Agent change the same data.
* **Capabilities:** the Agent and Session APIs, Connector, [unified tool entry](https://agent.minimax.io/docs/miniapp/authors/data.md#tools), and managed MCP access provided by the host, plus the CLIs, HTTP APIs, and local files the plugin reaches on its own.

Host management spans all three layers: it decides when the process runs, who can reach the port, and which capabilities are available, while business logic always belongs to the plugin.

### How the parts communicate

| From → to | Channel | How identity is checked |
| - | - | - |
| Page → Node service | Local HTTP with relative or same-origin URLs | The host main process checks the page's real origin and adds the run credential |
| Session Agent → Node service | Managed MCP (Streamable HTTP) | The host MCP client keeps the credential in request headers, never in config |
| Node service → host | IPC: `context.agent`, `context.session`, `context.connector`, `context.tool` | The host checks process identity, manifest declarations, and current permissions |
| Page → host | `window.miniapp`, injected by preload | Checked against the real page Electron reports, never against what the page claims |
| Node service → outside | Started by the plugin: CLIs, HTTP APIs, files | Handled by the plugin; the host adds no extra gate |

### Lifecycle

Mini Apps start on demand: enabling a plugin doesn't start it; selecting it with `@`, opening its page, publishing, or restarting does. Each plugin has one process at a time. From v3.1.11, the host sets a limit of 3–10 concurrent Mini App services from the device's total memory. Background pages and services can be put to sleep and reload when restored, so business data needs to be saved promptly.

Marketplace updates can keep the running version until applied; switching stops the old process before starting the new one. Install failures can roll back, but a failed startup after the old process stops does not restore it. See [Running and updating](https://agent.minimax.io/docs/miniapp/host/lifecycle.md).

## Example: one full call

Take a weekly risk dashboard: the user clicks a button on the page, the Node service asks the Agent to summarize the risks, the Agent calls back into this Mini App's own tool to read the data, and the result returns to the page.

![One full call](https://mintcdn.com/agent-en/2Cfj6wZq_L-8Rcg8/images/miniapp/call-flow-en.svg?fit=max\&auto=format\&n=2Cfj6wZq_L-8Rcg8\&q=85\&s=a4ae3104d4e50490cb8cfa559d9fbdb6)

The page hands the task to its Node service, Node hands it to the Agent, and the Agent calls back into this Mini App's own tools.

**1. Declare capabilities**

The dashboard needs two host capabilities: a managed MCP server for the Agent, and permission to start Agent sessions. Both are declared in `miniapp.json`:

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "runtime": { "kind": "process", "entry": "./miniapp/node/server.mjs" },
  "surface": { "path": "/risks" },
  "mcpEndpoints": [{ "server": "risk-board", "path": "/mcp/risk-board" }],
  "permissions": {
    "agent": ["run"]
  }
}
```

At publish time, the host connects the declared MCP endpoint. The manifest also lets the plugin request Agent execution through `context.agent`. Calls to capabilities the manifest leaves out of `permissions` reject with `NOT_PERMITTED`.

**2. Start and become ready**

The Node entry starts an HTTP server on the port the host assigned, serving the page, the business APIs, and `/mcp/risk-board`. After `start` returns, the host runs an authenticated probe and marks the service ready only when it passes.

```javascript miniapp/node/server.mjs (excerpt) theme={null}
export async function start(context) {
  const server = createServer((req, res) => route(context, req, res));
  await listen(server, context.listen.host, context.listen.port);
  return { dispose: () => close(server) };
}
```

**3. The page sends a request**

The user clicks "Weekly risks". The page calls only its own Node service with a relative URL; the host adds the credential as the request leaves the page, and page code never sees it.

```javascript miniapp/client/app.js theme={null}
summarizeButton.onclick = async () => {
  const res = await fetch('/api/weekly-risks', { method: 'POST' });
  if (!res.ok) showError(await res.text());
};
```

**4. The Node service hands the task to the Agent**

The request handler calls `context.agent.run`. Coming soon If `agent:run` is still undecided on first use, the host asks over the open page with **Allow this time**, **Always allow**, or **Deny**. Once allowed, the host creates an Agent session that only this Mini App can continue. The session stays out of the session list.

```javascript miniapp/node/server.mjs (excerpt) theme={null}
async function handleWeeklyRisks(context, res) {
  const result = await context.agent.run({
    text: 'Call list_risks to read this week\'s risks, summarize them by impact, and list what needs my confirmation.',
  });
  if (result.status !== 'finished') return sendJson(res, 502, { error: result.status });
  await saveSummary(context.dataDir, result.text);
  broadcast({ type: 'summary.updated' }); // push to every open page
  sendJson(res, 200, { sessionId: result.sessionId });
}
```

This call passes no `onEvent`. If a tool call in the turn needs approval and nobody can answer it, the host denies it right away and tells the model why, so the task never hangs; see [Approvals and questionnaires](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-interaction).

**5. The Agent calls the Mini App's tool**

The Agent in that session keeps its full capabilities, including this Mini App's own MCP tools. When it calls `list_risks`, the host forwards the request to the same Node service with the run credential:

```json POST /mcp/risk-board theme={null}
{
  "jsonrpc": "2.0",
  "id": 7,
  "method": "tools/call",
  "params": {
    "name": "list_risks",
    "arguments": { "week": "2026-W42" }
  }
}
```

The Node service reads the risk list from `dataDir` and returns it as the tool result. The page API and this tool call share the same business logic.

**6. The result returns to the page**

When the turn ends, `run()` resolves with the summary. Node writes the result to `dataDir` first and then notifies the page over SSE; if the push fails, the page simply reads again after reconnecting. If the user wants to see how the Agent worked, the page can call `window.miniapp.agent.open(sessionId)` to show the session in the chat panel.
