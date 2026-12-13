---
url: https://opencode.ai/br/docs/console/api/providers/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 2efe36aec50bc9912d594020c083ecc47563f5706591e7073c3abddf12964cb2
---
# API de provedores

Cada [provedor](/br/docs/console/providers) conectado ao seu espaço de trabalho tem uma URL própria no gateway do Console.
O OpenCode usa essa URL automaticamente após `/connect`. Para acessar os mesmos provedores nas suas ferramentas, envie requisições diretamente a essa URL.
O Console adiciona a credencial do provedor antes de encaminhar, então o segredo do provedor nunca sai do espaço de trabalho.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

## URL do provedor

Copie a **Console API URL** da página do provedor em **Providers**.

```text
https://opencode.ai/inference/custom/<connection_id>
```

## Autenticação

Substitua `<token>` por uma [chave de conta de serviço](/br/docs/console/api#service-accounts) criada no Console. O Console a troca
pela credencial da conexão antes de encaminhar.

```text
Authorization: Bearer <token>
```

O Console também lê a chave de `x-api-key`, `api-key` ou `x-goog-api-key`, então os SDKs de provedor funcionam quando apontados para a
URL da API do Console.

## Endpoints

Acrescente o caminho da API do provedor à URL da API do Console. O Console encaminha a requisição para a URL base da conexão e
retorna a resposta do provedor sem alterações.

| Formato               | Caminho                              |
| -------------------- | --------------------------------- |
| Chat Completions     | `/chat/completions`               |
| Responses API        | `/responses`                      |
| Anthropic Compatible | `/messages`                       |
| Google Generative AI | `/models/<model>:generateContent` |
| Embeddings           | `/embeddings`                     |

Envie o ID do modelo como aparece na página do provedor. Quando um modelo tem um ID de API diferente no provedor, o Console o reescreve.
Requisições para modelos que não estão ativados na conexão são rejeitadas.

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

`max_tokens` é obrigatório.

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

O modelo e o método fazem parte do caminho. Substitua `:generateContent` por `:streamGenerateContent` para transmitir a
resposta em streaming.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

## Uso

As requisições contam para os [orçamentos](/br/docs/console/budgets) usando o preço definido em cada modelo. O provedor
cobra pelos tokens.