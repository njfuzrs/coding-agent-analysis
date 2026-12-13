---
url: https://opencode.ai/da/docs/console/harnesses/pi/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 1955ed61cf3a567ca4720cb76da1672f29b2d469c4edaeb71aacb3d30f9ce6b1
---
# Pi

[Pi](https://pi.dev) har indbyggede OpenCode-udbydere til betaling efter forbrug og Go. Pi vælger det rette API for hver betalt model og Go-model. Gratis chatmodeller kræver OpenCode; anmoder du om dem fra Pi, får du HTTP `403`.

<Callout>
  [Console CLI](/da/docs/console/harnesses#console-cli) opsætter Pi med én kommando, inklusive arbejdsområdets politikker, MCP-servere,
  skills og instruktioner. Kør `npx @opencode/console setup pi`. Trinene nedenfor opsætter det manuelt.
</Callout>

| Udbyder      | Plan          |
| ------------ | ------------- |
| `opencode`   | Betaling efter forbrug |
| `opencode-go` | Go            |

## Opsætning

Begge udbydere læser nøglen fra `OPENCODE_API_KEY`. Opret en [personlig API-nøgle](/da/docs/console/harnesses#get-an-api-key).

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

Du kan også køre `/login` i Pi og vælge udbyderen. Pi gemmer nøglen i `~/.pi/agent/auth.json`.

```text
/login opencode
```

## Go

Brug udbyderen `opencode-go` med en nøgle fra et arbejdsområde med et [Go](/da/docs/console/go)-abonnement.

```bash
pi --model opencode-go/kimi-k3
```

## Modeller

Vælg en model som `<provider>/<model-id>` med ID'er fra tabellen for [Console](/da/docs/console/models#endpoints) eller
[Go](/da/docs/console/go#endpoints). Vis de modeller, Pi kender, med `--list-models`.

```bash
pi --list-models opencode-go
```

Angiv en standardmodel i `~/.pi/agent/settings.json`, eller tryk på `Ctrl+S` i modelvælgeren `/model`.

```json title="~/.pi/agent/settings.json"
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```

Kør `pi update --models`, når en ny Console-model endnu ikke vises.

## Console MCP

Pi v0.99.0 og nyere understøtter MCP. Tilføj [Console MCP](/da/docs/console/harnesses#console-mcp)-serveren, og log derefter ind i
browseren.

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```