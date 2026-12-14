---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://agent.minimax.io/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://agent.minimax.io/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Computer Use

> Let MiniMax Code operate apps on your computer directly for tasks that need a graphical interface.

Computer Use lets MiniMax Code operate apps on your computer directly: moving the mouse, clicking, typing, and reading the screen when needed. It fits work that can only be done through a graphical interface.

Computer Use is available in the desktop app on macOS and Windows. To use it from the terminal, see [Computer Use in the CLI](https://agent.minimax.io/docs/cli/computer-use.md).

## Before You Start

1. Enable the Computer Use plugin from the plugin marketplace.

![Computer Use in the plugin marketplace](https://mintcdn.com/agent-en/P5MzPaVjsb-042G7/images/code/computer-use-marketplace.png?fit=max\&auto=format\&n=P5MzPaVjsb-042G7\&q=85\&s=758ebc0198daa69c8fc3bf756d0d2275)

2. On macOS, grant `MiniMax Computer Use` the Screen Recording and Accessibility permissions. Follow the guide in the plugin details or the conversation: drag the app into the permission list in System Settings and turn on its switch, then return to MiniMax Code and click **Verify and continue**. No restart is needed.

![Computer Use permission request](https://mintcdn.com/agent-en/P5MzPaVjsb-042G7/images/code/computer-use-permissions.png?fit=max\&auto=format\&n=P5MzPaVjsb-042G7\&q=85\&s=cd8e8b4383772723e28b2a3e888c1054)

The system permission step applies only to macOS. Computer Use shows up in the `@` suggestions of the input box once the plugin is enabled and permissions are ready.

## Turn It On in a Conversation

### For one conversation

Type `@` in the input box, pick Computer Use, and send your message. The conversation keeps Computer Use for every following message, so you only need to `@` it once.

![Invoking Computer Use with @ in the input box](https://mintcdn.com/agent-en/P5MzPaVjsb-042G7/images/code/computer-use-invoke.png?fit=max\&auto=format\&n=P5MzPaVjsb-042G7\&q=85\&s=17048ca8debeefd161758d609c5477d6)

If permissions are not ready when you send, MiniMax Code opens the permission guide in the plugin marketplace and holds the message.

### For all conversations

Open the Computer Use plugin details in the marketplace and turn on **Enable Computer Use in conversations by default**. Local conversations can then use Computer Use from the next turn without `@`.

Turning this off later keeps Computer Use in conversations where you already selected it with `@`. The default covers local interactive conversations only. Scheduled tasks, subtasks, IM channel conversations, and conversations on SSH dev machines or in the cloud do not get Computer Use from it.

### Turn it off

Disabling or uninstalling the Computer Use plugin clears the selection in every conversation. After you enable the plugin again, select it with `@` again. Switching accounts stops any Computer Use session in progress.

## Background Desktop on Windows

On the Windows desktop app, Computer Use works in a separate background desktop by default: the Agent opens and operates apps there, without taking over your mouse, keyboard, or windows.

### Turn on the background desktop

The background desktop relies on Windows Remote Desktop. The first time it is needed, a setup card appears in the conversation, and you can also click **Turn on** in the Computer Use plugin details:

* Windows asks you to confirm once, and administrator rights are required
* Turning it on also turns on Windows Remote Desktop for every account on this computer. It stays on after a restart or after uninstalling MiniMax Code, and you can turn it off under Remote Desktop in Windows Settings
* Firewall settings are not changed; they decide whether other computers can connect
* It may take effect only after you sign out of Windows or restart the computer. The card can sign you out directly; signing out closes the apps open on this computer and stops tasks running in other conversations, so save your work first

The background desktop is not available when:

* Windows is the Home edition
* Your organization's policy turns off Remote Desktop; contact your IT administrator

### View and take over

* The preview panel on the right shows the background desktop in real time, and the **Background desktop running · View** entry in the conversation opens it too
* When the background desktop needs you to sign in, scan a QR code, enter a verification code or password, the Agent stops and a **Your turn** card appears in the conversation. Click **Take over** to open the background desktop, and close that window when you are done to hand it back
* Only one conversation uses the background desktop at a time
* The background desktop signs out after it sits idle for a while, and reopens the next time Computer Use runs
* An app opened on the background desktop keeps running until the background desktop closes. For apps that allow only one running copy, this can keep you from opening the same app on your own desktop

### Use your own desktop

When the background desktop is not available, the Agent uses your own desktop by default, where it moves your mouse and windows, and the conversation explains why. **Use my desktop when the background desktop isn't available** in the Computer Use plugin details is on by default; when it is off, Computer Use does not run while the background desktop is unavailable.

## While It Runs

These notices appear when the Agent operates your own desktop. With the background desktop on Windows, the work happens there and your desktop shows none of them.

* When an app needs to be operated in the foreground, a blue glow appears along the edges of every display, a **MiniMax Code is using your computer** bar appears at the top of the screen, and the MiniMax Code window minimizes so it does not cover the target
* Actions are shown with a separate cursor, and your own mouse pointer stays visible
* When an action may take keyboard focus, the conversation shows a foreground operation notice with the target app
* The preview panel on the right shows the desktop or the app being operated in real time, and you can hide it at any time. On macOS, the live preview needs Screen Recording permission for MiniMax Code itself and takes effect after restarting the app. This permission is optional and does not affect Computer Use

## Stop Computer Use

* Click **Stop conversation** on the bar at the top of the screen to end the current turn and release control of the computer
* Stopping the current turn in the conversation does the same
* When the turn finishes, fails, or is stopped, the edge glow and the bar close right away

## Good Fit For

* Operating local apps that have no API or command-line entry
* Flows that require switching between several apps
* Settings and form filling that are only available in the interface

## Not Supported

* Linux
* Conversations on SSH dev machines
* Scheduled tasks, subtasks, and IM channel conversations
* Controlling the same computer from the desktop app and the TUI at once. Only one of them can use Computer Use at a time; the other reports that the computer is busy until the current action ends

## FAQ

> [accordion] Computer Use does not appear when I type @
>
> Make sure the Computer Use plugin is enabled in the marketplace. On macOS, Screen Recording and Accessibility permissions must also be granted. If the plugin was disabled and enabled again, select it with `@` again. Computer Use is also hidden from the list when its component is unavailable; see "It says Computer Use is temporarily unavailable or Restricted (parental controls)".

> [accordion] The permission is on, but it still says it is missing
>
> Select the app in the System Settings permission list and click **−** to remove it. Then drag the app from the guide back into the list and turn on its switch. Restart the app if macOS asks you to. If the Screen Recording or Accessibility switch in System Settings is grayed out and cannot be turned on, Parental Controls or MDM on this device restrict these permissions. Ask your device administrator to allow them.

> [accordion] It says Computer Use is temporarily unavailable or Restricted (parental controls)
>
> These messages mean the local Computer Use component did not start correctly. Earlier versions show them as "Restricted (parental controls)" or "restricted by device policy (Parental Controls / MDM)". Quit MiniMax Code completely, open it again, and retry. If it still fails, follow the [Feedback](https://agent.minimax.io/docs/code/help/feedback.md) instructions and include a log upload ID.

> [accordion] The preview panel says it is unavailable
>
> On macOS, the live preview uses Screen Recording permission for MiniMax Code itself, separate from the `MiniMax Computer Use` permission. Grant it from the prompt on the preview card and restart the app. The preview also becomes unavailable when the target window closes.

> [accordion] It says the computer is busy
>
> Another desktop conversation or TUI session is controlling the computer. Wait for it to finish, or stop its current turn, then try again.

> [accordion] Windows says the background desktop isn't turned on
>
> The background desktop relies on Windows Remote Desktop. Click **Turn on** on the setup card in the conversation or in the Computer Use plugin details, then confirm once in Windows. It may take effect only after you sign out or restart the computer.

> [accordion] It says this Windows is the Home edition, or a company policy turns off Remote Desktop
>
> The Home edition has no background desktop, and a company policy that turns off Remote Desktop needs your IT administrator to allow it. In both cases the Agent works on your own desktop and takes over your mouse and windows.

> [accordion] The background desktop needs me to sign in or verify
>
> The Agent stops and a **Your turn** card appears in the conversation. Click **Take over** to open the background desktop, finish signing in or verifying, close the takeover window, then click **Done, continue**.

> [accordion] An app won't open on my own desktop after the background desktop is on
>
> The same app is already running on the background desktop, and apps that allow only one running copy cannot open twice. Wait for the background desktop to sign out after sitting idle, or ask the Agent to close that app there.

> [accordion] The background desktop disconnected, signed out, or went to another conversation
>
> It signs out after sitting idle for a while and shows as disconnected when the connection drops; either way it reopens the next time Computer Use runs. When it says another conversation is now using it, wait for that conversation to finish.

> [!WARNING]
>
> Computer Use clicks and types on your behalf. Keep an eye on the screen while it runs, and state the expected result in your instructions for actions that submit, send, or delete something.
