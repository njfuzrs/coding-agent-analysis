---
url: https://opencode.ai/uk/docs/console/api/providers/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: c27a2771d153a9f231504205ed7aa948c001573c7d5108091500df6360a18af5
---
# API провайдерів

Кожен [провайдер](/uk/docs/console/providers), підключений до вашого робочого простору, обслуговується через шлюз Console за власною
URL-адресою. OpenCode використовує її автоматично після `/connect`; викликайте її напряму, щоб користуватися тими самими провайдерами зі своїх інструментів.
Console додає облікові дані провайдера перед пересиланням, тож секрет провайдера ніколи не залишає робочий простір.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

## URL-адреса провайдера

Скопіюйте **Console API URL** зі сторінки провайдера в розділі **Providers**.

```text
https://opencode.ai/inference/custom/<connection_id>
```

## Автентифікація

Замініть `<token>` на [ключ сервісного облікового запису](/uk/docs/console/api#service-accounts), створений у Console. Console замінює його на
облікові дані підключення перед пересиланням.

```text
Authorization: Bearer <token>
```

Console також читає ключ із `x-api-key`, `api-key` або `x-goog-api-key`, тож SDK провайдерів працюють, коли їх спрямовано на
URL-адресу Console API.

## Ендпоінти

Додайте шлях API провайдера до URL-адреси Console API. Console пересилає запит на базову URL-адресу підключення й
повертає відповідь провайдера без змін.

| Формат               | Шлях                              |
| -------------------- | --------------------------------- |
| Chat Completions     | `/chat/completions`               |
| Responses API        | `/responses`                      |
| Anthropic Compatible | `/messages`                       |
| Google Generative AI | `/models/<model>:generateContent` |
| Embeddings           | `/embeddings`                     |

Надсилайте ID моделі так, як його вказано на сторінці провайдера. Якщо в API провайдера модель має інший ID, Console
підставляє його. Запити до моделей, не ввімкнених для цього підключення, відхиляються.

### Chat Completions

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### Responses API

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../responses" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.1-sol",
    "input": "Say hi"
  }'
```

### Anthropic Compatible

`max_tokens` обов'язковий.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../messages" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 1024,
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### Google Generative AI

Модель і метод є частиною шляху. Замініть `:generateContent` на `:streamGenerateContent`, щоб передавати
відповідь потоком.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

## Використання

Запити зараховуються до [бюджетів](/uk/docs/console/budgets) за ціною, заданою для кожної моделі. Провайдер
виставляє вам рахунок за токени.