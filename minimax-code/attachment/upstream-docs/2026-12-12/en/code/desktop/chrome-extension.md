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

# Chrome Browser Extension

> Let MiniMax Code open pages, read content, click, and fill in forms in the Google Chrome you are signed in to.

The Chrome Browser Extension lets the Agent work directly in your own signed-in Google Chrome: open pages, read content, click, fill in forms, and upload files. Watch it, or take over, any time.

It fits sites that need you to be signed in, such as GitHub, X, and admin consoles. It works in the desktop app on macOS and Windows and needs Google Chrome. No separate Node.js install is needed. Other Chromium-based browsers are not supported yet.

> [!TIP]
>
> For local pages (`file://`, `localhost`, `127.0.0.1`) and pages the Agent generates itself, the [built-in browser](https://agent.minimax.io/docs/code/desktop/browser.md) is a better fit for previewing and checking. For sites that need your sign-in, use the Chrome Browser Extension.

## Before You Start

If Chrome is not installed yet, download it from [google.com/chrome](https://www.google.com/chrome/).

**1. Install the plugin**

Find **Chrome Browser Extension** in the plugin marketplace and install it. When it finishes, MiniMax Code opens the Chrome Web Store in Chrome.

**2. Add the Chrome extension**

On the Chrome Web Store page, click **Add to Chrome** to install the extension named **MiniMax Code**. If you closed the store page, click **Install Chrome extension** on the plugin page to open it again, or go to the [Chrome Web Store](https://chromewebstore.google.com/detail/minimax-code/dikdibhbmegbieeigjacifcjdockofko) directly.

**3. Check the connection**

A green **ON** on the MiniMax Code icon in the Chrome toolbar means the extension is connected to MiniMax Code. A gray **OFF** means it is not connected yet. After installation the extension opens a **How to use** page once; click the toolbar icon to open it again later.

## Manage It in Settings

Open **Settings → Browser → Browser extension** to check and manage the extension:

* **Let MiniMax Code use your browser**: the main switch. Turning it on here also installs and enables the Chrome Browser Extension plugin, but does not open the store, so click **Install** below afterwards. Turning it off only disables the plugin. It does not uninstall the plugin or change the extension in Chrome.
* **MiniMax Code Chrome extension**: shows the current state of the extension.
  * Installed: ready to use.
  * Turned off: the extension is installed but turned off in Chrome. Click **Turn on** to copy `chrome://extensions`, paste it into Chrome's address bar, and turn on MiniMax Code there.
  * When the extension is not installed, an **Install** button opens the store page in Chrome.

### If the Chrome Web Store Is Unreachable

On the same page, click **Install manually** in the **Can't open the Chrome Web Store?** row, and follow the steps in the dialog to install it in developer mode:

**1. Open the extensions page in Chrome**

Click **Open**, paste the copied `chrome://extensions` into Chrome's address bar, and press Enter.

**2. Open the extension folder**

Click **Open folder** to find the prepared extension folder. This step needs **Let MiniMax Code use your browser** to be turned on first.

**3. Load the extension**

On the Chrome extensions page, turn on **Developer mode** in the top-right corner, then drag the whole folder onto the page. You can also click **Load unpacked** and choose the folder.

Once installed, come back to Settings and the extension shows as Installed. The extension folder is `%LOCALAPPDATA%\mcode-browser\extension` on Windows and `~/.local/share/mcode-browser/extension` on macOS.

> [!NOTE]
>
> Don't move or delete this folder. MiniMax Code updates it in the background. If Chrome asks you to disable developer mode extensions at startup, choose to keep them.

## Use It in a Conversation

Type `@Chrome` in the input box of any conversation, pick **Chrome Browser Extension**, and say what you need. You can also just say "use my Chrome to …". The Agent starts in your signed-in browser, with no switching tools.

![Typing @Chrome in the MiniMax Code input box](https://mintcdn.com/agent-en/gkDo43BbJZEYDkPx/images/code/chrome-extension-composer.png?fit=max\&auto=format\&n=gkDo43BbJZEYDkPx\&q=85\&s=ebad59ec8160993a0f7f5fa46542f054)

Try prompts like these:

* Open my GitHub notifications in Chrome and summarize what needs my attention today
* Fill in this form in the admin console I'm signed in to, and ask me before submitting
* Search X in my browser for recent discussion of this topic and summarize the key points

Clicking **Get started** on the **How to use** page opens the MiniMax Code home page with the Chrome Browser Extension already selected in the input box.

## While It Runs

### One task, one tab group

![One tab group per task](https://mintcdn.com/agent-en/gkDo43BbJZEYDkPx/images/code/chrome-extension-tabs.png?fit=max\&auto=format\&n=gkDo43BbJZEYDkPx\&q=85\&s=767498ad9dc9ca15ad9708b98f32de6e)

* Every conversation gets its own named, color-coded tab group in Chrome. The group is named after the task, or `MCode` plus the first 6 characters of the conversation ID when there is no task name. Parallel tasks never mix.
* When a task is done, its whole group closes. If a result page is kept for you, the group is collapsed and marked ✓.
* Groups idle for 30 minutes close automatically, except the one you are looking at.
* Dragging a tab out of a group or renaming the group means you have taken it over, and it will no longer be closed automatically.

### Works on the side, never interrupts

![MiniMax Code working in the browser](https://mintcdn.com/agent-en/gkDo43BbJZEYDkPx/images/code/chrome-extension-browser.png?fit=max\&auto=format\&n=gkDo43BbJZEYDkPx\&q=85\&s=103e19b6cf5f51f62ff2577699c1bb02)

Tab groups live in a separate Chrome window. The Agent reads pages, clicks buttons, and fills in forms there in the background, without switching away from the tab you are looking at, so you can keep using your own pages. If Chrome is not open, the Agent tries to open it.

### When it needs you

For sign-in, sign-up, captchas, SMS codes, or two-factor authentication, the Agent stops, brings that tab to the front, shows an orange badge on the extension icon (and a system notification on macOS), and asks you in the conversation to take over. Reply "done" when you finish, and the Agent continues. The Agent never types your password.

Before irreversible actions such as submitting, publishing, paying, deleting, or sending, the Agent asks you to confirm in the conversation.

## Good Fit For

* Reading and summarizing information on sites that need your sign-in, such as GitHub notifications or discussions on X
* Filling in forms and uploading files in admin consoles you are signed in to
* Research that needs comparing several web pages

## Not Supported

* Browsers other than Google Chrome
* `chrome://` pages, the Chrome Web Store, and settings pages of other extensions. Chrome does not let extensions operate on these pages, so you need to handle them yourself

## FAQ

> [accordion] The extension icon keeps showing OFF
>
> OFF means the extension is not connected to MiniMax Code on this computer yet. Make sure MiniMax Code is open and **Let MiniMax Code use your browser** is on in **Settings → Browser → Browser extension**. Then click the extension icon in the toolbar. The extension reconnects and opens the **How to use** page.

> [accordion] Settings says the extension is Turned off
>
> The extension is turned off in Chrome. Click **Turn on**, paste the copied `chrome://extensions` into Chrome's address bar, and turn on the MiniMax Code extension.

> [accordion] A bar at the top of the page says the extension started debugging this browser
>
> Chrome always shows this bar while an extension operates a page. Clicking **Cancel** disconnects the extension; it reconnects automatically the next time the Agent uses the browser.

> [accordion] Manual install says the plugin doesn't include the extension files yet
>
> The installed plugin version is out of date. Update the Chrome Browser Extension plugin in the plugin marketplace first, then click **Install manually** again.

> [accordion] Can I use it in the terminal TUI?
>
> You can use it in conversations, but the TUI has no settings page. If the extension is not installed yet, the Agent can only give you the Chrome Web Store link, and you install it in Chrome yourself.

## Privacy and Safety

* The extension talks only to MiniMax Code on your computer through Chrome's native messaging, and the extension itself connects to no server. Page content the Agent reads enters the conversation like any other tool result.
* Page content is treated as data only. The Agent does not follow instructions written in web pages.

> [!WARNING]
>
> Web pages and emails may hide instructions aimed at the AI. Watch each step with unknown links and files; you always type your own passwords and codes.
