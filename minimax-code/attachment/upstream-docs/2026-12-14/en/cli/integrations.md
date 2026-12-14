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

# ACP integration

> Connect MiniMax Code CLI to editors and Agent hosts that support Agent Client Protocol.

`mcode acp` runs MiniMax Code as an Agent Client Protocol server for editors and Agent hosts that support ACP.

## ACP

### Start the server

```bash theme={null}
mcode acp
```

ACP communicates over stdin/stdout. stdout is reserved for protocol messages; logs and diagnostics go to stderr. Do not write natural language directly to the process or mix wrapper logs into stdout.

To switch the account and config directory, pass `mcode acp --profile <name>` or set the `MINIMAX_PROFILE` environment variable; `--profile` takes precedence over `MINIMAX_PROFILE`, both sit below the data directory variable, and `--profile default` maps to the default data directory. In an editor config you can write `"args": ["acp", "--profile", "work"]`.

### Editor configuration

An editor that supports custom Agent servers can use this pattern:

```json theme={null}
{
  "agent_servers": {
    "minimax-code": {
      "type": "custom",
      "command": "mcode",
      "args": ["acp"],
      "env": {}
    }
  }
}
```

If the editor cannot find `mcode`, set `command` to the absolute executable path and restart the editor to refresh `PATH`.

### ACP capabilities and boundaries

The ACP host can receive:

* Agent replies, reasoning, and tool status;
* file locations and diffs;
* permission prompts and questions;
* cancellation;
* model and Plan controls;
* side questions (`/btw`, protocol method `mcode/session/btw`): a hidden side session answers concurrently from the main conversation's latest committed boundary, including while a turn is running, without writing into the main history;
* a context window control (`contextWindow`) with usage display.

The exact UI and controls depend on the ACP client. Manage authentication with `mcode login` or `mcode acp login --region <region>`.

## When should I use ACP?

| Need | Recommended entry point |
| - | - |
| Show Agent replies, diffs, and permission prompts in an editor | ACP |
| Let the host handle questions, cancellation, and model controls | ACP |
| Complete one task in a terminal | `mcode` or `mcode exec` |
