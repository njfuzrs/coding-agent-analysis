---
url: https://opencode.ai/it/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: b142280b53914466ccb715ebbd532a20f91e11273ffcf119f5fca928c7987005
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) include i provider OpenCode per l'utilizzo a consumo e per Go. Sceglie l'API
adatta a ogni modello a consumo o Go. I modelli di chat del piano Free richiedono OpenCode: da Hermes, le richieste a questi modelli restituiscono HTTP `403`.

<Callout>
  La [Console CLI](/it/docs/console/harnesses#console-cli) configura Hermes con un solo comando, incluse le policy, i server MCP,
  le skill e le istruzioni dello spazio di lavoro. Esegui `npx @opencode/console setup hermes`. I passaggi seguenti lo configurano a mano.
</Callout>

| Provider       | Piano     | Variabile della chiave |
| -------------- | --------- | ---------------------- |
| `opencode-zen` | A consumo | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go        | `OPENCODE_GO_API_KEY`  |

## Configurazione

Esegui la configurazione del modello e seleziona **OpenCode Zen** per il consumo o **OpenCode Go** per Go.

```bash
hermes model
```

Incolla una [chiave API personale](/it/docs/console/harnesses#get-an-api-key), poi scegli un modello. Hermes salva la
chiave in `~/.hermes/.env` e la selezione in `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go richiede un ID di sessione per ogni richiesta. Da Hermes v0.21.6, l'ID viene inviato automaticamente.</Callout>

## Modelli

Usa gli ID dei modelli della tabella [Console](/it/docs/console/models#endpoints) o [Go](/it/docs/console/go#endpoints) senza prefisso.
Cambia modello in una sessione con `/model`, oppure scegline uno per una singola esecuzione.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

Aggiungi il server [Console MCP](/it/docs/console/harnesses#console-mcp) con OAuth, poi accedi dal browser.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Oppure aggiungilo a `~/.hermes/config.yaml` ed esegui `/reload-mcp` in una sessione.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```