---
url: https://opencode.ai/br/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 794474fb82d8c083f20f184088f1f84a77ff83be382cc13a515c741eeee3c419
---
# Hermes

O [Hermes Agent](https://hermes-agent.nousresearch.com) inclui provedores OpenCode para pagamento por uso e Go. Ele escolhe a
API certa para cada modelo pago ou do Go. Os modelos de chat grátis exigem o OpenCode e retornam HTTP `403` pelo Hermes.

<Callout>
  A [CLI do Console](/br/docs/console/harnesses#console-cli) configura o Hermes com um comando, incluindo as políticas, os
  servidores MCP, as skills e as instruções do espaço de trabalho. Execute `npx @opencode/console setup hermes`. Os passos abaixo configuram tudo manualmente.
</Callout>

| Provedor       | Plano          | Variável da chave      |
| -------------- | -------------- | ---------------------- |
| `opencode-zen` | Pagamento por uso | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## Configurar

Execute a configuração de modelos e selecione **OpenCode Zen** para pagamento por uso ou **OpenCode Go** para Go.

```bash
hermes model
```

Cole uma [chave de API pessoal](/br/docs/console/harnesses#get-an-api-key) e escolha um modelo. O Hermes salva a
chave em `~/.hermes/.env` e a seleção em `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>O Go exige um ID de sessão em toda requisição. A partir da v0.21.6, o Hermes envia esse ID automaticamente.</Callout>

## Modelos

Use IDs de modelo da tabela do [Console](/br/docs/console/models#endpoints) ou do [Go](/br/docs/console/go#endpoints) sem prefixo.
Troque de modelo durante a sessão com `/model` ou escolha outro modelo só para uma execução.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

Adicione o servidor [Console MCP](/br/docs/console/harnesses#console-mcp) com OAuth e entre pelo navegador.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Ou adicione-o a `~/.hermes/config.yaml` e execute `/reload-mcp` em uma sessão.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```