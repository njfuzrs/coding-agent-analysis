---
url: https://opencode.ai/pl/docs/console/api/providers/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 89547aeda6e110d99425a26f7d101c89b8d1adf65c81596909a4982e87de7248
---
# API dostawców

Każdy [dostawca](/pl/docs/console/providers) podłączony do Twojego obszaru roboczego jest udostępniany przez bramkę Console
pod własnym adresem URL. OpenCode automatycznie używa tego adresu po `/connect`. Wywołuj go bezpośrednio, aby korzystać
z tych samych dostawców we własnych narzędziach. Console dodaje poświadczenie dostawcy przed przekazaniem żądania,
więc sekret dostawcy nie opuszcza obszaru roboczego.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

## URL dostawcy

Skopiuj **Console API URL** ze strony dostawcy w sekcji **Providers**.

```text
https://opencode.ai/inference/custom/<connection_id>
```

## Uwierzytelnianie

Zastąp `<token>` [kluczem konta usługowego](/pl/docs/console/api#service-accounts) utworzonym w Console. Console zamienia go
na poświadczenie połączenia przed przekazaniem.

```text
Authorization: Bearer <token>
```

Console odczytuje klucz także z `x-api-key`, `api-key` lub `x-goog-api-key`, więc SDK dostawców działają po wskazaniu
im adresu Console API.

## Endpointy

Dopisz ścieżkę API dostawcy do adresu Console API. Console przekazuje żądanie na bazowy URL połączenia i zwraca
odpowiedź dostawcy bez zmian.

| Format               | Ścieżka                          |
| -------------------- | -------------------------------- |
| Chat Completions     | `/chat/completions`              |
| Responses API        | `/responses`                     |
| Anthropic Compatible | `/messages`                      |
| Google Generative AI | `/models/<model>:generateContent` |
| Embeddings           | `/embeddings`                    |

Wysyłaj ID modelu w postaci ze strony dostawcy. Gdy model ma inne ID API po stronie dostawcy, Console je przepisuje.
Żądania do modeli, które nie są włączone w połączeniu, są odrzucane.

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

`max_tokens` jest wymagany.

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

Model i metoda są częścią ścieżki. Zastąp `:generateContent` przez `:streamGenerateContent`, aby strumieniować
odpowiedź.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

## Użycie

Koszt żądania wlicza się do [budżetów](/pl/docs/console/budgets) według stawek ustawionych dla danego modelu. Opłaty za tokeny
nalicza dostawca.