---
url: https://opencode.ai/uk/docs/build/sdk/cloudflare/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 8c8d927119eeda11026fd62b708b56fef6c1163b4d07008cf1caf8d3b4442112
---
# Cloudflare

Використовуйте `@opencode/sdk/workerd` усередині Cloudflare Durable Object. Цей профіль використовує сховище SQLite
об'єкта, зберігає події, потрібні для відновлення після вивантаження об'єкта, і замінює недоступні локальні
служби роботи з файловою системою та процесами.

```sh
bun add @opencode/sdk
```

Утримуйте один хост протягом життя екземпляра Durable Object, а не створюйте його на кожен запит.

```ts
import { OpenCodeWorkerd } from "@opencode/sdk/workerd"
import myPlugin from "./my-plugin"

export class OpenCodeDO {
  private readonly opencode: Promise<OpenCodeWorkerd.Interface>

  constructor(state: DurableObjectState) {
    this.opencode = state.blockConcurrencyWhile(() =>
      OpenCodeWorkerd.create({
        storage: state.storage,
        config: { default_agent: "build" },
        plugins: [myPlugin],
      }),
    )
  }

  async fetch() {
    const opencode = await this.opencode
    return Response.json(await opencode.server.info())
  }
}
```

`blockConcurrencyWhile` не пропускає жодну подію Durable Object, доки хост не буде готовий, і перезапускає об'єкт,
якщо ініціалізація не вдалася. Збережений Promise дає обробникам запитів прямий доступ до того самого хоста після запуску.

```ts
constructor(state: DurableObjectState) {
  this.opencode = state.blockConcurrencyWhile(() =>
    OpenCodeWorkerd.create({ storage: state.storage }),
  )
}
```

Wrangler вибирає безпечні для Workerd реалізації OpenCode через умову пакета `workerd`. Cloudflare може витіснити
Durable Object, не виконавши очищення, тож коректність не залежить від виклику `close()`.

```jsonc title="wrangler.jsonc"
{
  "compatibility_flags": ["nodejs_compat"]
}
```

## Маршрутизація вихідних запитів

Передайте `fetch`, щоб маршрутизувати вихідні HTTP-запити OpenCode (конфігурація OpenCode Console, запити до моделей, вебзавантаження й
пошук, well-known конфігурація та віддалені MCP-сервери) через власний обробник, як-от Service Binding. Код агента в
Code Mode і далі використовує `globalThis.fetch`.

```ts
OpenCodeWorkerd.create({
  storage: state.storage,
  fetch: (input, init) => {
    const request = new Request(input, init)
    return new URL(request.url).hostname === "console.example.com" ? env.CONSOLE.fetch(request) : fetch(request)
  },
})
```

## Налаштування

Налаштуйте свій екземпляр OpenCode, зареєструвавши плагіни, зібрані у вашому
Worker. Передайте плагіни в `OpenCodeWorkerd.create()`, щоб налаштувати агентів, моделі,
інструменти та іншу поведінку:

```ts
import { Plugin } from "@opencode/plugin"
import { OpenCodeWorkerd } from "@opencode/sdk/workerd"

const plugin = Plugin.define({
  id: "customize-agent",
  async setup(ctx) {
    await ctx.agent.transform((agents) => {
      agents.update("build", (agent) => {
        agent.description = "Builds features and fixes bugs for our team"
      })
    })
  },
})

await OpenCodeWorkerd.create({
  storage: state.storage,
  config: { default_agent: "build" },
  plugins: [plugin],
})
```

Дивіться [повну документацію з плагінів](/uk/docs/build/plugins/server), щоб дізнатися про хуки плагінів,
перетворення, інструменти й повний контекст плагіна.