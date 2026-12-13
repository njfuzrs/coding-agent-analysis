---
url: https://opencode.ai/es/docs/console/harnesses/codex/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 57c960acdad36236af5ab8ee7c3bc5e334f5dd0bfa40607fc10960e1ccc12c82
---
# Codex

Codex usa la API OpenAI Responses. Conéctalo a Console para usar cualquier modelo de pago o de Go, incluidos Claude, Gemini y
los modelos abiertos. Console traduce la solicitud para los modelos que no aceptan Responses.

<Callout>
  La [CLI de Console](/es/docs/console/harnesses#console-cli) configura Codex con un solo comando, incluidas las políticas, los
  servidores MCP, las skills y las instrucciones del espacio de trabajo. Ejecuta `npx @opencode/console setup codex`. Los pasos siguientes lo configuran
  a mano.
</Callout>

## Configurar

Agrega Console como proveedor de modelos en `~/.codex/config.toml` y conviértelo en el predeterminado.

```toml title="~/.codex/config.toml"
model = "gpt-6.1-sol"
model_provider = "opencode"

[model_providers.opencode]
name = "OpenCode Console"
base_url = "https://opencode.ai/inference/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

Codex agrega `/responses` a la URL base y lee la clave de `env_key`. Crea una
[clave de API personal](/es/docs/console/harnesses#get-an-api-key) y expórtala.

```bash
export OPENCODE_API_KEY="oc_sk_..."
codex
```

<Callout>
  Codex solo lee los proveedores de modelos de `~/.codex/config.toml`. El archivo `.codex/config.toml` de un proyecto no puede definirlos.
</Callout>

## Go

Usa la URL base de Go y una clave de un espacio de trabajo con una suscripción de [Go](/es/docs/console/go).

```toml title="~/.codex/config.toml"
model = "kimi-k3"
model_provider = "opencode-go"

[model_providers.opencode-go]
name = "OpenCode Go"
base_url = "https://opencode.ai/inference/go/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

## Modelos

Define `model` con cualquier ID de modelo de la tabla de [Console](/es/docs/console/models#endpoints) o [Go](/es/docs/console/go#endpoints). Sobrescríbelo
para una ejecución con `--model`.

```bash
codex --model claude-sonnet-5-5
```

Codex no conoce la ventana de contexto ni los ajustes de razonamiento de los modelos que no están en su propio catálogo. Usa valores predeterminados
genéricos para ellos e imprime una advertencia que puedes ignorar.

## Profiles

Usa un profile para mantener disponibles tanto el pago por uso como Go. Define ambos proveedores en `~/.codex/config.toml`
y agrega un archivo de profile que seleccione Go.

```toml title="~/.codex/go.config.toml"
model = "kimi-k3"
model_provider = "opencode-go"
```

```bash
codex --profile go
```

## MCP de Console

Agrega el servidor [MCP de Console](/es/docs/console/harnesses#console-mcp) e inicia sesión desde el navegador.

```bash
codex mcp add opencode-console --url https://opencode.ai/console/mcp
```

Si el proceso de inicio de sesión no se abre automáticamente, inícialo de forma manual.

```bash
codex mcp login opencode-console
```