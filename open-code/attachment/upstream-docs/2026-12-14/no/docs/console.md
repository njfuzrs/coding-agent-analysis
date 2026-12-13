---
url: https://opencode.ai/no/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: b224fb52933c53968d3647a3b3b2d442a1ee4b303779a7af096a8ac8eaafbaa3
---
# Introduksjon til Console

[OpenCode Console](https://opencode.ai/console) er en valgfri tjeneste som gir ekstra fordeler når du bruker
OpenCode, alene eller som team.

- [Arbeidsområder](/no/docs/console/workspaces) for å dele tilgang med [teamet](/no/docs/console/members)
- [Inferens](/no/docs/console/models) for både proprietære modeller og modeller med åpen kildekode
- [Leverandører](/no/docs/console/providers) for å koble til dine egne leverandørkontoer gjennom Console-gatewayen
- Sporing av bruk og kontroll av [budsjett](/no/docs/console/budgets)
- Rull ut policyer for hele teamet for å styre OpenCode-atferd
- [Nettsøk](/no/docs/console/websearch)
- Bruk Console-modeller fra Claude Code, Codex og andre agenter. Du finner oppsettet under [Harnesses](/no/docs/console/harnesses).
- [OpenCode Go, Go Plus og Go Teams](/no/docs/console/go) gir tilgang til modeller med åpen kildekode. Go koster $10 i måneden, Go Plus $40 i måneden og Go Teams $20 per medlem i måneden.

## Kom i gang

Du trenger ikke et team for å bruke Console. Hver konto starter med et **Personal**-arbeidsområde der du er det eneste
medlemmet.

1. Logg inn på [Console](https://opencode.ai/console).
2. Abonner på [Go](/no/docs/console/go), legg til [kreditter](/no/docs/console/billing#add-credits), eller koble til en [leverandør](/no/docs/console/providers).
3. Kjør `/connect` i OpenCode og velg arbeidsområdet.
4. Eventuelt kan du [invitere](/no/docs/console/members#invite-members) teamet ditt.

```text
/connect
```

## Policyer

Reglene for Providers og Tools på Policies-siden gjelder for alle OpenCode-klienter
som er koblet til arbeidsområdet. De sendes som [policyregler](/no/docs/policies#console) som går foran medlemmets bruker- og prosjektkonfigurasjon. De trer i kraft
innen omtrent ett minutt. Administrerte innstillinger og systemkonfigurasjonsfilen har fortsatt høyere prioritet enn arbeidsområdets policyer.
Se [prioritetsrekkefølgen](/no/docs/policies#precedence).