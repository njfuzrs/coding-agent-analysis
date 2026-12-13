---
url: https://opencode.ai/es/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 3ead22103dd91bc9d4ad68bef9e7e086e32854421bf0a1fe2ebc5d9e88dad942
---
# Raycast

Usa los modelos de Console y Go en Raycast AI Chat, Quick AI y AI Commands a través de la
[extensión de OpenCode](https://www.raycast.com/vimtor/opencode). Los modelos que proporcionan las extensiones requieren
[Raycast Pro](https://www.raycast.com/pro).

## Configurar

La extensión carga los modelos habilitados en tu espacio de trabajo y factura su uso a ese espacio. Elige modelos de pago o de Go.
Los modelos de chat del nivel gratuito requieren OpenCode; si los llamas desde Raycast, recibes HTTP `403`.

1. Instala la extensión desde la Raycast Store.
2. Crea una [clave de API personal](/es/docs/console/harnesses#get-an-api-key) y pégala en la preferencia **API Key** de la extensión.
3. Permite que la extensión proporcione modelos en el selector de modelos de Raycast.

Ejecuta **Refresh Models** después de habilitar o deshabilitar modelos en Console.

```text
Refresh Models
```

## Go

Usa una clave de un espacio de trabajo con una suscripción de [Go](/es/docs/console/go). La extensión muestra entonces los modelos de Go en el
selector de modelos.

## MCP de Console

Agrega el servidor [MCP de Console](/es/docs/console/harnesses#console-mcp) con el comando **Install MCP Server**.

| Campo      | Valor                             |
| ---------- | --------------------------------- |
| Transporte | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| Tipo OAuth | Dynamic                           |

Raycast te pide iniciar sesión la primera vez que usa el servidor.