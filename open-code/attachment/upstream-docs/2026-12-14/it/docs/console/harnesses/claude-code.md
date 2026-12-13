---
url: https://opencode.ai/it/docs/console/harnesses/claude-code/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 7630aee77ea9640e47b820d4f6751f82822f01003ced152ab5bc871ba2f7cff3
---
# Claude Code

Claude Code usa l'API Anthropic Messages. Configuralo per usare Console con due variabili d'ambiente e accedere a qualsiasi modello a consumo o Go,
inclusi GPT, Gemini e i modelli aperti. Console converte le richieste per i modelli che non accettano Anthropic
Messages.

<Callout>
  La [Console CLI](/it/docs/console/harnesses#console-cli) configura Claude Code con un solo comando, incluse le policy, i server MCP,
  le skill e le istruzioni dello spazio di lavoro. Esegui `npx @opencode/console setup claude-code`. I passaggi seguenti lo configurano
  a mano.
</Callout>

```bash
export ANTHROPIC_BASE_URL="https://opencode.ai/inference/anthropic"
export ANTHROPIC_AUTH_TOKEN="oc_sk_..."
claude --model claude-sonnet-5-5
```

Sostituisci `oc_sk_...` con una [chiave API personale](/it/docs/console/harnesses#get-an-api-key).

## Configurazione

Imposta le variabili in `~/.claude/settings.json` per usare Console in ogni sessione. Mappa gli alias `opus`, `sonnet` e `haiku`
sui modelli di Console, così `/model` e le attività in background li usano.

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

Claude Code aggiunge `/v1/messages` all'URL di base, quindi lascia fuori quel percorso. Esegui `/status` per
verificare che l'URL di base e il token siano attivi.

<Callout>
  Usa `ANTHROPIC_AUTH_TOKEN`, non `ANTHROPIC_API_KEY`. Se hai eseguito l'accesso a un account Claude, prima esegui `/logout`, così
   Claude Code non invia a Console le credenziali di quell'account.
</Callout>

## Go

Usa l'URL di base di Go e una chiave di uno spazio di lavoro con un abbonamento [Go](/it/docs/console/go).

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/go/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "minimax-m3",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

## Modelli

Usa qualsiasi ID di modello della tabella [Console](/it/docs/console/models#endpoints) o [Go](/it/docs/console/go#endpoints). Cambia modello in una
sessione con `/model`, oppure scegline uno per una singola esecuzione.

```bash
claude --model gpt-6.1-sol
```

## Console MCP

Aggiungi il server [Console MCP](/it/docs/console/harnesses#console-mcp) per tutti i tuoi progetti.

```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```

Esegui `/mcp` in Claude Code, seleziona `opencode-console` e accedi dal browser.