---
url: https://opencode.ai/ja/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 1d0b0186fcaf7e730bb3371557ed71b4f80b6a701e9b8332e6bf27a065ea43ed
---
# Console の概要

[OpenCode Console](https://opencode.ai/console) は、個人でもチームでも OpenCode をより便利に使えるようにする任意のサービスです。

- [チーム](/ja/docs/console/members)とアクセスを共有するための[ワークスペース](/ja/docs/console/workspaces)
- プロプライエタリモデルとオープンソースモデルの両方を扱える[推論](/ja/docs/console/models)
- Console のゲートウェイ経由で自分のプロバイダーアカウントを接続するための[プロバイダー](/ja/docs/console/providers)
- 使用量の追跡と[予算](/ja/docs/console/budgets)の管理
- チーム全体にポリシーを配信して OpenCode の動作を制御
- [Web 検索](/ja/docs/console/websearch)
- Claude Code、Codex などのエージェントから Console のモデルを使うための [harness](/ja/docs/console/harnesses)
- オープンソースモデルを利用するための月額サブスクリプション、[OpenCode Go、Go Plus、Go Teams](/ja/docs/console/go)（$10、$40、メンバーあたり $20）

## はじめに

Console を使うのにチームは必要ありません。すべてのアカウントは、自分だけがメンバーの **Personal** ワークスペースから始まります。

1. [Console](https://opencode.ai/console) にサインインします。
2. [Go](/ja/docs/console/go) を契約するか、[クレジット](/ja/docs/console/billing#add-credits)を追加するか、[プロバイダー](/ja/docs/console/providers)を接続します。
3. OpenCode で `/connect` を実行し、ワークスペースを選択します。
4. 必要に応じて[チームを招待](/ja/docs/console/members#invite-members)します。

```text
/connect
```

## ポリシー

ポリシーページのプロバイダーとツールのルールは、ワークスペースに接続しているすべての OpenCode クライアントに適用されます。ルールは[ポリシー](/ja/docs/policies#console)ステートメントとして配信され、メンバーのユーザー設定やプロジェクト設定より優先され、約 1 分以内に反映されます。管理対象の環境設定とシステム設定ファイルは引き続きワークスペースより優先されます。詳しくは[優先順位](/ja/docs/policies#precedence)を参照してください。