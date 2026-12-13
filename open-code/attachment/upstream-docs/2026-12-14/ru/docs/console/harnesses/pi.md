---
url: https://opencode.ai/ru/docs/console/harnesses/pi/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 157a1e10c14b1ee282bb2a66eb6a49a173acb303f0ba9eef3acf322badadf470
---
# Pi

[Pi](https://pi.dev) включает провайдеров OpenCode для оплаты по факту и Go. Он выбирает подходящий API для каждой платной модели или модели Go. Чат-модели бесплатного уровня требуют OpenCode и возвращают HTTP `403` из Pi.

<Callout>
  [Console CLI](/ru/docs/console/harnesses#console-cli) настраивает Pi одной командой, включая политики, MCP-серверы, навыки и
  инструкции рабочего пространства. Выполните `npx @opencode/console setup pi`. Ниже описана ручная настройка.
</Callout>

| Провайдер     | Тариф          |
| ------------- | -------------- |
| `opencode`    | Оплата по факту |
| `opencode-go` | Go             |

## Настройка

Оба провайдера читают ключ из `OPENCODE_API_KEY`. Создайте [личный API-ключ](/ru/docs/console/harnesses#get-an-api-key).

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

Также можно запустить `/login` в Pi и выбрать провайдера. Pi хранит ключ в `~/.pi/agent/auth.json`.

```text
/login opencode
```

## Go

Для провайдера `opencode-go` используйте ключ рабочего пространства с подпиской [Go](/ru/docs/console/go).

```bash
pi --model opencode-go/kimi-k3
```

## Модели

Укажите модель в формате `<provider>/<model-id>`, используя ID из таблицы [Console](/ru/docs/console/models#endpoints) или [Go](/ru/docs/console/go#endpoints). Чтобы вывести список моделей, известных Pi, используйте `--list-models`.

```bash
pi --list-models opencode-go
```

Задайте модель по умолчанию в `~/.pi/agent/settings.json` или нажмите `Ctrl+S` в меню выбора модели `/model`.

```json title="~/.pi/agent/settings.json"
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```

Запустите `pi update --models`, если новая модель Console ещё не появилась.

## MCP Console

Pi v0.99.0 и новее поддерживают MCP. Добавьте сервер [MCP Console](/ru/docs/console/harnesses#console-mcp), затем войдите из браузера.

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```