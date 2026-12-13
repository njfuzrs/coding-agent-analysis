---
url: https://opencode.ai/pl/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 9836dcf78de93dee4d8c7274364362ac6308c8340d3c74bc2fc79c752231e182
---
# Wprowadzenie do Console

[OpenCode Console](https://opencode.ai/console) to opcjonalna usługa, która daje dodatkowe korzyści podczas pracy
z OpenCode — samodzielnej lub zespołowej.

- [Obszary robocze](/pl/docs/console/workspaces) do udostępniania dostępu [zespołowi](/pl/docs/console/members)
- [Inferencja](/pl/docs/console/models) dla modeli własnościowych i open source
- [Dostawcy](/pl/docs/console/providers) do podłączania własnych kont dostawców przez bramkę Console
- Śledzenie użycia i kontrola [budżetów](/pl/docs/console/budgets)
- Wdrażanie zasad dla całego zespołu, które kontrolują działanie OpenCode
- [Wyszukiwanie w internecie](/pl/docs/console/websearch)
- [Harnessy](/pl/docs/console/harnesses) do korzystania z modeli Console w Claude Code, Codex i innych agentach
- [OpenCode Go, Go Plus i Go Teams](/pl/docs/console/go) — dostęp do modeli open source w miesięcznych subskrypcjach za odpowiednio $10, $40 i $20 za członka

## Zacznij

Nie potrzebujesz zespołu, aby korzystać z Console. Każde konto zaczyna się od obszaru roboczego **Personal**, w którym
jesteś jedynym członkiem.

1. Zaloguj się do [Console](https://opencode.ai/console).
2. Zasubskrybuj [Go](/pl/docs/console/go), doładuj [środki](/pl/docs/console/billing#add-credits) lub podłącz [dostawcę](/pl/docs/console/providers).
3. Uruchom `/connect` w OpenCode i wybierz obszar roboczy.
4. Opcjonalnie [zaproś](/pl/docs/console/members#invite-members) swój zespół.

```text
/connect
```

## Zasady

Zasady dotyczące dostawców i narzędzi ze strony Policies obowiązują każdego klienta OpenCode
podłączonego do obszaru roboczego. Są dostarczane jako [zasady](/pl/docs/policies#console),
które mają pierwszeństwo przed konfiguracją użytkownika i projektu członka i zaczynają obowiązywać
w ciągu około minuty. Preferencje zarządzane i systemowy plik konfiguracji nadal
mają pierwszeństwo przed obszarem roboczym; zobacz [kolejność pierwszeństwa](/pl/docs/policies#precedence).