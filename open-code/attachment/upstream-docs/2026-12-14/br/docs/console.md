---
url: https://opencode.ai/br/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 8a1cd5576ce3ec7674998d420654b4f8ee7e77f9216befbd19a511d104e741c3
---
# Introdução ao Console

O [OpenCode Console](https://opencode.ai/console) é um serviço opcional que traz benefícios adicionais ao
usar o OpenCode, sozinho ou em equipe.

- [Espaços de trabalho](/br/docs/console/workspaces) para compartilhar acesso com sua [equipe](/br/docs/console/members)
- [Inferência](/br/docs/console/models) para modelos proprietários e de código aberto
- [Provedores](/br/docs/console/providers) para conectar suas próprias contas de provedor pelo gateway do Console
- Acompanhamento de uso e controles de [orçamento](/br/docs/console/budgets)
- Aplicação de políticas a toda a equipe para controlar o comportamento do OpenCode
- [Pesquisa na web](/br/docs/console/websearch)
- [Harnesses](/br/docs/console/harnesses) para usar modelos do Console no Claude Code, no Codex e em outros agentes
- [OpenCode Go, Go Plus e Go Teams](/br/docs/console/go), assinaturas mensais de $10, $40 e $20 por membro para acesso a modelos de código aberto

## Primeiros passos

Você não precisa de uma equipe para usar o Console. Toda conta começa com um espaço de trabalho **Personal** no qual
você é o único membro.

1. Entre no [Console](https://opencode.ai/console).
2. Assine o [Go](/br/docs/console/go), adicione [créditos](/br/docs/console/billing#add-credits) ou conecte um [provedor](/br/docs/console/providers).
3. Execute `/connect` no OpenCode e escolha o espaço de trabalho.
4. Opcionalmente, [convide](/br/docs/console/members#invite-members) sua equipe.

```text
/connect
```

## Políticas

Regras de Provedores e Ferramentas da página de Políticas valem para todo cliente do OpenCode
conectado ao espaço de trabalho. Elas são enviadas como regras de [política](/br/docs/policies#console)
que têm precedência sobre as configurações pessoais e de projeto do membro e entram em vigor
em cerca de um minuto. As preferências gerenciadas e o arquivo de configuração do sistema ainda
têm precedência sobre o espaço de trabalho; consulte [precedência](/br/docs/policies#precedence).