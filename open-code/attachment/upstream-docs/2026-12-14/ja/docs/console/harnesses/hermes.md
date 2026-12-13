---
url: https://opencode.ai/ja/docs/console/harnesses/hermes/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 7dfb3f3bd983fd18e356af31560d14bf3cc5ae7f312bdb953304539f29d58252
---
# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) には、従量課金と Go の OpenCode プロバイダーが組み込まれています。Hermes は有料モデルや Go のモデルごとに適切な API を選択します。無料枠のチャットモデルは OpenCode でのみ利用でき、Hermes からリクエストすると HTTP `403` が返ります。

<Callout>
  [Console CLI](/ja/docs/console/harnesses#console-cli) を使えば、1 つのコマンドで Hermes を設定できます。ワークスペースのポリシー、MCP サーバー、スキル、指示も含まれます。`npx @opencode/console setup hermes` を実行してください。以下の手順は手動で設定する方法です。
</Callout>

| プロバイダー   | プラン     | キーの変数             |
| -------------- | ---------- | ---------------------- |
| `opencode-zen` | 従量課金   | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go         | `OPENCODE_GO_API_KEY`  |

## 設定

モデルのセットアップを実行し、従量課金なら **OpenCode Zen**、Go なら **OpenCode Go** を選択します。

```bash
hermes model
```

[パーソナル API キー](/ja/docs/console/harnesses#get-an-api-key)を貼り付け、モデルを選択します。Hermes はキーを `~/.hermes/.env` に、選択内容を `~/.hermes/config.yaml` に保存します。

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go ではすべてのリクエストにセッション ID が必要です。Hermes v0.21.6 以降は自動的に送信します。</Callout>

## モデル

[Console](/ja/docs/console/models#endpoints) または [Go](/ja/docs/console/go#endpoints) の表にあるモデル ID を、プレフィックスなしで使用します。セッション中は `/model` でモデルを切り替え、1 回の実行だけなら実行時に指定します。

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

OAuth を使って [Console MCP](/ja/docs/console/harnesses#console-mcp) サーバーを追加し、ブラウザからサインインします。

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

または、`~/.hermes/config.yaml` に追加し、セッションで `/reload-mcp` を実行します。

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```