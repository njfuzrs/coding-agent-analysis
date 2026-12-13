---
url: https://opencode.ai/ru/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: b6c8f8a8d553c4d6b71255c9be4c210c01f923180d32ebe3c8f1245ab6cf46ca
---
# Raycast

Используйте модели Console и Go в Raycast AI Chat, Quick AI и AI Commands через [расширение OpenCode](https://www.raycast.com/vimtor/opencode). Модели, предоставляемые расширениями, требуют [Raycast Pro](https://www.raycast.com/pro).

## Настройка

Расширение загружает модели, включённые в вашем рабочем пространстве, и относит расходы по запросам на это рабочее пространство. Выбирайте платные модели или модели Go: бесплатные чат-модели доступны только в OpenCode, а запросы к ним из Raycast возвращают HTTP `403`.

1. Установите расширение из Raycast Store.
2. Создайте [личный API-ключ](/ru/docs/console/harnesses#get-an-api-key) и вставьте его в настройку **API Key** расширения.
3. Разрешите расширению добавлять модели в меню выбора моделей Raycast.

Запустите **Refresh Models** после включения или отключения моделей в Console.

```text
Refresh Models
```

## Go

Используйте ключ рабочего пространства с подпиской [Go](/ru/docs/console/go). Тогда расширение покажет модели Go в меню выбора модели.

## MCP Console

Добавьте сервер [MCP Console](/ru/docs/console/harnesses#console-mcp) командой **Install MCP Server**.

| Поле       | Значение                          |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth Type | Dynamic                           |

Raycast просит войти при первом использовании сервера.