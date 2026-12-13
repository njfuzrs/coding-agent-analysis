---
url: https://opencode.ai/uk/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 84854c0905fa8b60f9b32fc626f519dde02d3c9d01d1bae1e79afdb736994105
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) має вбудованих провайдерів OpenCode для оплати за використання і для
Go. Він вибирає відповідний API для кожної платної моделі або моделі Go. Моделі тарифу Free для чату доступні лише в
OpenCode: запити до них із Hermes повертають HTTP `403`.

<Callout>
  [Console CLI](/uk/docs/console/harnesses#console-cli) налаштовує Hermes однією командою, включно з політиками, MCP-серверами,
  навичками та інструкціями робочого простору. Виконайте `npx @opencode/console setup hermes`. Кроки нижче показують
  ручне налаштування.
</Callout>

| Провайдер      | Тариф         | Змінна ключа           |
| -------------- | ------------- | ---------------------- |
| `opencode-zen` | Оплата за використання | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## Налаштування

Запустіть налаштування моделі й виберіть **OpenCode Zen** для оплати за використання або **OpenCode Go** для роботи за підпискою Go.

```bash
hermes model
```

Вставте [особистий API-ключ](/uk/docs/console/harnesses#get-an-api-key), а потім виберіть модель. Hermes зберігає ключ у
`~/.hermes/.env`, а вибір — у `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go вимагає ID сесії в кожному запиті. Hermes v0.21.6 і новіші надсилають його автоматично.</Callout>

## Моделі

Використовуйте ID моделей з таблиці [Console](/uk/docs/console/models#endpoints) або [Go](/uk/docs/console/go#endpoints) без префікса.
Перемикайте моделі в сесії за допомогою `/model` або виберіть одну для одного запуску.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

Додайте сервер [Console MCP](/uk/docs/console/harnesses#console-mcp) з OAuth, а потім увійдіть через браузер.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Або додайте його в `~/.hermes/config.yaml` і виконайте `/reload-mcp` у сесії.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```