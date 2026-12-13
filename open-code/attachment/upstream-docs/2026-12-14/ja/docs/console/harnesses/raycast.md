---
url: https://opencode.ai/ja/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 4b891c6aeaefa03567266d6b3ecb690274b4a35e3cc31855e8e9777ce3d41dc2
---
# Raycast

[OpenCode 拡張機能](https://www.raycast.com/vimtor/opencode)を通じて、Raycast AI Chat、Quick AI、AI Commands で Console と Go のモデルを使用できます。拡張機能が提供するモデルには [Raycast Pro](https://www.raycast.com/pro) が必要です。

## 設定

拡張機能は、ワークスペースで有効になっているモデルを読み込みます。使用料金はそのワークスペースに請求されます。有料モデルまたは Go のモデルを選択してください。無料枠のチャットモデルは OpenCode でのみ利用でき、Raycast からリクエストすると HTTP `403` が返ります。

1. Raycast Store から拡張機能をインストールします。
2. [パーソナル API キー](/ja/docs/console/harnesses#get-an-api-key)を作成し、拡張機能の **API Key** 設定に貼り付けます。
3. 拡張機能が提供するモデルを Raycast のモデル選択画面に表示できるようにします。

Console でモデルを有効または無効にした後は、**Refresh Models** を実行します。

```text
Refresh Models
```

## Go

[Go](/ja/docs/console/go) のサブスクリプションがあるワークスペースのキーを使用します。拡張機能のモデルピッカーに Go のモデルが表示されます。

## Console MCP

**Install MCP Server** コマンドで [Console MCP](/ja/docs/console/harnesses#console-mcp) サーバーを追加します。

| 項目         | 値                                |
| ------------ | --------------------------------- |
| Transport    | HTTP                              |
| URL          | `https://opencode.ai/console/mcp` |
| OAuth の種類 | Dynamic                           |

Raycast は初回使用時にサインインを求めます。