---
url: https://opencode.ai/fr/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 585c22927c209a8457595be87e0e179c8befc7825bda6045ebbc4bed1d81bba0
---
# Présentation de la Console

[OpenCode Console](https://opencode.ai/console) est un service facultatif qui étend les fonctionnalités d’OpenCode, que vous l’utilisiez seul ou en équipe.

- [Espaces de travail](/fr/docs/console/workspaces) pour partager l’accès avec votre [équipe](/fr/docs/console/members)
- [Inférence](/fr/docs/console/models) pour les modèles propriétaires et open source
- [Fournisseurs](/fr/docs/console/providers) pour connecter vos propres comptes de fournisseur via la passerelle Console
- Suivi de l’utilisation et gestion des [budgets](/fr/docs/console/budgets)
- Déploiement de politiques pour encadrer le comportement d’OpenCode au sein de toute l’équipe
- [Recherche web](/fr/docs/console/websearch)
- [Harnesses](/fr/docs/console/harnesses) pour utiliser les modèles Console depuis Claude Code, Codex et d’autres agents
- [OpenCode Go, Go Plus et Go Teams](/fr/docs/console/go), des abonnements mensuels à 10 $, 40 $ et 20 $/membre pour accéder aux modèles open source

## Premiers pas

Pas besoin d’équipe pour utiliser la Console. Chaque compte dispose au départ d’un espace de travail **Personal** où vous êtes le seul
membre.

1. Connectez-vous à la [Console](https://opencode.ai/console).
2. Abonnez-vous à [Go](/fr/docs/console/go), ajoutez des [crédits](/fr/docs/console/billing#add-credits) ou connectez un [fournisseur](/fr/docs/console/providers).
3. Lancez `/connect` dans OpenCode et choisissez l’espace de travail.
4. Si besoin, [invitez](/fr/docs/console/members#invite-members) votre équipe.

```text
/connect
```

## Politiques

Les règles relatives aux fournisseurs et aux outils, définies dans la page Policies, s’appliquent à chaque client OpenCode
connecté à l’espace de travail. Elles sont transmises sous forme de directives de [politique](/fr/docs/policies#console)
qui priment sur la configuration du membre et celle de ses projets et prennent effet
en une minute environ. Les préférences gérées et le fichier de configuration système
priment toujours sur l’espace de travail ; consultez l’[ordre de priorité](/fr/docs/policies#precedence).