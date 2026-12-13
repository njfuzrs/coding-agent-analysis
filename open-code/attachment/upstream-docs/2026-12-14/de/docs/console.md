---
url: https://opencode.ai/de/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: bb49478672f04a473d47b7cb0b418663426cdbf0753751f64eb04beec0abf360
---
# Einführung in die Console

Die [OpenCode Console](https://opencode.ai/console) ist ein optionaler Dienst mit zusätzlichen Funktionen für
OpenCode, ob du allein oder im Team arbeitest.

- [Workspaces](/de/docs/console/workspaces), um den Zugriff mit deinem [Team](/de/docs/console/members) zu teilen
- [Inference](/de/docs/console/models) für proprietäre und Open-Source-Modelle
- [Anbieter](/de/docs/console/providers), um deine eigenen Anbieterkonten über das Console-Gateway zu verbinden
- Nutzung erfassen und Ausgaben über [Budgets](/de/docs/console/budgets) begrenzen
- Teamweite Policies bereitstellen, um das Verhalten von OpenCode zu steuern
- [Websuche](/de/docs/console/websearch)
- [Harnesses](/de/docs/console/harnesses), um Console-Modelle aus Claude Code, Codex und anderen Agenten zu nutzen
- [OpenCode Go, Go Plus und Go Teams](/de/docs/console/go) bieten Zugriff auf Open-Source-Modelle für monatlich $10,
  $40 bzw. $20 pro Mitglied bei Go Teams

## Loslegen

Du brauchst kein Team, um die Console zu nutzen. Jedes Konto beginnt mit einem **Personal**-Workspace, in dem du das
einzige Mitglied bist.

1. Melde dich in der [Console](https://opencode.ai/console) an.
2. Abonniere [Go](/de/docs/console/go), füge [Guthaben](/de/docs/console/billing#add-credits) hinzu oder verbinde einen
   [Anbieter](/de/docs/console/providers).
3. Führe `/connect` in OpenCode aus und wähle den Workspace.
4. Lade optional dein Team [ein](/de/docs/console/members#invite-members).

```text
/connect
```

## Policies

Regeln für Anbieter und Tools auf der Policies-Seite gelten für alle OpenCode-Clients, die mit dem Workspace
verbunden sind. Sie werden als [Policy](/de/docs/policies#console)-Anweisungen bereitgestellt, haben Vorrang vor der
Benutzer- und Projektkonfiguration des Mitglieds und greifen nach etwa einer Minute. Verwaltete Einstellungen
und die Systemkonfigurationsdatei haben weiterhin Vorrang vor den Workspace-Regeln; siehe
[Rangfolge](/de/docs/policies#precedence).