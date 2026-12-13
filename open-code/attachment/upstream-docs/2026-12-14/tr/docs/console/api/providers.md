---
url: https://opencode.ai/tr/docs/console/api/providers/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 74815f9ed6448d21eb3f2b918bbd3eebb77b99e3a4877b94700f1aa63588d6cb
---
# Providers API

Çalışma alanınıza bağlı her [sağlayıcı](/tr/docs/console/providers), Console ağ geçidi üzerinden kendi URL'sinde sunulur.
OpenCode `/connect` sonrasında onu otomatik olarak kullanır; aynı sağlayıcıları kendi araçlarınızdan kullanmak için
doğrudan çağırın. Console iletmeden önce sağlayıcı kimlik bilgisini ekler; böylece sağlayıcı sırrı çalışma alanından
hiç çıkmaz.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

## Sağlayıcı URL'si

**Providers** altındaki sağlayıcı sayfasından **Console API URL** değerini kopyalayın.

```text
https://opencode.ai/inference/custom/<connection_id>
```

## Kimlik doğrulama

`<token>` yerine Console'da oluşturulmuş bir [hizmet hesabı anahtarı](/tr/docs/console/api#service-accounts) koyun. Console
iletmeden önce onu bağlantının kimlik bilgisiyle değiştirir.

```text
Authorization: Bearer <token>
```

Console ayrıca anahtarı `x-api-key`, `api-key` veya `x-goog-api-key` üzerinden okur; böylece sağlayıcı SDK'ları Console
API URL'sine yönlendirildiğinde çalışır.

## Endpoint'ler

Sağlayıcının API yolunu Console API URL'sinin sonuna ekleyin. Console, isteği bağlantının base URL'sine iletir ve sağlayıcının yanıtını değiştirmeden döndürür.

| Biçim                | Yol                               |
| -------------------- | --------------------------------- |
| Chat Completions     | `/chat/completions`               |
| Responses API        | `/responses`                      |
| Anthropic Compatible | `/messages`                       |
| Google Generative AI | `/models/<model>:generateContent` |
| Embeddings           | `/embeddings`                     |

Model kimliğini sağlayıcı sayfasında göründüğü şekliyle gönderin. Bir modelin yukarı akışta farklı bir API kimliği
olduğunda Console onu yeniden yazar. Bağlantıda etkin olmayan modeller için istekler reddedilir.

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

`max_tokens` zorunludur.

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

Model adı ve yöntem, istek yolunun parçasıdır. Yanıtı akış olarak almak için `:generateContent` yerine `:streamGenerateContent` kullanın.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

## Kullanım

İstekler her modelde ayarlı fiyatlandırmayı kullanarak [bütçelere](/tr/docs/console/budgets) sayılır. Token'lar için sağlayıcı sizi
faturalandırır.