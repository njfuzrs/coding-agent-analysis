---
url: https://opencode.ai/da/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 852249e196658995581182c3c5f2b406b730aaf8ac7a218680725720f35d0ce2
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) har indbyggede OpenCode-udbydere til betaling efter forbrug og Go. Hermes vælger det rette API for hver betalt model og Go-model. Gratis chatmodeller kræver OpenCode; anmoder du om dem fra Hermes, får du HTTP `403`.

<Callout>
  [Console CLI](/da/docs/console/harnesses#console-cli) opsætter Hermes med én kommando, inklusive arbejdsområdets politikker,
  MCP-servere, skills og instruktioner. Kør `npx @opencode/console setup hermes`. Trinene nedenfor opsætter det manuelt.
</Callout>

| Udbyder        | Plan          | Nøglevariabel          |
| -------------- | ------------- | ---------------------- |
| `opencode-zen` | Betaling efter forbrug | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## Opsætning

Kør modelopsætningen, og vælg **OpenCode Zen** for betaling efter forbrug eller **OpenCode Go** for Go.

```bash
hermes model
```

Indsæt en [personlig API-nøgle](/da/docs/console/harnesses#get-an-api-key), og vælg derefter en model. Hermes gemmer
nøglen i `~/.hermes/.env` og valget i `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go kræver et sessions-ID ved hver anmodning. Hermes v0.21.6 og nyere sender det automatisk.</Callout>

## Modeller

Brug model-ID'er fra tabellen for [Console](/da/docs/console/models#endpoints) eller [Go](/da/docs/console/go#endpoints) uden præfiks.
Skift model i en session med `/model`, eller vælg en til en enkelt kørsel.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

Tilføj [Console MCP](/da/docs/console/harnesses#console-mcp)-serveren med OAuth, og log derefter ind i browseren.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Du kan også tilføje den i `~/.hermes/config.yaml` og køre `/reload-mcp` i en session.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```