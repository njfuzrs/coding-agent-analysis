---
url: https://opencode.ai/br/docs/console/members/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 9bcda2284efde4498ac2f16ae51c420fd8a2769c2ecd6f34b92f81c450b89c42
---
# Membros

Proprietários e admins gerenciam os membros em **Settings › Members**. Abra a página de um membro para ver seu uso e suas políticas de orçamento.

## Convidar membros

1. Abra **Settings › Members** e clique em **Invite Members**.
2. Adicione um ou mais endereços de email. Separe-os com espaços, vírgulas ou ponto e vírgula, ou cole uma lista.
3. Clique em **Send invitations**.

Cada pessoa recebe um email com o título **Join Acme Inc. on OpenCode** e um botão **Join workspace**.

Os convites expiram após 7 dias. Todos entram como **Member**; [mude a função](#change-a-role) depois que entrarem.

<Callout>
  No [OpenCode Go](/br/docs/console/go) e no Go Plus, as pessoas que você convida usam os modelos grátis ou o saldo do espaço de
  trabalho. Para dar a cada pessoa limites próprios do Go, mude para o Go Teams ($20 por membro por mês, a partir de um
  membro). Cada membro que entra custa $20 por mês a partir da data de entrada.
</Callout>

Os membros também podem entrar automaticamente:

- O [SSO](/br/docs/console/sso#automatic-membership) adiciona pessoas dos seus domínios de email verificados no primeiro login.
- A [sincronização de diretório](/br/docs/console/scim) adiciona ou remove pessoas conforme você concede ou revoga o acesso delas no seu provedor de identidade.

## Aceitar um convite

A pessoa convidada precisa entrar com o endereço de email para o qual o convite foi enviado. Há duas formas de aceitar:

- Clique em **Join workspace** no email de convite e entre ou crie uma conta.
- Entre no Console, abra o menu do espaço de trabalho e clique em **Join** em **Pending invitations**.

Se ela tiver entrado com outra conta, o Console pede que clique em **Sign out and continue** e entre com o email que recebeu o convite.

## Gerenciar convites pendentes

Os convites pendentes aparecem na tabela de membros como **Pending · Expires** seguido da data, ou **Expired**.

| Ação     | Como                                                                                               |
| -------- | -------------------------------------------------------------------------------------------------- |
| Reenviar | **⋯ › Resend invitation**. Envia um novo link válido por 7 dias; o link antigo deixa de funcionar. |
| Revogar  | **⋯ › Remove...**. O link deixa de funcionar imediatamente.                                        |

## Mudar uma função

Abra o menu de funções na linha de um membro e escolha **Member**, **Admin** ou **Owner**.

Você só pode atribuir funções de nível igual ou inferior ao seu. O espaço de trabalho sempre precisa ter pelo menos um proprietário. Consulte
[Funções](/br/docs/console/workspaces#roles).

## Remover um membro

1. Clique em **⋯ › Remove...** na linha do membro.
2. Confirme com **Remove member**.

O acesso é revogado imediatamente, e você pode convidar a pessoa de novo mais tarde. O uso anterior dela permanece nos relatórios do espaço de trabalho.

Remover um membro também revoga as chaves de API que ele criou no espaço de trabalho, incluindo chaves de conta de serviço. As contas de serviço
em si permanecem, e as chaves criadas por outras pessoas continuam funcionando. Consulte [Revogação](/br/docs/console/api#revocation).

## Detalhes do membro

Clique em um membro para ver o orçamento mensal, os modelos e clientes que ele usa, os gráficos de uso e os logs de requisições. Daqui
você pode definir o [orçamento](/br/docs/console/budgets#member-budgets) dele e exportar o uso como CSV.