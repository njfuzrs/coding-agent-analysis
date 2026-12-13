---
url: https://opencode.ai/no/docs/console/harnesses/codex/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 872fc52662dca20a26eeaa00b61790c3aeeca2476ce098007b36112a5eb64698
---
# Codex

Codex bruker OpenAI Responses API. Koble Codex til Console for å bruke hvilken som helst betalt modell eller Go-modell, inkludert Claude, Gemini og
åpne modeller. Console oversetter forespørselen for modeller som ikke godtar Responses.

<Callout>
  [Console CLI](/no/docs/console/harnesses#console-cli) setter opp Codex med én kommando, inkludert arbeidsområdets policyer,
  MCP-servere, skills og instruksjoner. Kjør `npx @opencode/console setup codex`. Trinnene nedenfor setter det opp manuelt.
</Callout>

## Konfigurer

Legg til Console som modellleverandør i `~/.codex/config.toml` og gjør den til standard.

```toml title="~/.codex/config.toml"
model = "gpt-6.1-sol"
model_provider = "opencode"

[model_providers.opencode]
name = "OpenCode Console"
base_url = "https://opencode.ai/inference/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

Codex legger til `/responses` på basis-URLen og leser nøkkelen fra `env_key`. Opprett en
[personlig API-nøkkel](/no/docs/console/harnesses#get-an-api-key), og eksporter den.

```bash
export OPENCODE_API_KEY="oc_sk_..."
codex
```

<Callout>
  Codex leser bare modellleverandører fra `~/.codex/config.toml`. Et prosjekts `.codex/config.toml` kan ikke angi dem.
</Callout>

## Go

Bruk Go-basis-URLen og en nøkkel fra et arbeidsområde med [Go](/no/docs/console/go)-abonnement.

```toml title="~/.codex/config.toml"
model = "kimi-k3"
model_provider = "opencode-go"

[model_providers.opencode-go]
name = "OpenCode Go"
base_url = "https://opencode.ai/inference/go/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

## Modeller

Angi `model` til en hvilken som helst modell-ID fra tabellen for [Console](/no/docs/console/models#endpoints) eller [Go](/no/docs/console/go#endpoints). Overstyr
den for én kjøring med `--model`.

```bash
codex --model claude-sonnet-5-5
```

Codex kjenner ikke kontekstvinduet eller resonneringsinnstillingene for modeller utenfor sin egen katalog. Codex bruker derfor felles
standardinnstillinger for disse modellene og viser en advarsel som du kan se bort fra.

## Profiler

Bruk en profil for å ha både betaling etter bruk og Go tilgjengelig. Definer begge leverandørene i `~/.codex/config.toml`, og legg til en
profilfil som bytter til Go.

```toml title="~/.codex/go.config.toml"
model = "kimi-k3"
model_provider = "opencode-go"
```

```bash
codex --profile go
```

## Console MCP

Legg til [Console MCP](/no/docs/console/harnesses#console-mcp)-serveren og logg inn i nettleseren.

```bash
codex mcp add opencode-console --url https://opencode.ai/console/mcp
```

Hvis påloggingen ikke starter automatisk, starter du den selv.

```bash
codex mcp login opencode-console
```