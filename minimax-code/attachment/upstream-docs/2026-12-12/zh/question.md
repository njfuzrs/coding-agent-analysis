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

> MiniMax Code 客户端常见启动、登录、无响应和日志反馈问题的解决方案。

> [!NOTE]
>
> 本文适用于 MiniMax Code 当前版本的常见启动与无响应问题。`3.0.48` 以后 Windows 客户端已移除 OpenCode 依赖，旧版 OpenCode / daemon 相关排障步骤不再作为当前版本依据。

## 启动失败 - 类型1

如果启动时出现 `utility exited before ready (code=9)`，目前已知会影响部分 macOS x64（Intel）用户。

![MiniMax Code 启动失败-类型1示例](https://mintcdn.com/agent-cn/AoNGIi10KEXmxPmC/images/question/2.png?fit=max\&auto=format\&n=AoNGIi10KEXmxPmC\&q=85\&s=dcb6fde7513faa13a85b53b0e0fa17d0)

解决办法：请下载并重新安装 macOS Intel x64 的 3.1.1 版本。

| 平台 | 国内版本 | 海外版本 |
| - | - | - |
| macOS Intel x64 | [下载 v3.1.1](https://filecdn.minimax.chat/public/minimax-agent-prod/release/MiniMax%20Code-3.1.1.dmg) | [下载 v3.1.1](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.1.dmg) |

## Windows 打开浏览器失败

如果桌面端跳去网页登录时出现 `Failed to open: 找不到应用程序。 (0x800401F5)`，或返回 `no_default_browser`，通常是 Windows 没有可用的默认浏览器，或者浏览器关联异常。

解决办法：

1. 安装一个浏览器，例如 Edge 或 Chrome。
2. 将它设为 Windows 默认浏览器。
3. 重启 MiniMax Code 后重试。

如果仍然失败，请在 Windows 的“默认应用”里重新设置 Web 浏览器关联后再试。

你也可以直接在浏览器里打开登录页：[https://agent.minimaxi.com/login?sso=1](https://agent.minimaxi.com/login?sso=1)

## 通用问题

### MiniMax Code 启动失败

如果启动时出现异常提示，可先确认是否为旧安装包导致的问题。

![MiniMax Code 启动失败示例](https://mintcdn.com/agent-cn/KqDjIvGJjtvNjLA3/images/question/1.png?fit=max\&auto=format\&n=KqDjIvGJjtvNjLA3\&q=85\&s=4a08b73b7a807bafac31885ee7e1de83)

官方打包构建导致的启动问题已在新版中修复。请下载最新官方安装包并重新安装。

| 平台 | 国内版本 | 海外版本 |
| - | - | - |
| macOS Apple 芯片 | [下载 v3.1.1](https://filecdn.minimax.chat/public/minimax-agent-prod/release/MiniMax%20Code-3.1.1-arm64.dmg) | [下载 v3.1.1](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.1-arm64.dmg) |
| macOS Intel 芯片 | [下载 v3.1.1](https://filecdn.minimax.chat/public/minimax-agent-prod/release/MiniMax%20Code-3.1.1.dmg) | [下载 v3.1.1](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.1.dmg) |
| Windows 64 位 | [下载 v3.1.1](https://filecdn.minimax.chat/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.1.exe) | [下载 v3.1.1](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.1.exe) |

### MiniMax Code 没有响应

如果应用卡住、请求长时间无响应，或页面没有继续输出，请按下面顺序排查：

1. 检查网络连接是否正常。
2. 如果安装的是[国内版本](https://code.minimax.cn/about)，并且表现为超时未响应，检查电脑本地是否连接了代理。
3. 查看应用底部的服务状态指示器，确认服务是否正常。
4. 完全退出并重启应用。
5. 如果问题持续，在设置中上传日志并联系支持。

### MiniMax Code 服务启动失败

如果出现“服务启动失败”弹窗，先确认是否存在残留进程，再检查当前用户数据目录下的 `.mavis`、`.minimax` 是否存在且有效。

#### 先结束残留进程

Windows：

1. 打开任务管理器。
2. 搜索 `minimax`。
3. 找到对应进程后结束任务。
4. 等待约 10 秒。
5. 重新启动应用。

macOS：

1. 打开活动监视器。
2. 搜索 `minimax`。
3. 找到对应进程后强制退出。
4. 等待约 10 秒。
5. 重新启动应用。

#### 检查用户数据目录

如果重启后仍然服务启动失败，检查当前用户目录下的 `.mavis`、`.minimax`：

Windows PowerShell：

```powershell theme={null}
Test-Path "$env:USERPROFILE\.mavis"
Test-Path "$env:USERPROFILE\.minimax"
Get-ChildItem -Force "$env:USERPROFILE\.mavis" -ErrorAction SilentlyContinue | Select-Object -First 5
Get-ChildItem -Force "$env:USERPROFILE\.minimax" -ErrorAction SilentlyContinue | Select-Object -First 5
```

macOS 终端：

```bash theme={null}
ls -la ~/.mavis ~/.minimax
```

如果任意目录不存在、目录为空、文件明显损坏，或目录内容异常，可以先备份，再删除 `.mavis`、`.minimax` 后重启应用。

#### 备份并删除数据目录

Windows PowerShell：

```powershell theme={null}
$backupRoot = Join-Path $env:USERPROFILE ("minimax-data-backup-" + (Get-Date -Format "yyyyMMdd-HHmmss"))
New-Item -ItemType Directory -Path $backupRoot | Out-Null

if (Test-Path "$env:USERPROFILE\.mavis") {
  Copy-Item -Recurse -Force "$env:USERPROFILE\.mavis" $backupRoot
}

if (Test-Path "$env:USERPROFILE\.minimax") {
  Copy-Item -Recurse -Force "$env:USERPROFILE\.minimax" $backupRoot
}

Remove-Item -Recurse -Force "$env:USERPROFILE\.mavis", "$env:USERPROFILE\.minimax" -ErrorAction SilentlyContinue
```

macOS 终端：

```bash theme={null}
backup="$HOME/minimax-data-backup-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$backup"
[ -e "$HOME/.mavis" ] && cp -a "$HOME/.mavis" "$backup/"
[ -e "$HOME/.minimax" ] && cp -a "$HOME/.minimax" "$backup/"
rm -rf "$HOME/.mavis" "$HOME/.minimax"
```

> [!WARNING]
>
> 删除前务必先备份。`.mavis`、`.minimax` 可能包含本地配置、缓存或会话相关数据。

删除后重新启动应用，系统会重新生成必要的数据目录。如果仍然失败，在设置中上传日志并联系支持。

### 登录页登录按钮点击无反应

登录页跳转可能被代理或系统策略拦截。可以直接在浏览器打开登录链接：

* 国内：[https://agent.minimaxi.com/login?sso=1](https://agent.minimaxi.com/login?sso=1)
* 海外：[https://agent.minimax.io/login?sso=1](https://agent.minimax.io/login?sso=1)

登录完成后，选择打开 MiniMax Code 应用。

## Windows 问题

### 安装路径过长导致安装或升级失败

在 Windows 上，安装路径过长可能导致安装或升级失败，有时安装程序会停在以下提示，无法继续：

> MiniMax Code 无法关闭。请手动关闭它，然后单击重试以继续。

![Windows 安装过程中提示 MiniMax Code 无法关闭，右侧为任务管理器](https://mintcdn.com/agent-cn/r_h5CmDUF7d9dNa_/images/question/windows-install-update-failure.png?fit=max\&auto=format\&n=r_h5CmDUF7d9dNa_\&q=85\&s=1222444f58c13e8b7a5a32c4a8ced4c8)

#### 问题原因

Windows 的传统 Win32 文件操作存在 `MAX_PATH` 260 字符的路径长度限制（包含结尾的空字符）。计算范围是安装目录、内部子目录及文件名组成的完整路径。旧版本的部分资源目录层级较深、名称较长，叠加较长的安装目录后，可能触及这一限制，导致安装、卸载或覆盖升级失败。

产品已针对内部资源目录过长的问题进行缩短处理，但旧安装目录中的长路径文件仍可能阻塞旧卸载器，因此仅更换新版安装包进行覆盖升级也可能失败。选择较短的安装目录重新安装，可以为内部资源路径留出更多空间。

#### 解决办法

1. 取消本次失败的安装或更新，退出已打开的 MiniMax Code。
2. 前往[官网下载页](https://code.minimax.cn/about)，下载最新的 Windows 安装包。
3. 重新运行安装包，在选择安装位置时，改用层级较少、路径较短的目录，例如 `C:\MiniMaxCode`，然后完成安装。
4. 安装完成后，启动 MiniMax Code，确认可以正常使用。

已有用户反馈：单独更换较新版本的安装包仍然失败，按建议调整安装目录并重新安装后成功。如果更换安装包后仍遇到相同提示，可以尝试上述方法。

> [!NOTE]
>
> 任务管理器中显示的 MiniMax 相关进程也可能属于安装程序或更新程序。结束这些进程会中断安装，请先确认进程用途，不要直接结束所有名称包含 MiniMax 的进程。

如果仍然失败，请向支持同学提供报错截图、Windows 版本、安装包版本和完整安装路径，以便进一步排查。

### 双击启动后窗口闪一下就退出

已验证的常见原因是：Windows 安装目录 ACL 权限异常，导致 Chromium / Electron renderer sandbox 启动失败。

典型特征：

| 检查项 | 结果 |
| - | - |
| 崩溃来源 | `render_process_gone` |
| 崩溃原因 | `crashed` |
| exit code | `-2147483645`，即 `0x80000003 / EXCEPTION_BREAKPOINT` |
| 崩溃阶段 | renderer 进程启动阶段 |

#### 临时确认方式

通过 PowerShell 带 `--no-sandbox` 启动：

```powershell theme={null}
& "C:\Users\Admin\AppData\Local\Programs\MiniMax Internal Code\MiniMax Internal Code.exe" --no-sandbox
```

如果带 `--no-sandbox` 可以打开，而正常双击会闪退，基本说明问题在 Chromium renderer sandbox 权限链路。

> [!WARNING]
>
> `--no-sandbox` 只用于临时验证或临时打开应用，不建议长期使用，因为它会降低 Electron renderer 的安全隔离能力。

#### 解决办法

修复安装目录 ACL，然后重新正常双击启动：

```powershell theme={null}
icacls "C:\Users\Admin\AppData\Local\Programs\MiniMax Internal Code" /reset /T /C
icacls "C:\Users\Admin\AppData\Local\Programs\MiniMax Internal Code" /grant "*S-1-15-2-2:(OI)(CI)(RX)" /T /C
```

参数说明：

| 参数 | 含义 |
| - | - |
| `S-1-15-2-2` | Windows AppContainer 相关身份 |
| `RX` | Read + Execute，允许读取和执行 |
| `(OI)(CI)` | 权限继承到子文件和子目录 |
| `/T /C` | 递归处理，遇到错误继续 |

如果安装在其他目录，把命令里的路径替换为实际安装目录。例如：

```powershell theme={null}
icacls "D:\MiniMax Code" /grant "*S-1-15-2-2:(OI)(CI)(RX)" /T /C
```

## macOS 问题

### 启动后提示 render-process-gone（exitCode=5）

启动应用后，如果出现“页面运行异常”弹窗，并显示以下信息：

```text theme={null}
kind=render-process-gone
reason=crashed
exitCode=5
```

![macOS 启动后出现页面运行异常，错误为 render-process-gone、crashed、exitCode=5](https://mintcdn.com/agent-cn/m7eCMofm74QCy7lu/images/question/macos-render-process-gone.png?fit=max\&auto=format\&n=m7eCMofm74QCy7lu\&q=85\&s=9b54f70eea7ad7057b9688b788b59cde)

#### 一种已确认的原因：系统版本号兼容模式

在一个 macOS 12.7.6、MiniMax Code 3.0.74 的案例中，崩溃转储确认：应用子进程读取到的系统版本为兼容值 `10.16.0`，触发 Chromium 的系统版本检查并退出。此时页面进程与本地服务进程可能在启动阶段同时失败。

`SYSTEM_VERSION_COMPAT` 是 macOS 的系统版本号兼容开关。设为 `1` 时，相关系统接口可能向进程返回旧软件使用的兼容版本号；设为 `0` 可关闭这一兼容行为。该案例尚未确认变量的实际值及设置来源，也尚未收到用户机器上关闭兼容模式后的实测结果。

> [!NOTE]
>
> `exitCode=5` 本身不能确定原因。以下步骤用于排查系统版本号兼容问题；其他原因导致的崩溃仍需结合日志和崩溃转储判断。

#### 先做单次启动对照

1. 完全退出 MiniMax Code。若仍有残留进程，在活动监视器中确认并结束属于该应用的进程。

2. 打开终端，显式关闭兼容模式后启动应用：

   ```bash theme={null}
   SYSTEM_VERSION_COMPAT=0 "/Applications/MiniMax Code.app/Contents/MacOS/MiniMax Code"
   ```

   如安装位置不同，请替换为实际应用路径。观察启动结果期间保持终端打开。此设置仅作用于这次启动的进程及其子进程，不会修改系统配置或删除应用数据。

3. 如果能够正常启动，再检查原启动环境中 `SYSTEM_VERSION_COMPAT=1` 的来源，例如 shell 配置、启动脚本或登录会话环境。优先移除或调整该来源；确认用途前保留原配置，避免影响依赖兼容模式的旧软件。

#### 对当前用户登录会话关闭兼容模式

如果单次启动对照有效，且希望从 Finder 或 Dock 启动时也使用该设置，可以在终端执行以下操作，无需 `sudo`。

先查询并记录原值；没有输出通常表示该登录会话未设置此变量：

```bash theme={null}
launchctl getenv SYSTEM_VERSION_COMPAT
```

再设置并查询，预期第二条命令输出 `0`：

```bash theme={null}
launchctl setenv SYSTEM_VERSION_COMPAT 0
launchctl getenv SYSTEM_VERSION_COMPAT
```

完全退出应用后重新启动。设置影响后续继承该环境的进程，已有进程不会自动更新。终端与图形界面的启动环境可能不同，shell 配置或启动脚本也可能覆盖该变量；注销或重启后不保证保留。需要长期处理时，应定位并调整原来的设置来源。

> [!WARNING]
>
> 此设置作用于当前用户登录会话，可能影响同一环境中启动的其他应用。依赖兼容版本号的旧软件可能受影响。它不等于永久或所有用户生效的全局系统设置。

如需撤销：若原来未设置该变量，执行 `launchctl unsetenv SYSTEM_VERSION_COMPAT`；若原来已有值，使用 `launchctl setenv SYSTEM_VERSION_COMPAT 原值` 恢复。随后完全退出并重新启动受影响的应用。

#### 如果仍然崩溃

不要仅凭此错误码清空应用数据。点击弹窗中的“上传日志”（或在能够进入设置时上传日志），向支持同学提供 Upload ID、应用版本、macOS 版本、启动方式，以及单次启动对照的结果。若需要崩溃转储，请按支持同学的指引提供；不要将原始日志或转储公开发布。

### 启动或服务异常

如果出现上述 `render-process-gone` 报错，先按对应条目排查。其他 macOS 启动异常或服务状态异常，可按通用问题里的“MiniMax Code 服务启动失败”处理：先在活动监视器结束 `minimax` 相关进程，再检查、备份并按需删除 `~/.mavis`、`~/.minimax` 后重启应用。

### 上传日志

如果需要支持同学进一步排查，请在应用设置中上传日志，并补充以下信息：

| 信息 | 示例 |
| - | - |
| 操作系统 | Windows / macOS |
| 应用版本 | 如 `3.1.1` |
| 安装来源 | 国内版本 / 海外版本 / inside 包 |
| 现象 | 无响应 / 闪退 / 服务启动失败 |
| 是否使用代理 | 是 / 否 |
