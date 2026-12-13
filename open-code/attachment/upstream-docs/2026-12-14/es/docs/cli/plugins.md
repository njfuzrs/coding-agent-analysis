---
url: https://opencode.ai/es/docs/cli/plugins/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 5191d7989ce411d527191a279eac82a850c823845b4426384c334f028476c935
---
# Plugins de la CLI

La CLI carga automáticamente los plugins configurados en `opencode.json(c)` que exponen un componente de TUI. Para aprender a
crear plugins, consulta [Crear plugins](/es/docs/build/plugins). No necesitas agregar el mismo paquete a `cli.json`. La CLI
obtiene la lista de plugins activos del servidor de OpenCode conectado, así que esto también funciona cuando el servidor es remoto.

Usa `cli.json` para los plugins exclusivos de la CLI. Estos plugins se ejecutan localmente en el terminal y siguen activos cuando la CLI se conecta
a un servidor remoto:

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

Las entradas se procesan en orden. Antepón `-` a un ID o comodín para deshabilitar los plugins que coincidan:

```json title="cli.json"
{
  "plugins": ["*", "-opencode.notifications", "-team.*"]
}
```

Pasa las opciones del plugin en un objeto:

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

OpenCode también descubre plugins en el directorio de configuración global y en los directorios `.opencode` del proyecto. Cada plugin usa
la misma estructura que un paquete publicado, con los puntos de entrada del servidor y de la TUI juntos.

```text title="Plugin discovery paths"
<global-config>/plugins/status/index.ts
<global-config>/plugins/status/tui.ts
<project>/.opencode/plugins/status/index.ts
<project>/.opencode/plugins/status/tui.ts
```

Los plugins descubiertos pueden importar `@opencode/plugin/tui` directamente; OpenCode resuelve el paquete en tiempo de ejecución. Consulta
[Crear plugins de TUI](/es/docs/build/plugins/cli) para ver ejemplos.