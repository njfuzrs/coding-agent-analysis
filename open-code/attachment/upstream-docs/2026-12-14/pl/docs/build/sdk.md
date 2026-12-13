---
url: https://opencode.ai/pl/docs/build/sdk/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 9f4e75cd479c528a8ee55adaf1849c9d569754163a4583654b06e6e85a4f33c0
---
# Przegląd SDK

`@opencode/sdk` osadza OpenCode bezpośrednio w Twojej aplikacji. W przeciwieństwie do
[klienta sieciowego](/pl/docs/build/client) składa serwer OpenCode i kieruje wywołania API przez jego router HTTP w pamięci.
Nie otwiera nasłuchu HTTP, a wywołania między klientem a serwerem nie przechodzą przez sieć.

W przypadku Cloudflare Durable Objects zobacz [przewodnik po Cloudflare](/pl/docs/build/sdk/cloudflare).

Zainstaluj SDK:

```sh
bun add @opencode/sdk
```

## Tworzenie hosta

`OpenCode.create()` zwraca host, za którego cykl życia odpowiada kod wywołujący. Użyj `await using`, aby zwolnić jego
router, usługi Location, fibry i rejestracje pluginów związane z jego zakresem:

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

Wywołaj jawnie `await opencode.close()`, gdy jawne zarządzanie zasobami nie jest dostępne.

Osadzony host używa tych samych wartości Promise, deklarowanych błędów, opcji żądań i strumieni `AsyncIterable` co
`@opencode/client`. Udostępnia pełny wygenerowany klient i dodaje wygodne aliasy `sessions` i `events` dla grup sesji
i zdarzeń.

## Worktree

Operacje worktree wymagają `projectID`. Tworzenie i odświeżanie wczytują konfigurację i pluginy z zapisanego
kanonicznego checkoutu projektu. Lista odczytuje tylko zapisany spis; usuwanie aktywuje kanoniczne pluginy i używa
zapisanej strategii, kończąc się błędem, jeśli strategia jest niedostępna.

```ts
const projectID = session.projectID
const worktree = await opencode.worktree.create({ projectID, name: "task" })
await opencode.worktree.refresh({ projectID })
await opencode.worktree.remove({ projectID, directory: worktree.directory, force: false })
```

Odświeżanie odkrywa worktree we znanych korzeniach checkoutów, używając wszystkich dostępnych strategii. Zarejestruj
własną strategię przez [transformację worktree pluginu](/pl/docs/build/plugins/server#worktrees).

## Strumień zdarzeń

```ts
for await (const event of opencode.events.subscribe()) {
  console.log(event.type)
}
```

Przekaż `AbortSignal` przez wygenerowane opcje żądania albo opuść iterację, aby anulować treść odpowiedzi.

## Dostosowywanie

Dostosuj instancję OpenCode, rejestrując pluginy. Przekaż pluginy do `OpenCode.create()`, aby dostosować agentów,
modele, narzędzia i inne zachowania przy starcie osadzonego hosta:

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

Wywołaj `await opencode.plugin(plugin)`, aby zarejestrować kolejny plugin po starcie.

Pełną dokumentację hooków, transformacji, narzędzi i kontekstu pluginów znajdziesz w
[dokumentacji pluginów](/pl/docs/build/plugins/server).