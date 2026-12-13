---
url: https://opencode.ai/docs/console/websearch/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 1d1be84bfa62409b2780aceb894a34fe85fa9af6685423bf9d07331fe9fce39b
---
# Console web search

Console provides hosted web search to connected OpenCode users. A workspace owner or admin enables it once for the workspace, without giving members a separate search provider key.

Each successful search costs **$0.01** and counts toward the workspace balance and member spending limits.

## Enable

1. Sign in to the [Console](https://opencode.ai/console) as a workspace owner or admin.
2. Open **Integrations** and click **Set up** on **Hosted Web Search**.
3. Click **Enable**.

Each member then connects OpenCode to the workspace with `/connect`.

```text
/connect
```

The workspace configuration selects **OpenCode Web Search** as the default provider. Members do not need to set `websearch.provider` or add a provider API key. A member who sets their own `websearch.provider` keeps that choice instead.

## Search

Ask OpenCode for current information in a prompt. Searches run from OpenCode rather than from an interactive page in Console.

```text
Find the latest Bun release and summarize the changes with source links.
```

The hosted provider searches the public web and returns up to eight results. OpenCode uses the results to answer the prompt and cite sources.

See the [web search guide](/websearch) to configure permissions or disable the tool.

## Billing

Console charges **$0.01** after a search returns a valid result set. Failed and rate-limited searches are not charged.

Web search appears separately from model usage in **Activity › Usage**, **Activity › Overview**, member activity, invoices, and CSV exports. Applicable all-spend budget policies include web search charges.

## Privacy

Hosted web search has zero data retention. Console and its hosted search provider process each query and its results without storing their contents.