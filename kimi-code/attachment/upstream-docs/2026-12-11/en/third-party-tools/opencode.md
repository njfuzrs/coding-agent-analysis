---
status: mirror
era: timeless
last_verified: 2026-12-11
title: "Using Kimi in OpenCode"
lang: en
menu: "Third-Party Tools"
source: https://www.kimi.com/code/docs/en/third-party-tools/opencode.html
---

# Using Kimi in OpenCode

[OpenCode](https://opencode.ai/) is a terminal-based coding agent. This guide shows how to forward OpenCode model requests to Kimi For Coding via built-in authentication, with K3.1 Pro models, K3, or K2.8 Preview providing the model inference.

## Install OpenCode

The easiest way to install OpenCode is through the installation script:

```bash
curl -fsSL https://opencode.ai/install | bash
```

Or install via npm:

```bash
npm install -g opencode-ai
```

## Configure API key

Run `opencode auth login` and select **Kimi For Coding** from the provider list:

```bash
$ opencode auth login
┌  Add credentials
│
◆  Select provider
│  ● Kimi For Coding
│  ...
└
```

Enter your Kimi For Coding API Key:

```bash
$ opencode auth login
┌  Add credentials
│
◇  Select provider
│  Kimi For Coding
│
◇  Enter your API key
│  _
└
```

> API Keys can be created and managed in the [Kimi Code Console](https://www.kimi.ai/code/console) (up to 5 keys; each key is shown only once at creation).

## Launch and use

After configuring, start OpenCode:

```bash
$ opencode
```

Type `/models` in a session:

```bash
/models
```

Pick a model under the **Kimi For Coding** list.

> [!WARNING] K3 and K3 256K retiring
> K3 and K3 256K (`k3`, `k3-256k`) will be retired from the Kimi Code Plan on 2026-12-18 at 20:00 (UTC+8). Please switch your sessions or configuration to K3.1 Pro (`k3.1-pro`) or another available model before then.

Before you start, check your membership tier and what it entitles you to (see [Membership Benefits](../kimi-code/membership.md#plan-comparison) for a comparison of the legacy and new plans) — calling models or context windows beyond your plan will fail with an error:

| Tier | Available models | Context window |
| --- | --- | --- |
| Go (new plans) | No coding quota | — |
| Andante (legacy plans) | K2.8 Preview | `1048576` |
| Plus / Moderato | K3.1 Pro K3 (retiring 2026-12-18) K3-256K (retiring 2026-12-18) K2.8 Preview | K3.1 Pro: `262144` K3: `262144` K3-256K: `262144` K2.8 Preview: `1048576` |
| Pro and above / Allegretto and above | K3.1 Pro K3.1 Pro Highspeed K3 (retiring 2026-12-18) K3-256K (retiring 2026-12-18) K2.8 Preview K2.7 Code HighSpeed | K3.1 Pro: `1048576` K3.1 Pro Highspeed: `1048576` K3: `1048576` K3-256K: `262144` K2.8 Preview: `1048576` K2.7 Code HighSpeed: `262144` |

With K3.1 Pro, the K3 series, or K2.8 Preview selected, type `/variants` to switch the thinking effort:

```bash
/variants
```

> [!TIP] Thinking effort mapping
> OpenCode offers the variants `Default` / `low` / `high` / `max`, mapped to the K3 series' actual effort levels as follows (full mapping table in [Model configuration](../kimi-code/models.md#switch-model)):
>
> | OpenCode variant | K3 series actual effort |
> | --- | --- |
> | `Default` | `high` (K3.1 Pro default) / `high` (K3 series default) / `max` (K2.8 Preview default) |
> | `low` | `low` |
> | `high` | `high` (recommended) |
> | `max` | `max` |
>
> K3.1 Pro models, the K3 series, and K2.8 Preview support `low` / `high` / `max`. Disabling thinking for K3.1 Pro returns 400; with thinking disabled, requests to the K3 series, K2.8 Preview, and K2.7 Code HighSpeed are served by K2.8 Preview without thinking. K2.7 Code HighSpeed does not require this setting.

See [Model configuration](../kimi-code/models.md) for model capabilities and setup details.

## Next steps

- [Model configuration](../kimi-code/models.md) — Compare the models and see the full effort mapping table
- [Membership Benefits](../kimi-code/membership.md) — Confirm which models are available for your plan
