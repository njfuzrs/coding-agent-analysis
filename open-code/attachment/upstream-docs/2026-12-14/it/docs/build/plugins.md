---
url: https://opencode.ai/it/docs/build/plugins/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: d51c49a38151ee82b6bbcf37464576d62d016cc79e90c6a071bff14378ab8cdd
---
# Creare plugin

I plugin modificano il comportamento di OpenCode e aggiungono nuove funzionalità. Un plugin è un pacchetto con una parte server, una parte TUI, una parte GUI
o qualsiasi combinazione.

```ts title=".opencode/plugins/example/index.ts"
import { Plugin } from "@opencode/plugin"

export default Plugin.define({
  id: "example",
  async setup(ctx) {
    await ctx.storage.set("loaded", true)
  },
})
```

Per migrare un plugin OpenCode 1 esistente, segui la [guida alla migrazione dei plugin V1](/it/docs/build/plugins/migrate-v1).

## Parti

Il pacchetto esporta ogni parte separatamente. Una sola dipendenza, `@opencode/plugin`, fornisce l'SDK per tutte le parti.

```json title="package.json"
{
  "name": "opencode-acme-plugin",
  "version": "1.0.0",
  "type": "module",
  "exports": {
    ".": "./src/index.ts",
    "./tui": "./src/tui.tsx",
    "./gui-experimental": "./dist/gui-experimental.cjs",
    "./rpc": "./src/rpc.ts"
  },
  "files": ["src", "dist"],
  "dependencies": {
    "@opencode/plugin": "latest"
  }
}
```

- **Server** (`.` o `./server`) viene eseguito nel server OpenCode con `@opencode/plugin`. Aggiunge strumenti, hook,
  integrazioni, comandi e agenti. Vedi [Server](/it/docs/build/plugins/server) o [Plugin Effect](/it/docs/build/plugins/effect)
  per l'API Effect.
- **TUI** (`./tui`) viene eseguita nell'interfaccia del terminale con `@opencode/plugin/tui`. Vedi [TUI](/it/docs/build/plugins/cli).
- **GUI** (`./gui-experimental`) esegue il suo `setup` in ogni finestra di OpenCode Desktop e il suo `main` nel
  processo principale dell'app desktop, con `@opencode/plugin/gui`. Vedi [GUI](/it/docs/build/plugins/gui).
- **RPC** (`./rpc`) è un contratto tipizzato che la parte server implementa e che le altre parti e i client chiamano. Vedi
  [RPC](/it/docs/build/plugins/rpc).

L'`id` del plugin viene dal `Plugin.define` della sua parte server. Un pacchetto con una parte GUI e nessuna parte server prende
il nome del pacchetto (o il nome di una directory locale) come `id`. Una parte TUI dichiara il proprio `id`; una parte GUI non ne dichiara nessuno e
prende quello del plugin.

## Caricamento

I plugin sotto `.opencode/plugins/` vengono caricati automaticamente, come l'esempio locale qui sopra. Per caricare pacchetti pubblicati o
directory di plugin da altre posizioni, aggiungili a `plugins` in `opencode.json(c)`:

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": [
    "opencode-acme-plugin",
    "opencode-acme-plugin@1.2.0",
    "@acme/opencode-plugin",
    "./plugins/local",
    "../shared/plugin",
    "/absolute/path/plugin",
    "file:///home/me/plugins/local",
    {
      "package": "@acme/opencode-plugin",
      "options": {
        "agent": "reviewer",
        "strict": true,
      },
    },
  ],
}
```

- Una voce carica ogni parte. La TUI carica le parti TUI dei plugin che il suo server carica, e OpenCode Desktop carica
  le parti GUI dei plugin nel tuo `opencode.json(c)` globale.
- Un pacchetto con solo una parte TUI va invece in [`cli.json`](/it/docs/cli/plugins).
- Una directory di plugin locale con `name` ed `exports` in `package.json` carica le sue parti tramite quelli, come il pacchetto
  pubblicato. Senza, usa i nomi dei file alla radice: `server` (altrimenti `index`), `tui` e `rpc` con estensione `.ts`,
  `.tsx` o `.js`, e `gui-experimental.cjs` (o `.js`).
- Vedi [Configurare i plugin](/it/docs/plugins) per ulteriori opzioni di caricamento e configurazione.

## Pubblicazione

Un plugin pubblicato è un pacchetto npm con il `package.json` qui sopra. Le sue parti usano gli stessi default export di un plugin
locale.

```bash
npm publish
```

- Esporta `./rpc` quando altri plugin e client devono importare il tuo [contratto RPC](/it/docs/build/plugins/rpc) senza caricare
  la tua implementazione.
- Compila il bundle GUI prima di pubblicare e includilo tramite `files`. Vedi
  [Compilare il bundle](/it/docs/build/plugins/gui#build-the-bundle).
- Usa versioni compatibili con la release di OpenCode a cui miri e prova il pacchetto installato, non solo una
  copia collegata nello spazio di lavoro. Pubblica un aggiornamento compatibile del plugin quando adotti un contratto API più recente.

<CardGroup cols={2}>
  <Card title="Server" href="/build/plugins/server">
    Aggiungi strumenti, hook, integrazioni, comandi e agenti nel server OpenCode.
  </Card>
  <Card title="TUI" href="/build/plugins/cli">
    Aggiungi comandi, route, slot e renderer Markdown all'interfaccia del terminale.
  </Card>
  <Card title="GUI" href="/build/plugins/gui">
    Aggiungi pannelli, comandi, pagine di impostazioni e integrazioni native a OpenCode Desktop.
  </Card>
  <Card title="RPC" href="/build/plugins/rpc">
    Esponi metodi ed eventi tipizzati dalla parte server alle altre parti e ai client.
  </Card>
</CardGroup>