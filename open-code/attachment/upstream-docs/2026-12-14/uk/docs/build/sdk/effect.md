---
url: https://opencode.ai/uk/docs/build/sdk/effect/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 2df6a39271e3ce0a1ddb113c11d6564608ac978499971db8f81a318b06047924
---
# Effect SDK

`@opencode/sdk/effect` — це вбудований SDK, нативний для Effect. Операції повертають типізовані Effect і Stream, а закриття
відповідного Scope звільняє маршрутизатор, служби Location, файбери й реєстрації плагінів.

```sh
bun add @opencode/sdk effect@4.0.1
```

## Створення хоста

Створіть хост усередині `Effect.scoped`, а потім використовуйте його згенеровані групи API або псевдонім `sessions`.

```ts
import { AbsolutePath, Location, OpenCode } from "@opencode/sdk/effect"
import { Effect } from "effect"

const program = Effect.scoped(
  Effect.gen(function* () {
    const opencode = yield* OpenCode.create()
    const session = yield* opencode.sessions.create({
      location: Location.Ref.make({ directory: AbsolutePath.make("/workspace") }),
    })
    yield* opencode.sessions.prompt({
      sessionID: session.id,
      text: "Review the current changes",
    })
    return session
  }),
)

const session = await Effect.runPromise(program)
```

Вбудований хост використовує ті самі значення схем, оголошені помилки, параметри запитів і Stream, що й
`@opencode/client/effect`.

```ts
const info = yield* opencode.server.info()
const sessions = yield* opencode.sessions.list()
```

## Потокові події

Потокові ендпоінти повертають значення Effect `Stream`. Якщо споживачі мають працювати у фоні, запускайте
їх в окремих файберах у межах Scope хоста.

```ts
import { Effect, Stream } from "effect"

yield* opencode.events.subscribe().pipe(
  Stream.runForEach((event) => Effect.logInfo("OpenCode event", { type: event.type })),
  Effect.forkScoped,
)
```

## Налаштування

Налаштуйте свій екземпляр OpenCode, зареєструвавши Effect-плагіни. Використовуйте вбудований
хост, щоб налаштувати агентів, моделі, інструменти та іншу поведінку:

```ts
import { Plugin } from "@opencode/plugin/effect"
import { Effect } from "effect"

const plugin = Plugin.define({
  id: "customize-agent",
  effect: (ctx) =>
    Effect.gen(function* () {
      const agent = ctx.agent
      yield* agent.transform((agents) => {
        agents.update("build", (agent) => {
          agent.description = "Builds features and fixes bugs for our team"
        })
      })
    }),
})

yield* opencode.plugin(plugin)
```

Дивіться [повну документацію з Effect-плагінів](/uk/docs/build/plugins/effect), щоб дізнатися про хуки
плагінів, перетворення, інструменти й повний контекст плагіна.

## Layer

Використовуйте `OpenCode.layer()`, коли вбудований хост має бути службою застосунку.

```ts
import { OpenCode } from "@opencode/sdk/effect"
import { Effect } from "effect"

const program = Effect.gen(function* () {
  const opencode = yield* OpenCode.Service
  return yield* opencode.server.info()
})

const health = await Effect.runPromise(program.pipe(Effect.provide(OpenCode.layer())))
```