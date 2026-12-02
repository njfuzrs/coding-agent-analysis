---
status: mirror
era: timeless
last_verified: 2026-12-02
title: "FAQ and Troubleshooting"
lang: en
menu: "Kimi Code Desktop"
source: https://www.kimi.com/code/docs/en/kimi-code-desktop/help.html
---

# FAQ and Troubleshooting

## Which installer should I download?

There are two macOS installers: the Apple Silicon build for Macs with M-series chips, and the Intel build for Intel-based Macs. Check your chip in the Apple menu under About This Mac. Windows users should download the Windows installer. On x86_64 Linux, choose AppImage for a portable package, DEB for Debian/Ubuntu-based distributions, or RPM for Fedora/RHEL-based distributions.

[Kimi Code DesktopmacOS · Apple Silicon↓](https://code.kimi.com/kimi-code/desktop/download/KimiCode-mac-arm64.dmg)

[Kimi Code DesktopmacOS · Intel↓](https://code.kimi.com/kimi-code/desktop/download/KimiCode-mac-x64.dmg)

[Kimi Code DesktopWindows↓](https://code.kimi.com/kimi-code/desktop/download/KimiCode-win-x64.exe)

[Kimi Code DesktopLinux · AppImage↓](https://code.kimi.com/kimi-code/desktop/download/KimiCode-linux-x86_64.AppImage)

[Kimi Code DesktopLinux · DEB↓](https://code.kimi.com/kimi-code/desktop/download/KimiCode-linux-amd64.deb)

[Kimi Code DesktopLinux · RPM↓](https://code.kimi.com/kimi-code/desktop/download/KimiCode-linux-x86_64.rpm)

## Why can't I use the official Kimi models?

Official models require signing in with a Kimi account, and accounts without a Kimi membership cannot use the official models directly; available models also vary by membership plan. Open the membership entry from the account area to review plans, and see [Membership Benefits](../kimi-code/membership.md) and [Model Configuration](../kimi-code/models.md). Alternatively, you can [connect a third-party model provider](getting-started.md#connect-a-third-party-model-provider).

## What if a third-party model does not work?

Open the Model Providers area in Settings and check that the API key, base URL, and model information are correct. Save the configuration, switch to the model in the Composer, and send a read-only task to confirm it works. For the complete setup steps, see [Connect a third-party model provider](getting-started.md#connect-a-third-party-model-provider).

## Why can't I send a message?

An empty session must have a workspace before you can send a message. Click the folder name above the Composer to choose a recent folder or add a new workspace, then send your message. For other ways to add a workspace, see [Workspace management](project-and-session-management.md#workspace-management).

## How do I export diagnostics?

Choose **Help → Export Diagnostics…** in the app menu, or select the same entry in the desktop app's system-tray menu. The exported ZIP is saved to your system Downloads folder and includes logs, startup state, white-screen snapshots, and local crash reports from the last 30 days for troubleshooting startup failures, internal errors, and unexpected exits.

The app shows a loading page during startup. If startup is slow or fails, you can also export diagnostics, open the log folder, or restart the app from that page. Attach the exported diagnostic package when reporting a problem to support.

## Where can I get help with other issues?

- [Error Reference](../kimi-code/error-reference.md): look up the meaning and handling of error codes.
- [FAQ](../kimi-code/faq.md): read product-level frequently asked questions.
- [Contact & Feedback](../kimi-code/contact-and-feedback.md): get help through the community or feedback channels.
