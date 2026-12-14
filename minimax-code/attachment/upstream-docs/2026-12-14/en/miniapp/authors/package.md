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

# Package structure and manifests

> A Mini App is a regular MiniMax Plugin with a miniapp.json declaration and two runtime payloads, one for the page and one for Node.

## Directory layout

```text theme={null}
sales-board/
├── .minimax-plugin/
│   └── plugin.json          # plugin manifest
├── package.json             # only the mcode extension is needed
├── icon.png
├── servers.mcp.json         # optional
├── skills/                  # optional
└── miniapp/
    ├── miniapp.json         # MiniApp declaration
    ├── client/              # page payload
    │   ├── index.html
    │   └── client-api.ts    # optional: type checking only
    └── node/                # Node payload
        ├── server.mjs
        └── miniapp-api.ts   # optional: type checking only
```

New packages created by `init` use this layout. The host still reads the earlier `liveboard/` format, and updating an old package doesn't require converting it.

## Plugin manifest: plugin.json

`.minimax-plugin/plugin.json` is the single source of truth for plugin identity, metadata, icon, Skills, MCP, and Apps. Mini App authoring never reinterprets or clears these fields.

```json .minimax-plugin/plugin.json theme={null}
{
  "schemaVersion": 1,
  "name": "sales-board",
  "displayName": "Sales Board",
  "version": "1.0.0",
  "description": "Shows the verified sales pipeline.",
  "author": "Your Name",
  "icon": "icon.png",
  "category": "Business",
  "exampleQueries": ["Open my sales pipeline dashboard."],
  "apps": [],
  "mcpServers": [],
  "skills": []
}
```

* `name` is a lowercase machine name of up to 80 characters that starts with a letter and may use digits and `.` `_` `-` as separators. It is the Mini App's `pluginId`.
* `version` uses SemVer. `description`, `author`, and every `exampleQueries` entry must be non-empty.
* `icon` points to a PNG, JPEG, or WebP inside the package. `init` provides a default icon.
* `apps`, `mcpServers`, and `skills` keep their ordinary plugin meaning; use empty arrays for capabilities you don't have.

## Entry declaration: package.json

```json package.json theme={null}
{
  "mcode": {
    "schemaVersion": 2,
    "miniApp": "./miniapp/miniapp.json"
  }
}
```

The root `package.json` only needs this extension. The host never reads or runs engineering metadata such as `packageManager`, lockfiles, build scripts, or dependencies.

## Mini App declaration: miniapp.json

```json miniapp/miniapp.json theme={null}
{
  "schemaVersion": 1,
  "artifacts": {
    "client": ["./miniapp/client"],
    "node": ["./miniapp/node"]
  },
  "runtime": {
    "kind": "process",
    "entry": "./miniapp/node/server.mjs",
    "lifecycle": "on-demand"
  },
  "surface": {
    "path": "/dashboard",
    "window": { "width": 960, "height": 700, "resizable": true }
  },
  "mcpEndpoints": [],
  "engines": { "mcode": ">=3.1.20" },
  "permissions": {
    "connector": ["notion"],
    "agent": ["run"]
  },
  "agentConcurrency": 4
}
```

See [miniapp.json fields](https://agent.minimax.io/docs/miniapp/reference/manifest.md) for every field. Key points:

* `artifacts.client` and `artifacts.node` are both required. They define what the host hashes, adopts, and publishes; they can be source directories rather than build output, and they may overlap.
* `runtime.entry` is the Node entry, ending in `.js`, `.mjs`, or `.cjs`, inside the Node payload. `lifecycle` is always `on-demand`: enabling or scanning a plugin never starts the service.
* `surface.path` is the page route served by the Node service.
* Every group under `permissions` is an explicit grant; leave it out and you don't get it. Declare only what the runtime needs (legacy `*Access` fields remain readable for older packages, but cannot be mixed with `permissions` in one manifest; see [Legacy compatibility and migration](https://agent.minimax.io/docs/miniapp/reference/manifest.md#legacy)).

The example requests only Connector access and Agent execution. Add `permissions.session: ["read"]` to read user sessions, `permissions.tool: ["call"]` to call host tools, or `permissions.device: ["microphone"]` to use the microphone. Combine the declarations you need. Coming soon On first use, the host prompts over the page for Agent execution, session reading, and Connector access (v3.1.24 and earlier start declared items on). Device and navigation switches start on. Users can manage every permission in plugin details.

Camera and system notifications are available since v3.1.9, declared in `permissions.device` with `"camera"` and `"notifications"`. See [Device permissions](https://agent.minimax.io/docs/miniapp/reference/manifest.md#devices) for details.

Theme, interface language, and controlled navigation are available through the page's `window.miniapp.host` from v3.1.11. Observing navigation requires `permissions.host: ["navigation.read"]`; reading theme and language or opening a destination after user interaction requires neither this permission nor `permissions.session`. See [Host navigation permission](https://agent.minimax.io/docs/miniapp/reference/manifest.md#host-access).

To open local files with specific extensions, declare optional `fileHandlers` at the top level of `miniapp.json` (from v3.1.18) and receive paths through `window.miniapp.files.subscribe`; see [Local file routing](https://agent.minimax.io/docs/miniapp/reference/manifest.md#file-handlers).

Whenever a package uses v3.1.20 names (`permissions`, `window.miniapp`, `session.*`, `context.connector`), declare `"engines": { "mcode": ">=3.1.20" }` in `miniapp/miniapp.json`. See [Versions and capability detection](https://agent.minimax.io/docs/miniapp/reference/manifest.md#compat) for version gating and `capabilities.has(name)`.

## Payload rules

* The host doesn't install dependencies or run builds. Ship something ready to run, and bundle or vendor third-party runtime dependencies into a payload directory. Prefer Node built-ins and browser APIs.
* `node_modules` is build state: it is never published and must not sit inside a declared payload.
* Use portable relative paths: no absolute paths, `..`, backslashes, or symlinks, and nothing outside the package.
* Every file in a payload except `node_modules` goes into the digest. Delete logs, caches, temporary files, and anything else you don't want published before you publish.
