---
url: https://opencode.ai/pl/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: e9f2e563fd4d1038f593f6f743798eeebd5b6395e0d875c3412fa2063b2650e7
---
# Raycast

Korzystaj z modeli Console i Go w Raycast AI Chat, Quick AI i AI Commands przez
[rozszerzenie OpenCode](https://www.raycast.com/vimtor/opencode). Modele udostępniane przez rozszerzenia wymagają
[Raycast Pro](https://www.raycast.com/pro).

## Konfiguracja

Rozszerzenie wczytuje modele włączone w Twoim obszarze roboczym i rozlicza ich użycie na jego koncie. Wybierz model płatny
lub model Go. Darmowe modele czatu są dostępne tylko w OpenCode. Próba użycia ich w Raycast kończy się błędem HTTP `403`.

1. Zainstaluj rozszerzenie z Raycast Store.
2. Utwórz [osobisty klucz API](/pl/docs/console/harnesses#get-an-api-key) i wklej go w polu **API Key** w ustawieniach rozszerzenia.
3. Zezwól rozszerzeniu na dodawanie modeli do listy wyboru w Raycast.

Uruchom **Refresh Models** po włączeniu lub wyłączeniu modeli w Console.

```text
Refresh Models
```

## Go

Użyj klucza z obszaru roboczego z subskrypcją [Go](/pl/docs/console/go). Rozszerzenie wyświetli wtedy modele Go w wyborze
modeli.

## Console MCP

Dodaj serwer [Console MCP](/pl/docs/console/harnesses#console-mcp) poleceniem **Install MCP Server**.

| Pole       | Wartość                           |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth Type | Dynamic                           |

Raycast poprosi o zalogowanie przy pierwszym użyciu serwera.