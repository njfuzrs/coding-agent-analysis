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

# FAQ

> Frequently asked questions about MiniMax Code desktop.

> [accordion] What should I do if sign-in shows "Network or proxy error"?
>
> 1. Make sure your network works and you can open web pages in a browser.
> 2. If you use a VPN or proxy, switch it to **global proxy mode** (some tools call it Global mode, TUN mode, or Enhanced mode). In rule-based mode, or when only the browser is proxied, requests from MiniMax Code may not go through the proxy.
> 3. Go back to the sign-in window and try again. If it still fails, quit MiniMax Code completely and reopen it.
>
> **Note**: The international and China versions use different sign-in methods. The international version supports email, Google, and GitHub. The China version supports WeChat QR code, phone number with verification code, and account password. If the sign-in page in your browser is not what you expected, make sure you downloaded the version for your region.

> [accordion] What should I do if "Reset sign-in" fails?
>
> **Reset sign-in** clears the sign-in info saved on this computer and starts sign-in again. Your sessions, projects, and other local data are kept, but MiniMax Code CLI (`mcode`) will also need to sign in again. If the reset fails, MiniMax Code couldn't delete those sign-in files. Usually another program is using them, or they don't belong to your current system account.
>
> The sign-in files are in the `auth` folder of the data directory. By default this is `~/.minimax/auth` on macOS and `%USERPROFILE%\.minimax\auth` on Windows. If you set a custom data directory on Windows, look there instead.
>
> 1. Quit MiniMax Code completely and close any running `mcode` processes. Reopen MiniMax Code and click **Reset sign-in** again.
>
> 2. On Windows, antivirus software or search indexing may be using the files. Wait a few minutes or restart your computer, then try again.
>
> 3. On macOS, if you have ever run MiniMax Code or `mcode` with `sudo`, or marked these files as **Locked** in Finder, run the two commands below in Terminal. The first removes the lock, and the second gives the files back to your account. Enter your login password when asked. Then go back to the sign-in window and click **Reset sign-in** again.
>
>    ```bash theme={null}
>    sudo chflags -R nouchg ~/.minimax/auth
>    sudo chown -R "$(id -un)" ~/.minimax/auth
>    ```
>
> 4. If you moved the `auth` folder somewhere else and left a symbolic link or directory junction in its place, MiniMax Code won't use it. Move the `auth` folder back into the data directory. To store data in another location, move the whole data directory instead.
>
> 5. If it still fails, upload logs from Settings and contact support.

> [accordion] Does desktop data sync with the web app?
>
> The desktop app primarily uses a local runtime and local data directory. Web and mobile sync behavior follows their respective product surfaces.

> [accordion] Can I customize the data directory on Windows?
>
> Yes. MiniMax Code for Windows supports a custom data directory, so you can choose where local app data is stored based on disk space and file management preferences.

> [accordion] When should I use Coding mode?
>
> Use Coding mode when the Agent needs to read or edit code, run commands, inspect files and diffs, or debug web pages.

> [accordion] Why did a scheduled task not run?
>
> Make sure your computer is awake, MiniMax Code is running, and the scheduled task is enabled.

> [accordion] What should I check when a model connection test fails?
>
> Check the base URL, API key, model name, API format, and network environment.
