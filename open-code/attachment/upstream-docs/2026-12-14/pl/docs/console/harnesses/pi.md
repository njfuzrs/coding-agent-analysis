---
url: https://opencode.ai/pl/docs/console/harnesses/pi/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 8c65865fb3860abcb82c5e5f2004e025dd51469d2f0f4381d17b06015b8e5b27
---
# Pi

[Pi](https://pi.dev) zawiera dostawców OpenCode dla rozliczenia za użycie i Go. Dla każdego płatnego modelu lub modelu
Go wybiera odpowiednie API. Darmowe modele czatu są dostępne tylko w OpenCode. Próba użycia ich w Pi kończy się błędem HTTP `403`.

<Callout>
  [Console CLI](/pl/docs/console/harnesses#console-cli) konfiguruje Pi jednym poleceniem, wraz z zasadami obszaru roboczego, serwerami
  MCP, skillami i instrukcjami. Uruchom `npx @opencode/console setup pi`. Poniższe kroki opisują ręczną konfigurację.
</Callout>

| Dostawca      | Plan                  |
| ------------- | --------------------- |
| `opencode`    | Rozliczenie za użycie |
| `opencode-go` | Go                    |

## Konfiguracja

Obaj dostawcy odczytują klucz ze zmiennej `OPENCODE_API_KEY`. Utwórz [osobisty klucz API](/pl/docs/console/harnesses#get-an-api-key).

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

Możesz też uruchomić `/login` w Pi i wybrać dostawcę. Pi zapisuje klucz w `~/.pi/agent/auth.json`.

```text
/login opencode
```

## Go

Użyj dostawcy `opencode-go` z kluczem z obszaru roboczego z subskrypcją [Go](/pl/docs/console/go).

```bash
pi --model opencode-go/kimi-k3
```

## Modele

Wybierz model jako `<provider>/<model-id>`, używając identyfikatorów z tabeli [Console](/pl/docs/console/models#endpoints) lub
[Go](/pl/docs/console/go#endpoints). Modele znane Pi wyświetlisz opcją `--list-models`.

```bash
pi --list-models opencode-go
```

Ustaw domyślny model w `~/.pi/agent/settings.json` lub naciśnij `Ctrl+S` w wyborze `/model`.

```json title="~/.pi/agent/settings.json"
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```

Uruchom `pi update --models`, gdy nowy model Console jeszcze się nie pojawia.

## Console MCP

Pi v0.99.0 i nowsze obsługują MCP. Dodaj serwer [Console MCP](/pl/docs/console/harnesses#console-mcp), a następnie zaloguj się
w przeglądarce.

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```