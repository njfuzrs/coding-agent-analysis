---
url: https://opencode.ai/da/docs/websearch/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: d2508b270f2db05e1d54e78bcb09ca205a76835752dcf0786560a1059d0dbdb0
---
# Websøgning

Bed OpenCode om aktuelle oplysninger, og den kan søge på web, læse resultaterne og medtage kildelinks i sit svar.

```text
Find the latest Bun release and summarize the changes.
```

Den første søgning beder dig tillade websøgning og vælge en udbyder. OpenCode husker dit valg til senere sessioner.

## Udbydere

OpenCode indeholder fem søgeudbydere:

| Udbyder | ID | Miljøvariabel |
| --- | --- | --- |
| Exa | `exa` | `EXA_API_KEY` |
| Firecrawl | `firecrawl` | `FIRECRAWL_API_KEY` |
| Parallel | `parallel` | `PARALLEL_API_KEY` |
| Tavily | `tavily` | `TAVILY_API_KEY` |
| TinyFish | `tinyfish` | `TINYFISH_API_KEY` (valgfri) |

Forbind en konto fra TUI'en med `/connect`, eller angiv udbyderens miljøvariabel, før du starter OpenCode.

```bash
$ TAVILY_API_KEY=your-key opencode
```

### Claude Agent

Når [Claude Agent](/da/docs/claude-agent) er forbundet, tilbyder den også en søgeudbyder med ID'et `claude-agent`. Den kører Claude Codes WebSearch, så søgninger tæller med i dit Claude-abonnement og kræver ingen søge-API-nøgle. Alle modeller kan bruge den, ikke kun Claude.

Claude Agent vælges aldrig automatisk. Vælg den i `opencode.jsonc`:

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "websearch": {
    "provider": "claude-agent",
  },
}
```

WebSearch returnerer sideindhold krypteret, så en Claude-model skal køre hver søgning. Haiku kører den, og dens korte resumé af resultaterne kommer først efterfulgt af linkene. Søgninger bruger Claude Agent-udbyderens forbindelsesindstillinger og den konto, dine chats brugte senest.

## Valg

Angiv en udbyder i `opencode.jsonc` for at springe valgprompten over.

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "websearch": {
    "provider": "tavily",
  },
}
```

Brug `"random"` til automatisk at vælge en tilgængelig udbyder. Hver session fortsætter med at bruge sin valgte udbyder, indtil den udbyder rammer en rate limit.

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "websearch": {
    "provider": "random",
  },
}
```

## Grænser

Hvis du bruger tilfældigt valg, og en udbyder returnerer HTTP 429, prøver OpenCode søgningen igen hos en anden tilgængelig udbyder. Udbyderen, der har nået sin rate limit, sættes på pause i den tid, der er angivet i `Retry-After`, eller i 60 sekunder, hvis svaret ikke angiver en gyldig ventetid.

```text
Exa returns HTTP 429
→ Exa enters cooldown
→ OpenCode retries with another provider
```

Hvis alle udbydere er sat på pause, mislykkes søgningen med det samme. Når du flytter en session eller genstarter dens server, nulstilles dens valg af udbyder; sessioner i samme arbejdsområde deler udbydernes ventetider.

## Tilladelser

Websøgninger bruger tilladelseshandlingen `websearch` og søgeforespørgslen som ressource. Spørg før søgninger, der ikke er eksplicit tilladt.

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "permissions": [
    {
      "action": "websearch",
      "resource": "*",
      "effect": "ask",
    },
  ],
}
```

Se [Tilladelser](/da/docs/permissions) for reglerækkefølge og matchning.

## Deaktivér

Angiv `websearch` til `false` for at fjerne websøgeværktøjet fra modelanmodninger.

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "websearch": false,
}
```