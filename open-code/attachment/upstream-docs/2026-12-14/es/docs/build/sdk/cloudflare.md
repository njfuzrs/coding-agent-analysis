---
url: https://opencode.ai/es/docs/build/sdk/cloudflare/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: ff9588f05f9532d93af34937a39668440a9cb2c44a4aa746067fa2ad6436fd3e
---
# Cloudflare

Usa `@opencode/sdk/workerd` dentro de un Cloudflare Durable Object. Este perfil usa el almacenamiento SQLite del objeto,
guarda eventos duraderos para que el objeto pueda recuperarse si se retira de memoria y sustituye los servicios locales
de sistema de archivos y procesos que no están disponibles.

```sh
bun add @opencode/sdk
```

Mantén un host durante toda la vida de la instancia del Durable Object en lugar de crear uno para cada solicitud.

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

`blockConcurrencyWhile` bloquea la entrega de eventos al Durable Object hasta que el host esté listo y reinicia el
objeto si falla la inicialización. Una vez iniciado, los manejadores de solicitudes acceden directamente al mismo
host mediante la Promise que se guardó.

```ts
constructor(state: DurableObjectState) {
  this.opencode = state.blockConcurrencyWhile(() =>
    OpenCodeWorkerd.create({ storage: state.storage }),
  )
}
```

Wrangler selecciona las implementaciones de OpenCode compatibles con Workerd mediante la condición de paquete `workerd`.
Cloudflare puede retirar un Durable Object de memoria sin ejecutar la limpieza, de modo que el funcionamiento correcto
no depende de que se llame a `close()`.

```jsonc title="wrangler.jsonc"
{
  "compatibility_flags": ["nodejs_compat"]
}
```

## Enrutar solicitudes salientes

Pasa `fetch` para enrutar las solicitudes HTTP salientes de OpenCode (configuración de OpenCode Console, solicitudes a los
modelos, obtención de páginas y búsqueda web, configuración well-known y servidores MCP remotos) a través de un
manejador personalizado como un Service Binding. El código del agente en
Code Mode sigue usando `globalThis.fetch`.

```ts
OpenCodeWorkerd.create({
  storage: state.storage,
  fetch: (input, init) => {
    const request = new Request(input, init)
    return new URL(request.url).hostname === "console.example.com" ? env.CONSOLE.fetch(request) : fetch(request)
  },
})
```

## Personalizar

Personaliza tu instancia de OpenCode registrando plugins incluidos en tu
Worker. Pasa plugins a `OpenCodeWorkerd.create()` para personalizar agentes, modelos,
herramientas y otro comportamiento:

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

Consulta la [documentación completa de plugins](/es/docs/build/plugins/server) para los hooks, las
transformaciones, las herramientas y el contexto completo de plugins.