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

# Submit and share

> Enterprise developers submit to the plugin marketplace through the official partnership process; individual developers share through the open-source community.

## Enterprise developers

We recommend submitting your Mini App to the MiniMax Code plugin marketplace through the official partnership process. For general package rules, directory layout, security limits, and common rejection reasons, see the [MiniMax Plugin Development and Submission Guide](https://agent.minimax.io/docs/code/agents/plugin-submission.md).

* If your Mini App uses an MCP service officially provided by your company, contact us first.
* Never put OAuth credentials, access tokens, refresh tokens, client secrets, or API keys in a plugin. Capabilities that need the user's identity go through App / Connector integration first.
* Bump `version` whenever anything in the package changes.

## Individual developers: open-source community

[MiniMax-Code-MiniApps](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps) is the official community repository for MiniMax Code Mini Apps, and anyone can contribute through a pull request. Tools, games, visualizations, and small experiments are all welcome, and the team regularly selects high-quality Mini Apps for the marketplace.

**1. Start from the example**

Fork the repository, copy `examples/hello-miniapp/` to `plugins/<your-github-username>/<plugin-id>/`, and build there. Package rules live in the repository's `docs/`, and AI coding agents read `AGENTS.md` automatically.

**2. Document it**

Include a README and a license that cover setup, the data and services the app accesses, and the versions you tested.

**3. Open a pull request**

Add your Mini App to the tables in both root READMEs, run `npm run check`, and open a pull request.

> [!NOTE]
>
> Use your lowercase GitHub username for the author directory. The plugin directory name must match `name` in `plugin.json` and be unique across the repository, because the installed path has no author directory.

From v3.1.18, after `/miniapp-creator` finishes building a new Mini App—or whenever you ask to contribute one from the current workspace—you can also let the Agent prepare the contribution. It strips credentials, local paths, and real business data in a separate copy, adds `README.md`, `LICENSE`, and the rows in both root READMEs, and runs `npm run check`; it then shows you the complete pull request for confirmation before pushing to your fork with your signed-in GitHub CLI (`gh`), leaving your workspace package and installed app untouched.

Want a runtime capability Mini App doesn't have yet, such as a new `context` API or window behavior? Comment on the pinned [capability wishlist](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/issues/9).

## Install a community Mini App

Read the author's README before installing to check compatible versions and the data it accesses.

### Import from a Git repository

MiniMax Code v3.1.11 and later can import Mini Apps from public Git repositories. The repository root or selected subdirectory must be a complete, runnable [MiniMax Plugin package](https://agent.minimax.io/docs/miniapp/authors/package.md#layout). The host does not install dependencies or run a build.

**1. Open the import dialog**

In the plugin marketplace, click **Create**, then choose **Import from a Git repository** under **Mini App**.

**2. Enter the package address**

Paste a repository URL. If a GitHub repository contains multiple packages, use the link to the specific plugin directory, such as [CadQuery Viewer](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/hanzijie/cq-viewer) in the community repository, then click **Preview**. Do not import the entire community repository as one Mini App.

**3. Review the preview**

Check the package name, version, source directory, commit, and declared permissions. The preview also shows a README or minimum MiniMax Code version requirement when the package provides them.

**4. Import and open**

Click **Import**. The app takes you to plugin management when import finishes, without restarting MiniMax Code. Confirm the plugin is enabled, then [open it as usual](https://agent.minimax.io/docs/miniapp/sessions.md#open). Importing alone does not open its page or start its service.

Import uses the commit resolved during preview and does not automatically track branch updates. The permission preview lists permissions requested from the host; it does not cover all local file and network access by the Mini App's own code. Users can manage host permissions individually in the plugin details. See the [Security model](https://agent.minimax.io/docs/miniapp/host/security.md) for the full boundaries.

### Install manually

You can also copy a prepared plugin package manually:

**1. Download**

Download or clone the repository and find the Mini App under `plugins/<author>/`. Read its README first to see which local files and network services it uses.

**2. Copy**

Copy the whole plugin directory, including the hidden `.minimax-plugin`, to `<dataDir>/plugins/<plugin-id>/` (by default `~/.minimax/plugins/`). Leave out the author directory level.

**3. Open**

Restart MiniMax Code, confirm the plugin is recognized and enabled, and open it as its README describes.

You can also hand the directory or ZIP to the Agent and let it publish it as a [finished package](https://agent.minimax.io/docs/miniapp/authors/quickstart.md#finished).

> [!WARNING]
>
> Mini App code runs on your machine as you. Install only packages from sources you trust. See [Security model](https://agent.minimax.io/docs/miniapp/host/security.md).

## Official examples

The Mini App creation team built several products through Vibe Coding for you to explore.

### Stocks

* Full candlestick charts and stock watchlists.
* A dashboard that brings together stock information scattered across platforms such as Zsxq (知识星球), Jinmen Finance (进门财经), and Tencent Docs (腾讯文档).
* The Agent sees everything on the dashboard and is ready to pick up the work whenever you need help.

![Stocks Mini App: candlestick charts, watchlist, and information dashboard](https://mintcdn.com/agent-en/mM6ovYl9sr4HdU6x/images/miniapp/case-stock.png?fit=max\&auto=format\&n=mM6ovYl9sr4HdU6x\&q=85\&s=d7c518183b4de5e19f058c810e7781b7)

Stocks Mini App

### CadQuery Viewer

* View local STL and STEP models in MiniMax Code, and watch models pushed live from CadQuery scripts.
* Mark positions on the model and send them to the conversation in one click, so the Agent knows exactly which face, hole, or edge you mean.
* The Agent can open models in the viewer through MCP tools, and the package bundles a CadQuery parametric-design Skill.

![CadQuery Viewer demo: the Agent builds a 3D model of the MiniMax octopus and turns the mouth red based on an annotation on the model](https://mintcdn.com/agent-en/Ur3T7x6p_97gqiG0/images/miniapp/case-cq-viewer.gif?s=1bc68e62e8ab0aa3035ff95ffc39f0e4)

CadQuery Viewer Mini App: one prompt has the Agent build a 3D model of the MiniMax octopus; mark the mouth on the model, note “make the mouth red”, and send it back to the conversation for the Agent to change

[source in the community repository](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/hanzijie/cq-viewer)

### Desktop Pet (MiniMax Pet)

* Summarizes task status, answer-needed reminders, and Markdown-rendered latest replies across visible conversations in the main window, pops out as a transparent always-on-top desktop pet, and switches the main window to a conversation in one click.
* Bundles four pets (three v2 pets follow the cursor across 16 look directions), follows the MiniMax Code theme and interface language, and lets you set how long desktop notification cards stay.
* Includes the `minimax-pet` Skill and PNG validator so the Agent can generate, validate, and help import custom pet spritesheets.

See the [Desktop Pet guide](https://agent.minimax.io/docs/miniapp/pet.md) · [source in the community repository](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/minimax-ai/minimax-pet)

## Community Mini Apps

| Mini App | What it does | Author |
| - | - | - |
| [Token Usage Board](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/amszuidas/mcode-token-usage-board) | Explore local Token usage by date, model, and session, including input, output, and cache usage | amszuidas |
| [Token Usage Monitor](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/yanhy2000/mcode-usage-monitor) | Watch local Token usage, output speed, and cache hit rate in near real time | yanhy2000 |
| [Model Manager](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/ocoomber/openrouter-model-manager) | Browse, search, and enable or disable models in `~/.minimax/config.yaml`, with bulk actions and one-click undo | ocoomber |
| [Self-drive Route Planner](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/hanzijie/self-drive-route-planner) | Official plugin with place search, route alternatives, and Xiaohongshu 3:4 itinerary cards | HanZijie |
| [Git Commit Tree](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/microbiosis/git-tree) | Inspect a local Git repository's history with a swim-lane graph, branches, and per-file change stats | Microbiosis |
| [Chinese Divination](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/weekbin/chinese-divination) | Cast hexagrams with the Plum Blossom method, read results by the body/use rules, and browse all sixty-four hexagrams with a ganzhi almanac | weekbin |
| [Session Trajectory](https://github.com/MiniMax-AI/MiniMax-Code-MiniApps/tree/main/plugins/avatasia/mmc-trajectory) | Browse a conversation's model trajectory: messages, reasoning, tool calls, Token usage, and per-turn timing | avatasia |
