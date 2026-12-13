---
url: https://opencode.ai/uk/docs/console/harnesses/codex/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 0414b9e2645b418f1464b5ccbb294e3d467450b2c90981fcec3dc6762ffacef4
---
# Codex

Codex працює через API OpenAI Responses. Підключіть його до Console, щоб користуватися будь-якою платною моделлю або
моделлю Go, зокрема Claude, Gemini та відкритими моделями. Якщо модель не підтримує Responses, Console перетворює запит на потрібний формат.

<Callout>
  [Console CLI](/uk/docs/console/harnesses#console-cli) налаштовує Codex однією командою, включно з політиками, MCP-серверами,
  навичками та інструкціями робочого простору. Виконайте `npx @opencode/console setup codex`. Кроки нижче показують
  ручне налаштування.
</Callout>

## Налаштування

Додайте Console до `~/.codex/config.toml` як провайдера моделей за замовчуванням.

```toml title="~/.codex/config.toml"
model = "gpt-6.1-sol"
model_provider = "opencode"

[model_providers.opencode]
name = "OpenCode Console"
base_url = "https://opencode.ai/inference/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

Codex додає `/responses` до базової URL-адреси й читає ключ із `env_key`. Створіть
[особистий API-ключ](/uk/docs/console/harnesses#get-an-api-key), а потім експортуйте його.

```bash
export OPENCODE_API_KEY="oc_sk_..."
codex
```

<Callout>
  Codex читає провайдерів моделей лише з `~/.codex/config.toml`. Файл `.codex/config.toml` у проєкті не може їх
  задавати.
</Callout>

## Go

Використовуйте базову URL-адресу Go і ключ із робочого простору з підпискою [Go](/uk/docs/console/go).

```toml title="~/.codex/config.toml"
model = "kimi-k3"
model_provider = "opencode-go"

[model_providers.opencode-go]
name = "OpenCode Go"
base_url = "https://opencode.ai/inference/go/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

## Моделі

Задайте в `model` будь-який ID моделі з таблиці [Console](/uk/docs/console/models#endpoints) або
[Go](/uk/docs/console/go#endpoints). Перевизначте його для одного запуску за допомогою `--model`.

```bash
codex --model claude-sonnet-5-5
```

Codex не має даних про розмір вікна контексту й налаштування міркування для моделей поза власним каталогом.
Для них він застосовує загальні значення за замовчуванням і виводить попередження, яке можна проігнорувати.

## Profiles

Щоб користуватися й оплатою за використання, і Go, налаштуйте profile. Укажіть обох провайдерів у `~/.codex/config.toml`,
а потім додайте файл profile для перемикання на Go.

```toml title="~/.codex/go.config.toml"
model = "kimi-k3"
model_provider = "opencode-go"
```

```bash
codex --profile go
```

## Console MCP

Додайте сервер [Console MCP](/uk/docs/console/harnesses#console-mcp) і увійдіть через браузер.

```bash
codex mcp add opencode-console --url https://opencode.ai/console/mcp
```

Якщо вхід не починається автоматично, запустіть його вручну.

```bash
codex mcp login opencode-console
```