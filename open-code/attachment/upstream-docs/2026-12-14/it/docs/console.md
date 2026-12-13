---
url: https://opencode.ai/it/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 767237f3b0f2200b651e3d43810da8c90895120f9e676d1ee40bc39086f6ef12
---
# Introduzione a Console

L'[OpenCode Console](https://opencode.ai/console) è un servizio opzionale che offre vantaggi aggiuntivi
nell'uso di OpenCode, da soli o in team.

- [Spazi di lavoro](/it/docs/console/workspaces) per condividere l'accesso con il tuo [team](/it/docs/console/members)
- [Inferenza](/it/docs/console/models) per modelli proprietari e open source
- [Provider](/it/docs/console/providers) per collegare i tuoi account provider tramite il gateway di Console
- Monitoraggio dell'utilizzo e controlli di [budget](/it/docs/console/budgets)
- Distribuzione di policy a tutto il team per controllare il comportamento di OpenCode
- [Ricerca web](/it/docs/console/websearch)
- [Harness](/it/docs/console/harnesses) per usare i modelli di Console da Claude Code, Codex e altri agenti
- [OpenCode Go, Go Plus e Go Teams](/it/docs/console/go), abbonamenti per accedere ai modelli open source: rispettivamente $10 al mese, $40 al mese e $20 al mese per membro

## Per iniziare

Non serve un team per usare Console. Ogni account parte con uno spazio di lavoro **Personal** in cui sei l'unico
membro.

1. Accedi alla [Console](https://opencode.ai/console).
2. Abbonati a [Go](/it/docs/console/go), aggiungi [crediti](/it/docs/console/billing#add-credits) o collega un [provider](/it/docs/console/providers).
3. Esegui `/connect` in OpenCode e scegli lo spazio di lavoro.
4. Se vuoi, [invita](/it/docs/console/members#invite-members) il tuo team.

```text
/connect
```

## Policy

Le regole Providers e Tools della pagina Policies si applicano a ogni client OpenCode
connesso allo spazio di lavoro. Vengono distribuite come istruzioni [policy](/it/docs/policies#console)
che prevalgono sulla configurazione utente e di progetto del membro e hanno effetto
entro circa un minuto. Le preferenze gestite e il file di configurazione di sistema restano
comunque prioritari rispetto allo spazio di lavoro; vedi la [precedenza](/it/docs/policies#precedence).