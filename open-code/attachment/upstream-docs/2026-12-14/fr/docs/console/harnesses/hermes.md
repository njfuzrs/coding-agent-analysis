---
url: https://opencode.ai/fr/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 9cdd946ec247949259895362f14506ef91beb3cbca6627f7cf7ff8a3e0952399
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) inclut des fournisseurs OpenCode pour le paiement à l’usage et Go. Il choisit la bonne API pour chaque modèle payant ou Go. Les modèles de chat de l’offre gratuite nécessitent OpenCode et renvoient un HTTP `403` depuis Hermes.

<Callout>
  Le [Console CLI](/fr/docs/console/harnesses#console-cli) configure Hermes en une commande, y compris les politiques, serveurs
  MCP, skills et instructions de l’espace de travail. Lancez `npx @opencode/console setup hermes`. Les étapes ci-dessous le
  configurent à la main.
</Callout>

| Fournisseur | Offre | Variable d’environnement de la clé |
| --- | --- | --- |
| `opencode-zen` | Paiement à l’usage | `OPENCODE_ZEN_API_KEY` |
| `opencode-go` | Go | `OPENCODE_GO_API_KEY` |

## Configuration

Lancez la configuration des modèles et sélectionnez **OpenCode Zen** pour le paiement à l’usage ou **OpenCode Go** pour Go.

```bash
hermes model
```

Collez une [clé d’API personnelle](/fr/docs/console/harnesses#get-an-api-key), puis choisissez un modèle. Hermes enregistre la clé dans `~/.hermes/.env` et la sélection dans `~/.hermes/config.yaml`.

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go exige un ID de session à chaque requête. À partir de la version v0.21.6, Hermes l’envoie automatiquement.</Callout>

## Modèles

Utilisez les ID de modèle des tableaux [Console](/fr/docs/console/models#endpoints) ou [Go](/fr/docs/console/go#endpoints) sans préfixe. Changez de modèle dans une session avec `/model`, ou choisissez-en un pour une exécution unique.

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

Ajoutez le serveur [Console MCP](/fr/docs/console/harnesses#console-mcp) avec OAuth, puis connectez-vous depuis le navigateur.

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

Ou ajoutez-le à `~/.hermes/config.yaml` et lancez `/reload-mcp` dans une session.

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```