---
url: https://opencode.ai/uk/docs/console/harnesses/claude-code/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 53f644434dbb97d293431f0a2c5e5fbff8542f8d94896858f9d1932cb1f87054
---
# Claude Code

Claude Code працює через API Anthropic Messages. Підключіть його до Console за допомогою двох змінних середовища
й користуйтеся будь-якою платною моделлю або моделлю Go, зокрема GPT, Gemini та відкритими моделями. Якщо модель
не підтримує Anthropic Messages, Console перетворює запит на потрібний формат.

<Callout>
  [Console CLI](/uk/docs/console/harnesses#console-cli) налаштовує Claude Code однією командою, включно з політиками,
  MCP-серверами, навичками та інструкціями робочого простору. Виконайте `npx @opencode/console setup claude-code`.
  Кроки нижче показують ручне налаштування.
</Callout>

```bash
export ANTHROPIC_BASE_URL="https://opencode.ai/inference/anthropic"
export ANTHROPIC_AUTH_TOKEN="oc_sk_..."
claude --model claude-sonnet-5-5
```

Замініть `oc_sk_...` на [особистий API-ключ](/uk/docs/console/harnesses#get-an-api-key).

## Налаштування

Задайте змінні в `~/.claude/settings.json`, щоб використовувати Console у кожній сесії. Зіставте псевдоніми `opus`,
`sonnet` і `haiku` з моделями Console, щоб `/model` і фонові завдання використовували їх.

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

Claude Code додає `/v1/messages` до базової URL-адреси, тому не вказуйте цей шлях. Виконайте `/status`, щоб
переконатися, що базова URL-адреса й токен активні.

<Callout>
  Використовуйте `ANTHROPIC_AUTH_TOKEN`, а не `ANTHROPIC_API_KEY`. Якщо ви ввійшли в обліковий запис Claude, спершу
  виконайте `/logout`, щоб Claude Code не надсилав до Console дані авторизації цього облікового запису.
</Callout>

## Go

Використовуйте базову URL-адресу Go і ключ із робочого простору з підпискою [Go](/uk/docs/console/go).

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/go/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "minimax-m3",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

## Моделі

Використовуйте будь-який ID моделі з таблиці [Console](/uk/docs/console/models#endpoints) або
[Go](/uk/docs/console/go#endpoints). Перемикайте моделі в сесії за допомогою `/model` або виберіть одну для одного запуску.

```bash
claude --model gpt-6.1-sol
```

## Console MCP

Додайте сервер [Console MCP](/uk/docs/console/harnesses#console-mcp) для всіх ваших проєктів.

```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```

Виконайте `/mcp` у Claude Code, виберіть `opencode-console` і увійдіть через браузер.