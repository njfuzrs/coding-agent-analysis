---
url: https://opencode.ai/no/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 45581337e1a6c88d6b6f9ca60594767c1b54678e06536911a6f2d2dec59b7986
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) har innebygd støtte for OpenCode-leverandører med betaling etter bruk og Go.
Hermes velger riktig API for hver betalte modell og Go-modell. Chatmodeller på gratisnivået krever OpenCode. Bruker du dem fra Hermes, får du HTTP `403`.

<Callout>
  [Console CLI](/no/docs/console/harnesses#console-cli) setter opp Hermes med én kommando, inkludert arbeidsområdets policyer,
  MCP-servere, skills og instruksjoner. Kjør `npx @opencode/console setup hermes`. Trinnene nedenfor setter det opp manuelt.
</Callout>

| Leverandør     | Plan          | Nøkkelvariabel         |
| -------------- | ------------- | ---------------------- |
| `opencode-zen` | Betaling etter bruk | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## Konfigurer

Kjør modelloppsettet og velg **OpenCode Zen** for betaling etter bruk eller **OpenCode Go** for Go.

```bash
hermes model
```

Lim inn en [personlig API-nøkkel](/no/docs/console/harnesses#get-an-api-key), og velg en modell. Hermes lagrer
nøkkelen i `~/.hermes/.env` og valget i `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go krever en økt-ID i hver forespørsel. Hermes v0.21.6 og nyere sender den automatisk.</Callout>

## Modeller

Bruk modell-ID-er fra tabellen for [Console](/no/docs/console/models#endpoints) eller [Go](/no/docs/console/go#endpoints) uten prefiks.
Bytt modell i en økt med `/model`, eller velg én for en enkelt kjøring.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

Legg til [Console MCP](/no/docs/console/harnesses#console-mcp)-serveren med OAuth, og logg inn i nettleseren.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Eller legg den til i `~/.hermes/config.yaml` og kjør `/reload-mcp` i en økt.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```