---
url: https://opencode.ai/it/docs/console/harnesses/pi/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: bd0d59eac97da823625175979d828155c5024d12a441b8ab4d6eaa673dc185b1
---
# Pi

[Pi](https://pi.dev) include i provider OpenCode per il consumo e Go. Sceglie l'API giusta per ogni modello a consumo o Go.
I modelli di chat del piano Free richiedono OpenCode: da Pi, le richieste a questi modelli restituiscono HTTP `403`.

<Callout>
  La [Console CLI](/it/docs/console/harnesses#console-cli) configura Pi con un solo comando, incluse le policy, i server MCP,
  le skill e le istruzioni dello spazio di lavoro. Esegui `npx @opencode/console setup pi`. I passaggi seguenti lo configurano a mano.
</Callout>

| Provider      | Piano     |
| ------------- | --------- |
| `opencode`    | A consumo |
| `opencode-go` | Go        |

## Configurazione

Entrambi i provider leggono la chiave da `OPENCODE_API_KEY`. Crea una [chiave API personale](/it/docs/console/harnesses#get-an-api-key).

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

Puoi anche eseguire `/login` in Pi e selezionare il provider. Pi memorizza la chiave in `~/.pi/agent/auth.json`.

```text
/login opencode
```

## Go

Usa il provider `opencode-go` con una chiave di uno spazio di lavoro con un abbonamento [Go](/it/docs/console/go).

```bash
pi --model opencode-go/kimi-k3
```

## Modelli

Seleziona un modello come `<provider>/<model-id>`, usando gli ID della tabella [Console](/it/docs/console/models#endpoints) o
[Go](/it/docs/console/go#endpoints). Elenca i modelli che Pi conosce con `--list-models`.

```bash
pi --list-models opencode-go
```

Imposta un valore predefinito in `~/.pi/agent/settings.json`, oppure premi `Ctrl+S` nel selettore `/model`.

```json title="~/.pi/agent/settings.json"
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```

Esegui `pi update --models` quando un nuovo modello di Console non compare ancora.

## Console MCP

Pi supporta MCP dalla versione v0.99.0. Aggiungi il server [Console MCP](/it/docs/console/harnesses#console-mcp), poi accedi dal
browser.

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```