---
url: https://opencode.ai/br/docs/console/harnesses/pi/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 2caf629626910d99dfa1d07c82914cdc051fdc691fc034b2655fed535f889a7f
---
# Pi

O [Pi](https://pi.dev) inclui provedores OpenCode para pagamento por uso e Go. Ele escolhe a API certa para cada modelo
pago ou do Go. Os modelos de chat grátis exigem o OpenCode e retornam HTTP `403` pelo Pi.

<Callout>
  A [CLI do Console](/br/docs/console/harnesses#console-cli) configura o Pi com um comando, incluindo as políticas, os servidores
  MCP, as skills e as instruções do espaço de trabalho. Execute `npx @opencode/console setup pi`. Os passos abaixo configuram tudo manualmente.
</Callout>

| Provedor      | Plano          |
| ------------- | ------------- |
| `opencode`    | Pagamento por uso |
| `opencode-go` | Go            |

## Configurar

Os dois provedores leem a chave de `OPENCODE_API_KEY`. Crie uma [chave de API pessoal](/br/docs/console/harnesses#get-an-api-key).

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

Você também pode executar `/login` no Pi e selecionar o provedor. O Pi guarda a chave em `~/.pi/agent/auth.json`.

```text
/login opencode
```

## Go

Use o provedor `opencode-go` com uma chave de um espaço de trabalho com assinatura [Go](/br/docs/console/go).

```bash
pi --model opencode-go/kimi-k3
```

## Modelos

Selecione um modelo como `<provider>/<model-id>`, usando IDs da tabela do [Console](/br/docs/console/models#endpoints) ou do
[Go](/br/docs/console/go#endpoints). Use `--list-models` para ver a lista de modelos disponíveis no Pi.

```bash
pi --list-models opencode-go
```

Defina um padrão em `~/.pi/agent/settings.json` ou pressione `Ctrl+S` no seletor de `/model`.

```json title="~/.pi/agent/settings.json"
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```

Execute `pi update --models` quando um novo modelo do Console ainda não aparecer.

## Console MCP

O Pi oferece suporte a MCP a partir da v0.99.0. Adicione o servidor [Console MCP](/br/docs/console/harnesses#console-mcp) e entre
pelo navegador.

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```