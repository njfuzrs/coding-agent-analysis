---
url: https://opencode.ai/no/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 47e25260331078453357ab31f8c88db149a98363b89925931ca028c1dbc72312
---
# Raycast

Bruk Console- og Go-modeller i Raycast AI Chat, Quick AI og AI Commands gjennom
[OpenCode-utvidelsen](https://www.raycast.com/vimtor/opencode). Modeller fra utvidelser krever
[Raycast Pro](https://www.raycast.com/pro).

## Konfigurer

Utvidelsen henter modellene som er aktivert i arbeidsområdet ditt. Bruken belastes arbeidsområdet. Velg betalte modeller eller Go-modeller.
Chatmodeller på gratisnivået krever OpenCode. Bruker du dem fra Raycast, får du HTTP `403`.

1. Installer utvidelsen fra Raycast Store.
2. Opprett en [personlig API-nøkkel](/no/docs/console/harnesses#get-an-api-key) og lim den inn i utvidelsens **API Key**-innstilling.
3. Tillat at utvidelsen tilbyr modeller i Raycast-modellvelgeren.

Kjør **Refresh Models** etter at du har aktivert eller deaktivert modeller i Console.

```text
Refresh Models
```

## Go

Bruk en nøkkel fra et arbeidsområde med [Go](/no/docs/console/go)-abonnement. Utvidelsen viser da Go-modellene i
modellvelgeren.

## Console MCP

Legg til [Console MCP](/no/docs/console/harnesses#console-mcp)-serveren med kommandoen **Install MCP Server**.

| Felt       | Verdi                             |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth Type | Dynamic                           |

Raycast ber deg logge inn første gang den bruker serveren.