---
status: mirror
era: timeless
last_verified: 2026-12-11
title: "Kimi Code Overview"
lang: en
menu: "Kimi Code / Product Overview"
source: https://www.kimi.com/code/docs/en/
---

# Kimi Code Overview

## What is Kimi Code

Kimi Code is an intelligent programming service for developers included in [Kimi membership benefits](https://www.kimi.ai/membership/pricing?from=kfc_docs_overview). Built on Kimi's latest flagship models, it provides AI-assisted capabilities—such as code reading, file editing, and command execution—through product forms like the Desktop app, CLI, and VS Code extension. Subscribers can also obtain an API Key to integrate Kimi Code's model capabilities into third-party development tools and platforms.

## Core Advantages

**1. Models and inference**

All-new flagship K3.1 Pro series

Powered by our latest flagship model, K3.1 Pro — 3T-class parameters and up to 1M context — with substantial improvements in coding, 3D creation, financial research, and other long-horizon agent capabilities.

1M-token context window

A million-token context loads an entire large codebase with cross-module dependencies in one pass, enabling whole-project understanding and refactoring.

High-speed inference options

Regular and high-speed model versions let you balance output quality and speed for each task and code more efficiently.

**2. Ecosystem and extensibility**

Professional data sources

Plug in professional-grade data sources to extend what AI coding can do.

Works with mainstream tools

Compatible with Kimi Code CLI, Claude Code, VS Code, and other mainstream agent tools — switch models seamlessly.

Early access to experimental features

Be first to try Kimi's latest model and inference capabilities as they land.

## Getting Started

Kimi Code allows members to use their benefits in both the official client and third-party platforms, covering different development scenarios.

### Using the Official Client

Choose the client that fits you and install with one click:

For developers who prefer a graphical app. Open a local project folder in Kimi Code Desktop and let the Agent read code, edit files, run commands, and verify results through conversation. Available on macOS, Windows, and Linux.

[Kimi Code DesktopmacOS · Apple Silicon](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-mac-arm64.dmg)

[Kimi Code DesktopmacOS · Intel](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-mac-x64.dmg)

[Kimi Code DesktopWindows](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-win-x64.exe)

[Kimi Code DesktopLinux · AppImage↓](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-linux-x86_64.AppImage)

[Kimi Code DesktopLinux · DEB↓](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-linux-amd64.deb)

[Kimi Code DesktopLinux · RPM↓](https://code.kimi.ai/kimi-code/desktop/download/KimiCode-linux-x86_64.rpm)

After installing, open the app and sign in with your Kimi account as prompted—no API Key management needed. See [Desktop Quick Start](kimi-code-desktop/getting-started.md) for more.

For developers who prefer terminal operations. Chat with AI in the terminal, letting it read code, edit files, execute commands, search the web, and autonomously complete development tasks.

> [!WARNING] 📢 CLI Upgraded
> Kimi Code CLI has gone through a major version upgrade — moving from Python/uv to Node.js, bringing a simpler install experience, faster startup, and a redesigned terminal UI. The legacy version will no longer be maintained. See [Version Upgrade](kimi-code-cli/guides/migration.md) for details and migration instructions, or refer to the legacy Python-based Kimi Code [docs](https://moonshotai.github.io/kimi-cli/en/) if needed.

```bash
# macOS / Linux
curl -fsSL https://code.kimi.ai/kimi-code/install.sh | bash
```

```powershell
# Windows (PowerShell)
irm https://code.kimi.ai/kimi-code/install.ps1 | iex
```

After installation, run `kimi` in the terminal to start; on first use, log in to the Kimi Code platform with the `/login` command to complete the connection — no need to manually manage an API Key.

For developers who prefer the VS Code editor. Collaborate with AI in the editor sidebar, supporting code completion, file editing, web search, and automated tasks.

Search for "Kimi Code" in the VS Code Extensions marketplace to install, or visit [Visual Studio Marketplace](vscode:extension/moonshot-ai.kimi-code). After installation, complete the connection via the login button in the sidebar — no need to manually manage an API Key.

> If the extension doesn't appear after installation, restart VS Code or run "Developer: Reload Window" from the Command Palette (Mac: Cmd+Shift+P, Windows/Linux: Ctrl+Shift+P).

Other editors such as JetBrains and Zed can connect via CLI's ACP protocol. See [Using Kimi Code CLI in IDEs](kimi-code-cli/guides/ides.md) for details.

### API Access

When integrating Kimi Code into third-party development tools, you need to manually configure an API Key to complete authentication.

#### Service Endpoint

The Kimi Code API is compatible with both OpenAI and Anthropic protocols. Different tools have different requirements for address configuration:

- **Base URL**: Some tools (e.g., Claude Code) only require the Base URL, and the tool will automatically append the subsequent path.
- **Full Endpoint**: Some tools (e.g., Trae) require the complete API request address.

Choose the corresponding address as needed:

| Protocol | Base URL | Common Endpoint Examples |
| --- | --- | --- |
| OpenAI Compatible (Chat Completions and Responses protocols) | China: `https://api.kimi.com/coding/v1` Overseas: `https://api.kimi.ai/coding/v1` | `https://api.kimi.ai/coding/v1/chat/completions` `https://api.kimi.ai/coding/v1/responses` |
| Anthropic Compatible | China: `https://api.kimi.com/coding/` Overseas: `https://api.kimi.ai/coding/` | `https://api.kimi.ai/coding/v1/messages` |

#### Model IDs

Different model IDs correspond to different membership tiers and context windows. See [Membership Benefits](kimi-code/membership.md) for details.

Both protocols accept the following 6 model IDs:

> [!WARNING] K3 and K3 256K retiring
> K3 and K3 256K (`k3`, `k3-256k`) will be retired from the Kimi Code Plan on 2026-12-18 at 20:00 (UTC+8). Please switch your sessions or configuration to K3.1 Pro (`k3.1-pro`) or another available model before then.

| Model ID | Description |
| --- | --- |
| `k3.1-pro` | K3.1 Pro — available to Moderato / Plus members and above; Allegretto / Pro members and above unlock up to 1M context. Thinking is required, with `max` as the default; requests with thinking disabled are rejected. |
| `k3.1-pro-highspeed` | K3.1 Pro Highspeed — available to Allegretto / Pro members and above; delivers approximately 2–3× the output speed of K3.1 Pro at about 2× the quota usage, with up to 1M context. |
| `k3` (retiring 2026-12-18) | K3 — available to Moderato / Plus members and above; Allegretto / Pro members and above unlock the up-to-1M context window; supports `low` / `high` / `max` thinking effort levels. Best for large codebase analysis, multi-file refactoring, and long-document processing. |
| `k3-256k` (retiring 2026-12-18) | K3 256K context version — available to Moderato / Plus members and above; supports `low` / `high` / `max` thinking effort levels. Within 256k context, it delivers the same results as K3. `k3` (1M) consumes about twice as much quota as `k3-256k`. Ideal for everyday Q&A, code completion, routine feature development, and single-file or small-file edits — video input is not supported. |
| `kimi-for-coding` | K2.8 Preview — available to Andante / Plus members and above; supports up to 1M context and `low` / `high` / `max` reasoning effort. |
| `kimi-for-coding-highspeed` | K2.7 Code HighSpeed — available to Allegretto / Pro members and above. |

See [Model configuration](kimi-code/models.md) for model capabilities and setup details.

#### Obtaining an API Key

Kimi members can create and manage API Keys in the [Kimi Code Console](https://www.kimi.ai/code/console) (up to 5 keys; each is shown only once upon creation—please keep it safe).

#### Configuring in Third-Party Tools

After obtaining an API Key, configure the corresponding Base URL and API Key in the environment variables of the respective tool to start using it. For detailed setup steps, see the corresponding tool guide:

[Claude CodeAnthropic's command-line coding assistant](third-party-tools/claude-code.md)

[OpenCodeA terminal-based coding agent](third-party-tools/opencode.md)

[CodexOpenAI's coding agent](third-party-tools/codex.md)

> **Note**: Please maintain the tool's real identity identifier when using. Tampering with the client identifier (User-Agent) is considered a violation and may result in suspension of membership benefits.

## Platform Comparison

Kimi Code membership benefits are designed specifically for programming scenarios. If you need to call large model capabilities in your own product, or require team collaboration and usage management, please visit the [Kimi Platform](https://platform.kimi.ai).

| Comparison Item | Kimi Code Platform | Kimi Platform |
| --- | --- | --- |
| Base URL | OpenAI Compatible: China `https://api.kimi.com/coding/v1` Overseas `https://api.kimi.ai/coding/v1` Anthropic Compatible: China `https://api.kimi.com/coding/` Overseas `https://api.kimi.ai/coding/` | China `https://api.moonshot.cn/v1` Overseas `https://api.moonshot.ai/v1` |
| Billing | Membership subscription, monthly/annual payment, with rate limiting | Pay-as-you-go, top up and use |
| Best For | Terminal/IDE Agent programming, multi-file engineering tasks | Product integration, enterprise-level calls, multimodal application development |

## Next Steps

- [Kimi Code CLI Quick Start](kimi-code-cli/guides/getting-started.md) – Install, log in, and start your first conversation
- [Kimi Code for VS Code Quick Start](kimi-code-for-vscode/getting-started.md) – Install the extension, log in, and typical workflows
- [Using in More Third-Party Tools](third-party-tools/claude-code.md) – Claude Code, OpenCode, Codex, and more
- [Membership Benefits](kimi-code/membership.md) – Quota refresh and rate limits, quota sharing, Extra Usage, and more
- [FAQ](kimi-code/faq.md) – Common issues with installation, login, and usage
