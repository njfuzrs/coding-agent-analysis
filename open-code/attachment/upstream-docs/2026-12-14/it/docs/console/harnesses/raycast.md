---
url: https://opencode.ai/it/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 784335e21279f2c5c2fc65f74a8cacacf008a8ad93eada46591b96412a3edab4
---
# Raycast

Usa i modelli di Console e Go in Raycast AI Chat, Quick AI e AI Commands tramite
l'[estensione OpenCode](https://www.raycast.com/vimtor/opencode). I modelli forniti dalle estensioni richiedono
[Raycast Pro](https://www.raycast.com/pro).

## Configurazione

L'estensione carica i modelli abilitati nel tuo spazio di lavoro e addebita l'utilizzo a quello spazio di lavoro. Scegli modelli a consumo o Go:
i modelli di chat del piano Free richiedono OpenCode e le richieste effettuate da Raycast restituiscono HTTP `403`.

1. Installa l'estensione dal Raycast Store.
2. Crea una [chiave API personale](/it/docs/console/harnesses#get-an-api-key) e incollala nella preferenza **API Key** dell'estensione.
3. Consenti all'estensione di fornire modelli nel selettore di modelli di Raycast.

Esegui **Refresh Models** dopo aver abilitato o disabilitato modelli in Console.

```text
Refresh Models
```

## Go

Usa una chiave di uno spazio di lavoro con un abbonamento [Go](/it/docs/console/go). L'estensione elenca poi i modelli Go nel
selettore di modelli.

## Console MCP

Aggiungi il server [Console MCP](/it/docs/console/harnesses#console-mcp) con il comando **Install MCP Server**.

| Campo      | Valore                            |
| ---------- | --------------------------------- |
| Trasporto  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| Tipo OAuth | Dinamico                          |

Raycast ti chiede di accedere la prima volta che usa il server.