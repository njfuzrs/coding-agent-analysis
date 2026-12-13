---
url: https://opencode.ai/da/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 4e93f68bc2d44130ec1d51cc926e10c471dcb5c2156971f37f38af1874063a88
---
# Introduktion til Console

[OpenCode Console](https://opencode.ai/console) er en valgfri tjeneste med ekstra funktioner til dig, der bruger OpenCode alene eller i et team.

- [Arbejdsområder](/da/docs/console/workspaces) til at dele adgang med dit [team](/da/docs/console/members)
- [Inferens](/da/docs/console/models) til både proprietære og open source-modeller
- [Udbydere](/da/docs/console/providers) til at forbinde dine egne udbyderkonti gennem Console-gatewayen
- Forbrugsstatistik og [budgetstyring](/da/docs/console/budgets)
- Udrul politikker for hele teamet for at styre OpenCodes adfærd
- [Websøgning](/da/docs/console/websearch)
- [Harnesses](/da/docs/console/harnesses) til at bruge Console-modeller fra Claude Code, Codex og andre agenter
- [OpenCode Go, Go Plus og Go Teams](/da/docs/console/go) giver adgang til open source-modeller. Månedsprisen er $10 for Go, $40 for Go Plus og $20 pr. medlem for Go Teams

## Kom i gang

Du behøver ikke et team for at bruge Console. Hver konto starter med et **Personal**-arbejdsområde, hvor du er det eneste medlem.

1. Log ind på [Console](https://opencode.ai/console).
2. Abonnér på [Go](/da/docs/console/go), tilføj [kredit](/da/docs/console/billing#add-credits), eller forbind en [udbyder](/da/docs/console/providers).
3. Kør `/connect` i OpenCode, og vælg arbejdsområdet.
4. Du kan også [invitere](/da/docs/console/members#invite-members) dit team.

```text
/connect
```

## Politikker

Reglerne for udbydere og værktøjer på siden Politikker gælder for alle OpenCode-klienter, der er forbundet til arbejdsområdet. Reglerne leveres som [politikerklæringer](/da/docs/policies#console), der har forrang for medlemmets bruger- og projektkonfiguration og træder i kraft inden for cirka et minut. Centralt administrerede indstillinger og systemets konfigurationsfil har stadig forrang for arbejdsområdets politikker; se [prioritetsrækkefølgen](/da/docs/policies#precedence).