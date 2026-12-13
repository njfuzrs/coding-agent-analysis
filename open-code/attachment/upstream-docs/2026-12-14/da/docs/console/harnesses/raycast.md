---
url: https://opencode.ai/da/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: ed46ec0fa6485e76a6a62c0a60dfb1ec4d431f9c3b15a2c9127d03c11fdfda2d
---
# Raycast

Brug Console- og Go-modeller i Raycast AI Chat, Quick AI og AI Commands gennem
[OpenCode-udvidelsen](https://www.raycast.com/vimtor/opencode). Modeller, som udvidelser stiller til rådighed, kræver
[Raycast Pro](https://www.raycast.com/pro).

## Opsætning

Udvidelsen indlæser de modeller, der er aktiveret i dit arbejdsområde, og afregner forbruget på arbejdsområdet. Vælg betalte modeller eller Go-modeller; gratis chatmodeller kræver OpenCode, og Raycast-anmodninger om dem får HTTP `403`.

1. Installér udvidelsen fra Raycast Store.
2. Opret en [personlig API-nøgle](/da/docs/console/harnesses#get-an-api-key), og indsæt den i udvidelsens **API Key**-indstilling.
3. Tillad, at udvidelsen stiller modeller til rådighed i Raycasts modelvælger.

Kør **Refresh Models**, når du har aktiveret eller deaktiveret modeller i Console.

```text
Refresh Models
```

## Go

Brug en nøgle fra et arbejdsområde med et [Go](/da/docs/console/go)-abonnement. Udvidelsen viser derefter Go-modellerne i
modelvælgeren.

## Console MCP

Tilføj [Console MCP](/da/docs/console/harnesses#console-mcp)-serveren med kommandoen **Install MCP Server**.

| Felt       | Værdi                             |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth-type | Dynamic                           |

Raycast beder dig logge ind, første gang den bruger serveren.