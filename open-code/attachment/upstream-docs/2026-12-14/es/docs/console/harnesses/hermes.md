---
url: https://opencode.ai/es/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: d08120b2202626176101bf99c66cc8d4fb8ccd6798743bf66e100fd9e101e74a
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) incluye proveedores de OpenCode para el pago por uso y Go. Elige la
API adecuada para cada modelo de pago o de Go. Los modelos de chat del nivel gratuito requieren OpenCode; si los llamas desde Hermes, recibes HTTP `403`.

<Callout>
  La [CLI de Console](/es/docs/console/harnesses#console-cli) configura Hermes con un solo comando, incluidas las políticas del
  espacio de trabajo, los servidores MCP, las skills y las instrucciones. Ejecuta `npx @opencode/console setup hermes`. Los pasos siguientes lo configuran
  a mano.
</Callout>

| Proveedor      | Plan          | Variable para la clave |
| -------------- | ------------- | ---------------------- |
| `opencode-zen` | Pago por uso  | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## Configurar

Abre el asistente de configuración de modelos y selecciona **OpenCode Zen** para el pago por uso o **OpenCode Go** para Go.

```bash
hermes model
```

Pega una [clave de API personal](/es/docs/console/harnesses#get-an-api-key) y elige un modelo. Hermes guarda la
clave en `~/.hermes/.env` y la selección en `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go requiere un ID de sesión en cada solicitud. Hermes v0.21.6 y posteriores lo envían automáticamente.</Callout>

## Modelos

Usa los ID de modelo de la tabla de [Console](/es/docs/console/models#endpoints) o [Go](/es/docs/console/go#endpoints) sin prefijo.
Cambia de modelo en una sesión con `/model`, o elige uno para una sola ejecución.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## MCP de Console

Agrega el servidor [MCP de Console](/es/docs/console/harnesses#console-mcp) con OAuth y luego inicia sesión desde el navegador.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

O agrégalo a `~/.hermes/config.yaml` y ejecuta `/reload-mcp` en una sesión.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```