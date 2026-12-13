---
url: https://opencode.ai/br/docs/console/harnesses/claude-code/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: e92cf9b9cbb47458375af739407aec09039e3da7a8b624febaf6221fa0ca3807
---
# Claude Code

O Claude Code usa a API Anthropic Messages. Configure-o para acessar o Console com duas variáveis de ambiente e use qualquer modelo
pago ou do Go, incluindo GPT, Gemini e modelos abertos. O Console traduz a requisição para modelos que não aceitam
Anthropic Messages.

<Callout>
  A [CLI do Console](/br/docs/console/harnesses#console-cli) configura o Claude Code com um comando, incluindo as políticas, os
  servidores MCP, as skills e as instruções do espaço de trabalho. Execute `npx @opencode/console setup claude-code`. Os passos abaixo configuram tudo
  manualmente.
</Callout>

```bash
export ANTHROPIC_BASE_URL="https://opencode.ai/inference/anthropic"
export ANTHROPIC_AUTH_TOKEN="oc_sk_..."
claude --model claude-sonnet-5-5
```

Substitua `oc_sk_...` por uma [chave de API pessoal](/br/docs/console/harnesses#get-an-api-key).

## Configurar

Defina as variáveis em `~/.claude/settings.json` para usar o Console em todas as sessões. Mapeie os aliases `opus`, `sonnet` e `haiku`
para modelos do Console, para que `/model` e as tarefas em segundo plano os usem.

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

O Claude Code acrescenta `/v1/messages` à URL base, então não inclua esse caminho. Execute `/status` para
confirmar que a URL base e o token estão ativos.

<Callout>
  Use `ANTHROPIC_AUTH_TOKEN`, não `ANTHROPIC_API_KEY`. Se você estiver conectado a uma conta Claude, execute `/logout` primeiro para que
  o Claude Code não envie as credenciais dessa conta ao Console.
</Callout>

## Go

Use a URL base do Go e uma chave de um espaço de trabalho com assinatura [Go](/br/docs/console/go).

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/go/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "minimax-m3",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

## Modelos

Use qualquer ID de modelo da tabela do [Console](/br/docs/console/models#endpoints) ou do [Go](/br/docs/console/go#endpoints). Troque de modelo em uma
sessão com `/model` ou escolha um para uma execução única.

```bash
claude --model gpt-6.1-sol
```

## Console MCP

Adicione o servidor [Console MCP](/br/docs/console/harnesses#console-mcp) para todos os seus projetos.

```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```

Execute `/mcp` no Claude Code, selecione `opencode-console` e entre pelo navegador.