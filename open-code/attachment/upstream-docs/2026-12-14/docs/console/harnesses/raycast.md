---
url: https://opencode.ai/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: eec370ff4482f7e2dd8d7a734a918d8caa1c567d535c79ca8d7fc115acc24025
---
# Raycast

Use Console and Go models in Raycast AI Chat, Quick AI, and AI Commands through the
[OpenCode extension](https://www.raycast.com/vimtor/opencode). Models provided by extensions require
[Raycast Pro](https://www.raycast.com/pro).

## Configure

The extension loads the models enabled in your workspace and bills them to it. Choose paid or Go models;
free-tier chat models require OpenCode and return HTTP `403` from Raycast.

1. Install the extension from the Raycast Store.
2. Create a [personal API key](/console/harnesses#get-an-api-key) and paste it into the extension's **API Key** preference.
3. Allow the extension to provide models in the Raycast model picker.

Run **Refresh Models** after enabling or disabling models in the Console.

```text
Refresh Models
```

## Go

Use a key from a workspace with a [Go](/console/go) subscription. The extension then lists the Go models in the model
picker.

## Console MCP

Add the [Console MCP](/console/harnesses#console-mcp) server with the **Install MCP Server** command.

| Field      | Value                             |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth Type | Dynamic                           |

Raycast asks you to sign in the first time it uses the server.