---
url: https://opencode.ai/uk/docs/cli/plugins/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 1bb5e7c311211a4a798b410d9a797852c5c53acf4f4b95418b42f33f61e75459
---
# Плагіни CLI

CLI автоматично завантажує плагіни, налаштовані в `opencode.json(c)`, які надають компонент TUI. Щоб дізнатися,
як створювати плагіни, дивіться [Створення плагінів](/uk/docs/build/plugins). Додавати той самий пакет у `cli.json` не потрібно. CLI
отримує список активних плагінів від підключеного сервера OpenCode, тож це працює й тоді, коли сервер віддалений.

Використовуйте `cli.json` для плагінів лише для CLI. Ці плагіни працюють локально в терміналі й лишаються активними, коли CLI
підключається до віддаленого сервера:

```json title="cli.json"
{
  "plugins": [
    "opencode.example",
    "opencode.example@1.0.0",
    "@example/opencode-tui",
    "@example/opencode-tui@1.0.0",
    "./plugins/status",
    "../plugins/status",
    "/home/user/plugins/status",
    "file:///home/user/plugins/status"
  ]
}
```

Записи обробляються в порядку додавання. Поставте `-` перед ID або шаблоном, щоб вимкнути відповідні плагіни:

```json title="cli.json"
{
  "plugins": ["*", "-opencode.notifications", "-team.*"]
}
```

Передавайте параметри плагіна в об'єктній формі:

```json title="cli.json"
{
  "plugins": [
    {
      "package": "@example/opencode-tui",
      "options": {
        "compact": true
      }
    }
  ]
}
```

OpenCode також знаходить плагіни в глобальному каталозі конфігурації та в каталогах `.opencode` проєкту. Кожен плагін має
ту саму структуру, що й опублікований пакет, із серверними точками входу й точками входу TUI разом.

```text title="Plugin discovery paths"
<global-config>/plugins/status/index.ts
<global-config>/plugins/status/tui.ts
<project>/.opencode/plugins/status/index.ts
<project>/.opencode/plugins/status/tui.ts
```

Знайдені плагіни можуть імпортувати `@opencode/plugin/tui` безпосередньо. OpenCode знаходить цей пакет під час виконання.
Приклади наведено в розділі [Створення TUI-плагінів](/uk/docs/build/plugins/cli).