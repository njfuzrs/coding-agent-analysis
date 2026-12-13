---
url: https://opencode.ai/ja/docs/console/harnesses/claude-code/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: f878783b7b24df605fe59d51baeecdd99372307602f12a93c9486241a7dc0786
---
# Claude Code

Claude Code は Anthropic Messages API に対応しています。2 つの環境変数を設定して Console に接続すると、GPT、Gemini、オープンモデルを含む、すべての有料モデルと Go のモデルを利用できます。Anthropic Messages に対応していないモデル向けには、Console がリクエストを変換します。

<Callout>
  [Console CLI](/ja/docs/console/harnesses#console-cli) を使えば、1 つのコマンドで Claude Code を設定できます。ワークスペースのポリシー、MCP サーバー、スキル、指示も含まれます。`npx @opencode/console setup claude-code` を実行してください。以下の手順は手動で設定する方法です。
</Callout>

```bash
export ANTHROPIC_BASE_URL="https://opencode.ai/inference/anthropic"
export ANTHROPIC_AUTH_TOKEN="oc_sk_..."
claude --model claude-sonnet-5-5
```

`oc_sk_...` は[パーソナル API キー](/ja/docs/console/harnesses#get-an-api-key)に置き換えます。

## 設定

`~/.claude/settings.json` に変数を設定すると、すべてのセッションで Console を使用できます。`opus`、`sonnet`、`haiku` のエイリアスを Console のモデルに割り当てて、`/model` やバックグラウンドタスクでも使われるようにします。

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

Claude Code はベース URL に `/v1/messages` を追加するため、このパスは含めないでください。`/status` を実行して、ベース URL とトークンが有効になっていることを確認します。

<Callout>
  `ANTHROPIC_API_KEY` ではなく `ANTHROPIC_AUTH_TOKEN` を使用してください。Claude アカウントにサインインしている場合は、先に `/logout` を実行して、そのログイン情報が Console に送信されないようにします。
</Callout>

## Go

Go のベース URL と、[Go](/ja/docs/console/go) のサブスクリプションがあるワークスペースのキーを使用します。

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/go/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "minimax-m3",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

## モデル

[Console](/ja/docs/console/models#endpoints) または [Go](/ja/docs/console/go#endpoints) の表にある任意のモデル ID を使用できます。セッション中は `/model` でモデルを切り替え、1 回の実行だけなら実行時に指定します。

```bash
claude --model gpt-6.1-sol
```

## Console MCP

すべてのプロジェクトで使うには、[Console MCP](/ja/docs/console/harnesses#console-mcp) サーバーを追加します。

```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```

Claude Code で `/mcp` を実行し、`opencode-console` を選択して、ブラウザからサインインします。