---
url: https://opencode.ai/uk/docs/console/harnesses/pi/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: ae5bd667c422ae5de1ed44a7c53bace3a142b878fa27572de86ae9f1aeade3fd
---
# Pi

[Pi](https://pi.dev) має вбудованих провайдерів OpenCode для оплати за використання і для Go. Він вибирає відповідний API
для кожної платної моделі або моделі Go. Моделі тарифу Free для чату доступні лише в OpenCode: запити до них із Pi повертають HTTP `403`.

<Callout>
  [Console CLI](/uk/docs/console/harnesses#console-cli) налаштовує Pi однією командою, включно з політиками, MCP-серверами,
  навичками та інструкціями робочого простору. Виконайте `npx @opencode/console setup pi`. Кроки нижче показують ручне
  налаштування.
</Callout>

| Провайдер     | Тариф         |
| ------------- | ------------- |
| `opencode`    | Оплата за використання |
| `opencode-go` | Go            |

## Налаштування

Обидва провайдери читають ключ із `OPENCODE_API_KEY`. Створіть
[особистий API-ключ](/uk/docs/console/harnesses#get-an-api-key).

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

Також можна виконати `/login` у Pi і вибрати провайдера. Pi зберігає ключ у `~/.pi/agent/auth.json`.

```text
/login opencode
```

## Go

Використовуйте провайдера `opencode-go` з ключем із робочого простору з підпискою [Go](/uk/docs/console/go).

```bash
pi --model opencode-go/kimi-k3
```

## Моделі

Вибирайте модель як `<provider>/<model-id>`, використовуючи ID з таблиці [Console](/uk/docs/console/models#endpoints) або
[Go](/uk/docs/console/go#endpoints). Перегляньте моделі, які знає Pi, за допомогою `--list-models`.

```bash
pi --list-models opencode-go
```

Задайте типову модель у `~/.pi/agent/settings.json` або натисніть `Ctrl+S` у списку вибору `/model`.

```json title="~/.pi/agent/settings.json"
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```

Виконайте `pi update --models`, якщо нова модель Console ще не з'являється.

## Console MCP

Pi v0.99.0 і новіші підтримують MCP. Додайте сервер [Console MCP](/uk/docs/console/harnesses#console-mcp), а потім увійдіть
через браузер.

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```