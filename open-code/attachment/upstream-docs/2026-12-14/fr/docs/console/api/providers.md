---
url: https://opencode.ai/fr/docs/console/api/providers/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 5c17eca482f63641b669793b7bbfc51e3c0b3ca0749f2fe7b3425f223a6b523c
---
# API des fournisseurs

Chaque [fournisseur](/fr/docs/console/providers) connecté à votre espace de travail est accessible via la passerelle Console à une URL dédiée. OpenCode l’utilise automatiquement après `/connect` ; appelez-la directement pour utiliser les mêmes fournisseurs depuis vos propres outils. La Console ajoute le secret d’authentification du fournisseur avant de transmettre la requête, de sorte que ce secret ne quitte jamais l’espace de travail.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-v4.1-flash",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

## URL du fournisseur

Copiez l’**Console API URL** depuis la page du fournisseur sous **Providers**.

```text
https://opencode.ai/inference/custom/<connection_id>
```

## Authentification

Remplacez `<token>` par une [clé de compte de service](/fr/docs/console/api#service-accounts) créée dans Console. Console la remplace par le secret d’authentification de la connexion avant de transmettre la requête.

```text
Authorization: Bearer <token>
```

Console lit aussi la clé dans `x-api-key`, `api-key` ou `x-goog-api-key`, afin que les SDK de fournisseurs fonctionnent si vous les configurez avec l’URL d’API de la Console.

## Endpoints

Ajoutez le chemin d’API du fournisseur à l’URL d’API Console. Console transmet la requête à l’URL de base de la connexion et renvoie la réponse du fournisseur inchangée.

| Format | Chemin |
| --- | --- |
| Chat Completions | `/chat/completions` |
| Responses API | `/responses` |
| Anthropic Compatible | `/messages` |
| Google Generative AI | `/models/<model>:generateContent` |
| Embeddings | `/embeddings` |

Envoyez l’ID de modèle tel qu’il apparaît sur la page du fournisseur. Lorsqu’un modèle a un ID d’API différent en amont, Console le réécrit. Les requêtes vers des modèles non activés sur la connexion sont rejetées.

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

`max_tokens` est requis.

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

Le modèle et la méthode font partie du chemin. Remplacez `:generateContent` par `:streamGenerateContent` pour recevoir la réponse en continu.

```bash
curl -X POST "https://opencode.ai/inference/custom/conn_.../models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

## Utilisation

Le coût des requêtes est imputé aux [budgets](/fr/docs/console/budgets) selon la tarification définie sur chaque modèle. Le fournisseur vous facture les tokens.