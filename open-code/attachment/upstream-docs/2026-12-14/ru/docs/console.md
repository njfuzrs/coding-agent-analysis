---
url: https://opencode.ai/ru/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 34f8a49f19ac4d79e88bb20273354108706f72f8f4955fc4ff10e064b6187589
---
# Введение в Console

[OpenCode Console](https://opencode.ai/console) — дополнительный сервис для тех, кто пользуется OpenCode самостоятельно или в команде.

- [Рабочие пространства](/ru/docs/console/workspaces) для совместного доступа с [командой](/ru/docs/console/members)
- [Инференс](/ru/docs/console/models) для проприетарных моделей и моделей с открытым исходным кодом
- [Провайдеры](/ru/docs/console/providers) для подключения собственных аккаунтов провайдеров через шлюз Console
- Учёт использования и управление [бюджетами](/ru/docs/console/budgets)
- Политики для всей команды, управляющие поведением OpenCode
- [Веб-поиск](/ru/docs/console/websearch)
- [Harness](/ru/docs/console/harnesses) для доступа к моделям Console из Claude Code, Codex и других агентов
- [OpenCode Go, Go Plus и Go Teams](/ru/docs/console/go) — подписки для доступа к моделям с открытым исходным кодом: $10 в месяц за Go, $40 в месяц за Go Plus и $20 за участника в месяц за Go Teams

## Начало работы

Для работы в Console не нужна команда. В каждом новом аккаунте есть рабочее пространство **Personal**, где вы единственный участник.

1. Войдите в [Console](https://opencode.ai/console).
2. Оформите [Go](/ru/docs/console/go), добавьте [кредиты](/ru/docs/console/billing#add-credits) или подключите [провайдера](/ru/docs/console/providers).
3. Выполните `/connect` в OpenCode и выберите рабочее пространство.
4. При необходимости [пригласите](/ru/docs/console/members#invite-members) команду.

```text
/connect
```

## Политики

Правила Providers и Tools со страницы Policies действуют во всех клиентах OpenCode, подключённых к рабочему пространству. Console передаёт их как положения [политики](/ru/docs/policies#console): они имеют приоритет над пользовательскими настройками и настройками проекта и вступают в силу примерно в течение минуты. Управляемые настройки и системный файл конфигурации по-прежнему имеют приоритет над политиками рабочего пространства; см. [порядок применения](/ru/docs/policies#precedence).