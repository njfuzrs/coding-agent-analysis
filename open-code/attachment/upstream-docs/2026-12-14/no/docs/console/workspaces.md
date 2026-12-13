---
url: https://opencode.ai/no/docs/console/workspaces/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 81e207a7fce58681a6ed24dc93287d8976d159009fa00b16583929c7f3c6bc04
---
# Grunnleggende

Et arbeidsområde samler alt i [Console](https://opencode.ai/console): medlemmer, kreditter, budsjetter, leverandører,
policyer og tjenestekontoer. Bruk og fakturering registreres per arbeidsområde.

Et arbeidsområde kan ha ett enkelt medlem. Du kan bruke kreditter, [dine egne leverandører](/no/docs/console/providers), budsjetter og [Go](/no/docs/console/go) på egen hånd,
og [invitere medlemmer](/no/docs/console/members) bare når du trenger det.

## Ditt første arbeidsområde

Console oppretter et arbeidsområde som heter **Personal** når du registrerer deg, med deg som eier og eneste medlem.
Hvis du registrerer deg fra en invitasjon, blir du med i arbeidsområdet som inviterte deg i stedet, og det opprettes
ikke noe Personal-arbeidsområde.

## Opprett et arbeidsområde

1. Åpne arbeidsområdemenyen i topplinjen.
2. Klikk **Create Workspace**.
3. Angi et **Workspace name** og klikk **Create**.

Du blir eier av det nye arbeidsområdet.

## Bytt arbeidsområde

Velg et annet arbeidsområde i arbeidsområdemenyen. Console åpner den tilsvarende siden der, så hvis du bytter fra
`/acme/settings/members`, åpnes Members-siden i det andre arbeidsområdet.

Ventende invitasjoner vises øverst i samme meny. Se [Members](/no/docs/console/members#accept-an-invitation).

## Koble til OpenCode

Kjør `/connect` i OpenCode og velg arbeidsområdet i nettleseren. OpenCode bruker deretter arbeidsområdets modeller,
policyer og budsjetter.

```text
/connect
```

Kjør `/connect` på nytt for å koble OpenCode til et annet arbeidsområde. Det nye arbeidsområdets [policyer](/no/docs/policies#console)
erstatter de gamle. Når du kobler fra, fjernes arbeidsområdets policyer.

## Roller

Hvert medlem har én rolle. Nye medlemmer blir alltid med som **Member**.

| Rolle          | Kan gjøre                                                                                                            |
| ------ | -------------------------------------------------------------------------------------------------------------------- |
| Medlem         | Bruke OpenCode, se egen bruk, egne logger og eget budsjett.                                                           |
| Administrator  | Alt et medlem kan, pluss administrere medlemmer, fakturering, budsjetter, leverandører, policyer, tjenestekontoer og innstillinger. |
| Eier           | Alt en administrator kan, pluss administrere SSO og katalogsynkronisering, gi eierrollen og slette arbeidsområdet.   |

Medlemmer ser egen bruk og egne logger på **Activity**, samt ledertavlen når den er synlig for medlemmer.
Når arbeidsområdet har et [Go Teams](/no/docs/console/go)-abonnement, ser de også **Go**, med egne grenser.
De åpner **Account** fra kontomenyen.

### Rolleregler

- Et arbeidsområde kan ha flere eiere, og har alltid minst én.
- Du kan ikke tildele en rolle høyere enn din egen, så bare eiere kan gjøre noen til eier.
- Du kan ikke endre din egen rolle.

### Overfør eierskap

1. Som eier åpner du **Settings › Members** og setter den nye eierens rolle til **Owner**.
2. Be den nye eieren endre rollen din til **Admin** eller **Member**.

## Slett et arbeidsområde

Bare eiere kan slette et arbeidsområde, og bare når de tilhører minst ett annet arbeidsområde.

1. Åpne **Settings › General** og klikk **Delete workspace**.
2. Kryss av for hver bekreftelse.
3. Klikk **Delete workspace** for å bekrefte.

Slettingen er umiddelbar og kan ikke angres:

- Medlemmer mister tilgangen med en gang.
- Alle API-nøkler for tjenestekontoer og ventende invitasjoner tilbakekalles.
- Automatisk påfyll stopper.
- Et aktivt Go-abonnement avsluttes.
- En eventuell gjenværende kredittsaldo bortfaller.

<Callout type="warning">Du kan ikke slette arbeidsområdet mens en betaling behandles. Prøv igjen om noen minutter.</Callout>

## Forlat et arbeidsområde

1. Åpne **Account** fra kontomenyen.
2. Under **Connected workspaces** klikker du **Leave** ved siden av arbeidsområdet.
3. Bekreft med **Leave workspace**.

Den siste eieren kan ikke forlate arbeidsområdet; gjør et annet medlem til eier først. I arbeidsområder med SSO eller
katalogsynkronisering administrerer identitetsleverandøren medlemskapet, så du kan ikke forlate det fra Console. For å
bli med igjen etter å ha forlatt det, be om en ny invitasjon.