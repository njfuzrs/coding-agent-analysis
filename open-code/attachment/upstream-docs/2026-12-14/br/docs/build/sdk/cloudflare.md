---
url: https://opencode.ai/br/docs/build/sdk/cloudflare/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 7c9b2016015ee41b00d6f28c4f4f9fc46bef1d06212a17f9161ab177a3f93646
---
# Cloudflare

Use `@opencode/sdk/workerd` dentro de um Cloudflare Durable Object. Este perfil usa o armazenamento SQLite do objeto,
persiste eventos duráveis para permitir a recuperação se a instância for removida da memória e substitui os serviços locais de sistema de arquivos e de processos que não estão disponíveis.

```sh
bun add @opencode/sdk
```

Mantenha um host durante toda a vida da instância do Durable Object em vez de criar um a cada requisição.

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

`blockConcurrencyWhile` mantém todo evento do Durable Object bloqueado até o host ficar pronto e reinicia o objeto se
a inicialização falhar. A Promise armazenada dá aos handlers de requisição acesso direto ao mesmo host após a inicialização.

```ts
constructor(state: DurableObjectState) {
  this.opencode = state.blockConcurrencyWhile(() =>
    OpenCodeWorkerd.create({ storage: state.storage }),
  )
}
```

O Wrangler seleciona as implementações do OpenCode compatíveis com Workerd pela condição de pacote `workerd`. A Cloudflare pode remover
um Durable Object da memória sem executar a limpeza. Por isso, o funcionamento correto não depende de uma chamada a `close()`.

```jsonc title="wrangler.jsonc"
{
  "compatibility_flags": ["nodejs_compat"]
}
```

## Encaminhar requisições de saída

Passe `fetch` para encaminhar as requisições HTTP de saída do OpenCode (configuração do OpenCode Console, requisições de modelo, web fetch e
pesquisa, configuração well-known e servidores MCP remotos) por um handler personalizado, como um Service Binding. O código de agente no
Code Mode continua usando `globalThis.fetch`.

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

Personalize a sua instância do OpenCode registrando plugins empacotados com o seu
Worker. Passe plugins para `OpenCodeWorkerd.create()` para personalizar agentes, modelos,
ferramentas e outros comportamentos:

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

Consulte a [documentação completa de plugins](/br/docs/build/plugins/server) para hooks de plugin,
transformações, ferramentas e o contexto completo de plugin.