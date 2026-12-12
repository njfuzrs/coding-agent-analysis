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

# Running and updating

> How the host discovers, starts, updates, and cleans up a Mini App. You don't need this page to build one; come back when you hit an edge case.

## Definitions and runtimes are separate

* An enabled, validated package enters the Mini App catalog and can be discovered, but that doesn't start it.
* By default, only explicit activation (`@` selection, `open`, `publish`, `restart`) starts the target service; at capacity, a user's open action may put another idle Mini App to sleep, see [Capacity and sharing](#capacity). If you turn on [Start with app](#autostart), the desktop app also opens that Mini App once on launch, without displacing running services Coming soon.
* Apps, Skills, and ordinary MCP in the same package publish automatically under ordinary plugin rules, without waiting for the Mini App to start.

## Starting

**1. Copy a runtime copy**

The host copies the installed package into a runtime directory it manages and re-checks identity, content digests, and entry location before running it. The process never reads the workspace or the installation directory, so files the Agent is editing don't affect the running instance until the next publish.

**2. Assign a port**

Ports come from 49152–65535. The host picks a starting point from a hash of the plugin ID, moves on if the port is taken, and remembers the chosen port to try it first next time.

**3. Install the request guard**

The child process first runs host startup code, receives an initialization message over IPC and validates every field, installs a request guard on the HTTP servers in the process, and only then loads plugin code; see [Ports and credentials](https://agent.minimax.io/docs/miniapp/host/security.md#guard).

**4. Wait for readiness**

After the plugin's `start(context)` returns, the host probes twice: a request without the credential must be rejected (`401`) and one with it must succeed (`204`). If this doesn't pass within the startup limit (currently 10 seconds), startup fails.

## Readiness

A runtime is ready only when the entry's `start(context)` has completed, the child process has reported a started message that matches the current run, and the host's authenticated probe of the assigned port passes (`401` without the credential, `204` with it).

This catches problems such as bypassing the guard or another process holding the port, but it doesn't prove the plugin itself is safe. On a port collision, startup retries on another port within a bounded range; other startup errors fail immediately and clean up the process, port, and runtime directory.

## Marketplace updates

When a new marketplace version still provides a Mini App definition compatible with this host and the update needs a process restart, the host keeps the entire adopted package while the Mini App is running or starting, including its page, Node service, managed MCP, and Skills. Apply it from the toolbar or plugin details to begin the switch below. Once the service stops or exits, the available new definition is adopted without automatically starting it.

This hold does not apply if the new package removes the Mini App definition or the host withholds it because of its `engines.mcode` requirement. The old service is then retired; the update does not wait for explicit confirmation.

Updates limited to Skills, ordinary MCP, or display metadata can be adopted directly when no restart is needed. Local directories and workspace `publish` keep their existing publishing flow. After an explicit update, the initiating session reopens its page; other sessions need to refresh or reopen theirs.

## Updating a running Mini App

Simply stopping the old process and starting a new one could easily interrupt work in progress: the Agent may be waiting on an MCP tool, or the Mini App may be calling a Connector. Since a Mini App can only have one process at a time, the host treats stopping the old process as the dividing line:

![Updating a running Mini App](https://mintcdn.com/agent-en/mM6ovYl9sr4HdU6x/images/miniapp/update-en.svg?fit=max\&auto=format\&n=mM6ovYl9sr4HdU6x\&q=85\&s=f4b14f065ad61b3741111a3d56a36037)

Stopping the old process is the line: before it you can back out, after it there is no going back.

* **Before the stop, the host can back out at any time.** It validates the new package, stops the old process from taking new Connector calls, and waits, within a limit, for calls already sent. If any step fails, the update is abandoned, the old process keeps serving, and the action fails (for example with `BUSY`); retry later.
* **After the stop, there is no going back.** The host stops the old process and confirms it exited, copies the new runtime, starts the new process, and lets it take over only after a full readiness check; managed MCP reconnects and the new capability snapshot is committed.
* **If the new process fails to start,** the Mini App enters a failed state and the host doesn't revive the old process. Apps, Skills, and ordinary MCP in the package stay available until the next `open`, `publish`, or `restart`.

Publish, restart, and stop all go through the plugin system's single operation queue. The capability snapshot switches only when no conversation turn is in progress; a running turn keeps the snapshot it started with.

## Which changes replace the process

When publishing, the host computes three content digests: the whole package, the page payload, and the Node payload. Changing only a Skill or an ordinary MCP declaration doesn't replace the running process; only changes to the page or Node payload go through the update flow above. Manifest grant declarations such as `permissions` take effect with the process, so changing them restarts it too.

Changes to a grant or switch in the [permission panel](https://agent.minimax.io/docs/miniapp/host/security.md#permissions) apply to later calls and to in-flight calls whose access can still be revoked. The package and running process stay in place.

## Stopping and exit

* On stop, the host first disconnects the Connector channel, then asks the plugin to `dispose`.
* Exit has to be confirmed: the host waits a 2-second grace period, sends `SIGTERM`, forces the process to end if it is still running, and waits for the actual exit.
* If exit still can't be confirmed, the host marks the plugin unavailable, stops routing requests to its port, and keeps its service slot.

## Capacity and sharing

* A Mini App has one Node process at any time. On replacement, the old process must be confirmed exited before the new one starts.
* From v3.1.11, the host sets a limit of 3–10 concurrent services from the device's total memory: for example, 3 on an 8 GiB device, 6 on 16 GiB, and 10 on 32 GiB or more. Slots count services with different `pluginId` values; opening the same Mini App in several sessions doesn't take another slot. v3.1.10 and earlier use a fixed limit of 3.
* This limit does not track current free memory. Services that are still starting take a slot too, and a slot is released only after process exit is confirmed.
* Cold starts of different Mini Apps run independently and don't wait on each other.
* When a user opens or `@`-selects a Mini App that needs a slot, the host tries to put the least recently used, unprotected background Mini App to sleep. If no slot can be freed, the action still fails with `BUSY` and `busyReason: 'capacity_busy'`, and the reference stays. Automatic background starts never put other Mini Apps to sleep to make room.

## Background sleep and restore

From v3.1.11, the host can put background pages or services to sleep in response to system memory pressure, as well as to free a service slot. Under normal memory pressure, being idle alone does not trigger sleep.

* **Page sleep:** destroys a hidden page and keeps its tab and address; the Node service can keep running.
* **Service sleep:** puts all of the Mini App's pages to sleep before stopping the shared Node service. Visible pages, services held by the current main-session turn, and services starting or stopping are protected. Under critical system memory pressure, other background services can still be stopped.
* **Restore:** selecting a sleeping tab automatically attempts to restore its page, restarting the service if needed. A failed restore offers a retry; if no service slot is available, one must be freed first.

Restoring reloads the page; it does not restore the old JavaScript memory, subscriptions, or media streams. Authors should save business data to `dataDir` promptly, reload it when the page loads and the service's `start` runs, and clean up resources in `dispose`. Saving data must not depend on a background process or page staying alive; see [State and persistence](https://agent.minimax.io/docs/miniapp/authors/data.md#state).

## Start with app

Coming soon

In Mini App Pad, open the `⋯` menu on an installed card to turn on **Start with app**. On each launch, the desktop app opens that Mini App once for the signed-in account:

* The switch is off by default, saved per device, and shared across accounts on that machine. It runs only in local desktop mode, and switches turned on during the current session take effect on the next app launch. The number of installed, enabled Mini Apps that can have the switch on matches the device's concurrent service limit (3–10); when full, turn another switch off first.
* These Mini Apps don't start in the background before the main window appears. Once the app is in local mode with a signed-in account and a visible (unhidden, unminimized) main window, Mini Apps with the switch on open in the order their switches were enabled. Separate-window mode opens minimized in the Dock or taskbar without taking focus or covering the main window; side-panel mode puts the page in the home side panel and expands it only while the main window is on local home. Opening pauses while the main window is minimized or hidden and continues with the remaining apps once it is visible again. These opens don't count as recent use.
* If a Mini App is already running, already has an open page, or is starting, updating, restarting, publishing, or stopping, the host skips it and does not retry when that action finishes. Clicking to open the app during its cold start takes over the same startup; an explicit stop, restart, update, publish, or Agent `open` cancels the autostart instead. Autostart does not check `agent:run` or other permissions up front; calls made after startup are checked as usual.
* When concurrent services are already at the device limit, autostart fails with `capacity_busy` instead of putting another running Mini App to sleep. Once started, the app gets the usual 60-second startup protection and then follows normal background sleep rules. Apps that fail to open on launch (whether from the concurrent service limit, a process startup error, or a page display error) are combined into one toast in the main window: a warning when only the service limit was reached, or an error if startup or display failed. Cards and the runtime manager do not keep a persistent failure state.

## Stop, shutdown, and account switching

* `stop` ends the process and keeps the installed package, its enabled state, and the package's Apps, Skills, and ordinary MCP. Later ordinary publishes don't start it implicitly.
* When the user signs out or switches accounts, official Mini Apps running under the previous account are retired before the new account can activate them. Refreshing credentials within the same sign-in doesn't affect running Mini Apps.

### Uninstalling and auto-resume cleanup

Coming soon

* When an explicit uninstall commits (a local uninstall, a marketplace uninstall, or an uninstall triggered by removing a third-party marketplace), the host clears the device's Start-with-app switch and grants for that source. It also clears scheduled "auto-continue on quota reset" plans on the Mini App's private sessions and aborts any running turns started by auto-continue. Other running turns are not aborted, though if they later hit a quota limit after uninstall, they do not schedule a new plan.
* Private session history and the plugin's `dataDir` stay on disk, so a reinstalled Mini App can keep using them.
* If another installed Mini App copy with the same plugin ID remains on the device (for example, a same-name package from another source, including a disabled copy or one withheld by `engines.mcode`), its auto-continue plans and Start-with-app switch stay in place. Grants for a source also remain while another same-name copy from that source is still installed.
* When an official plugin uninstalled on another device is silently removed here during full sync, local explicit uninstall does not run: plans already scheduled may still fire at their reset time (up to the consecutive auto-retry limit), and overdue plans interrupted more than 24 hours earlier are dropped on restart or wake reconciliation.
* Stopping a Mini App service or disabling the plugin leaves scheduled auto-continue plans and the Start-with-app switch alone.
