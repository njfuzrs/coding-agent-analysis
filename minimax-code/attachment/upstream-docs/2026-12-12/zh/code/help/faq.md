---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://agent.minimaxi.com/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://agent.minimaxi.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# 常见问题

> MiniMax Code 桌面端常见问题。

> [accordion] 登录时提示「网络或代理异常」怎么办？
>
> 1. 确认网络正常，能在浏览器中打开网页。
> 2. 如果开了 VPN 或代理，切换为**全局代理**模式（部分工具称为「全局模式」「TUN 模式」或「增强模式」）。规则模式或仅代理浏览器时，MiniMax Code 的请求可能没有经过代理。
> 3. 回到登录窗口重试；仍然失败就完全退出 MiniMax Code 后重新打开。
>
> **提示**：国内版和海外版的登录方式不同。国内版支持微信扫码、手机号验证码和账号密码登录；海外版支持邮箱、Google 和 GitHub 登录。如果浏览器打开的登录页和你预期的不一致，请确认下载的是对应地区的版本。

> [accordion] 点「重置登录」后提示「重置登录失败」怎么办？
>
> 「重置登录」会清除这台电脑上保存的登录信息，再重新发起登录。会话、项目和其他本地数据不受影响，MiniMax Code CLI（`mcode`）也需要重新登录。提示重置失败，说明 MiniMax Code 删不掉这些登录文件，常见原因是文件正被其他程序占用，或者文件不属于当前系统账号。
>
> 登录文件在数据目录的 `auth` 文件夹里，默认位置是 macOS 的 `~/.minimax/auth`、Windows 的 `%USERPROFILE%\.minimax\auth`。Windows 上自定义过数据目录的，以自定义位置为准。
>
> 1. 完全退出 MiniMax Code，并关闭正在运行的 `mcode`，重新打开后再点「重置登录」。
>
> 2. Windows：杀毒软件或系统索引可能正在占用登录文件。稍等几分钟或重启电脑后再试。
>
> 3. macOS：如果曾用 `sudo` 运行过 MiniMax Code 或 `mcode`，或者在访达里把这些文件设为「已锁定」，在终端执行下面两条命令：第一条解除锁定，第二条把文件交还给当前账号，按提示输入开机密码。然后回到登录页再点「重置登录」。
>
>    ```bash theme={null}
>    sudo chflags -R nouchg ~/.minimax/auth
>    sudo chown -R "$(id -un)" ~/.minimax/auth
>    ```
>
> 4. 如果把 `auth` 文件夹单独移到了别处，原位置只留了符号链接或目录联接，MiniMax Code 会拒绝使用。请把 `auth` 文件夹移回数据目录；需要换存放位置时，迁移整个数据目录。
>
> 5. 仍然失败时，在设置中上传日志并联系支持。

> [accordion] 桌面端数据会和网页端同步吗？
>
> 桌面端主要使用本地运行环境和本地数据目录；网页端和移动端的数据同步规则以对应产品入口为准。

> [accordion] Windows 可以自定义数据目录吗？
>
> 可以。Windows 桌面端支持自定义 MiniMax Code 的数据目录，你可以根据磁盘空间和文件管理习惯选择保存位置。

> [accordion] 什么时候使用 Coding 模式？
>
> 需要读取或修改代码、运行命令、查看文件和 diff、调试网页时，建议使用 Coding 模式。

> [accordion] 定时任务为什么没有执行？
>
> 请确认电脑处于唤醒状态、MiniMax Code 正在运行，并且任务处于启用状态。

> [accordion] 模型连接测试失败怎么办？
>
> 检查 Base URL、API Key、模型名和网络环境。自定义供应商还需要确认 API Format 是否匹配。
