---
url: https://opencode.ai/uk/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 3cc1862e1b5e1154103fbf72a6a491ad4e00d94f2ba7edc7c9952e91c3831573
---
# Вступ до Console

[OpenCode Console](https://opencode.ai/console) — необов'язковий сервіс, який дає додаткові можливості
для роботи з OpenCode — самостійно або в команді.

- [Робочі простори](/uk/docs/console/workspaces) для спільного доступу з вашою [командою](/uk/docs/console/members)
- [Інференс](/uk/docs/console/models) для пропрієтарних моделей і моделей із відкритим кодом
- [Провайдери](/uk/docs/console/providers) для підключення власних облікових записів провайдерів через шлюз Console
- Відстеження використання та контроль [бюджетів](/uk/docs/console/budgets)
- Політики, що визначають поведінку OpenCode для всієї команди
- [Вебпошук](/uk/docs/console/websearch)
- [Harness](/uk/docs/console/harnesses) для використання моделей Console з Claude Code, Codex та інших агентів
- [OpenCode Go, Go Plus і Go Teams](/uk/docs/console/go) — підписки на моделі з відкритим кодом за $10 і $40 на місяць для Go і Go Plus відповідно та $20 за учасника на місяць для Go Teams

## Початок роботи

Щоб користуватися Console, команда не потрібна. Для кожного облікового запису спочатку створюється робочий простір **Personal**, у якому ви єдиний учасник.

1. Увійдіть у [Console](https://opencode.ai/console).
2. Підпишіться на [Go](/uk/docs/console/go), додайте [кредити](/uk/docs/console/billing#add-credits) або підключіть [провайдера](/uk/docs/console/providers).
3. Виконайте `/connect` в OpenCode і виберіть робочий простір.
4. За бажанням [запросіть](/uk/docs/console/members#invite-members) свою команду.

```text
/connect
```

## Політики

Правила для провайдерів та інструментів зі сторінки Policies діють у кожному клієнті OpenCode, підключеному до робочого простору. Вони надходять у вигляді [політик](/uk/docs/policies#console), які мають вищий пріоритет за конфігурацію учасника й проєкту та починають діяти приблизно за хвилину. Керовані налаштування й системний файл конфігурації мають вищий пріоритет за політики робочого простору; дивіться [порядок пріоритетів](/uk/docs/policies#precedence).