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

# Two-way collaboration with the Agent

> The Agent can call a Mini App's tools, and a Mini App can hand work to the Agent. A person confirms at every key point.

## Three channels

| Direction | Mechanism | Who confirms |
| - | - | - |
| Agent → Mini App | [Managed MCP](https://agent.minimax.io/docs/miniapp/authors/agent.md#mcp): the Mini App's Node service acts as an MCP server and exposes tools to the Agent | The Agent's existing tool permissions |
| Mini App → message input | [host.composer.append](https://agent.minimax.io/docs/miniapp/authors/client-api.md#append): appends page content to the message input | Host confirmation dialog; the user sends it |
| Mini App → Agent session | [Agent API](https://agent.minimax.io/docs/miniapp/authors/agent.md#agent-api): starts Agent turns from the page or Node | Tool approvals and questionnaires are rendered by the Mini App or handed to the host sidebar |

## Let the Agent call your Mini App: managed MCP

Each MCP server uses exactly one lifecycle:

* **Ordinary plugin MCP:** runs independently (for example over stdio) without the Mini App's Node service. Don't list it in `mcpEndpoints`.
* **Mini App-managed MCP:** implemented by the Mini App's Node service and available only while it runs. Use it when tools should share business state with the page.

For managed MCP, first declare a Streamable HTTP server in the plugin's `*.mcp.json`, using this fixed placeholder `url` that the host rewrites after publishing:

```json servers.mcp.json theme={null}
{
  "schemaVersion": 1,
  "mcpServers": {
    "board-summary": {
      "type": "streamable-http",
      "url": "http://127.0.0.1:9/mcp/board-summary",
      "headers": {},
      "description": "Summarizes the current board data.",
      "timeout": 30000
    }
  }
}
```

Then mount it on a Node service path in `miniapp.json`, and reference `servers.mcp.json` from `mcpServers` in `plugin.json`:

```json miniapp/miniapp.json theme={null}
{
  "mcpEndpoints": [
    { "server": "board-summary", "path": "/mcp/board-summary" }
  ]
}
```

* Before `start` returns, the Node entry must implement Streamable HTTP MCP at that path on `context.listen`. The host rewrites only this server's address; tool discovery, ordering, calls, and errors stay with the plugin MCP runtime.
* When the user sends a message that references the Mini App, the host starts the service, connects MCP, and confirms the tools are available before calling the model. If a required managed MCP is unavailable, the request fails instead of letting the model continue without its tools.
* Keep `tools/list` light: return tool definitions only, without importing data, scanning documents, or calling remote services. Put business initialization in the tool calls that need it.
* A broken MCP handler doesn't affect the page, but the Agent can't use those tools until you fix it and publish again.

## Hand off to the message input

Use this when you prepare context and let the user decide whether to send it; see [host.composer.append](https://agent.minimax.io/docs/miniapp/authors/client-api.md#append). If the Agent should change tables, cards, or other business objects, give it MCP tools and use stable business IDs in requests and tools. Users can edit or delete the text in the input, so it can't serve as a correlation ID between a request and a turn.

## Agent and Session APIs

A Mini App can start Agent turns directly from the page (`window.miniapp.agent`) or from Node (`context.agent`). The Agent keeps its full capabilities: files, shell, Skills, and MCP, including this Mini App's own MCP. Reading and observing the user's chat sessions uses the separate `window.miniapp.session` and `context.session` namespaces.

See [Agent and Session API reference](https://agent.minimax.io/docs/miniapp/reference/agent-api.md) for full signatures, model and questionnaire types, session fields, and event structures, and [Error reference](https://agent.minimax.io/docs/miniapp/reference/errors.md#agent) for error handling.

### Enable it

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "agent": ["run"]
  },
  "agentConcurrency": 4
}
```

* Without the corresponding `permissions` group, access is denied. Declare `permissions.agent: ["run"]` to request running and managing owned turns (permission `agent:run`), `permissions.session: ["read"]` to request reading and observing user conversations (permission `session:read`), or both. Neither permission grants the other.
* `agentConcurrency` is optional, from 1 to 32, default 4: how many turns this Mini App runs at once. Extra calls wait in order, in a queue up to four times the concurrency. Each session runs one turn at a time.
* Manifest grants take effect with the process: changing `permissions` and publishing again restarts the service.
* Coming soon `agent:run` and `session:read` start undecided, and the host saves each signed-in account's choices (in v3.1.24 and earlier, declared permissions start on without a first-use prompt). On the first call that needs a choice, the host asks over the open Mini App page with **Allow this time**, **Always allow**, or **Deny**. The call waits automatically, and the wait doesn't count toward request timeouts. `models()`, `list()`, `reply()`, and page `session.get()` outside a chat tab proceed without waiting.
* Users can change permissions any time in plugin details without a restart. Switching off or denying access ends dispatched turns with `status: 'aborted'`, rejects queued or undelivered calls with `PERMISSION_DENIED`, and ends affected observers. Coming soon With three-state grants, **Ask next time** leaves active work alone, and switching accounts ends observers, cancels queued calls, and aborts dispatched turns.

> [!NOTE]
>
> The namespaces stay available. At the call site, handle `NOT_PERMITTED` for a missing manifest declaration and `PERMISSION_DENIED` when access is off or denied. Tell users they can change it in plugin details. Coming soon `APPROVAL_REQUIRED` means the grant is undecided and the host couldn't ask, so it didn't dispatch the call; call again while a page is open, and never retry in a loop.

### Who owns a session

| | Page-initiated | Node-initiated |
| - | - | - |
| Agent | The agent of the chat the Mini App is open in | The primary agent; list others with `agent.list()` and choose one at creation |
| Working directory | That chat's project directory; without one, this Mini App's own Agent directory | This Mini App's own Agent directory |
| Model | Inherits the model and thinking level of the chat it was created from | The runtime default model |

These sessions don't appear in the user's conversation list. Each Mini App can continue only sessions it created, and a continued session keeps its agent and directory. Declaring `permissions.session: ["read"]` separately lets it read and observe user conversations, but does not let it continue them. `agent.run` and `agent.answer` can pass `model` to switch models; it must be a model the user can see in `agent.models()`. See [Mini Apps and sessions](https://agent.minimax.io/docs/miniapp/sessions.md#agent-sessions) for how these sessions relate to chats.

### Methods

| Method | Page | Node | Purpose |
| - | - | - | - |
| `agent.run({ text, sessionId?, model?, agent?, whenBusy? })` | ✓ | ✓ | Runs one turn and resolves with `{ sessionId, turnId?, model?, status, text?, error?, pendingQuestion? }`; `status` is `finished`, `error`, `aborted`, or `steered` for a busy-session follow-up |
| `agent.reply({ sessionId, requestId, decision })` | ✓ | ✓ | Decides a tool approval; `decision` is `allowOnce` or `deny` |
| `agent.answer(...)` | ✓ | ✓ | Answers a paused questionnaire and observes the continuation turn. The page identifies the questionnaire with `questionId`; Node uses `requestId` |
| `agent.cancel(requestId)` | ✓ | — | Cancels a page-initiated run or observer; Node cancels with `signal` |
| `agent.open(sessionId)` | ✓ | — | Opens the session in the host chat sidebar so the user can interact there |
| `agent.models()` / `agent.list()` | ✓ | ✓ | Lists available models and the user's configured agents |
| `agent.create({ agent? })` | ✓ | ✓ | Creates a session without running it and returns `{ sessionId }` |
| `session.list()` / `session.get(sessionId?)` | ✓ | ✓ | Lists recent user conversations or reads a session's details (ID required in Node); accessing user conversations requires `permissions.session: ["read"]` (see [below](#agent-read) for owned-session and unhosted no-argument `session.get()` exceptions) |
| `session.observe({ all: true })` / `session.observe({ sessionId })` | ✓ | ✓ | Observes session progress continuously; pass `onEvent` in the second argument to receive events; `all: true` and user conversations require `permissions.session: ["read"]` (owned sessions also accept `permissions.agent: ["run"]`) |

### Follow up while a session is busy

From MiniMax Code v3.1.15, pass `whenBusy` together with `sessionId` when continuing a session:

```javascript theme={null}
const result = await agent.run({ sessionId, text, whenBusy: 'queue' });
```

* `queue`: the message runs as its own turn after the current turn finishes and returns that turn's result.
* `steer`: hands the message to the running turn to adjust its work. Once read, the follow-up resolves with `status: 'steered'` and no separate `text`; the original turn's call receives the reply. If that turn finishes before reading the message, the message runs as the next turn instead.
* On an idle session, both start a turn immediately. Without `whenBusy`, a busy session rejects with `error.code === 'BUSY'` on both surfaces.
* After the user stops a session, its existing queue may pause and follow-ups wait for the user to resume it. Waiting keeps a run slot; cancel the call to give it up. A steered message already handed to the running turn cannot be withdrawn.

### Read and observe user conversations

```json miniapp/miniapp.json theme={null}
{
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "session": ["read"]
  }
}
```

`permissions.session: ["read"]` exposes user conversations and their final replies. Declare it only when the product needs that content; it does not grant permission to run turns.

* `session.list()` returns `{ sessions }`, with up to 50 recently updated user conversations. Mini App, scheduled, and sub-Agent sessions are excluded.
* `session.get(sessionId)` returns the conversation's state, project directory, model, and latest assistant reply when available. Inside a chat tab, `session.get()` without an ID reads the session that opened the page. The host checks who owns that session. User conversations require `session:read`, and sessions owned by the Mini App accept either `agent:run` or `session:read`. Outside a chat tab, the call never waits. It resolves `undefined` if the manifest declares `agent:run` or `session:read` and the user hasn't denied that grant. Otherwise it rejects with `NOT_PERMITTED` or `PERMISSION_DENIED`. Node has no current chat and requires an explicit ID.
* `session.observe({ all: true }, { onEvent })` receives `turn.started`, the final reply in `message.committed`, and `turn.finished` from every user conversation. Passing `sessionId` observes that conversation's progress instead. Observers never receive approvals or questionnaires.
* Each Mini App can have up to four subscriptions, none of which starts a run or takes a run slot. On the page, pass a `requestId` to `observe` and use `agent.cancel(requestId)` to end the subscription. In Node, use `signal` in the second argument. Affected subscriptions also end normally when the page closes or the service stops. Switching off or denying `session:read` ends subscriptions, and switching off or denying `agent:run` also ends them unless `session:read` is declared and currently allowed. Coming soon Changing the signed-in account also ends affected subscriptions normally, while **Ask next time** leaves observers running.
* Reading or observing this Mini App's own sessions can also be authorized by `permissions.agent: ["run"]`. Other Mini Apps' sessions and sub-Agent sessions cannot be read.

Check host support with `capabilities?.has('session.observe')` and `capabilities?.has('session.list')` before calling. Support does not mean the manifest declared the permission or the user still allows it.

### Approvals and questionnaires

![Who can answer an approval](https://mintcdn.com/agent-en/mM6ovYl9sr4HdU6x/images/miniapp/approvals-en.svg?fit=max\&auto=format\&n=mM6ovYl9sr4HdU6x\&q=85\&s=934915e2d1442ab4a3bda5a89910c664)

The host lets an approval wait only when someone can answer it; otherwise it is denied right away.

* `permission.requested` → `agent.reply`: a tool call waits for approval. Only "allow once" and "deny" exist; there is no "always allow", because a Mini App never writes the user's global permission rules.
* `question.requested` → `agent.answer`: the turn paused on a questionnaire (`ask_user`, a feature enable, or a Plan review). Call `answer` after the paused `run` returns.
* An approval waits only while someone can answer it: the call passed `onEvent`, or a page has the session open in the sidebar through `open`. Otherwise it is denied, and the model is told that nobody can approve it and to continue without the tool.
* There is no timeout. A waiting call is released by cancellation, process exit, or republishing.
* When the Agent delegates to a child session, the child's approvals also arrive through `onEvent`, with the child's own `sessionId`. Don't filter events by the root turn, or the call waits forever.

### Page example

```javascript theme={null}
const agent = window.miniapp?.agent;
if (agent) {
  const result = await agent.run(
    { text: 'Summarize this week\'s risks for the current filters and list what needs my confirmation.' },
    {
      onEvent(event) {
        if (event.type === 'text.delta') output.textContent += event.text;
        if (event.type === 'permission.requested') {
          // Render an approval card on the page; after the user decides, call:
          // agent.reply({ sessionId: event.sessionId, requestId: event.requestId, decision: 'allowOnce' })
          renderApproval(event);
        }
      },
    },
  );
  if (result.pendingQuestion) renderQuestionnaire(result.pendingQuestion.request);
  openInChatButton.onclick = () => agent.open(result.sessionId);
}
```

### Node example

```typescript theme={null}
import type {
  MiniAppAgentClient,
  MiniAppAgentQuestionAnswer,
  MiniAppAgentQuestionnaire,
  MiniAppAgentRunEvent,
} from './miniapp-api.js';

// Your own UI round trips, for example an SSE push to the page and a POST back.
declare function askUser(request: MiniAppAgentQuestionnaire): Promise<MiniAppAgentQuestionAnswer[]>;
declare function confirmTool(toolName: string, reason: string): Promise<boolean>;

async function runWithQuestions(agent: MiniAppAgentClient, text: string) {
  const onEvent = (event: MiniAppAgentRunEvent) => {
    if (event.type !== 'permission.requested') return;
    // The run waits for this decision; the event names the session even on its first run.
    void confirmTool(event.toolName, event.reason)
      .then((allowed) =>
        agent.reply({
          sessionId: event.sessionId,
          requestId: event.requestId,
          decision: allowed ? 'allowOnce' : 'deny',
        }),
      )
      .catch(() => {}); // REQUEST_NOT_FOUND: the run was cancelled meanwhile.
  };
  let result = await agent.run({ text }, { onEvent });
  // Answer only after the run resolves: until then it holds the session's single-run slot.
  while (result.pendingQuestion) {
    const answers = await askUser(result.pendingQuestion.request);
    result = await agent.answer(
      { sessionId: result.sessionId, requestId: result.pendingQuestion.requestId, answers },
      { onEvent },
    );
  }
  return result;
}
```

Call `context.agent` from a request handler, never in `start`. A service restart cancels turns in flight.

### Events

The table summarizes common events. See [Agent event reference](https://agent.minimax.io/docs/miniapp/reference/agent-api.md#events) for complete fields, busy-session follow-up events, and the difference between run and observation events.

| Event | Meaning |
| - | - |
| `run.queued` | All run slots are taken and the call is waiting; `position` is its place in line |
| `turn.started` | The turn began; carries the `model` it was dispatched with |
| `text.delta` | The next piece of the streamed reply |
| `message.committed` | One complete assistant message; a turn can have several |
| `tool.started` / `tool.finished` | A tool was called / returned; `ok` is `false` on failure |
| `permission.requested` | A tool waits for approval; carries `requestId`, `reason`, and optional `toolInput` |
| `question.requested` | The turn paused on a questionnaire; sent just before `turn.finished` |
| `turn.finished` | Last for a turn; carries the same `status`, `text`, and `error` as the result; a follow-up that resolves as `steered` does not emit its own event |

Ignore event types you don't recognize; more may be added.

## Design guidance

* Put the task, data scope, required interaction, success criteria, and stop conditions in `text`. Page labels, form state, and the host chat's context aren't carried over automatically.
* `deny` rejects only that one tool request; it doesn't put the file off-limits from then on. Enforce boundaries that must hold across calls with host permissions or Hook rules.
* A root turn's `finished` status doesn't mean background child tasks are done. If you need a child's result, use foreground delegation in the business request.
* Page `RESULT_UNKNOWN` and Node `AGENT_OUTCOME_UNKNOWN` mean the turn may already have run. Reconcile the session state first; don't retry automatically.
