---
url: https://opencode.ai/br/docs/console/harnesses/codex/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 6e2ceb49df1ffd003d94605489a57cb0b6446fa60d2db9af0ffe7adc3ff2960f
---
# Codex

O Codex usa a API OpenAI Responses. Configure-o para acessar o Console e use qualquer modelo pago ou do Go, incluindo Claude, Gemini e
modelos abertos. O Console traduz a requisição para modelos que não aceitam Responses.

<Callout>
  A [CLI do Console](/br/docs/console/harnesses#console-cli) configura o Codex com um comando, incluindo as políticas, os
  servidores MCP, as skills e as instruções do espaço de trabalho. Execute `npx @opencode/console setup codex`. Os passos abaixo configuram tudo manualmente.
</Callout>

## Configurar

Adicione o Console como provedor de modelos em `~/.codex/config.toml` e torne-o o padrão.

```toml title="~/.codex/config.toml"
model = "gpt-6.1-sol"
model_provider = "opencode"

[model_providers.opencode]
name = "OpenCode Console"
base_url = "https://opencode.ai/inference/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

O Codex acrescenta `/responses` à URL base e lê a chave de `env_key`. Crie uma
[chave de API pessoal](/br/docs/console/harnesses#get-an-api-key) e exporte-a.

```bash
export OPENCODE_API_KEY="oc_sk_..."
codex
```

<Callout>
  O Codex só lê provedores de modelos de `~/.codex/config.toml`. O `.codex/config.toml` de um projeto não consegue defini-los.
</Callout>

## Go

Use a URL base do Go e uma chave de um espaço de trabalho com assinatura [Go](/br/docs/console/go).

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

Defina `model` com qualquer ID de modelo da tabela do [Console](/br/docs/console/models#endpoints) ou do [Go](/br/docs/console/go#endpoints). Substitua-o
em uma execução com `--model`.

```bash
codex --model claude-sonnet-5-5
```

O Codex não conhece a janela de contexto nem as configurações de raciocínio de modelos fora do catálogo dele. Ele usa padrões genéricos
para esses modelos e exibe um aviso, que você pode ignorar.

## Profiles

Use um profile para ter acesso tanto ao pagamento por uso quanto ao Go. Defina os dois provedores em `~/.codex/config.toml` e depois adicione um
arquivo de profile que selecione o Go.

```toml title="~/.codex/go.config.toml"
model = "kimi-k3"
model_provider = "opencode-go"
```

```bash
codex --profile go
```

## Console MCP

Adicione o servidor [Console MCP](/br/docs/console/harnesses#console-mcp) e entre pelo navegador.

```bash
codex mcp add opencode-console --url https://opencode.ai/console/mcp
```

Se o login não começar automaticamente, inicie-o manualmente.

```bash
codex mcp login opencode-console
```