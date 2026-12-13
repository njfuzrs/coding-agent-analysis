---
url: https://opencode.ai/de/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 9d3c4a61bba01917bc57dc7e2ff5fbcc4143ba20ee16deda73d5bd5f927e0a2d
---
# Raycast

Über die [OpenCode-Erweiterung](https://www.raycast.com/vimtor/opencode) kannst du Console- und Go-Modelle in
Raycast AI Chat, Quick AI und AI Commands nutzen. Modelle aus Erweiterungen setzen
[Raycast Pro](https://www.raycast.com/pro) voraus.

## Konfigurieren

Die Erweiterung lädt die Modelle, die in deinem Workspace aktiviert sind. Die Nutzung wird über den Workspace
abgerechnet. Wähle kostenpflichtige Modelle oder Go-Modelle. Chatmodelle des Free-Tarifs sind nur in OpenCode
verfügbar. Anfragen aus Raycast erhalten für diese Modelle HTTP `403`.

1. Installiere die Erweiterung aus dem Raycast Store.
2. Erstelle einen [persönlichen API-Schlüssel](/de/docs/console/harnesses#get-an-api-key) und füge ihn in die Einstellung
   **API Key** der Erweiterung ein.
3. Erlaube der Erweiterung, Modelle im Modellauswahl von Raycast bereitzustellen.

Führe **Refresh Models** aus, nachdem du Modelle in der Console aktiviert oder deaktiviert hast.

```text
Refresh Models
```

## Go

Nutze einen Schlüssel aus einem Workspace mit [Go](/de/docs/console/go)-Abo. Die Erweiterung listet dann die Go-Modelle im
Modellauswahl.

## Console-MCP

Füge den [Console-MCP](/de/docs/console/harnesses#console-mcp)-Server mit dem Befehl **Install MCP Server** hinzu.

| Feld       | Wert                              |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth Type | Dynamic                           |

Raycast bittet dich, dich bei der ersten Nutzung des Servers anzumelden.