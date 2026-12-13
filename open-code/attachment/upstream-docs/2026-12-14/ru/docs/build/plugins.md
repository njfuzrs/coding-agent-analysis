---
url: https://opencode.ai/ru/docs/build/plugins/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 024e50741f6a1ca81a701d1195ab587f228a191eb16a2ad9281064812a5cf523
---
# Создание плагинов

Плагины изменяют поведение OpenCode и добавляют новые функции. Плагин — это один пакет с серверной частью, частью TUI, частью GUI или любой их комбинацией.

```ts title=".opencode/plugins/example/index.ts"
import { Plugin } from "@opencode/plugin"

export default Plugin.define({
  id: "example",
  async setup(ctx) {
    await ctx.storage.set("loaded", true)
  },
})
```

Переносите существующий плагин OpenCode 1? Следуйте [руководству по миграции плагинов V1](/ru/docs/build/plugins/migrate-v1).

## Из чего состоит плагин

Каждая часть экспортируется из пакета. Одна зависимость `@opencode/plugin` предоставляет SDK для всех частей.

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

- **Сервер** (`.` или `./server`) работает в сервере OpenCode с `@opencode/plugin`. Добавляет инструменты, хуки,
  интеграции, команды и агентов. См. [Сервер](/ru/docs/build/plugins/server) или [Effect-плагины](/ru/docs/build/plugins/effect)
  для Effect API.
- **TUI** (`./tui`) работает в терминальном интерфейсе с `@opencode/plugin/tui`. См. [TUI](/ru/docs/build/plugins/cli).
- **GUI** (`./gui-experimental`) запускает `setup` в каждом окне OpenCode Desktop и `main` в главном процессе
  десктопного приложения с `@opencode/plugin/gui`. См. [GUI](/ru/docs/build/plugins/gui).
- **RPC** (`./rpc`) — типизированный контракт, который реализует серверная часть, а вызывают другие части и клиенты. См.
  [RPC](/ru/docs/build/plugins/rpc).

`id` плагина берётся из `Plugin.define` его серверной части. Пакет с частью GUI и без серверной части берёт в качестве `id` имя пакета (или имя локального каталога). Часть TUI объявляет свой `id`; часть GUI не объявляет его и берёт идентификатор плагина.

## Загрузка

Плагины в `.opencode/plugins/` загружаются автоматически, как локальный пример выше. Чтобы загрузить опубликованные пакеты или каталоги плагинов из других мест, добавьте их в `plugins` в `opencode.json(c)`:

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

- Одна запись загружает каждую часть. TUI загружает части TUI плагинов, которые загружает его сервер, а OpenCode Desktop
  загружает части GUI плагинов из вашего глобального `opencode.json(c)`.
- Пакет только с частью TUI указывается в [`cli.json`](/ru/docs/cli/plugins).
- Если в `package.json` локального плагина заданы `name` и `exports`, его части загружаются так же, как из опубликованного пакета.
  Без них используются имена файлов в корне: `server` (иначе `index`), `tui` и `rpc` с расширением `.ts`, `.tsx` или
  `.js`, а также `gui-experimental.cjs` (или `.js`).
- О других параметрах загрузки и настройки см. [Настройка плагинов](/ru/docs/plugins).

## Публикация

Опубликованный плагин — это пакет npm с `package.json` выше. Его части используют те же экспорты по умолчанию, что и локальный плагин.

```bash
npm publish
```

- Экспортируйте `./rpc`, когда другие плагины и клиенты должны импортировать ваш [контракт RPC](/ru/docs/build/plugins/rpc), не загружая реализацию.
- Соберите бандл GUI перед публикацией и включите его через `files`. См.
  [Сборка бандла](/ru/docs/build/plugins/gui#build-the-bundle).
- Используйте версии, совместимые с релизом OpenCode, на который ориентируетесь, и тестируйте установленный пакет, а не только
  копию, подключённую через рабочее пространство менеджера пакетов. Публикуйте совместимое обновление плагина при переходе на новый контракт API.

<CardGroup cols={2}>
  <Card title="Server" href="/build/plugins/server">
    Добавляйте инструменты, хуки, интеграции, команды и агентов в сервер OpenCode.
  </Card>
  <Card title="TUI" href="/build/plugins/cli">
    Добавляйте команды, маршруты, слоты и рендереры Markdown в терминальный интерфейс.
  </Card>
  <Card title="GUI" href="/build/plugins/gui">
    Добавляйте панели, команды, страницы настроек и нативные интеграции в OpenCode Desktop.
  </Card>
  <Card title="RPC" href="/build/plugins/rpc">
    Предоставляйте типизированные методы и события из серверной части другим частям и клиентам.
  </Card>
</CardGroup>