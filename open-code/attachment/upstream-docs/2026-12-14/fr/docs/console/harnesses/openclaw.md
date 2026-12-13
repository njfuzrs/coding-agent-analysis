---
url: https://opencode.ai/fr/docs/console/harnesses/openclaw/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: ca29cc6e894ad925dec0df09265782738504c2031cce0fc1fe47b047797ff1c5
---
# OpenClaw

[OpenClaw](https://openclaw.ai) inclut des fournisseurs OpenCode pour le paiement à l’usage et Go. Il choisit la bonne API pour chaque modèle payant ou Go et envoie un ID de session à chaque requête Go. Les modèles de chat de l’offre gratuite nécessitent OpenCode et renvoient un HTTP `403` depuis OpenClaw.

<Callout>
  Le [Console CLI](/fr/docs/console/harnesses#console-cli) configure OpenClaw en une commande, y compris les politiques, serveurs
  MCP, skills et instructions de l’espace de travail. Lancez `npx @opencode/console setup openclaw`, puis `openclaw gateway
  restart`. Les étapes ci-dessous le configurent à la main.
</Callout>

| Fournisseur | Offre | Préfixe de modèle |
| --- | --- | --- |
| `opencode` | Paiement à l’usage | `opencode/...` |
| `opencode-go` | Go | `opencode-go/...` |

Le fournisseur Go est intégré à OpenClaw. Le fournisseur de paiement à l’usage est un plugin ; installez-le si `openclaw models list` ne l’affiche pas.

```bash
openclaw plugins install @openclaw/opencode-provider
```

## Connexion

Connectez-vous depuis le navigateur au lieu de coller une clé. La connexion par navigateur nécessite OpenClaw 2026.11.7 ou une version ultérieure.

```bash
openclaw models auth login --provider opencode-go --method oauth
```

Ouvrez le lien affiché par OpenClaw, confirmez le code dans Console et choisissez un espace de travail abonné à [Go](/fr/docs/console/go). OpenClaw conserve les informations de connexion et les renouvelle automatiquement.

Connectez-vous séparément à chaque fournisseur. Connectez-vous aussi à `opencode` pour les modèles en paiement à l’usage.

```bash
openclaw models auth login --provider opencode --method oauth
```

Vous pouvez aussi choisir **OpenCode Go (browser sign-in)** pendant `openclaw onboard`, avec `/login` dans le chat, ou depuis **Settings › Models › Add account**.

## Utiliser une clé d’API

Les deux fournisseurs lisent la même clé dans `OPENCODE_API_KEY`. Créez une [clé d’API personnelle](/fr/docs/console/harnesses#get-an-api-key) et indiquez-la lors de la configuration initiale.

```bash
openclaw onboard --opencode-go-api-key "$OPENCODE_API_KEY"
```

Ou définissez-la dans `~/.openclaw/openclaw.json`.

```json5 title="~/.openclaw/openclaw.json"
{
  env: { vars: { OPENCODE_API_KEY: "oc_sk_..." } },
  agents: { defaults: { model: { primary: "opencode-go/kimi-k3" } } },
}
```

Une clé d’un espace de travail sans Go liste quand même les modèles Go, mais les requêtes vers ceux-ci échouent tant que l’espace de travail n’est pas abonné.

## Modèles

Sélectionnez un modèle sous la forme `<provider>/<model-id>`, avec les ID des tableaux [Console](/fr/docs/console/models#endpoints) ou [Go](/fr/docs/console/go#endpoints). OpenClaw lit la liste des modèles depuis Console : les nouveaux modèles apparaissent donc sans mise à jour.

```bash
openclaw models list --provider opencode-go
```

Définissez le modèle par défaut de vos agents.

```bash
openclaw config set agents.defaults.model.primary "opencode-go/kimi-k3"
```

## Console MCP

Ajoutez le serveur [Console MCP](/fr/docs/console/harnesses#console-mcp) avec OAuth, puis connectez-vous depuis le navigateur pendant que la passerelle est en cours d’exécution.

```bash
openclaw mcp set opencode-console '{"url":"https://opencode.ai/console/mcp","transport":"streamable-http","auth":"oauth"}'
openclaw mcp login opencode-console
```