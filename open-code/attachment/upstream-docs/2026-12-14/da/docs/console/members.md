---
url: https://opencode.ai/da/docs/console/members/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 6e3f65bdda43d1de9eb0ace04ca723be3f066ab00738adcc244744a4787cc73b
---
# Medlemmer

Ejere og administratorer administrerer medlemmer under **Settings › Members**. Åbn et medlems side for at se personens forbrug og budgetpolitikker.

## Inviter medlemmer

1. Åbn **Settings › Members**, og klik på **Invite Members**.
2. Tilføj en eller flere e-mailadresser. Adskil dem med mellemrum, kommaer eller semikoloner, eller indsæt en liste.
3. Klik på **Send invitations**.

Hver person modtager en e-mail med titlen **Join Acme Inc. on OpenCode** og en knap **Join workspace**.

Invitationer udløber efter 7 dage. Alle får rollen **Member**, når de bliver medlem; [skift deres rolle](#change-a-role) bagefter.

<Callout>
  Med [OpenCode Go](/da/docs/console/go) og Go Plus bruger de personer, du inviterer, gratis modeller eller betaler via
  arbejdsområdets saldo. Hvis alle skal have deres egne Go-grænser, skal du opgradere til Go Teams ($20 pr. medlem pr.
  måned, fra ét medlem). For hvert medlem opkræves $20 om måneden fra den dag, personen bliver medlem.
</Callout>

Medlemmer kan også komme med automatisk:

- [SSO](/da/docs/console/sso#automatic-membership) tilføjer personer på dine verificerede e-maildomæner, når de logger ind
  første gang.
- [Katalogsynkronisering](/da/docs/console/scim) tilføjer og fjerner personer, efterhånden som du tildeler dem i din
  identitetsudbyder.

## Acceptér en invitation

Den inviterede skal logge ind med den e-mailadresse, som invitationen blev sendt til. Der er to måder at acceptere:

- Klik på **Join workspace** i invitationsmailen, og log derefter ind, eller opret en konto.
- Log ind på Console, åbn arbejdsområdemenuen, og klik på **Join** under **Pending invitations**.

Hvis den inviterede er logget ind med en anden konto, beder Console vedkommende vælge **Sign out and continue** og fortsætte med den e-mailadresse, invitationen blev sendt til.

## Administrer ventende invitationer

Ventende invitationer vises i medlemstabellen som **Pending · Expires** efterfulgt af datoen eller som **Expired**.

| Handling    | Sådan                                                                                                          |
| ----------- | -------------------------------------------------------------------------------------------------------------- |
| Send igen   | **⋯ › Resend invitation**. Sender et nyt link, der er gyldigt i 7 dage; det gamle link holder op med at virke. |
| Tilbagekald | **⋯ › Remove...**. Linket holder op med at virke med det samme.                                                |

## Skift en rolle

Åbn rollemenuen på et medlems række, og vælg **Member**, **Admin** eller **Owner**.

Du kan kun tildele en rolle på niveau med din egen eller derunder, og arbejdsområdet har altid mindst én ejer. Se [Roller](/da/docs/console/workspaces#roles).

## Fjern et medlem

1. Klik på **⋯ › Remove...** på medlemmets række.
2. Bekræft med **Remove member**.

Adgangen tilbagekaldes med det samme, og du kan invitere personen igen senere. Deres tidligere forbrug bliver i
arbejdsområdets rapporter.

Når du fjerner et medlem, tilbagekaldes også de API-nøgler, som personen har oprettet i arbejdsområdet, herunder nøgler
til tjenestekonti. Selve tjenestekontiene består, og nøgler, som andre har oprettet, virker fortsat. Se
[Tilbagekaldelse](/da/docs/console/api#revocation).

## Medlemsoplysninger

Klik på et medlem for at se personens månedsbudget, anvendte modeller og klienter, forbrugsgrafer og anmodningslogfiler. Her kan du angive medlemmets [budget](/da/docs/console/budgets#member-budgets) og eksportere forbruget som CSV.