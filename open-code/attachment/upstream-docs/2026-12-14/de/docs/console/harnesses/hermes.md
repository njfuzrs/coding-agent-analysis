---
url: https://opencode.ai/de/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 8252db9a7ff7d15405de1fe225ff4e801e8d4831845ab682a495e15a1d203f44
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) bringt OpenCode-Anbieter für Pay-as-you-go und Go mit.
Für jedes kostenpflichtige Modell und Go-Modell wählt er die passende API. Chatmodelle des Free-Tarifs sind
nur in OpenCode verfügbar. Anfragen aus Hermes erhalten für diese Modelle HTTP `403`.

<Callout>
  Die [Console-CLI](/de/docs/console/harnesses#console-cli) richtet Hermes mit einem Befehl ein, einschließlich der Policies,
  MCP-Server, Skills und Anweisungen des Workspace. Führe `npx @opencode/console setup hermes` aus. Die folgenden
  Schritte richten ihn von Hand ein.
</Callout>

| Anbieter       | Tarif         | Schlüsselvariable      |
| -------------- | ------------- | ---------------------- |
| `opencode-zen` | Pay-as-you-go | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## Konfigurieren

Führe das Modell-Setup aus und wähle **OpenCode Zen** für Pay-as-you-go oder **OpenCode Go** für Go.

```bash
hermes model
```

Füge einen [persönlichen API-Schlüssel](/de/docs/console/harnesses#get-an-api-key) ein und wähle dann ein Modell. Hermes
speichert den Schlüssel in `~/.hermes/.env` und die Auswahl in `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go benötigt bei jeder Anfrage eine Session-ID. Ab Hermes v0.21.6 wird sie automatisch mitgesendet.</Callout>

## Modelle

Nutze die Modell-IDs aus der [Console](/de/docs/console/models#endpoints)- oder [Go](/de/docs/console/go#endpoints)-Tabelle
ohne Präfix. Wechsle das Modell innerhalb einer Session mit `/model` oder wähle es für eine einzelne
Ausführung.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console-MCP

Füge den [Console-MCP](/de/docs/console/harnesses#console-mcp)-Server mit OAuth hinzu und melde dich dann im Browser an.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Oder füge ihn zu `~/.hermes/config.yaml` hinzu und führe `/reload-mcp` in einer Session aus.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```