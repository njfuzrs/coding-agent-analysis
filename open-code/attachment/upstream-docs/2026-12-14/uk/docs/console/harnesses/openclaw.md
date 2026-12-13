---
url: https://opencode.ai/uk/docs/console/harnesses/openclaw/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: f7b9887fe8418820818556a82280cc81d14f125d6980c6cf487dba861c1e2c26
---
# OpenClaw

[OpenClaw](https://openclaw.ai) має провайдерів OpenCode для оплати за використання і для Go. Він вибирає відповідний
API для кожної платної моделі або моделі Go й надсилає ID сесії з кожним запитом Go. Моделі тарифу Free для чату
доступні лише в OpenCode: запити до них з OpenClaw повертають HTTP `403`.

<Callout>
  [Console CLI](/uk/docs/console/harnesses#console-cli) налаштовує OpenClaw однією командою, включно з політиками,
  MCP-серверами, навичками та інструкціями робочого простору. Виконайте `npx @opencode/console setup openclaw`, а потім `openclaw gateway
  restart`. Нижче наведено кроки для ручного налаштування.
</Callout>

| Провайдер     | Тариф         | Префікс моделі    |
| ------------- | ------------- | ----------------- |
| `opencode`    | Оплата за використання | `opencode/...` |
| `opencode-go` | Go            | `opencode-go/...` |

Провайдер Go постачається разом з OpenClaw. Провайдер оплати за використання — це плагін. Встановіть його, якщо
`openclaw models list` його не показує.

```bash
openclaw plugins install @openclaw/opencode-provider
```

## Вхід

Увійдіть через браузер замість вставляння ключа. Потрібен OpenClaw 2026.11.7 або новіший.

```bash
openclaw models auth login --provider opencode-go --method oauth
```

Відкрийте посилання, яке друкує OpenClaw, підтвердіть код у Console і виберіть робочий простір із підпискою
[Go](/uk/docs/console/go). OpenClaw сам зберігає й оновлює вхід.

Для кожного провайдера потрібно ввійти окремо. Щоб користуватися моделями з оплатою за використання, увійдіть також у `opencode`.

```bash
openclaw models auth login --provider opencode --method oauth
```

Також можна вибрати **OpenCode Go (browser sign-in)** під час `openclaw onboard`, за допомогою `/login` у чаті або з
**Settings › Models › Add account**.

## Використання API-ключа

Обидва провайдери читають той самий ключ із `OPENCODE_API_KEY`. Створіть
[особистий API-ключ](/uk/docs/console/harnesses#get-an-api-key) і передайте його під час початкового налаштування.

```bash
openclaw onboard --opencode-go-api-key "$OPENCODE_API_KEY"
```

Або задайте його в `~/.openclaw/openclaw.json`.

```json5 title="~/.openclaw/openclaw.json"
{
  env: { vars: { OPENCODE_API_KEY: "oc_sk_..." } },
  agents: { defaults: { model: { primary: "opencode-go/kimi-k3" } } },
}
```

Ключ із робочого простору без Go усе одно показує моделі Go, але запити до них не вдаються, доки робочий простір не
підпишеться.

## Моделі

Вибирайте модель як `<provider>/<model-id>`, використовуючи ID з таблиці [Console](/uk/docs/console/models#endpoints) або
[Go](/uk/docs/console/go#endpoints). OpenClaw читає список моделей з Console, тому нові моделі з'являються без оновлення.

```bash
openclaw models list --provider opencode-go
```

Задайте типову модель для ваших агентів.

```bash
openclaw config set agents.defaults.model.primary "opencode-go/kimi-k3"
```

## Console MCP

Додайте сервер [Console MCP](/uk/docs/console/harnesses#console-mcp) з OAuth, а потім увійдіть через браузер, поки працює шлюз.

```bash
openclaw mcp set opencode-console '{"url":"https://opencode.ai/console/mcp","transport":"streamable-http","auth":"oauth"}'
openclaw mcp login opencode-console
```