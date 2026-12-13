---
url: https://opencode.ai/de/docs/build/sdk/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 2b8c2a86a34ce6eddfc8a0de5a442a2b598c012189a3877702365f9135038c2c
---
# SDK-Überblick

`@opencode/sdk` führt OpenCode direkt in deiner Anwendung aus. Anders als der [Netzwerk-Client](/de/docs/build/client)
setzt es den OpenCode-Server selbst zusammen und leitet API-Aufrufe im Speicher über dessen HTTP-Router. Es
startet keinen HTTP-Listener und benötigt keinen zusätzlichen Netzwerkschritt zwischen Client und Server.

Für Cloudflare Durable Objects siehe die [Cloudflare-Anleitung](/de/docs/build/sdk/cloudflare).

Installiere das SDK:

```sh
bun add @opencode/sdk
```

## Host erstellen

`OpenCode.create()` gibt einen Host zurück, dessen Lebensdauer du explizit verwaltest. Nutze `await using`, um
den Router, die Location-Dienste, die Fibers und die an den Scope gebundenen Plugin-Registrierungen
freizugeben:

```ts
import { OpenCode } from "@opencode/sdk"

await using opencode = await OpenCode.create()
const session = await opencode.sessions.create({
  location: { directory: "/workspace" },
})

await opencode.sessions.prompt({
  sessionID: session.id,
  text: "Review the current changes",
})
```

Wenn explizites Ressourcenmanagement nicht verfügbar ist, rufe `await opencode.close()` direkt auf.

Der eingebettete Host verwendet dieselben Promise-Werte, deklarierten Fehler,
Request-Optionen und `AsyncIterable`-Streams wie `@opencode/client`. Er stellt den
vollständigen generierten Client bereit und ergänzt die Komfort-Aliase `sessions`
und `events` für die Session- und Event-Gruppen.

## Worktrees

Worktree-Operationen benötigen eine `projectID`. Beim Erstellen und Aktualisieren werden Konfiguration und
Plugins aus dem gespeicherten kanonischen Checkout des Projekts geladen. Beim Auflisten wird nur der
gespeicherte Bestand gelesen. Beim Entfernen werden die Plugins des kanonischen Checkouts aktiviert und die
hinterlegte Strategie verwendet. Ist sie nicht verfügbar, schlägt das Entfernen fehl.

```ts
const projectID = session.projectID
const worktree = await opencode.worktree.create({ projectID, name: "task" })
await opencode.worktree.refresh({ projectID })
await opencode.worktree.remove({ projectID, directory: worktree.directory, force: false })
```

Beim Aktualisieren werden Worktrees in den bekannten Checkout-Verzeichnissen mit allen verfügbaren Strategien
ermittelt. Registriere eine eigene Strategie über den
[Worktree-Transform eines Plugins](/de/docs/build/plugins/server#worktrees).

## Events streamen

```ts
for await (const event of opencode.events.subscribe()) {
  console.log(event.type)
}
```

Übergib ein `AbortSignal` über die generierten Request-Optionen oder brich eine
Iteration ab, um ihren Response-Body abzubrechen.

## Anpassen

Passe deine OpenCode-Instanz an, indem du Plugins registrierst. Übergib Plugins an
`OpenCode.create()`, um Agenten, Modelle, Tools und anderes Verhalten beim Start
des eingebetteten Hosts anzupassen:

```ts
import { Plugin } from "@opencode/plugin"
import { OpenCode } from "@opencode/sdk"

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

await using opencode = await OpenCode.create({ plugins: [plugin] })
```

Rufe `await opencode.plugin(plugin)` auf, um nach dem Start ein weiteres Plugin zu registrieren.

Siehe die [vollständige Plugin-Dokumentation](/de/docs/build/plugins/server) für Plugin-Hooks,
Transforms, Tools und den vollständigen Plugin-Kontext.