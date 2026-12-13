---
url: https://opencode.ai/br/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: bffce42ec50c86a367f20b2ab5188bbe7b84593b5e46ab63d0278cb1e0435e70
---
# Raycast

Use modelos do Console e do Go no Raycast AI Chat, Quick AI e AI Commands com a
[extensão do OpenCode](https://www.raycast.com/vimtor/opencode). Modelos fornecidos por extensões exigem o
[Raycast Pro](https://www.raycast.com/pro).

## Configurar

A extensão carrega os modelos ativados no seu espaço de trabalho, e o uso é cobrado nesse mesmo espaço. Escolha modelos pagos ou do Go:
os modelos de chat grátis só funcionam no OpenCode e retornam HTTP `403` no Raycast.

1. Instale a extensão na Raycast Store.
2. Crie uma [chave de API pessoal](/br/docs/console/harnesses#get-an-api-key) e cole no campo **API Key** nas preferências da extensão.
3. Permita que a extensão forneça modelos no seletor de modelos do Raycast.

Execute **Refresh Models** depois de ativar ou desativar modelos no Console.

```text
Refresh Models
```

## Go

Use uma chave de um espaço de trabalho com assinatura [Go](/br/docs/console/go). A extensão então lista os modelos do Go no
seletor de modelos.

## Console MCP

Adicione o servidor [Console MCP](/br/docs/console/harnesses#console-mcp) com o comando **Install MCP Server**.

| Campo      | Valor                             |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth Type | Dynamic                           |

O Raycast pede que você entre na primeira vez que usar o servidor.