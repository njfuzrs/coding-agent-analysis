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

# Changelog

> Track every update to MiniMax Code.

> [tab] Desktop
>
> ## v3.1.25\~v3.1.26 — 2026-12-11
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.26-arm64.dmg)
> >
> > Download v3.1.26
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.26.dmg)
> >
> > Download v3.1.26
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.26-x64.exe)
> >
> > Download v3.1.26
>
> > [card] [Windows (ARM64)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.26-arm64.exe)
> >
> > Download v3.1.26
>
> This update upgrades the canvas so the Agent can design directly on it. Mini Apps can now open automatically when the app starts or when you start a conversation in a bound project, any conversation can be popped out into its own window, the built-in browser gains history and bookmarks, the Edge browser extension is here, and the Agent can reach out to you through IM or desktop notifications, with a new QQ bot available through IM integration.
>
> ### New and Improved
>
> * **Canvas upgrade:** The canvas gains new editing tools. The Agent can now build frames, place layers, lay things out, and export PNGs right on the canvas, with each edit undoable in one step, and you can annotate anywhere.
> * **Edge browser extension:** The Edge browser extension is now in the plugin marketplace. Install it from the Edge Add-ons store and let the Agent complete web tasks in the Edge browser you are already signed in to, with the same capabilities as the Chrome extension.
> * **The Agent reaches out to you:** When a task makes progress or needs your attention, the Agent messages you and sends files through Feishu, Telegram, or WeChat, or shows a desktop notification that takes you straight to the conversation. IM integration also adds a QQ bot: bind it by scanning a QR code or manually, then send tasks, get replies, and handle approvals in QQ private chats.
> * **Mini Apps open automatically:** Mini Apps can start with the app, or be bound to a project and open automatically when you start a new conversation.
> * **Conversations in their own window:** Pop any conversation out into a separate window and place it next to the main window, so you can keep an eye on several tasks without switching back and forth.
> * **Built-in browser history and bookmarks:** The built-in browser now keeps your browsing history on this device, grouped by day or by task, and ⌘Y (Ctrl+H on Windows) opens it in global search. The address bar suggests recently visited pages, and the star icon bookmarks a page so it shows up on the new tab page.
>
> ***
>
> ## v3.1.22 — 2026-12-03
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.22-arm64.dmg)
> >
> > Download v3.1.22
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.22.dmg)
> >
> > Download v3.1.22
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.22-x64.exe)
> >
> > Download v3.1.22
>
> > [card] [Windows (ARM64)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.22-arm64.exe)
> >
> > Download v3.1.22
>
> ### New Features
>
> * **M4 debuts in MiniMax Code:** Native by design. Peak Efficiency.
>
> ***
>
> ## v3.1.20\~v3.1.21 — 2026-12-01
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.21-arm64.dmg)
> >
> > Download v3.1.21
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.21.dmg)
> >
> > Download v3.1.21
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.21-x64.exe)
> >
> > Download v3.1.21
>
> > [card] [Windows (ARM64)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.21-arm64.exe)
> >
> > Download v3.1.21
>
> This update moves Computer Use to the background without taking over your screen or focus, lets you share plugins, skills, and generated images and videos, adds storage management and plugin-based appearance customization, and lets the Agent suggest turning your work into a Mini App or taking on follow-up tasks.
>
> ### New and Improved
>
> * **Background Computer Use:** On macOS, working in other apps no longer steals window focus or switches desktop spaces. On Windows, tasks run in a separate background desktop with live preview and instant takeover.
> * **Share plugins and skills:** Click Share on the Plugins or Skills page. MiniMax Code packages your work, checks it for secrets, and creates a share link. Others can review the details in the desktop app and install after confirming. Manage shared items in Settings › My Profile.
> * **Share images and videos with one link:** Hover over a generated image or video, or click Share in the viewer, to create and copy a link. Each link keeps the version you shared, and you can stop sharing anytime.
> * **Storage management:** Check local disk usage by category in Settings › Manage › Storage. Clear old chats, set how many worktrees to keep, or restore and delete archived chats, with a preview list before anything is removed.
> * **Customize the look:** Themes, fonts, wallpapers, and launch animations are now on the Plugin Marketplace. Set UI and code fonts separately—including fonts installed on your computer—and use images or silent looping videos as wallpaper.
> * **Proactive Mini App and follow-up task suggestions:** When a result looks reusable, MiniMax Code suggests turning it into a Mini App above the input box after you review the plan. When the Agent spots useful follow-up work, it offers a task card so you can pick a model and run it in a new or the current conversation.
> * **Slash commands and progress display for plugin extensions:** In-chat plugin extensions can now add "/" commands to toggle states, open panels, or run plugin tools right from the input box without a model turn, and show progress bars and clickable links in status bars and side panels.
> * **More complete SSH development:** SSH sessions now support the terminal, Fork, Canvas, and code review, with local attachments and @-mentioned files transferred directly over your SSH connection.
>
> ### Fixes
>
> * Fixed some known issues.
>
> ***
>
> ## v3.1.17\~v3.1.19 — 2026-11-24
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.19-arm64.dmg)
> >
> > Download v3.1.19
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.19.dmg)
> >
> > Download v3.1.19
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.19-x64.exe)
> >
> > Download v3.1.19
>
> > [card] [Windows (ARM64)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.19-arm64.exe)
> >
> > Download v3.1.19
>
> This update lets the Agent operate your Chrome directly, adds screenshots and screen recording, and lets Mini Apps open local files. The sidebar is clearer and the Agent can tidy it for you, and you can build a personal knowledge base in Space.
>
> ### New and Improved
>
> * **Let the Agent operate your Chrome:** Install the Chrome extension and the Agent can open pages, click, fill in forms, and upload files in your signed-in Google Chrome. It runs in a separate background window and asks you to take over for sign-ins or CAPTCHAs.
> * **Build a personal knowledge base in Space:** Upload or drag in local folders and files, save files the Agent creates, and organize everything into project folders. Use @ in a conversation to bring in existing materials, and set organizing rules that work with scheduled tasks to keep collecting new ones.
> * **Screenshots, scrolling captures, and screen recordings, right in the chat:** Click the screenshot button in the input box or press Cmd/Ctrl+Shift+S to annotate a screenshot, take a scrolling capture, or record your screen. The result is added to the input box as an attachment and sent only after you confirm.
> * **Open files with Mini Apps:** Once a Mini App that supports the file type is installed, choose it under Open With in Finder or File Explorer. Matching files in the chat open with it first, too.
> * **A clearer sidebar the Agent can tidy for you:** The sidebar is split into Pinned, Projects, and Tasks, with drag-to-reorder. The Agent can also pin items, move them into projects, and reorder them, and you can answer questions, approve requests, and retry other conversations right from the sidebar.
> * **A tidier built-in browser you can take over anytime:** The Agent reuses open tabs first and closes temporary pages when done, while pages you opened or interacted with stay put. Page reading is leaner and uses fewer tokens, and every browser step appears in the conversation as the actual action. While the Agent is working, click "Take over" at the top of the browser page to get control back.
> * **Create an extension with one sentence:** An extension is a small program inside a plugin. Describe what you need and the Agent writes one that adds a status bar above the input box or a panel on the side, calls the plugin's own tools, and helps draft messages. Preview it in the current conversation first, then install it for all conversations.
>
> ### Fixes
>
> * Fixed some known issues.
>
> ***
>
> ## v3.1.15\~v3.1.16 — 2026-11-16
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.16-arm64.dmg)
> >
> > Download v3.1.16
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.16.dmg)
> >
> > Download v3.1.16
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.16-x64.exe)
> >
> > Download v3.1.16
>
> > [card] [Windows (ARM64)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.16-arm64.exe)
> >
> > Download v3.1.16
>
> This update makes image, video, and document tools easier to get started with, suggests plugins when you need them, and brings Mini App creation, previews, and runtime management together. It also improves working on the current page, worktree creation progress, and answering the Agent's questions.
>
> ### New and Improved
>
> * **Image, video, and document tools, ready to use:** Image generation, video generation, and the Word, Excel, PDF, and PPT plugins are installed by default. Just ask in the chat. Video tasks can ask for missing details and deliver the file when generation finishes.
> * **Plugin suggestions when you need them:** When a task needs a plugin that is not ready, install or enable it, or connect the required account, right in the chat. The task then continues from your latest request without restating it.
> * **Create, revisit, and manage Mini Apps:** Describe what you want on the Mini App home page to create an app and follow its progress. Recent cards keep a preview of your last session, favorites keep your go-to apps close, and running apps can be viewed, stopped, or closed all at once.
> * **Pick up interrupted chats:** After a brief network drop or service issue, the chat can wait and resume. When your 5-hour quota runs out, you see the reset time and can choose to continue automatically after it resets. Completed work is kept.
> * **Agent picks up from the current page:** Open a web page, Mini App, or supported Office document and let the Agent keep working on it. Reading and editing a selected Excel range is supported first.
> * **Worktree progress you can see:** When you start a task in a new worktree, the chat shows setup and checkout progress, along with the reason if something fails. Branch names can reflect the task, and the environment bar shows the actual branch.
> * **Answer in the chat card, then keep going:** When the Agent needs a decision, pick options right in the conversation card. Review and revise multiple answers before submitting them together; the session list shows when a reply is waiting, and a summary stays after you submit.
>
> ### Fixes
>
> * Fixed some known issues.
>
> ***
>
> ## v3.1.14 — 2026-11-10
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.14-arm64.dmg)
> >
> > Download v3.1.14
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.14.dmg)
> >
> > Download v3.1.14
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.14.exe)
> >
> > Download v3.1.14
>
> ### New Features
>
> * **H3 Image is here:** MiniMax Code now supports MiniMax H3 Image, an open-source SOTA model for image generation and editing.
>
> ***
>
> ## v3.1.12\~v3.1.13 — 2026-11-09
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.13-arm64.dmg)
> >
> > Download v3.1.13
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.13.dmg)
> >
> > Download v3.1.13
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.13.exe)
> >
> > Download v3.1.13
>
> ### Fixes
>
> * Fixed some known issues.
>
> ***
>
> ## v3.1.11 — 2026-11-07
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.11-arm64.dmg)
> >
> > Download v3.1.11
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.11.dmg)
> >
> > Download v3.1.11
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.11.exe)
> >
> > Download v3.1.11
>
> This update brings live voice typing, a flexible layout with a floating input box for full-screen chat, direct PPT editing, and Remove Background and Enhance on Canvas. You can now run up to 10 Mini Apps at once, create sidebar sections, remove projects in bulk, and import Chrome sign-ins on Windows.
>
> ### New and Improved
>
> * **Live voice typing:** Press Control+D on macOS or Ctrl+D on Windows and each sentence appears at your cursor as you speak. Type or edit while recording; nothing is sent automatically.
> * **Flexible layout & floating input:** Keep the chat on the left or right, or go full screen to hide it. Read web pages and docs or create on the canvas with the Agent, without breaking your focus.
> * **More Mini Apps at once:** The limit now scales with your computer's memory, up to 10.
> * **Easier Canvas editing:** Zoom into chat images and videos and send them to Canvas in one click. Canvas adds Remove Background and Enhance.
> * **Sidebar sections:** Right-click a chat or project to group it into your own sections, or ask the Agent to organize your sidebar.
> * **Bulk remove projects:** Remove multiple local projects at once in Manage Projects, with full paths shown.
> * **Chrome sign-ins on Windows:** Import cookies from Chrome on Windows so the built-in browser stays signed in.
> * **Edit PPT directly:** Open a local PPTX to edit text, charts, and animations, or select content and let the Agent revise it. Saves as native PPTX.
>
> ***
>
> ## v3.1.10 — 2026-11-01
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.10-arm64.dmg)
> >
> > Download v3.1.10
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.10.dmg)
> >
> > Download v3.1.10
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.10.exe)
> >
> > Download v3.1.10
>
> ### Fixes
>
> * **Confirm before moving a Mini App to another window:** Moving a Mini App to a different window reloads its page. You'll now see a confirmation first, letting you know that unsaved input and any recording, camera use or screen sharing in progress may be interrupted.
>
> ***
>
> ## v3.1.9 — 2026-10-31
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.9-arm64.dmg)
> >
> > Download v3.1.9
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.9.dmg)
> >
> > Download v3.1.9
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.9.exe)
> >
> > Download v3.1.9
>
> This update lets **a single project span multiple folders**. Search now reaches into messages, web pages and files, and Mini Apps can use the camera and send system notifications. We've also fixed several stability issues in long conversations.
>
> ### New and Improved
>
> * **Multiple folders per project:** Add more than one folder to a project and switch between them in the file panel on the right. Adding folders isn't supported for SSH remote projects yet.
> * **Search that finds more:** Cmd/Ctrl+K now matches message content directly. Cmd/Ctrl+F follows whatever is open in the right panel, so you can search within a web page, a file, a side chat or a Mini App.
> * **Find files faster with @:** Mentioning a file with @ supports fuzzy matching and returns results faster in large projects.
> * **Custom project icons:** Pick an emoji and a color for each project. Your choice shows up on your other devices too.
> * **See when the Agent needs you:** When the Agent is waiting on your answer, the sidebar marks that conversation with “Needs input”.
> * **Smoother Goal mode:** You can edit queued messages, failures now come with a clear explanation, and progress steps can be collapsed. If a goal hits its budget limit, editing the goal lets it keep going.
> * **Manage queued side chat messages:** Messages sent from a side chat to the main conversation that are still waiting in the queue can be edited, deleted or reordered.
> * **Camera and notifications for Mini Apps:** Mini Apps can now request access to the camera and send system notifications. You can review these permissions before installing.
> * **Pick up where you left off:** Switching back to a conversation takes you to where you were last reading.
> * **IM follow-ups follow your settings:** Consecutive messages sent from an IM app are either queued or sent straight into the current task, based on Settings › Follow-up behavior.
> * **Programmatic Tool Calling (PTC, Beta):** Turn it on in Settings › General, and the Agent can combine tool calls in code, which helps with batch work and multi-step tasks. It takes effect in new conversations or after context compaction.
>
> ### Fixes
>
> * Fixed web search and website deployment failing in long conversations when the sign-in session expired.
> * Reduced memory usage in long conversations.
> * The app no longer modifies your shell config files or your Windows user PATH at startup.
> * MiniMax Code now appears in your system's “Open with” list, but no longer makes itself the default app.
> * Pressing Cmd/Ctrl+R inside the built-in browser now reloads only the web page, not the whole app.
> * When a link can't be opened, you'll see a message and can copy the link with one click.
> * If a built-in Agent's configuration file is missing or damaged, it's restored automatically at startup, so the Agent can reply again.
> * Computer Use overlays now appear only on the screen of the window being controlled, and desktop control locks left behind by a crashed session are released automatically.
> * Fixed images with relative paths not showing in Markdown files in the right panel.
>
> ***
>
> ## v3.1.7 — 2026-10-28
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.7-arm64.dmg)
> >
> > Download v3.1.7
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.7.dmg)
> >
> > Download v3.1.7
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.7.exe)
> >
> > Download v3.1.7
>
> ### Fixes
>
> * Fixed an issue where Agent questions inside Mini Apps (such as MiniMax Bot) didn't appear and the task got stuck.
> * Fixed some known issues
>
> ***
>
> ## v3.1.6 — 2026-10-23
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.6-arm64.dmg)
> >
> > Download v3.1.6
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.6.dmg)
> >
> > Download v3.1.6
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.6.exe)
> >
> > Download v3.1.6
>
> This update brings **Hooks, next message suggestions and more flexible scheduled tasks**. You can now choose how the Agent asks you questions, including a new Auto mode. The built-in browser now has device preview, and you can check background task progress at any time. Your routine workflows run on their own, and you can see more clearly how each task is going.
>
> ### New and Improved
>
> * **Hooks are here:** Set up commands in Settings › Plugins › Hooks, and the Agent runs them automatically at key points in a task. A hook can apply to all projects or to just one.
> * **Next message suggestions:** When a reply finishes, the input box suggests a message you could send next. Press Tab to fill it in and Enter to send it. Turn on “Next message suggestion” in Settings › General › Preferences. The feature is off by default. During Beta, it is available to subscribers using official models; BYOK models do not generate suggestions. Generating suggestions counts toward the selected model's usage allowance.
> * **More flexible scheduled tasks:** A scheduled task can now continue in an existing conversation. There's also a new “Does not repeat” option for tasks that only need to run once.
> * **Device preview for web pages:** Open “Device preview” in the built-in browser to switch between 13 preview options across desktop, tablet and mobile and see how your page looks.
> * **See your background tasks:** Tasks running in the background all show up under “Background tasks”. You can check their progress or stop them at any time, and you'll get a notification when they finish.
> * **Agent questions, at your pace:** In Settings › General › Questions, choose Block, Skip or Auto. You can set the global default, Goal mode and Plan mode separately. In Auto mode, the Agent judges how important each question is. It waits for your answer on the ones that matter and skips the rest so it can keep working.
>
> ***
>
> ## v3.1.4 — 2026-10-19
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.4-arm64.dmg)
> >
> > Download v3.1.4
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.4.dmg)
> >
> > Download v3.1.4
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.4.exe)
> >
> > Download v3.1.4
>
> ### Fixes
>
> * Fixed some known issues.
>
> ***
>
> ## v3.1.3 — 2026-10-18
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.3-arm64.dmg)
> >
> > Download v3.1.3
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.3.dmg)
> >
> > Download v3.1.3
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.3.exe)
> >
> > Download v3.1.3
>
> ### Fixes
>
> * Fixed some known issues.
>
> ***
>
> ## v3.1.2 — 2026-10-17
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.2-arm64.dmg)
> >
> > Download v3.1.2
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.2.dmg)
> >
> > Download v3.1.2
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.2.exe)
> >
> > Download v3.1.2
>
> ### What's New
>
> * **Side Chat:** In a local conversation, enter `/side` or click **+** in the right panel to start a side chat with the current context while your main task keeps running. Select text from a reply to discuss it in a side chat, then promote that chat to a new main conversation when you want to take it further.
> * **MiniMax Bot:** Build a team of Bots powered by Mini Apps, with group chats and scheduled tasks. Use `@` mentions to hand off work in a group chat. Long-running tasks continue in the background and return their results to the conversation. Each Bot has its own model, reasoning level, memory, and appearance settings.
> * **Remote Control across devices:** Connect one phone to multiple computers, or connect to other computers from your desktop. Add a device with a pairing code, select the computer and working directory, and pick up its projects and existing conversations.
> * **More file previews:** Preview local ZIP archives, XMind mind maps, email files, and SQLite data directly in MiniMax Code. Add supported mind map nodes, email text, or data cells to a conversation for further discussion or analysis.
> * **Windows command environment:** Choose an available PowerShell or Git Bash installation in Settings for Agent commands. The choice applies to new conversations; existing conversations keep their current environment.
>
> ### Improvements
>
> * **An improved Mini App experience:** Run analyses independently in a Mini App, track progress, and cancel midway without tying up the main conversation. Pop the workspace out into a separate window without losing its state, and find running Mini Apps in the conversation list.
>
> ***
>
> ## v3.1.1 — 2026-10-04
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.1-arm64.dmg)
> >
> > Download v3.1.1
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.1.dmg)
> >
> > Download v3.1.1
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.1.exe)
> >
> > Download v3.1.1
>
> ### What's New
>
> * **Usage resets:** Subscribers can view available reset cards and the past 30 days of grant and usage history in Usage settings. Select a card and confirm to reset the applicable limits.
> * **Worktree selection:** Projects opened from an existing Git worktree now also support choosing a branch and where to run the task.
>
> ### Improvements
>
> * **Usage and subscription reminders:** M Plan users receive reminders when their remaining quota is low or exhausted. Subscriptions without automatic renewal also receive reminders before expiration, with options to check usage, reset limits, or renew.
> * **Session status:** The session list shows clearer indicators for running tasks and pending permission requests, including relevant activity in child sessions.
> * **Goal results and file downloads:** Completed Goals show a final reply with delivered files in the results area. Choose a save location before downloading generated files.
>
> ### Fixes
>
> * Fixed BYOK model order reverting after saving a drag-and-drop reorder.
> * Fixed clipped double-digit list numbers, numbered questions being misread as headings, and incorrect rendering of single-line code blocks without a language label.
> * Fixed missing files required by the DOCX skill in desktop installation packages.
> * Fixed some conversation interruptions after questionnaire responses and context compaction, and improved automatic retries for model timeouts and certain network errors.
>
> ***
>
> ## v3.1.0 — 2026-09-30
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.0-arm64.dmg)
> >
> > Download v3.1.0
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.1.0.dmg)
> >
> > Download v3.1.0
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.1.0.exe)
> >
> > Download v3.1.0
>
> ### A Refreshed MiniMax Code
>
> * **A new look and feel:** Refreshed branding and visuals, with refined interactions for a smoother everyday experience.
> * **Agent upgrades:** Improved Computer Use, Mini Apps, appearance customization, the Git Graph panel, and live Agent activity updates.
> * **Introducing M Plan:** M Plan builds on Token Plan with unchanged subscription prices and text usage quotas. Select tiers include access to the full MiniMax model lineup, including H3.
>
> ### Limited-time offers
>
> * **50% off the first month:** Through October 14, new M Plan subscriptions and upgrades to M Plan receive 50% off the first month. Renewals return to the regular price from the second month.
> * **Seven days of unlimited usage:** From October 1 through 7, all subscribers can use M3.1-Flash-Preview without usage limits in MiniMax Code.
> * **Bonus points for Token Plan users:** All Token Plan users will receive bonus points within 24 hours of this release.
>
> ***
>
> ## v3.0.74 — 2026-09-28
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.74-arm64.dmg)
> >
> > Download v3.0.74
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.74.dmg)
> >
> > Download v3.0.74
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.74.exe)
> >
> > Download v3.0.74
>
> ### What's New
>
> * **M3.1-Flash-Preview:** MiniMax's latest text model debuts in MiniMax Code, supporting everyday development work from bug fixes to complete feature implementation.
>
> ### Limited-time offers
>
> * **Double check-in points:** From September 28 through October 7, log in to MiniMax Code and complete the daily check-in to receive double free points. New and existing users can participate, and points can be used with all supported text and multimodal models.
> * **Token Plan quota reset:** Token Plan quotas have been reset for all users following the launch of M3.1-Flash-Preview.
>
> ***
>
> ## v3.0.73 — 2026-09-18
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.73-arm64.dmg)
> >
> > Download v3.0.73
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.73.dmg)
> >
> > Download v3.0.73
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.73.exe)
> >
> > Download v3.0.73
>
> ### Fixes
>
> * Fixed known issues.
>
> ***
>
> ## v3.0.72 — 2026-09-14
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.72-arm64.dmg)
> >
> > Download v3.0.72
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.72.dmg)
> >
> > Download v3.0.72
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.72.exe)
> >
> > Download v3.0.72
>
> ### What's New
>
> * **Local-to-cloud task handoff:** Hand local tasks to the cloud to continue work, review files before upload, then download cloud outputs or compare and sync changes back to local files.
> * **Infinite Canvas HTML preview and annotations:** Drag HTML files onto the canvas for side-by-side previews, scroll through long pages, resize preview areas, and comment on elements or selected regions for the Agent to revise.
> * **Voice input:** Use the microphone in the input box to dictate ideas with real-time transcription, appending new speech to any existing text.
> * **Independent Subagent chats:** Start dedicated conversations with configured Subagents, and manage each custom Agent's name, avatar, instructions, and model in one place.
> * **In-app notifications:** A new notification center gathers release updates, official activities, tutorials, and account-related reminders.
>
> ***
>
> ## v3.0.71 — 2026-09-11
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.71-arm64.dmg)
> >
> > Download v3.0.71
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.71.dmg)
> >
> > Download v3.0.71
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.70.exe)
> >
> > Download v3.0.70
>
> ### Improvements
>
> * Updated the macOS app signing certificate to improve installation and launch compatibility.
>
> ### Fixes
>
> * Fixed known issues.
>
> ***
>
> ## v3.0.70 — 2026-09-10
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.70-arm64.dmg)
> >
> > Download v3.0.70
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.70.dmg)
> >
> > Download v3.0.70
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.70.exe)
> >
> > Download v3.0.70
>
> ### Fixes
>
> * Fixed login-related issues.
>
> ***
>
> ## v3.0.69 — 2026-09-08
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.69-arm64.dmg)
> >
> > Download v3.0.69
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.69.dmg)
> >
> > Download v3.0.69
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.69.exe)
> >
> > Download v3.0.69
>
> ### What's New
>
> * **Infinite Canvas:** Gather images and videos from chats and the workspace into one canvas, then search, filter, preview, batch manage, and send selected assets back into the conversation.
> * **Local and cloud sync:** The desktop app now shows both local and cloud sessions, and can start cloud work, view results, and download cloud task outputs directly.
> * **H3 Max:** Added the H3 Max video model with text-to-video, image-to-video, 480p/768p output, and synchronized audio generation.
> * **Custom Mini Apps:** Build a personal visual workspace with natural language, then keep adjusting pages, modules, and connected data sources.
>
> ### Improvements
>
> * **AI watermark:** Image generation can now disable watermarks directly, with settings available under General; the default watermark style is also improved.
> * **Git and code review:** Review all uncommitted changes or only the last Agent-generated changes, open source files from review, mark files as viewed, and keep Diff display preferences across tasks.
>
> ***
>
> ## v3.0.68 — 2026-08-27
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.68-arm64.dmg)
> >
> > Download v3.0.68
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.68.dmg)
> >
> > Download v3.0.68
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.68.exe)
> >
> > Download v3.0.68
>
> ### What's New
>
> * **Memory management:** Settings now include a clearer memory management view, and new chats can choose whether to use and generate memory.
> * **Goal mode:** Improved long-running task execution by reducing repeated replies, looping, and interruptions, while keeping target edits and status tracking available during a run.
> * **Browser Use:** Better page reading, form filling, and issue diagnosis for spotting errors, loading problems, and failed requests.
> * **Remote Control:** Added artifact download and task notification cards, plus better remote Plan, Goal, branch, and Worktree management.
>
> ### Improvements
>
> * **Settings search:** Quickly find model, connection, shortcut, Worktree, and custom instruction settings by keyword.
> * **Project creation:** Improved the project creation flow and related guidance.
> * **Permissions and stability:** Improved permission handling, browser verification, and runtime stability.
>
> ***
>
> ## v3.0.67 — 2026-08-26
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.67-arm64.dmg)
> >
> > Download v3.0.67
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.67.dmg)
> >
> > Download v3.0.67
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.67.exe)
> >
> > Download v3.0.67
>
> ### Fixes
>
> * Fixed known issues.
>
> ***
>
> ## v3.0.66 — 2026-08-19
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.66-arm64.dmg)
> >
> > Download v3.0.66
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.66.dmg)
> >
> > Download v3.0.66
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.66.exe)
> >
> > Download v3.0.66
>
> ### What's New
>
> * **H3 video generation:** The flagship H3 video model is now integrated. Pair it with built-in Skills, Browser Use, Remote Control, and Goal to turn ideas into videos faster.
> * **Site / Fork & Rewind / Plan:** Added site management, conversation branching and rewind, plus a Plan mode that reviews before editing.
> * **MCP Servers:** Added a dedicated configuration page for viewing, adding, and managing MCP Servers in one place.
> * **Text selection comments and preview:** You can comment on selected text, and preview flows for markdown, SVG, LaTeX, and similar files are smoother.
>
> ### Improvements
>
> * **Worktree management:** View and clean up worktrees from Settings while protecting active, uncommitted, or locked directories.
> * **Plugin Marketplace:** Added WPS and WeCom plugins for common office workflows.
> * **BYOK:** Configure Model ID, context window, max output tokens, and reasoning level in custom model settings.
> * **Goal:** Improved long-running task continuity, timer display, and pause, edit, and delete entry points.
>
> ## v3.0.65 — 2026-08-13
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.65-arm64.dmg)
> >
> > Download v3.0.65
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.65.dmg)
> >
> > Download v3.0.65
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.65.exe)
> >
> > Download v3.0.65
>
> ### Fixes
>
> * Fixed known issues.
>
> ***
>
> ## v3.0.63 — 2026-08-12
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.63-arm64.dmg)
> >
> > Download v3.0.63
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.63.dmg)
> >
> > Download v3.0.63
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.63.exe)
> >
> > Download v3.0.63
>
> ### What's New
>
> * **Plugin Marketplace:** Added a built-in plugin marketplace with initial plugins for financial data, company lookup, legal search, knowledge workflows, and Office work.
> * **Code Review:** Added a built-in Review command for checking local code changes and linking findings to specific code lines.
> * **Red Skill Search:** Added Red Skill search.
>
> ### Improvements
>
> * **Conversation Navigation:** Long conversations now support quick jumps to target turns.
> * **Browser Use 2.0:** Added multi-tab support for opening, keeping, and switching between pages in the same task.
> * **Account, Billing, and Usage:** Improved account, billing, and usage displays.
> * **Windows Custom Directory:** Windows now supports a custom data directory.
>
> ***
>
> ## v3.0.60 — 2026-08-07
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.60-arm64.dmg)
> >
> > Download v3.0.60
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.60.dmg)
> >
> > Download v3.0.60
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.60.exe)
> >
> > Download v3.0.60
>
> ### Fixes
>
> * Fixed an issue with file uploads in the conversation flow.
>
> ***
>
> ## v3.0.59 — 2026-08-05
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.59-arm64.dmg)
> >
> > Download v3.0.59
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.59.dmg)
> >
> > Download v3.0.59
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.59.exe)
> >
> > Download v3.0.59
>
> ### Fixes
>
> * Fixed several known issues.
>
> ***
>
> ## v3.0.58 — 2026-08-05
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.58-arm64.dmg)
> >
> > Download v3.0.58
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.58.dmg)
> >
> > Download v3.0.58
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.58.exe)
> >
> > Download v3.0.58
>
> ### What's New
>
> * **Daily Check-In Rewards:** Check in daily to earn 400 points. Check-ins on days 4 and 7 award 1,000 points, for up to 4,000 points in a full week. Points are valid for 30 days and can be used across MiniMax Code tasks.
> * **Text Selection Comments:** Select text, code, or table content in an Agent response to quote and comment on it. Multiple selections can be annotated and sent with the next instruction.
> * **Proactive Memory:** MiniMax Code can retain useful long-term context such as communication preferences, work habits, project conventions, and problem-solving experience, then use it when relevant in future tasks.
> * **Like and Dislike Responses:** Rate each Agent response individually and add a reason when needed, helping us improve response quality and task execution.
>
> ### Improvements
>
> * **Usage and Billing:** The usage page now shows context-window usage details broken down by messages, tools, skills, system prompts, and memory. MiniMax Code also warns when usage is near or at its limit and provides relevant next steps.
> * **Windows Office File Preview:** Windows desktop now supports PPTX previews alongside DOCX and XLSX. You can preview all three common Office formats directly in the app, including conversation attachments and local files.
> * **Browser Use:** The built-in Browser now includes a mobile preview mode and a visible cursor with movement tracking during Agent operations. You can choose the built-in Browser or the system default browser separately for regular web pages and local development pages, with preferences saved automatically.
>
> ***
>
> ## v3.0.57 — 2026-07-30
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.57-arm64.dmg)
> >
> > Download v3.0.57
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.57.dmg)
> >
> > Download v3.0.57
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.57.exe)
> >
> > Download v3.0.57
>
> ### Fixes
>
> * Fixed known issues.
>
> ***
>
> ## v3.0.56 — 2026-07-29
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.56-arm64.dmg)
> >
> > Download v3.0.56
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.56.dmg)
> >
> > Download v3.0.56
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.56.exe)
> >
> > Download v3.0.56
>
> ### Fixes
>
> * Fixed network errors related to proxies.
>
> ***
>
> ## v3.0.55 — 2026-07-28
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.55-arm64.dmg)
> >
> > Download v3.0.55
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.55.dmg)
> >
> > Download v3.0.55
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.55.exe)
> >
> > Download v3.0.55
>
> ### Fixes
>
> * Fixed a history display issue in edge cases.
>
> ***
>
> ## v3.0.54 — 2026-07-27
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.54-arm64.dmg)
> >
> > Download v3.0.54
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.54.dmg)
> >
> > Download v3.0.54
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.54.exe)
> >
> > Download v3.0.54
>
> ### What's New
>
> * **Browser Control:** MiniMax Code can now operate continuously inside the built-in browser: reading pages, filling forms, uploading files from the current task or workspace, and checking the result after each action. For outward-facing actions such as publishing, sending, or submitting, it asks for confirmation before proceeding. On first use, you can also confirm importing cookies from Chrome to reuse existing sign-in sessions; the import does not include browsing history, cache, or saved passwords.
> * **Goal Mode:** Set complex or long-running work as a Goal so MiniMax Code can keep progressing around a clear objective. You can check the current status and elapsed time at any point. When more information or permission is needed, the Agent asks at the relevant step; when the Goal is completed or can no longer continue, it returns a clear result.
> * **Feedback Center:** The issue reporting and response workflow has been upgraded. You can submit feedback from the lower-left menu or from a conversation, with task context, workspace, and client version attached automatically. Screenshots and diagnostic logs can be added, and log upload can be turned off if privacy is a concern. After submission, My Feedback shows the ticket ID and handling status.
>
> ### Improvements
>
> * **File outputs in conversations:** File results and interactions in conversations are clearer. Files generated or referenced by MiniMax Code are presented as actionable results, and clicking them can locate the exact file, folder, or code line in the project.
> * **Default shortcuts:** New default shortcuts are available, with a unified shortcut management entry in Settings. You can search, edit, delete, or restore shortcuts, and quickly trigger common actions such as creating a task, opening a project, searching, toggling the sidebar, opening the terminal, and switching tasks from the keyboard.
>
> ***
>
> ## v3.0.52 — 2026-07-20
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.52-arm64.dmg)
> >
> > Download v3.0.52
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.52.dmg)
> >
> > Download v3.0.52
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.52.exe)
> >
> > Download v3.0.52
>
> ### What's New
>
> With the MiniMax Code 2.0 foundation now in place, we’re excited to ship the features you’ve been asking for. Here’s what’s new:
>
> * **Remote Control:** Connect to your desktop Agent from your phone to check progress, send instructions, and approve permission requests on the go.
> * **Built-in Browser:** Open web pages and HTML artifacts directly in the app sidebar, so you can preview results, debug pages, and update code without leaving the task.
> * **Coding / Work Modes:** Coding mode keeps your project environment, Git branches, worktree tools, and other development context close at hand. Work mode simplifies technical details so you can focus on task progress and final deliverables.
> * **BYOK Model Configuration:** Use your MiniMax API key, or add a custom provider using a base URL, API key, and model name.
>
> ***
>
> ## v3.0.50\~v3.0.51 — 2026-07-14
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.51-arm64.dmg)
> >
> > Download v3.0.51
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.51.dmg)
> >
> > Download v3.0.51
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.51.exe)
> >
> > Download v3.0.51
>
> ### Bug Fixes
>
> * Fixed an issue where, after upgrading, some users could see an “LLM service error” in existing conversations, experience interrupted responses, or be unable to continue the conversation.
>
> ***
>
> ## v3.0.48\~v3.0.49 — 2026-07-13
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.49-arm64.dmg)
> >
> > Download v3.0.49
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.49.dmg)
> >
> > Download v3.0.49
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.49.exe)
> >
> > Download v3.0.49
>
> ### MiniMax Code 2.0: All-New Core
>
> We rebuilt MiniMax Code at its core to make conversations, workflows, and long-running tasks smoother and more reliable.
>
> ### Improvements
>
> * Reduced the time from starting a new conversation to the first output, cutting p95/p99 first-token latency by over 90%.
> * Reduced unexpected interruptions and silent stalls during conversations, with clearer status feedback when errors occur.
> * Improved how conversation state and tool-call data are saved and carried over, reducing cases where conversations are unexpectedly lost or execution context is interrupted.
> * Reduced runtime dependencies for smoother performance on low-memory devices.
> * Streamlined the Windows installation process to reduce setup time.
>
> ***
>
> ## v3.0.47
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.47-arm64.dmg)
> >
> > Download v3.0.47
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.47.dmg)
> >
> > Download v3.0.47
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.47.exe)
> >
> > Download v3.0.47
>
> ### Bug Fixes
>
> * Fixed an issue causing service unavailability in certain proxy environments;
> * Fixed a version data conflict between existing opencode installations and the built-in opencode version.
>
> ***
>
> ## v3.0.46
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.46-arm64.dmg)
> >
> > Download v3.0.46
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.46.dmg)
> >
> > Download v3.0.46
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.46.exe)
> >
> > Download v3.0.46
>
> ### New Features
>
> * **Worktree base ref picker**: Choose base branch when creating new worktrees; cross-surface ref validation before submit.
>
> ### Improvements
>
> * Context compaction (/compact) now shows full feedback loop: thinking indicator → pending state → auto-refreshed history.
> * TurnDiffCard rendered per user input turn; Agent Team multi-turn shows one card at turn end only; scratchpad/memory changes excluded from diff.
> * Sidebar visual details aligned with Figma; project sort order persisted; group position stable on archive.
> * Agent Team switched to explicit user toggle (default team, opt-in single); deep-research skill retired (requires explicit /team).
> * Skill Hub deduplication, Workspace panel scroll fix, slash palette ghost entry fix.
> * User images render as images instead of file cards; questionnaire internal protocol text hidden.
>
> ### Bug Fixes
>
> * Stream stall heartbeat detection and recovery; tool-call blackhole passive recovery; SSE heartbeat extended.
> * Windows: Team plan EPERM rename, plugin dir colon separator, dangling junction startup crash, TLS root CA trust via NODE\_EXTRA\_CA\_CERTS.
> * macOS Squirrel.Mac update race fix; GUI launcher ENAMETOOLONG tolerance; daemon health-check timeout raised to 60s.
> * MCP JSON corruption graceful recovery; cron orphan session cleanup; bash timeout description consistency.
> * /resume framework session id misjudgment; compaction regression revert; session restore loader flicker reduction.
>
> ### Security
>
> * mavis-trash hardened: flag parsing, path resolution, root/PWD bypass prevention, dash-prefixed filename protection.
> * Telegram/IM sender verification: owner-on-first-DM gate, hard-block non-p2p events, per-plugin opt-out.
>
> #### Others
>
> * Computer Use has been temporarily disabled due to compatibility and user experience concerns. We are working on improvements and plan to bring it back in a future version.
>
> ***
>
> ## v3.0.37\~3.0.40 — 2026-06-08
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.40-arm64.dmg)
> >
> > Download v3.0.40
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.40.dmg)
> >
> > Download v3.0.40
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.40.exe)
> >
> > Download v3.0.40
>
> ### Feature
>
> * **IM /stop Command**: Send `/stop` in WeChat, Feishu, or Telegram to interrupt the Agent's current reply — same as the desktop Stop button.
> * **IM Queue Notification**: Text-only channels like WeChat now show queue position when messages are waiting behind an active reply.
> * **Cron Auto-Delivery**: Cron task results are automatically pushed to all IM channels bound to the Agent — no extra configuration needed.
> * **IDE Quick Open**: New IDE picker in the chat top bar — open the current project in Cursor, VS Code, WebStorm, Zed, and 20+ other editors with one click.
> * **Diff Preview on Hover**: Hover over a file change row to see a quick diff preview without opening the full review panel.
> * **Skill Localization**: Built-in skills show localized names and descriptions in the slash command palette, with bilingual search support.
> * **Deep Research Quick Access**: Deep Research now appears as a top-level entry in both the "+" menu and slash palette.
> * **Feedback Group Entry**: Sidebar user menu now includes a QR code to join the Feishu feedback group.
>
> ### Improvements
>
> * Redesigned usage popover showing 5-hour window usage, weekly usage, video quota, and credit balance.
> * Sidebar history defaults to project-grouped view with status dots and collapsible project sections.
> * Standalone Thinking toggle button next to the model selector.
> * Unified toolbar dropdowns with auto-flip near viewport edges.
> * Feedback now creates a ticket with screenshots, task context, and diagnostic logs attached automatically, with status available in My Feedback.
> * Markdown links open in the system browser; anchor links scroll in-page.
> * First-screen HTTP requests merged and cached to reduce concurrent spikes.
> * Code blocks in long conversations render lazily — syntax highlighting only triggers when scrolled into view.
>
> ### Fix
>
> * Fixed CLI failing to start on Windows when install path contains Chinese characters.
> * Fixed mavis-trash following NTFS junctions and deleting target data on Windows.
> * Fixed "Reveal in File Explorer" not selecting the target file on Windows.
> * Fixed GPU crash loop on Windows devices with Intel integrated graphics.
> * Fixed deleted cron tasks still showing in the sidebar.
> * Fixed OpenCode session state lost after restart (session not found).
> * Fixed tooltip text unreadable in dark mode.
>
> ### Security
>
> * File reads outside the workspace directory are now subject to permission mode review.
>
> ***
>
> ## v3.0.34 \~ v3.0.36 — 2026-06-04
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.36-arm64.dmg)
> >
> > Download v3.0.36
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.36.dmg)
> >
> > Download v3.0.36
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.36.exe)
> >
> > Download v3.0.36
>
> ### Feature
>
> * **Run Location Picker**: Choose where the Agent runs when starting a conversation — current project, a fresh branch, or an existing branch. Replaces the old Worktree toggle.
> * **Code Change Review**: New file preview panel with diff comparison and one-click commit for reviewing Agent code changes.
> * **Sidebar Search**: Search conversation history by keyword in the desktop sidebar.
> * **Environment Variable Management**: Securely manage secrets and environment variables within conversations for Agent use.
> * **Deep Research**: Built-in five-step research skill that auto-searches, analyzes multiple sources, and produces evidence-backed reports.
> * **Agent Team Enhancements**: New task detail panel, automatic stuck-task recovery for long-running tasks, and reduced polling during decision waits.
> * **Queue Messages**: Send follow-up messages while the Agent is still working — they're queued and injected at the right time.
> * **Task History by Project**: Sidebar supports grouping conversation history by project directory.
> * **Disable Global Shortcut**: The global launch shortcut can now be left empty to disable it, avoiding conflicts with other apps.
>
> ### Improvements
>
> * Redesigned home toolbar with Team mode toggle moved into the menu.
> * Slash command panel keeps skill submenus open on hover. Multi-image preview order aligned with thumbnails.
> * Sidebar Agent list UX unified with session history items.
>
> ### Fix
>
> * Fixed built-in Skill compatibility on Windows — now auto-routes through Git Bash.
> * Fixed PowerShell corrupting UTF-8 files on Windows.
> * Fixed enterprise proxy environment variables causing connection issues.
> * Fixed WeChat QR binding not refreshing after expiry.
> * Fixed missing recovery prompt when conversation context overflows.
>
> ***
>
> ## v3.0.33 — 2026-05-29
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.33-arm64.dmg)
> >
> > Download v3.0.33
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.33.dmg)
> >
> > Download v3.0.33
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.33.exe)
> >
> > Download v3.0.33
>
> ### Feature
>
> * **Desktop Rebrand**: Desktop app officially renamed to MiniMax Code. New name appears in Dock / Taskbar, with a new minimax CLI shortcut added.
> * **Enhanced Questionnaire**: The multi-step questionnaire now supports close, skip, and free-text replies. Enabled by default for all users.
> * **Skill Auto-Discovery**: Automatically scans and imports existing skills from Claude Code, Codex, and other AI coding tools — no manual reinstall needed.
> * **Quick Scroll Navigation**: Click the "scroll to bottom" button once to jump to the previous question, double-click to go to the top.
>
> ### Improvements
>
> * Slash command names simplified — redundant prefixes auto-stripped, case-insensitive matching.
> * AI reply action buttons left-aligned to body text. File picker dialog centered on screen.
> * Scheduled task auto-archive off by default. Task runs refresh on click.
> * Sidebar Agents section collapsed by default. Project selector auto-flips when bottom space is tight.
> * Onboarding and branding visual updates.
>
> ### Fix
>
> * Fixed Windows install path and shortcut issues during brand migration.
> * Fixed permission system not handling file deletions correctly in full-authorize mode.
> * Fixed schedule agent selector display issue.
>
> ***
>
> ## v3.0.32 — 2026-05-26
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.32-arm64.dmg)
> >
> > Download v3.0.32
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.32.dmg)
> >
> > Download v3.0.32
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.32.exe)
> >
> > Download v3.0.32
>
> ### Feature
>
> * **Clear Default Conversation**: The home page default conversation now supports a clear action. Notification toggle persists across sessions.
> * **Auto-Generated Archive Titles**: Archived conversations now get a short AI-generated topic summary as the title for easier browsing.
> * **Sidebar Context Menu**: Pinned and history sessions now support right-click actions. "Bookmarks" section renamed to "Pinned" for clarity.
> * **Windows Install Improvements**: Auto-creates desktop shortcut, warns about system-protected directories, auto-configures firewall rules on first launch.
> * **Smart Power Management**: System sleep prevention now activates only when Agent is actively running, saving battery during idle time.
> * **Settings Shortcut**: Ctrl+, shortcut to open settings on Windows.
>
> ### Improvements
>
> * Input box only auto-detects links with explicit http(s):// protocol, preventing false positives on regular text.
> * @ file mention search results show full file path on hover.
> * Feishu IM card interaction and notification style improvements.
> * Long code replies now scroll horizontally. Multiple visual refinements.
>
> ### Fix
>
> * Fixed schedule agent selector incorrectly showing internal project agents.
> * Fixed IM message filter rules not persisting across restarts.
> * Fixed project selector dropdown direction in mini-window mode.
> * Improved SSL connection compatibility for some enterprise networks.
>
> ***
>
> ## v3.0.31 — 2026-05-23
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.31-arm64.dmg)
> >
> > Download v3.0.31
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.31.dmg)
> >
> > Download v3.0.31
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.31.exe)
> >
> > Download v3.0.31
>
> ### Improvements
>
> * More accurate permission handling for compound commands and file deletions.
>
> ### Fix
>
> * Fixed permission rules not applying correctly in some scenarios.
>
> ***
>
> ## v3.0.30 — 2026-05-22
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.30-arm64.dmg)
> >
> > Download v3.0.30
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.30.dmg)
> >
> > Download v3.0.30
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.30.exe)
> >
> > Download v3.0.30
>
> ### Feature
>
> * **Skill Lifecycle Management**: New "Needs Attention" and "Archived" filters in the Skill panel. Keep, archive, pin, or restore skills with one click. Unused skills are auto-archived with notifications.
> * **Batch Skill Import**: Preview GitHub repo contents before installing. Select and install multiple skills from the same repo in one go.
> * **Multi-Step Questionnaire**: Agent can present structured multi-step questions with single/multi-select options, free-text input, and images.
> * **Content Filter Graceful Fallback**: When the model can't complete a response, the original message returns to the input box with a friendly notice instead of an error. Rephrase and resend directly.
> * **Avatar Click-to-Upload**: Click the Agent avatar on the home page to upload a custom image.
> * **Message Hover Timestamp**: Hover near the copy button to see when a message was sent.
> * **Worktree Mode Toggle**: Opt into isolated code development mode when starting a new conversation.
> * **Subscription Tier Display**: Current subscription tier shown in user menus with one-click upgrade.
>
> ### Improvements
>
> * Markdown heading levels auto-optimized in chat for cleaner visual hierarchy.
> * Unified folder permissions: one authorization covers read, write, edit, and search — no repeated prompts for the same folder.
> * Smarter permission handling for common command patterns, significantly fewer prompts in daily use.
> * Schedule panel and IM connection panel visual polish.
>
> ### Fix
>
> * Fixed occasional "Service Start Failed" after desktop app restart.
> * Fixed memory leak when closing tabs.
> * Fixed multi-line commands being incorrectly blocked by the permission system.
> * Fixed Agent tool calls passing inaccurate parameters in some scenarios.
> * Windows firewall blocking now shows dedicated setup guidance.
>
> ***
>
> ## v3.0.29 — 2026-05-20
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.29-arm64.dmg)
> >
> > Download v3.0.29
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.29.dmg)
> >
> > Download v3.0.29
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.29.exe)
> >
> > Download v3.0.29
>
> ### Improvements
>
> * Agent reflection entries now surface as cards instead of occupying the chat stream.
> * User-level memory writes now require a reason to prevent project-specific info from leaking into personal memory.
>
> ***
>
> ## v3.0.28 — 2026-05-19
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.28-arm64.dmg)
> >
> > Download v3.0.28
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.28.dmg)
> >
> > Download v3.0.28
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.28.exe)
> >
> > Download v3.0.28
>
> ### Feature
>
> * **In-Session Search (Cmd+F / Ctrl+F)**: Search the current conversation with keyboard shortcuts. Supports keyword highlighting, prev/next navigation, and IME input.
> * **Native MCP Tool Exposure**: Selected MCP tools can now be registered as model-native tools for improved call efficiency and success rate.
> * **Windows Recycle Bin Support**: File deletions now go through the system Recycle Bin, making accidental deletions recoverable.
> * **Permission Review Reasons**: Permission cards now display LLM review rationale, helping users understand why confirmation is needed.
> * **Chat Scroll Progress Bar**: A scroll progress indicator in long conversations for quick orientation.
>
> ### Improvements
>
> * Permission mode dropdown reordered: Ask First → Smart Authorize → Always Authorize.
> * "Always Allow" label unified across UI and Feishu to match native OS wording.
> * Temp directory and home directory reads auto-allowed, reducing unnecessary permission prompts.
>
> ### Security
>
> * Introduced HARD / SOFT dual-tier risk registries — high-risk commands blocked immediately, medium-risk routed to LLM contextual review.
> * Added detection for Windows delete commands, disk erasure, reverse shells, and interpreter inline deletions.
>
> ***
>
> ## v3.0.27 — 2026-05-16
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.27-arm64.dmg)
> >
> > Download v3.0.27
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.27.dmg)
> >
> > Download v3.0.27
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.27.exe)
> >
> > Download v3.0.27
>
> ### Feature
>
> * **Credit & Usage Limit System**: Clear prompts when credits are exhausted with direct links to subscription renewal — no more infinite loading.
> * **Home Page Quick Actions**: Shortcut buttons below the input box to quickly start creating teams, slides, PDFs, documents, and spreadsheets.
> * **Feishu One-Click Authorization**: Automatic user authorization after Feishu app registration — one scan to get the recommended permission set.
> * **Desktop Notifications**: System notifications when Agent encounters errors or needs permission confirmation.
> * **Enhanced Scheduled Tasks**: New hourly frequency option, /watch shortcut command, and improved task result cards.
> * **Deeplink Support**: Open specific conversations directly via links.
>
> ### Improvements
>
> * Markdown typography overhaul: headings, tables, code blocks, and blockquotes redesigned per Figma specs.
> * Project selector improvements: Windows paths shown as folder names with full path tooltips on hover.
> * Activity panel redesign with privacy safeguards and day-by-day navigation.
>
> ### Security
>
> * Permission classifier upgraded from binary to three-state (allow / confirm / block), with 90+ common commands on the fast track.
> * Catastrophic commands now require explicit user confirmation and cannot be bypassed.
>
> ### Fix
>
> * Fixed API failures causing infinite Agent restarts.
> * Fixed SSE reconnection process leak (100+ processes observed on Windows).
> * Fixed orphaned processes remaining after Electron quit.
> * Fixed onboarding page reappearing after app updates.
>
> ***
>
> ## v3.0.26 — 2026-05-14
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.26-arm64.dmg)
> >
> > Download v3.0.26
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.26.dmg)
> >
> > Download v3.0.26
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.26.exe)
> >
> > Download v3.0.26
>
> ### Improvements
>
> * **Simplified Permission Modes**: Permission mode selection streamlined to Smart Authorize and Always Authorize.
> * **Scoped Permission Cards**: Permission prompts now only show requests from the active session tree.
> * **Compression Image**: Optimized image compression pipeline for faster uploads.
>
> ### Fix
>
> * Fixed IM message reply errors.
> * Multiple UI stability improvements.
>
> ***
>
> ## v3.0.25 — 2026-05-13
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.25-arm64.dmg)
> >
> > Download v3.0.25
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.25.dmg)
> >
> > Download v3.0.25
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.25.exe)
> >
> > Download v3.0.25
>
> ### Improvements
>
> * Built-in Skills status corrected to show as installed, ensuring proper invocation.
> * Migration guide popup visual upgrade with clearer copy.
>
> ### Fix
>
> * Fixed multiple Windows compatibility issues.
>
> ***
>
> ## v3.0.24 — 2026-05-13
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.24-arm64.dmg)
> >
> > Download v3.0.24
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.24.dmg)
> >
> > Download v3.0.24
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.24.exe)
> >
> > Download v3.0.24
>
> ### Feature
>
> * **Composer Image Preview**: Preview attached images before sending a message.
> * **Sidebar No-Project Indicator**: Sessions without an associated project now display a dot icon for quick identification.
> * **Workspace Panel Optimization**: Working Folders area supports internal scrolling without expanding the page.
> * **Keep-Awake Default**: New installations default to preventing system sleep, ensuring long-running tasks are not interrupted.
>
> ### Improvements
>
> * Unified avatar component with consistent visual style.
> * Dark mode scan light effect fixed.
> * Team member usage display compatibility improvements.
>
> ### Fix
>
> * Fixed data resumption errors when switching sessions.
> * Fixed queued messages being incorrectly aborted.
>
> ***
>
> ## v3.0.23 — 2026-05-11
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.23-arm64.dmg)
> >
> > Download v3.0.23
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.23.dmg)
> >
> > Download v3.0.23
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.23.exe)
> >
> > Download v3.0.23
>
> ### Feature
>
> * **Sidebar Pin & Drag-to-Reorder**: Pin frequently used sessions to the top and reorder them via drag-and-drop.
> * **Session-Level Message Management**: Manage and organize messages at the session level.
> * **Work Insights**: Activity panel now includes work insight analysis with multimodal model awareness.
> * **Auto-Compaction Summaries**: Long conversations display collapsible summary blocks when auto-compacted.
>
> ### Improvements
>
> * Session rotation mechanism upgraded for smoother transitions.
> * IM message filtering improvements.
> * Daemon login state automatically cleared on logout.
>
> ### Fix
>
> * Fixed IM multi-message send pipeline issues.
> * Fixed Windows installer display name.
>
> ***
>
> ## v3.0.22 — 2026-05-08
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.22-arm64.dmg)
> >
> > Download v3.0.22
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.22.dmg)
> >
> > Download v3.0.22
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.22.exe)
> >
> > Download v3.0.22
>
> ### Feature
>
> * **Rich Text Input**: Input box upgraded to a rich text editor with support for richer formatting.
> * **@File References**: Reference files with @ in conversations — Agent can read and process them directly.
> * **Mini Window Defaults to Main Agent**: Quick-launch mini window now defaults to the main Agent.
>
> ### Fix
>
> * Improved send-immediately and loading experience.
> * Fixed multiple permission and security edge cases.
>
> ***
>
> ## v3.0.21 — 2026-05-06
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.21-arm64.dmg)
> >
> > Download v3.0.21
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.21.dmg)
> >
> > Download v3.0.21
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.21.exe)
> >
> > Download v3.0.21
>
> ### Feature
>
> * **Unified Upload Flow**: File upload pipeline unified for a more consistent experience.
>
> ### Improvements
>
> * Agent Team waiting state display improvements.
> * Scroll and expand/collapse interaction polish.
>
> ### Fix
>
> * Fixed Electron build signing symlink issues.
> * Fixed plugin SDK dependency cold-start delay.
> * Fixed MCP tool calls losing tokens.
>
> ***
>
> ## v3.0.20 — 2026-05-01
>
> > [card] [macOS (Apple silicon)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.20-arm64.dmg)
> >
> > Download v3.0.20
>
> > [card] [macOS (Intel)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code-3.0.20.dmg)
> >
> > Download v3.0.20
>
> > [card] [Windows (64-bit)](https://file.cdn.minimax.io/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%203.0.20.exe)
> >
> > Download v3.0.20
>
> ### New Architecture Launch
>
> **MiniMax Code Desktop fully upgraded to the next-generation architecture** — rebuilt from the ground up for more powerful Agent capabilities and a smoother experience.
>
> ### Feature
>
> * **Agent Persona System**: Configure independent personas for each Agent, including personality, behavior style, and domain expertise.
> * **Cross-Session Memory**: Three-layer memory system (User / Agent / Project) for persistent learning across conversations.
> * **Multi-Agent Collaboration**: Multiple sub-agents work in parallel, automatically splitting and assigning complex tasks.
> * **Security & Permissions**: Built-in content safety and permission management — Agent asks for confirmation before executing sensitive operations.
> * **MCP Tool Integration**: Connect to the MCP tool ecosystem to extend Agent capabilities.
> * **Multi-Channel Access**: Integrated with Feishu, Telegram, and other IM platforms for 24/7 real-time conversations.
> * **Scheduled Tasks**: Create recurring tasks with natural language — Agent executes and reports results automatically.

> [tab] CLI
>
> ## 0.8.8 · 2026-12-10
>
> ### Added
>
> * When running without a signed-in MiniMax account or saved region preference (and `MAVIS_REGION` is unset), the CLI automatically infers the default endpoint region from the system IANA time zone (mainland China time zones default to `cn`, and all other time zones default to `en`).
> * Setting `MCODE_DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`, or `MCODE_OFFLINE=1` — or adding `offline: true` to the active profile's `config.yaml` — now silences usage events, client and embedded Runtime metrics, automatic failure reports, evaluation trajectory uploads, startup/daemon automatic update checks, and background model catalog refreshes across the interactive TUI and CLI subcommands (`mcode exec`, `mcode acp`, `mcode app-server`), while keeping sign-in, explicit `mcode update` / `/update`, and configured model requests working.
> * Computer Use adds a compact interactive observation view and batched actions, and deduplicates repeated screenshots of the same target inside PTC `run_code` while preserving prompt-cache prefixes to cut context usage during multi-step desktop automation.
>
> ### Improved
>
> * `/feedback` diagnostic bundles now stream into ZIP64 archives on disk and upload as a stream (raising the packed archive cap with workspace snapshots to 4 GiB and extending upload timeouts and draft expiry), avoiding loading large archives into memory.
>
> ### Fixed
>
> * Fixed Qwen AI Platform and QwenCloud MaaS endpoints demoting the `system` message role when thinking mode is enabled.
> * Fixed stale context window, thinking effort, and variant parameters carrying over across model switches or retired default-model replacements; unsupported stored values now fall back cleanly to the active model's catalog defaults.
> * Fixed pre-request File API media uploads counting against the model stream first-event timeout on slow uplinks; upload timeouts now scale with media size and retry notices stay consistent.
> * Fixed per-project correlated subqueries in project listing causing high CPU usage and Runtime health-check timeouts on large local databases.
> * Fixed archiving a session leaving running background subagents or async Bash tasks alive or delivering completion wake-ups to the archived session, and preserved settled background-task turns when forking session history.
> * Fixed Bunny `send_to_user` failing or looping on stringified JSON arrays and malformed parameters from third-party models, as well as edge-case errors in background-task status forwarding and post-write space context reads.
> * Fixed historical path-case mismatches on Windows reviving duplicate project entries when creating a session.
>
> ## 0.8.7 · 2026-12-09
>
> ### Added
>
> * `/skills` now opens an interactive Skills manager where you can enable or disable built-in and local user/workspace standalone Skills directly with `Space` / `Enter` and refresh with `Ctrl+R`. Toggling updates `/` slash-command completions immediately, shares persisted disable state with Desktop when using the same data directory, and routes plugin-provided Skills to `/plugins`.
>
> ## 0.8.6 · 2026-12-09
>
> ### Added
>
> * Every distribution, the public production build included, can start straight into the Bunny main conversation with `mcode --bunny`, optionally with an initial task (`mcode --bunny "follow up on this request"`). An explicit Bunny launch turns the Bunny switch on for that process regardless of the distribution's default, and never rewrites `config.yaml`. `--bunny` still applies to the interactive TUI only (`exec`, `acp` and other subcommands reject it).
> * When an account is on hold, the interactive TUI and `mcode login` show an account notice with an appeal link; a Turn that fails because of the hold shows a fixed message without retry guidance.
> * Browser Program adds a structured `input.arg` so long text no longer needs escaping, and supports holding keyboard and mouse input, reading page console messages and network requests, and reading form values live.
>
> ### Improved
>
> * `/advisor` no longer asks for a context window after picking an advisor model: it uses that model's largest declared window, and keeps the advisor transcript prefix stable across Turns and over-budget consultations so less is re-sent.
> * In `auto` permission mode, reading public HTTP(S) addresses no longer raises an approval card every time, and a public address can no longer redirect to a local or intranet address.
>
> ### Fixed
>
> * Fixed grep / glob searches in a workspace that contains private runtime data, such as the home directory, repeatedly raising private-runtime-data approval cards.
> * Fixed stdio MCP Servers inheriting local model API keys, cloud credentials and CI tokens at startup; long-running MCP tool calls are no longer evicted as idle, and concurrent reconnects no longer exceed the concurrency limit.
> * Fixed the remote app-server idle check before an automatic update ignoring running background tasks, which killed background polling tasks.
> * Fixed concurrent credential refreshes crossing into another account and re-issuing credentials that are already invalid.
> * Fixed automatic compaction and the system reminder admitting on different request projections near the context limit, which double-counted historical images; a long Session that accumulates many images no longer fails on a single oversized serialization.
> * Fixed reading WebP / JPEG images with trailing container data hanging; streaming very large tool call arguments no longer leaves the terminal unresponsive for a long time; a model repeating the same tool arguments is now detected as a loop and stopped.
> * Fixed Computer Use component installation on Windows failing when antivirus briefly holds a file, and leftover half-finished staging directories no longer accumulate.
>
> ## 0.8.5 · 2026-12-07
>
> ### Added
>
> * Bunny-capable distributions can start straight into the Bunny main conversation with `mcode --bunny`, optionally with an initial task (`mcode --bunny "follow up on this request"`). `--bunny` takes precedence over `MCODE_TUI_DEFAULT_AGENT`, applies to the interactive TUI only (`exec`, `acp` and other subcommands reject it), and cannot be combined with the Session picker without an ID, `--mode lightweight`, or `--computer-use`; it combines with `-m/--model`, `--advisor`, `--tui-mode`, `--ptc/--no-ptc`, and `--session <id>`, and stays on Bunny through the `/login` restart.
> * `mcode acp` adds `mcode/session/btw` (editor-side `/btw`) side questions: a hidden side session answers concurrently from the parent's latest committed boundary, including while a main turn is running, inheriting the parent's attachment and normal permission policy while auto-rejecting `permission.ask` / `questionnaire.ask` prompts; answers never enter the main history and never block the main turn's settle.
> * `mcode acp` accepts `--profile <name>` (or `MINIMAX_PROFILE`) to select the account and config profile, with `--profile` ahead of `MINIMAX_PROFILE` and both below the data directory variable; session config also exposes a `contextWindow` option and usage so editors can show and switch the context window.
>
> ### Improved
>
> * Switching models while the history is close to the context limit now trims the pre-switch history into a stateless request first, so the first request on the new, larger-window model no longer fails on an over-limit history.
> * Session titles (first naming, reply review, rename and archive titles) now default to the cloud-provided Flash model on official managed channels with a lower thinking effort; local `sessionTitle.model` still overrides or disables it.
>
> ### Fixed
>
> * Fixed `/context` not accepting the Runtime's `snake_case` context snapshot fields, which left some sessions unable to display context usage.
> * Fixed `mcode acp` session and project writes taking `DEFERRED` locks and failing with `database is locked` under concurrent writes; write transactions now use `IMMEDIATE`.
> * Fixed PTC context compaction writing its resume reminder as a regular history message and forking the cross-turn prompt prefix; it is now persisted as a hidden message.
> * Fixed PTC tool behavior inside `run_code`: reading a background task's output with no new content no longer waits out the whole poll (three consecutive no-progress reads now return `TASK_POLLING_NO_PROGRESS`), read cursors are tracked per task so parallel reads no longer overwrite each other, disabled Skills no longer unlock tools through `tool_search` or appear in hints, and a subagent pinning the same M4 model inherits the parent's 1M context window and thinking effort (explicit subagent settings still win, and a different parent model never leaks its window or effort).
> * Fixed same-name Agent migration overwriting the symlink backup.
> * Fixed `mcode update` and install validation locating the wrong directory when MCode is installed to a non-default global modules directory such as `lib64/node_modules`.
>
> ## 0.8.4 · 2026-12-06
>
> ### Improved
>
> * `/advisor` now opens the advisor model picker directly on `Enter`, offers `model`, `on`, and `off` completions with `model` first (accepting `/advisor model [filter]` to pre-filter the list), opens the model picker right away when `/advisor on` runs on a session with no advisor model yet, and adds the global `Advisor` switch (`advisor.enabled`) to `/settings` with live status-line updates.
> * Proactive advisor mode (`advisor.mode: proactive`) now shares a single system prompt across mid-work and pre-delivery reviews and places the review-stage note after `</transcript>`, keeping the advisor's prompt-cache prefix reusable across both review stages.
>
> ### Fixed
>
> * Fixed turns routed through a MiniMax API Key (`minimax_api`) for the same official MiniMax model reporting a false model-replacement notice on every turn.
>
> ## 0.8.3 · 2026-12-05
>
> ### Improved
>
> * `mcode acp` now returns a structured `models` catalog (`currentModelId` and `availableModels` with `_meta["minimax-code/model"]` per-model thinking and context metadata) in `session/new`, `session/load`, and `session/resume`, adds `session/set_model` (accepting `provider/model[#variant]`, unambiguous bare model IDs such as `MiniMax-M4`, and legacy `m:...` values), collapses `forced_on` thinking models into a single entry, accepts `thinkingEffort` / `effort` / `thought_level` config option IDs, and adds `MiniMax-M4` to the built-in MiniMax API Key model catalog.
> * Upgraded model request retry and stream recovery across turns and context compaction: transient HTTP `408` / `409` / `429` / `529`, non-deterministic upstream `5xx` (`server_error`), incomplete stream terminations (`without message_start`, `before message_stop`, `without stop_reason`), and additional socket, DNS, and HTTP/2 reset errors now retry automatically while honoring `Retry-After`, `x-ratelimit-reset-*` / `*-ratelimit-*-reset`, and `x-should-retry` headers (quota, auth, safety, context-overflow, and deterministic `4xx` rejections still fail closed). Interactive TUI partial-stream recovery also resets and resends thinking-only attempts interrupted before any visible text or tool call is rendered.
> * Dedicated compaction model routing (`compaction.model`, with `compaction.modelMode` defaulting to `cache_expired`) is now enabled by default across all builds, including public production releases (`beta.compactionModel: false` and `compaction.modelMode: off` remain available in `config.yaml`).
>
> ### Fixed
>
> * Fixed partial-stream recovery counting normal streaming output duration after a recovered disconnect against the 300-second retry window, which could prevent retrying a later disconnect on long responses.
> * Fixed `advisor` tool consultations and proactive advisor reviews writing rows into the Session's main token-usage table, keeping Session cumulative token counts, cache hit rates, and `mcode exec` main-model attribution scoped to the main conversation's requests (`advisor` / `advisor_review` entries and Goal token budgets continue to record their own usage).
> * Fixed stopping a Session's background tasks not persisting delivery suppression across restarts, preventing startup recovery from re-delivering completion notifications for stopped tasks.
> * Clarified PTC `run_code` literal guidance so escaping backticks and `\${` applies to regular template literals rather than `String.raw`, and ignored legacy `review_start` rows in `review.mode: subagent` projection.
> * Fixed subagent model substitution rule validation applying managed-only thinking defaults to MiniMax API Key and custom provider models, fixed Windows project path case mismatches returning `500` in sidebar project and section tools, and fixed plugin-extension session context usage reading `snake_case` `context_usage` fields on persisted assistant replies.
>
> ## 0.8.2 · 2026-12-03
>
> ### Improved
>
> * The `bash` tool now takes `timeout_ms` (in milliseconds) instead of `timeout` across direct tool calls and `run_code` (`tools.bash`), rejecting bare `timeout` arguments so unit mismatches fail fast instead of running with the default timeout. Explicit background commands (`run_in_background: true`) now accept `timeout_ms` up to `86400000` (24 hours; 1 hour when omitted), and `run_in_background: false` is accepted on foreground-only turns.
> * Local interactive TUI sessions now make Computer Use available on demand when the official Computer Use Plugin is enabled, starting the `MiniMax Computer Use` component lazily on its first call without requiring `@` selection first (remote SSH `mcode app-server` sessions still require explicit `@` selection).
> * `/status` and `/usage` hide the `5-hour` quota row on plans that have no 5-hour quota limit.
> * PTC tool descriptions and prompts clarify that `tool_search` stays a top-level call on PTC turns (never `tools.tool_search` inside `run_code`), warn about escaping backticks and `\${` in JavaScript template literals, and curb repeated phase banners or re-stated interim conclusions in TUI progress updates.
>
> ### Fixed
>
> * Fixed `@minimax-ai/code-acp` failing with npm `ETARGET` / `notarget` from stale cached metadata right after a new release publishes: when `--prefer-offline` fails to resolve the target version, bootstrap cleans partial staging files and retries once with `--prefer-online`.
> * Fixed prompt-cache breakpoints on Messages, message-level-cached OpenAI Completions, and Amazon Bedrock landing on ephemeral per-request tail reminders instead of the last durable message before them, restoring conversation history cache hits across turns.
> * Fixed BYOK Gemini requests failing with `400 Function call is missing a thought_signature` when a user message carrying an image (or deferred tool media) follows a turn that ended in a tool result after unsigned cross-model tool calls.
> * Fixed interrupted `mcode login` or Desktop login attempts leaving an orphan device-authorization lease that blocked subsequent logins: leases now record their owning process and expiry and are reclaimed automatically once the owner exits or the lease expires.
> * Fixed Computer Use window observations on CUA 0.47+ omitting structured element tokens (restoring short `e12`-style refs and app-launch readiness checks), and retried Windows component activation on transient antivirus or indexer rename locks.
> * Fixed `/review` rejecting sessions originally created in Desktop Work Mode, aligned `mcode app-server` default `review.mode` to `inline`, and removed redundant start rows in `review.mode: subagent`.
> * Fixed Desktop SSH `mcode app-server` rejecting cross-environment attachments on running remote-OAuth daemons and bound its managed updater to the daemon's active build environment.
> * Fixed local Runtime SQLite connections failing when the system temporary directory is unwritable by keeping temporary tables and statement journals in memory (`PRAGMA temp_store = MEMORY`).
>
> ## 0.8.1 · 2026-12-01
>
> ### Added
>
> * The interactive TUI and `mcode exec` turn on Programmatic Tool Calling (PTC) by default in every build, the public release included, together with saved `run_code` scripts (`beta.ptcScripts`) and the `store` / `load` session store (`beta.ptcStore`). Setting any of the three to `false` in `config.yaml` turns it off, and the new `--no-ptc` flag makes one process call tools directly (passing both `--ptc` and `--no-ptc` is an error). `mcode exec review`, ACP and `mcode app-server` keep the build default.
> * Proactive advisor mode: with `advisor.mode: proactive` in `config.yaml`, the agent no longer gets the `advisor` tool; instead every `advisor.reviewEverySteps` steps (default 10) the Runtime has the advisor review the work and adds the advice to the conversation, shown as `Advisor reviewing` / `Advisor reviewed` rows. In `mcode exec`, `stream-json` reports each review as an `advisor_review` entry and the final result lists them under `advisor.reviews`.
> * `config.yaml` gains a `compaction` section: `compaction.model` (with optional `modelVariant` / `modelThinking`) names a separate model for context compaction, and `compaction.modelMode` (`off`, `cache_expired` or `always`) decides when it is used.
>
> ### Improved
>
> * When a response hits the output limit while the model is still reasoning, the reasoning is kept and the model continues from it instead of starting over; a response cut off inside an incomplete tool call is still retried.
> * An oversized `run_code` return value is now truncated along its JSON structure, keeping every key and the overall shape, instead of being cut as plain text.
> * Computer Use: every native call has a deadline (30 s for ordinary observations and actions, 60 s for `app_launch`); a call that times out returns `computer_timeout` and the stuck driver is stopped and replaced. After 5 consecutive failed Computer Use calls in one turn, further calls are refused and the agent is told to report the problem instead of waiting.
> * Context compaction requests reuse the main request's prefix by default, improving cache reuse.
> * Custom provider (BYOK) models without a configured context window now assume 512K tokens (282K for Codex OAuth providers).
> * In tool mode the advisor checks visual deliverables against screenshots of the result, and the `/advisor` tip is no longer shown when `beta.advisor: false` hides the command.
>
> ### Fixed
>
> * Fixed automatic compaction in the same turn failing with a ZodError after a tool argument validation failure, which repeated `compaction_failed` on every turn.
> * Fixed media uploads being retransmitted concurrently on slow uplinks and contending with model requests.
> * Fixed streamable HTTP MCP servers on the same origin opening too many standalone GET SSE streams and exhausting the connection pool.
> * Fixed Desktop and the CLI overwriting each other's recycle-bin launcher on Windows when they share a data directory.
> * Fixed BYOK Gemini errors missing their HTTP status code, so key rotation, error classification and logs now match the other protocols.
> * Fixed importing two skills from the same repository shortly after each other previewing the first skill for the second link.
>
> ## 0.8.0 · 2026-11-27
>
> ### Improved
>
> * `mcode acp` binds stdio immediately at startup and answers `initialize` while loading and initializing the Runtime in the background; later requests wait for readiness automatically, and a client that disconnects right after an `initialize` probe exits without starting the full Runtime. `mcode acp` and `mcode exec` also skip the full `smartCleanup` retention sweep on cold start and run sign-in lease projection in parallel with built-in tool setup, which shortens startup.
> * For custom provider (BYOK) models, recognized `thinking.effortOptions` keywords (such as `off`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`, and `ultra`) are now ordered from weakest to strongest, while unrecognized vendor-specific levels and `default` keep their original position. This fixes the reasoning effort cycling order and the default level.
> * Progress updates in the conversation are now sent at phase changes, key findings, or plan adjustments instead of before every tool call, and routine retries and intermediate trial-and-error details are left out.
> * Desktop SSH sessions: the remote `mcode app-server` now runs Memory V2 (recall, capture, memory tools, and the `/memory` switch) under the remote host's own data directory.
>
> ### Fixed
>
> * Fixed crashes or stuck recovery when an older migrated session without a history checkpoint recovers an interrupted `run_code` turn at startup.
> * Fixed diagnostic snapshot uploads and remote context token counting retrying on timeouts and competing with model requests for bandwidth on slow or unstable networks; both now back off exponentially after a timeout or network error.
> * Fixed deleting a session leaving its subagent and background-task child sessions behind as top-level sessions instead of deleting them together.
> * Fixed `session_create` on Windows lowercasing the registered project directory, which created a duplicate project for the same folder and hid earlier sessions.
> * Fixed media generation receipts going unrecognized when polling output lines are prefixed with `POLL <number>:`.
>
> ## 0.7.10 · 2026-11-26
>
> ### Added
>
> * Pasting 5,000 or more characters (a terminal paste or clipboard text read with `Ctrl+V`) saves the text as a `pasted-text.txt` attachment, as Desktop does. The Composer shows `[Pasted text #1 +N lines]` and the preview line gives its size and line count; `Backspace` removes the whole attachment and undo restores it. Shell commands starting with `!` stay inline, and a paste whose file cannot be written stays inline with a notice. Pasting no longer reports a false failure or makes the input flicker.
> * The advisor ships in every build: `/advisor` and `--advisor` are no longer limited to internal and test builds. `beta.advisor: false` in `config.yaml` turns it off; `/advisor` is then not listed and `--advisor` fails at startup with that reason.
> * `smartCleanup.enabled: false` in `config.yaml` turns off local data retention cleanup and database backup expiry from the next start (on by default; retention periods still come from `storageRetention`). Databases created by this version return freed space to the disk.
>
> ### Improved
>
> * Model call retries share one backoff schedule: at most 10 retries within 300 seconds.
> * An invalid section in `config.yaml` falls back to its defaults instead of stopping startup. The TUI names the reset section, the reason, and the file in the transcript, and `mcode exec` prints the same notice on stderr. An invalid `plugins` section loads only official plugins for that start.
> * ACP `session/new` only reserves a Session ID; the Runtime Session is created on first use (`session/prompt`, `session/load` / `resume` / `fork`, or a state-changing MCode extension method). Sessions a client opens and never uses no longer appear in `session/list`, the TUI session picker, or the Desktop sidebar. A model or effort chosen before the first prompt is applied once the Session is created.
> * With `beta.browserUseTooling: false`, a Browser request now tells you to set it to `true` and restart MCode, instead of showing an enable card that cannot take effect.
> * Browser: at turn end the Agent's temporary pages close again, and a page used during the turn is no longer kept automatically; `mark_tab { retention: "carryover" }` (`page.keep()`) keeps one for the next turn only. In Browser programs each `browser.tabs()` entry carries the `list_tabs` row as `info`, and `browser.panel()` reads the panel without opening a page. Page titles and URLs in the per-turn tab context are escaped, and a list of more than 12 tabs keeps the current and most recent pages and says how many were left out.
> * BYOK: models on the OpenAI Chat Completions protocol that declare video input can now receive videos, and the Responses protocol sends video as `input_video`.
> * Desktop SSH sessions: the remote `mcode app-server` offers next-message suggestions (the switch reads the dev machine's own `config.yaml`), and a large response such as a long history page no longer holds up other requests on the connection.
>
> ### Fixed
>
> * Fixed `mcode app-server` crashes on Node 24.19+ and 26, where a locally compiled `better-sqlite3` hit a Node assertion during GC: postinstall now replaces it with the official prebuild from npmmirror after checking its SHA-256 and loading it, keeps the local build when any step fails, and respects `npm_config_build_from_source`. A child that crashes at startup fails the start at once instead of waiting for the timeout, and an occupied socket fails early.
> * When the data directory is on a filesystem without hard links (FAT32, exFAT, some network or cloud-synced drives), startup now stops with `Cannot store data in <directory>: its filesystem does not support hard links` instead of failing later.
> * An `auth.json` whose permissions were widened (for example by a recursive `chmod`) is restored to `0700` / `0600` without signing in again. When the credential files cannot be read or are corrupt, `mcode logout` resets the local credentials so you can sign in again.
> * Fixed every turn of a session returning 400 after a broken video entered its history: media are checked against the provider's limits before sending, and media the gateway rejects are removed and the request is sent again. Images more elongated than 200:1 are replaced with a placeholder that names their size.
> * Fixed token estimation and context compaction hanging for a long time when history contains very long runs of one symbol, such as ⭐ or full-width spaces from a looping model.
> * Fixed a `session_send` steer handed back by an abnormally ended Goal Turn blocking the Session's queue.
>
> ## 0.7.8 · 2026-11-19
>
> ### Added
>
> * Browser tabs move to a controlled-tab model: each turn has one controlled tab, the agent's write actions require it, and read actions can use any tab in the session. The TUI adds `mark_tab` (`page.keep()` in a Browser program) to keep a page across turns; at the end of a turn only unmarked agent temporary pages are closed, and subagents use their own isolated profile. A Browser program's `browser.page()` always resolves to a concrete page, so the first program of a new turn no longer fails with `INVALID_OP`.
> * ACP authentication is split by account region and adds API key entry: `initialize` offers Mainland China and Global terminal login methods, plus two API key methods that read `MCODE_PROVIDER_API_KEY`. When the chosen region differs from the current Runtime, the Runtime is rebuilt for the new region.
> * ACP can address, stop, and read individual delegation members: `mcode/session/delegation/message` and `mcode/session/delegation/transcript` are new, and `mcode/session/delegation/stop` with a `targetSessionId` stops only that member and its children.
> * The agent can no longer modify MCode's own state directories: writes there through file-write tools, Bash, and scripts that Bash hands to an interpreter are denied before any permission mode or rule applies.
>
> ### Improved
>
> * Page JavaScript no longer needs per-site authorization: `page.evaluate` and `waitForFunction` in `run_script`, and the evaluate family in Browser programs, run directly like other Browser actions without an authorization card.
> * The per-turn tool discovery budget for remote MCP servers increases from 2 seconds to 30 seconds, matching stdio servers. `MCODE_MCP_REMOTE_DISCOVERY_TIMEOUT_MS` and `MCODE_MCP_STDIO_DISCOVERY_TIMEOUT_MS` adjust them separately.
> * PTC turns no longer use `mcp_invoke`: the split-out tools enter permission approvals and hooks under their own names, so an approval prompt shows which tool it is for.
> * When the Runtime replaces the requested model, the conversation now states which model actually answered. The TUI, `mcode exec`, and ACP all show it.
> * Session titles are generated and reviewed in the interface language, so an English interface no longer gets Chinese titles. The first title is generated once, and sessions that had no title are named after the first reply.
>
> ### Fixed
>
> * Fixed sending a message to a session returning 500 permanently after the Turn sequence allocator fell behind existing turns; the Runtime repairs the allocator at startup.
> * Fixed v1 legacy history blocking context compaction, `/rewind`, and `/fork`, and lowered the memory peak during compaction.
> * Fixed session locks left behind by an exited Runtime not being reclaimed when the PID is reused, and sessions stuck in "deleting" forever when deletion failed before cleanup.
> * Fixed the TUI counting a disconnected terminal, such as `read EIO` after the terminal window closes, as a crash; SSH connections on slow machines no longer keep timing out.
> * Fixed later messages being rejected after the hidden continuation turn that follows an ACP questionnaire answer, and tool call IDs being merged for anonymous tools with the same name.
> * Fixed MCode failing to start when `config.yaml` is corrupt; startup tolerance is restored.
> * Fixed every request in a session being rejected (`invalid params 2013`) after a video with too few frames was read; truncated mp4 files are no longer inlined into history, and already affected sessions send placeholder text instead.
> * Fixed local memory search returning nothing when several keywords are used; memory consolidation now keeps its draft when the model service fails and resumes on the next run, and entries from sessions outside the budget are no longer dropped.
> * Fixed custom provider issues: BYOK pointing at Mistral returning HTTP 422 every turn; rate-limit messages now say the limit came from your model provider; Gemini connectivity test streaming and timeouts; and Gemini 4 / Gemini 3 support.
> * Fixed the permission panel's layout jumping while moving the cursor; choosing Always for a short rule now saves in one step.
>
> ## 0.7.7 · 2026-11-12
>
> ### Added
>
> * PTC supports reusable scripts: the agent can save a program with `save_run_code_script`, run it with `run_code({ path, args })`, or import it into another program with `import()`. This is off by default in public production builds. With PTC enabled, set `beta.ptcScripts: true` in `config.yaml` and restart MCode to enable it.
> * PTC adds session-local `store` / `load`, so the agent can reuse collected data across `run_code` calls instead of reading it again. Stored data lasts until the Runtime restarts and is not shared between sessions. This is off by default in public production builds. With PTC enabled, set `beta.ptcStore: true` in `config.yaml` and restart MCode to enable it.
>
> ### Improved
>
> * The attachment limit per message in the TUI, `mcode exec`, and ACP increases from 10 to 20. The total size limit remains 100 MiB.
> * Default shortcuts on Windows and same-host WSL avoid keys reserved by Windows Terminal: `Ctrl+Q` queues a message, `Alt+Q` or `Shift+←` recalls a queued message, and `Ctrl+F` searches fullscreen history. You can still customize them in `/hotkeys`.
> * Replaying long session histories reuses previously rendered content to reduce repeated layout work, while preserving viewport and scrolling behavior.
> * When a model request fails because the device is offline, the TUI shows that it is waiting for the network and retries automatically within the waiting limit. Offline waits do not consume the ordinary retry count.
>
> ### Fixed
>
> * Fixed `/sessions` omitting sessions from the current workspace when Windows paths used different slash directions or letter casing.
> * Fixed ACP clients changing the permission mode in the shared `config.yaml`, affecting Desktop and other Runtimes. Permission mode changes now apply only to the current ACP process.
> * Fixed MCode launchers pointing to a deleted Node.js version after a Homebrew or Linuxbrew upgrade and failing to find `node`. Installation and updates now use the Node formula's stable path.
> * Fixed reads of Runtime-provided Plugin Skill files or the current Plugin Agent's package unexpectedly triggering private-directory approval requests that could not be approved automatically.
> * Removed the source-length limit on `run_code`, so long programs, including those containing substantial Chinese text, are no longer rejected before execution for exceeding 64 KiB of source. Execution-time, memory, and tool-result limits still apply.
>
> ## 0.7.6 · 2026-11-05
>
> ### Added
>
> * Remote MCP servers that need OAuth can be authorized from `/mcp`, or with `mcode mcp login <name>` and `mcode mcp logout <name>`. This works for servers you define yourself, project `.mcp.json` servers (`--project`), and local Plugin servers (`--plugin`). `/mcp` shows each server's authorization state: Enter authorizes, `R` reauthorizes, `D` disconnects. Over SSH or with `--no-browser`, the sign-in address is printed and you paste back the redirect URL.
> * Custom providers can have several API keys: keys added in Desktop, or listed under the provider's `options.apiKeys` in `config.yaml`, are used in order. When a key is rejected, rate limited, or out of quota, the request moves to the next key and the failed key rests for a while; network errors, server errors, and timeouts don't switch keys. `/provider` and `mcode provider list` show how many keys a provider has and how many are resting. Changing the key in the TUI replaces only the first key.
> * `mcode acp` prompt responses carry token usage (input, output, reasoning, cache read/write, and total) and the turn's details under `_meta["minimax-code/turn"]`.
>
> ### Improved
>
> * `mcode acp` no longer returns `end_turn` while work started by the prompt is still running. Turns started afterwards by background tasks, subagents, queued messages, Goal continuations, or self reminders stream into the same prompt, so ACP clients get the final answer instead of an intermediate reply. The prompt ends as soon as nothing is left, and waits at most 10 minutes.
> * `usage.totalTokens` in `mcode exec` results is now the sum of input, output, cache read, and cache write tokens, the same as ACP. It used to count only input and output.
> * When the model gets stuck repeating the same few lines, words, or emoji in its reasoning or reply, the reply now stops with an error that says so, instead of running on to the output limit. What was received is kept; ask again or use `/retry`.
> * A completely empty model reply, with no text and no tool call, is requested again automatically up to twice before the agent stops.
> * `write` no longer overwrites an existing file that the agent has not read in this session, or that changed after its last read, for example edited by another session, a command, or your editor. Nothing is written, and the agent reads the file again before retrying. A partial read is enough; creating new files and `edit` work as before.
> * The `skills` field in `agent.md` now lists skills to load up front: their full instructions are added on the session's first turn, and they no longer limit which skills the agent can use. Built-in subagents can use the `skill` tool.
> * When `web_search` or another MiniMax tool request fails, the agent is told why: not signed in, sign-in rejected or expired, access denied, timed out, or a network error. It can ask you to sign in again or fix the configuration instead of retrying blindly.
> * With several images attached, the agent can match each inline image to its file name and path, numbered in order even across messages sent together. For images that cannot be sent inline, it reads the original file or a converted copy.
> * After you send three messages without the agent updating its todo list, the old list no longer pulls the agent back to finished work until it writes the list again.
> * In `/model`, `+ Add 3rd-party provider…` is renamed `+ Add provider…`.
> * When Desktop opens a project over SSH, `mcode app-server` on the remote macOS or Windows machine provides Computer Use there; permissions are granted on that machine with `/computer-use permissions`.
>
> ### Fixed
>
> * Fixed Ctrl+J sending the draft as guidance while a reply was running in terminals without enhanced keyboard support, such as Windows Terminal. It now inserts a newline in regular and fullscreen mode.
> * Fixed Node.js warnings, such as the `NODE_TLS_REJECT_UNAUTHORIZED` notice, being printed over the input area. They are now printed once, without duplicates, after you exit.
> * Fixed ←/→ in `/model` only moving the search cursor after you typed a search; they now change the highlighted model's thinking effort as the footer hint says.
> * Fixed `/model` stalling for about 10 seconds every time it opened when the model list could not be fetched; after a failure the cached list is used for 60 seconds.
> * Fixed `mcode update` failing with `Cannot locate npm-cli.js` when npm is provided by vite-plus; it now uses the npm bundled with Node.
> * Fixed `mcode exec` and `mcode acp` reporting an unreachable content review service or an expired sign-in as `CONTENT_REVIEW_BLOCKED`; they now report `CONTENT_REVIEW_UNAVAILABLE` or `CONTENT_REVIEW_AUTH_EXPIRED`.
> * Fixed MCode re-running its data migration at startup after every macOS restart, which could run out of memory and fail to start with a large local database.
> * Fixed the Runtime running out of memory when a long session that had been compacted many times was compacted again.
> * Fixed turns on Windows being interrupted when antivirus, the search indexer, or a backup tool briefly held the session history file; saving now waits and retries.
> * Fixed garbled Chinese and other non-ASCII output from native Windows programs run through Bash: output that is not UTF-8 is decoded with the system code page, such as GBK. Python scripts print UTF-8 by default, so characters like `✔` no longer fail with `UnicodeEncodeError`; a `PYTHONIOENCODING` you set still wins.
> * Fixed a time limit such as `mcode exec --timeout` carrying over to later turns in the same session; the remaining-time reminder now applies only to the turn that set it.
> * Fixed `run_code` not running when the model left out `description`.
> * Fixed PTC sessions never reminding the agent to update a todo list that had gone unchanged for a while.
> * Fixed `/btw` being unable to open a side conversation after you stopped a turn, until another turn finished.
> * Fixed the OpenCode Go provider being unusable at its new `https://opencode.ai/inference/go` address because a required session header was missing.
> * Fixed custom providers on Gemini's OpenAI-compatible API splitting one streamed tool call into several empty calls.
>
> ## 0.7.4 · 2026-10-31
>
> ### Fixed
>
> * Fixed Gemini custom providers served through Vertex AI rejecting the request with `Requests ending with a model turn are not supported` when a reminder followed a tool result, which stopped the agent.
>
> ## 0.7.3 · 2026-10-30
>
> ### Added
>
> * Custom providers support the native Google Gemini protocol: adding a provider from `/model` and `mcode provider add --api-format` now offer Google Gemini. The API key authenticates the way Gemini expects, `/v1beta` is added when the Base URL is only a domain, and available models can be discovered automatically. Thinking efforts are low, medium, and high; higher efforts are sent as high.
> * Gemini models can read audio and whole PDFs directly: once audio or pdf is checked in the model's input capabilities, audio and PDF files added with `@`, a pasted path, or the clipboard, and audio and PDFs read by the `read` tool, are passed to the model as they are. When you switch to a model on another protocol, audio and PDFs in the history become text notes.
>
> ### Improved
>
> * Videos sent to a model without audio input configured have their audio track removed first (MP4, MOV, MKV, WebM), so uploads are smaller and you are not billed for sound the model cannot hear. The session history keeps the original video, so a model with audio configured still hears it.
> * History media the current model does not support, such as videos after switching to an image-only model, become text notes in the request instead of getting the request rejected. The history is unchanged, and the media is sent again after switching back to a model that supports it.
> * Each `web_search` page body over 4 KiB keeps only its beginning and end; the full body is saved to a file you can open with `read`, so the context of long sessions grows more slowly.
> * Context compaction no longer rewrites tool results that were already sent; automatic compaction only summarizes, so the prompt cache is more stable. `enabled`, `watermarkKiB`, `minSavingsKiB`, `minCandidateKiB`, and `keepRecentRounds` under `toolResultCompaction` no longer take effect, and old values are ignored.
> * Custom models can declare whether their thinking is bound to the preceding conversation with `capabilities.thinking_prefix_binding`; when it is not declared, the model ID decides as before.
>
> ### Fixed
>
> * Fixed automatic compaction failing in long sessions for models whose thinking is bound to the preceding conversation, with `Canonical ToolResult compaction changed a non-result message`, and `/retry` unable to recover, leaving the session stuck.
> * Fixed Gemini 3 occasionally returning an empty reply after a tool call, which made the agent stop abruptly.
> * Fixed Gemini 3.7 / 3.8 Flash and Gemini 4 returning 400 for a thinking effort below LOW; truncated or blocked replies now end correctly, and token usage no longer counts cached tokens twice.
>
> ## 0.7.2 · 2026-10-30
>
> ### Added
>
> * When a Goal reaches its limits, edit it with `/goal edit` to reset the limits and continue. Usage so far is kept, and any time, token, or request caps stated in the new objective take effect; if a new cap is still at or below the usage, the Goal stops at its limits again. The Goal banner and hints now point to `/goal edit` instead of clearing and starting a new Goal.
>
> ### Improved
>
> * Deleting a third-party connection moved from `/model` to `/provider`: press `d`, and on the confirmation page only `y` deletes; any other key, including Enter, cancels. Deleting removes the connection's saved API key and all of its models. If the current session uses a model from that connection, switch to another model in `/model` first.
> * A session that is running in another MCode process is read-only in this one: your message is not sent as a steer or queued, and the draft is kept. When the other process finishes, the session refreshes and you can press Enter to send. Stop that turn from the process that runs it.
> * Sending a message no longer waits for the Token Plan quota to refresh, so it goes out immediately even when the quota cache has expired.
> * Whether PTC applies now depends only on the session mode (set when the session is created or after a compaction), and subagents, including Explore, follow their own session mode. The prompt prefix of a session no longer changes between turns, so prompt caching is more stable.
> * Child calls inside `run_code` hand their full results to the program instead of being replaced with a file receipt by the per-call output budget.
> * Built-in subagents can use your configured MCP servers and plugin tools. The tool selectors in `agent.md` follow one rule for built-in, custom, and plugin agents: tools whose names start with `mcp__` are filtered by `mcpServers`, other tools by `tools`, and `disallowedTools` removes any tool.
> * Lower peak memory in long sessions: reading session history only processes the new part.
> * On Windows, the Runtime no longer probes shells at startup. Shells are discovered in the background when you first create a session or run Bash, so a misbehaving probe can no longer slow down or break startup.
> * When remote token counting fails for a BYOK model, the context usage falls back to a local estimate without blocking the conversation. Automatic probing stops when the endpoint is unsupported or the credentials are rejected; network errors back off and resume on their own without a restart.
> * On macOS, moving files to the Trash no longer plays the Finder sound for every file.
> * Computer Use on macOS no longer clicks a pixel position to focus before background key presses. When needed it escalates in order (background element, background coordinates, then foreground) and says which app will take focus before switching to the foreground.
>
> ### Fixed
>
> * Fixed `web_search` failing with 401 in long turns because it kept using the login token from the start of the turn after the token was refreshed.
> * Fixed turns stopping silently as if they had finished normally when an Anthropic-compatible stream was cut off without a `stop_reason`. You now see a model service error, and the content received so far is kept.
> * Fixed a session staying in the running state and refusing new messages after the turn's final result failed to save to the database.
> * Fixed the Git Bash path safety check on Windows parsing heredoc bodies passed to interpreters such as python or node as shell, which misread comparison operators as file writes and blocked the command.
> * Fixed built-in agents being unable to reply when their configuration file was missing or damaged. Startup restores the factory content, archiving a damaged file in the same folder first. Every startup reloads built-in agents to the factory content of the current version and keeps only the model settings; use a custom agent for custom behavior.
> * Fixed moving a file to the Trash inside the sandbox possibly overwriting a file with the same name. Name conflicts now get a suffix, and the source file is kept on failure.
> * Fixed Desktop SSH connections failing because the App Server state lacked installation details. After a successful update, old releases no longer used by any process are removed; a rolled-back update no longer keeps creating repair copies until the disk fills up, and failed restarts back off before retrying.
> * Fixed the agent writing "(Recommended)" into question option labels, which duplicated the recommendation marker.
>
> ## 0.7.1 · 2026-10-27
>
> ### Added
>
> * Local MiniMax-format plugins can declare Apps (`*.app.json`) like official plugins. Once you connect the App, the agent can call its tools through `mcode-tools`. Invalid App references are skipped with a diagnostic, and the rest of the plugin still loads.
> * Goals pick up request and time limits stated in the objective, in addition to the token budget. The Goal banner shows usage against each limit (tokens, requests, time) and what the Goal is waiting for, such as the names and progress of the background tasks it needs.
>
> ### Improved
>
> * Long streaming replies render much faster: the streaming reply redraws at a rate based on how long it takes to render, while the composer and status bar still update every frame. Code blocks over 64K characters or 1,250 lines skip syntax highlighting and are shown as plain text.
> * The built-in deep-research skill is now a single writing guide instead of a five-step flow, so research tasks finish faster with less output. Reports are saved to the working directory and the absolute path is returned. When an answer depends on a decisive clue, the agent verifies that clue before answering.
> * Regular reads and appends in long sessions no longer rescan the full history chain. A damaged older compaction snapshot no longer blocks the conversation; the next compaction or a rewind across that snapshot is still refused.
> * With BYOK models, prompt suggestions are no longer sent to MiniMax content review.
> * Built-in tools loaded on demand through `tool_search` accept numeric fields that the model writes as strings (such as `"2"`), as direct calls already do.
>
> ### Fixed
>
> * Fixed `/status` showing the name the account was registered with instead of its current name, and the 5-hour quota showing `resets in 5h 1m`. The countdown now rounds down, never exceeds the window length, and shows `<1m` in the last minute.
> * Fixed mouse report fragments such as `;24M;35M` appearing in the composer while the TUI was busy, for example after switching tabs in Warp and moving the mouse. A split fragment could also be read as Escape and stop the running task.
> * Fixed long integers in tool arguments (beyond 2^53, such as 18-digit ID numbers) being silently changed when the model wrote them without quotes. String fields now keep the exact digits.
> * Fixed App calls in the agent's `bash` failing with `Embedded mcode-tools requires MCODE_AUTH_PROVIDER=shared-broker` when another `mcode-tools`, such as one from a global npm install, came earlier in `PATH`.
> * Fixed repeated "context compaction failed" errors when a bash background task finished, its notification started a new turn, and that turn triggered automatic compaction.
> * Fixed messages queued before an async question running before your answer. During the question's countdown they now wait until you answer or skip, the countdown ends, or you send a new message.
> * Fixed `mcode exec` not exiting on stop or timeout when the process reading its stdout stopped reading. It now exits with code 6 on timeout and 130 on cancel; output not yet written at that point, including the final `exec.completed` line, is dropped.
> * A Goal continuation or automatically sent queued message that is stopped by content review is now reported as stopped by review with the review notice, instead of as an empty response.
>
> ## 0.7.0 · 2026-10-26
>
> ### Added
>
> * Programmatic Tool Calling (PTC, beta): when enabled, the agent writes a `run_code` program that combines `read`, `grep`, `bash`, and other tool calls in a sandbox and brings only the filtered results back into context, which suits bulk file reads and multi-step tasks. Toggle "Programmatic Tool Calling" under Preferences in `/settings` (stored as `beta.ptc` in `config.yaml`, off by default), or use `mcode --ptc` / `mcode exec --ptc` to enable it for the current process only. Changes apply to new sessions and the next compaction, not to running sessions. Tool permissions, approvals, and cancellation work as before, and read-only subagents such as Explore still call tools directly. In the transcript, `run_code` lists its child calls as a tree and collapses to call and failure counts when done; press `Ctrl+O` to see the program and full output.
> * `mcode app [path]` opens a directory (the current directory by default) as the project on a new task page in MiniMax Code Desktop, on macOS and Windows. If Desktop is not installed, it prints the download page.
> * Plugins from the official marketplace can declare subagents for delegated tasks.
> * Prompt suggestions can be turned on or off under Preferences in `/settings`.
>
> ### Improved
>
> * Plugin MCP servers no longer have a tool count limit (previously 128 per server), so plugins with many tools no longer fail to load. When there are more than 64 MCP tools or their schemas take too much context, they are loaded on demand through `tool_search`.
> * The Runtime no longer edits shell profiles such as `~/.zshrc` and `~/.bashrc` or the Windows user `PATH`; it adds its `bin` directory only to the `PATH` of its own process and child processes. To use the `mcode` command in your terminal, install it with the install script or `npm i -g`.
> * With `permission.nativeDelete` enabled, delete commands whose targets cannot be resolved statically (such as PowerShell variables, pipelines, or paths outside the workspace) are no longer rejected outright and go through normal permission approval instead. Drive roots, Windows system directories, and recursive deletion of home are still rejected in every permission mode.
> * In tasks with a time limit such as `--timeout`, remaining-time reminders are written to session history so later requests keep the prompt-cache prefix and avoid recomputation.
> * In PTC, time spent waiting for your approval of a child call no longer counts toward the `run_code` time limit, so leaving an approval open no longer ends the program with a timeout. Denying a child call now fails only that call, like a native denial; the program keeps running and returns the full result to the agent. To stop the whole program, stop the turn.
> * The agent now writes `bash` descriptions (also used as background task names) and subagent titles in your language, keeping commands, paths, and identifiers as they are.
>
> ### Fixed
>
> * Fixed the composer wrapping character by character and redrawing repeatedly when typing ZWJ emoji in regular mode.
> * Fixed PTC child calls appearing at the top level instead of under their `run_code` after reopening a session.
> * Fixed Browser's headless Chrome renderer crashing repeatedly in containers with a small `/dev/shm`, such as Docker and Kubernetes; Chrome now uses `/tmp` when `/dev/shm` is smaller than 256 MB.
> * Fixed old sessions being unable to run commands after their bound shell was uninstalled or reinstalled elsewhere; the session now rebinds to a shell of the same kind.
> * Fixed the root/home recursive deletion guard blocking commands because of data in a heredoc body.
> * Computer Use now reclaims desktop control locks left by exited processes instead of reporting that the computer is busy, and on Windows no longer rejects a `dataDir` root moved to another drive with a junction.
>
> ## 0.6.13 · 2026-10-23
>
> ### Added
>
> * Prompt suggestions: when a turn you started finishes, the empty composer shows a likely next message as placeholder text; press `Tab` to fill it in. Turn them off or on with `/suggestions off` / `/suggestions on` or `promptSuggestion.enabled` in `config.yaml`. Suggestions are not generated in Plan Mode, Goal turns, subagent sessions, `mcode exec`, ACP, or the App Server.
> * Computer Use on macOS and Windows: select the official Computer Use plugin with `@` to let the session control the computer, or start with `mcode --computer-use "<task>"`. `/computer-use status` shows component and permission status, and `/computer-use permissions` requests system permissions.
> * `contextManagement.compactionTriggerAt` starts automatic compaction earlier, as a fraction of the context window or a token count.
>
> ### Improved
>
> * The default model for new users is now MiniMax M3.1 Flash, replacing the M3.1 Flash Preview.
> * `/retry` resumes a paused, usage-limited, or blocked Goal. Deleting a Goal no longer stops the running turn, which continues as an ordinary turn.
> * Startup recovery no longer delays Runtime readiness, and on Windows shell detection runs in the background instead of blocking the first message.
> * Compaction and review steps no longer count toward `--max-steps`.
>
> ### Fixed
>
> * Fixed `mcode exec` hanging on Node 26 when the global `fetch` negotiated HTTP/2; TUI connections now always use HTTP/1.1.
> * Fixed `mcode init` with the default or a relative directory leaving the first session without a resolvable project.
> * Fixed fullscreen mode not scrolling to `/status` and other inspection panels after browsing history.
> * Fixed forking a session from a message sent mid-turn failing with HTTP 400.
> * Fixed being signed out after a failed credential save caused an old refresh token to be reused.
> * Fixed startup being blocked for up to 30 minutes after MCode exited during startup and left a storage lock behind.
> * Fixed `edit` with `replace_all` falsely failing on files with a BOM or CRLF line endings.
> * Session-owned files the Runtime hands to the agent, such as large tool output, attachments, and compaction snapshots, can be read without a permission prompt that could not be auto-approved.
> * Starting a subagent when the concurrency limit is reached no longer leaves an empty child session behind.
> * Context usage is updated right after a manual `/compact` instead of staying empty until the next reply.
>
> ## 0.6.12 · 2026-10-15
>
> ### Added
>
> * Plan Review shows the plan file path and opens the full plan with `Ctrl+O`. Closing the full view preserves the selected action and feedback draft.
> * Terminal titles show the session name and whether it is working, waiting for approval, or waiting for input. Notifications include the session name and failures, and completion notifications wait for queued work to finish. Configure titles, notifications, and OSC 7501 program status with `tui.terminalTitle`, `tui.notifications`, and `tui.programStatus`.
> * ACP accepts PNG, JPEG, WebP, and GIF images and replays image attachments when a session is loaded again.
> * Local plugins can declare subagents for delegated tasks, and the plugin list shows their count.
> * A standalone App Server supports SSH connections to a remote Runtime, including connection recovery, authentication state, and version updates.
>
> ### Improved
>
> * Sessions and tasks using a retired official model switch to the current default model instead of failing to run with an unavailable model.
> * Context compaction prioritizes the latest user request and retains reusable steps and failed approaches, reducing repeated work and stale task continuation.
> * Stopping the main conversation also stops background subagents and handles background tasks according to configuration, with more reliable handling of concurrent stop and result notifications.
>
> ### Fixed
>
> * Fixed disappearing message history, repeated warnings, and clipboard read error handling. Long hints are clipped in narrow terminals to prevent redraw crashes.
> * Fixed missing review prompts after a plan is written and queued questionnaire answers that could leave execution stuck.
> * Fixed Windows startup stalls caused by stale migration locks and repeated probes or incorrect rejection of the selected shell.
> * Finished self-reminders no longer remain in the task list, and large `--timeout` values no longer cancel a run immediately.
>
> ## 0.6.11 · 2026-10-14
>
> ### Improved
>
> * Context compaction for custom providers (BYOK) reuses the main request's prompt-cache prefix, making compaction faster and cheaper; if the provider does not accept it, compaction falls back to the previous standalone request.
>
> ### Fixed
>
> * When a gateway returns HTTP 200 and then reports an oversized request inside the stream (such as `Input is too long`), the request is no longer resent unchanged and goes straight to compaction recovery; a compaction request that hits the same rejection switches to a smaller summary candidate.
>
> ## 0.6.10 · 2026-10-13
>
> ### Added
>
> * Browser Use adds a `run_script` action for page checks that single actions cannot express: holding keys while moving, modifier keys combined with mouse input, timed or repeated input, and loops that read page state before deciding where to click. Scripts drive the current tab and its signed-in state without starting another browser or installing extra tools; keys and mouse buttons still held are released when a script finishes, fails, times out, or is cancelled. Results include the return value, logs, the failing line, and screenshots. Available only in the TUI headless browser.
>
> ## 0.6.9 · 2026-10-12
>
> ### Added
>
> * `config.yaml` adds `permission.nativeDelete`, which defaults to `false`. When set to `true`, new
>   Bash calls use the current shell's native delete commands instead of moving files to the trash,
>   so deleted files may not be recoverable. Normal permission modes, sandboxing, root/home
>   recursive-delete protection and network-share blocking remain active; Windows delete commands
>   whose targets cannot be resolved statically are still rejected.
>
> ### Improved
>
> * The default tool-discovery budget for stdio MCP servers rises from 15 to 30 seconds, so servers
>   that install dependencies on first launch (such as `npx` or `uvx`) are more likely to provide
>   tools in the current turn. The effective budget is still the smaller of this default and the
>   server `timeout` in `mcp.json`; HTTP/SSE discovery stays at 2 seconds and tool-call timeouts are
>   unchanged. A failing stdio server can delay a turn by up to 30 seconds.
>
> ### Fixed
>
> * A turn no longer ends silently when the model uses the whole output limit while thinking, before
>   producing any text. The cut-off response is discarded (an unfinished tool call in it does not
>   run) and the request is retried with a hint to reason more briefly, up to 3 times; if it still
>   does not finish, a dedicated error message is shown.
> * Images that cannot be decoded (corrupt, truncated, or unsupported) no longer enter the
>   conversation history, fixing a single bad image causing every later request to fail with
>   400 (2013). Such images in tool results are replaced by a note with their type and size;
>   attached ones keep only their file path.
> * The `agents` / `background` counts in the `tui.statusLine: [build-mode]` status line now follow
>   notification receipts persisted by the Runtime: finished background tasks and sub-agents still
>   count until their results are handed back to the agent, then drop to zero. The counts no longer
>   get stuck or reach zero early because of event ordering or process restarts.
>
> ## 0.6.8 · 2026-10-11
>
> ### Added
>
> * Windows TUI adds `skipWindowsHardSafetyChecks` in `config.yaml` to opt out of command-text and
>   path checks that can reject valid scripts. It defaults to `false` and requires a restart.
>   Enabling it weakens protected-path checks; supported deletions still go to the trash, and other
>   permission checks remain active.
>
> ### Fixed
>
> * On macOS and Linux, deleting files with `rm` now preserves shell variables, globs, quoting and
>   redirections when moving files to the trash. Successful cleanup allows following commands such
>   as `&& npm run build` to continue.
> * With `rm -f`, missing files, empty arguments and repeated targets no longer incorrectly stop
>   cleanup. Directory deletion still requires `-r`; real failures return a nonzero exit status, and
>   protected directories remain blocked. Dynamic targets still require explicit approval when no
>   sandbox is enabled, unless full permission was explicitly granted.
>
> ## 0.6.7 · 2026-10-10
>
> ### Added
>
> * Set `MCODE_BROWSER_USE_SWIFTSHADER=true` to enable software WebGL rendering in the
>   TUI browser on virtual machines without a usable GPU. Browser Use must also be enabled.
>   This opt-in mode is intended for trusted local page testing; CPU rendering is slower
>   and does not measure hardware-accelerated game performance.
>
> ## 0.6.6 · 2026-10-10
>
> ### Added
>
> * `config.yaml` has a new `requestMedia` block, read on every use so changes need no restart.
>   `requestMedia.image.max_width`, `max_height` and `max_base64_bytes` set the size every image
>   entering the conversation is encoded to, for both tool results and user attachments (defaults
>   2000 px, 2000 px and 4.5 MiB; the byte limit is capped at 5 MiB). `requestMedia.recoveryDivisor`
>   (default `2`) sets how much of the images a rejected request keeps when it is resent. Invalid
>   values fall back to the defaults field by field.
>
> ### Improved
>
> * When a provider rejects a request because it carries too many images or too many bytes (HTTP 413,
>   `request_too_large`, "Request Entity Too Large", "too many images", per-image size limits), the
>   turn now drops the older images and resends once instead of failing every later request the same
>   way. The newest image is always kept. Tool result images dropped this way are saved to the
>   Session's `reports/tool-outputs/` folder and replaced with a note giving the path, so `read` can
>   load them again.
> * Images in each request are kept within a budget: 20 images for MiniMax M3 models and 100 for other
>   models unless the model sets `max_images_per_request`, and two thirds of the request body budget in
>   bytes. The request body budget defaults by endpoint (28 MiB for the official Messages API host,
>   26 MiB for Google Cloud, 64 MiB for `api.openai.com`, 18 MiB for other gateways) unless the model
>   sets `max_request_body_bytes`.
> * MCP tool images, Computer Use screenshots and pasted or `@path` images are encoded like Read tool
>   images. A shrunk image is followed by a note with its original size and the coordinate scale.
>   Computer Use sessions no longer keep only the latest 2 screenshots per step.
> * Compaction summaries no longer send images to the summary model; each image is described by its
>   saved path. After a compaction, the summary names the Session's `snapshots/` and
>   `reports/tool-outputs/` folders so earlier files can be found.
>
> ### Fixed
>
> * A stdio MCP server returning a message over 10 MiB, such as a full-size image, no longer closes
>   the connection with `Connection closed`; the limit is now 64 MiB.
> * A 413 with a JSON body from a BYOK provider now recovers: the error keeps its HTTP status, so the
>   image recovery above applies instead of the request failing.
> * `requestMedia.image` is now the only resize applied to Read tool images, attached images and
>   browser screenshots. Limits above 1920 or 2000 px take effect, an image within the limits is sent
>   unchanged, and a scaled-down image, attachments included, carries one note on its original size
>   instead of two. Attached images no longer share a 512 KiB budget per message, so one 1900×1000
>   image among several is no longer halved. A screenshot taken after a browser action stays within
>   1280 px and 1 MiB, or the configured limits when smaller.
> * Rejections for image dimensions, and errors that report a 413 inside another status, are no longer
>   retried as transient failures; the image recovery above runs on the first rejection.
> * When images just returned by tools push the context over the automatic compaction threshold, the
>   older tool result images are saved to `reports/tool-outputs/` and replaced with their path, keeping
>   the newest, instead of summarizing the whole conversation. The summary dropped those images, and
>   the model went on to describe images it no longer had.
> * A Bash `rm -f` that is moved to the trash keeps `-f`, so a missing path in
>   `cd project && rm -rf missing && mkdir -p output` no longer fails and stops the commands after
>   `&&`. A redirect such as `2>&1`, even after `--`, is no longer treated as a file to delete.
> * Long-thinking models behind a gateway that holds the response until generation finishes no longer
>   fail after about 5 minutes 15 seconds with `LLM request timed out`. SSE heartbeats from such a
>   gateway are not model events, so the stream idle bound used to cut the request and its single
>   retry. The stream idle default is now 60 minutes; the first-response bound stays 300 seconds, and
>   a connection that stops sending any bytes is still closed after 300 seconds.
>   `MCODE_LLM_STREAM_IDLE_TIMEOUT_MS` still overrides it.
>
> ## 0.6.5 · 2026-10-08
>
> ### Added
>
> * The TUI and embedded CLI now honor the per-Session subagent concurrency limit from
>   `config.yaml`, the same setting Desktop already used. The default stays `4`, and only a positive
>   safe integer takes effect. New `task` and activating `task_append` calls are admitted immediately:
>   when the limit is reached they return `SUBAGENT_CONCURRENCY_LIMIT` instead of queueing and
>   reporting Started first. Changing the value takes effect after restarting the Runtime. When a TUI
>   and Desktop share one data directory, both count occupancy from the same parent-child records, so
>   each process sees the same usage.
>
> ### Fixed
>
> * The output-speed readout no longer spikes at the start of a turn. Output buffered upstream and
>   released in one burst is now excluded, so a burst arriving within the first tenth of the request
>   no longer reports a rate far above what the model actually produced.
>
> ## 0.6.4 · 2026-10-08
>
> ### Added
>
> * Start a new Session in lightweight conversation mode with `--mode lightweight`. It sends a small
>   conversational system prompt and no tool schemas, and omits workspace instructions, Skills, memory
>   blocks, and MCP schemas, so it cannot inspect or change local files. The mode is fixed when a root
>   Session is created and cannot be combined with `--session` or `--continue`; child Agents,
>   `/compact`, ACP, and Desktop Sessions stay on the standard context. Reopening a lightweight
>   Session keeps its mode and shows `Lightweight` in the status line.
> * Each model request attempt now has a first-response bound and a stream idle bound, both 300
>   seconds by default. A request that passes a bound is aborted and reported as a retryable timeout,
>   so the normal model-request retry runs instead of waiting out the 20-minute overall request
>   limit; once visible output has started, the turn fails instead of retrying. Override the bounds
>   with `MCODE_LLM_FIRST_EVENT_TIMEOUT_MS` and `MCODE_LLM_STREAM_IDLE_TIMEOUT_MS`, where `0` disables
>   a bound.
>
> ### Improved
>
> * A single model request carries at most 20 images by default. Older images in the request are
>   replaced with a text note while the stored history keeps every image, and a provider that allows
>   fewer images per request can set `max_images_per_request` on the model. `/compact` falls back to
>   a candidate without attachments when the provider rejects an image limit.
> * Deterministic provider rejections, such as an image limit or an HTTP 400 `invalid_request_error`,
>   are now reported immediately instead of being retried.
>
> ### Fixed
>
> * Scrolling back through a long conversation no longer snaps the viewport back to the top of the
>   session when output changes already-scrolled text or collapses a region while you have not typed
>   anything. The rebuild is deferred to your next keystroke, so the screen holds your position;
>   readers following the tail still stay at the bottom.
> * Clearing or pausing a Goal while a response is still running now says that the current response
>   keeps running and to press Esc to interrupt it, instead of implying the turn already stopped.
> * `/retry` is only offered when the Session is idle. A response that is still running has not failed
>   yet, so the command points at stopping it instead of reporting that there is nothing to retry.
> * `cron once --after` accepts `w` (weeks) alongside the existing duration units.
>
> ## 0.6.3 · 2026-10-05
>
> ### Added
>
> * Customize the main Agent's system prompt at startup with `--system-prompt` or
>   `--system-prompt-file`, or extend it with `--append-system-prompt` or
>   `--append-system-prompt-file`. Available in the interactive TUI, `exec`, `exec review`, and ACP.
> * Replacement and appended prompts can be combined. They apply only to the current process,
>   preserve runtime rules and project instructions, and do not affect Task child Agents.
>
> ## 0.6.2 · 2026-10-02
>
> ### Fixed
>
> * In a `/btw` side session, pressing Esc on an empty Composer no longer suggests editing the latest
>   message; `/edit` is unavailable there.
> * Switching between a side session and the main conversation no longer resets the main run's
>   Running/Loading timer to zero.
>
> ## 0.6.1 · 2026-10-01
>
> ### Added
>
> * `/doctor` and `/feedback` now work inside a `/btw` side session, so you can diagnose or report a
>   failed side response without leaving it.
>
> ## 0.6.0 · 2026-10-01
>
> ### Added
>
> * `/retry` now works inside a `/btw` side session. When a side-session model request fails and can
>   be retried, run `/retry` there to resend the side session's last message without switching back
>   to the main conversation.
>
> ### Improved
>
> * The official default model is now `MiniMax-M3.1-Flash-Preview` when no model has been selected.
> * When a Goal is marked complete, the agent now ends with one final reply that summarizes what was
>   done and where the deliverables are, instead of stopping right after the status update.
> * Safety refusals from the model provider are no longer retried, including on BYOK. The original
>   error is shown and identified as a refusal from the model provider.
> * TLS record verification errors during a model request now trigger the automatic retry like
>   other transient network failures.
>
> ### Fixed
>
> * In regular mode, the screen no longer jumps back to the opening logo and replays the whole
>   conversation while a run is in progress.
> * The `tok/s` speed is no longer inflated when the provider hides thinking text; generation time
>   now starts when thinking starts.
> * Fixed repeated failures after context compaction during an automatic continuation.
> * Fixed sessions that could pause unexpectedly after continuing from a questionnaire answer.
>
> ## 0.5.10 · 2026-09-30
>
> ### Fixed
>
> * Your own messages now appear exactly as typed in the conversation, pending instructions, and the
>   transcript viewer. Text such as `__pycache__`, `*`, and a leading `>` is no longer reformatted as
>   Markdown, and trailing blank lines no longer add empty rows.
> * The TUI no longer stays stuck showing a run as in progress after Runtime has already finished it.
>   Enter now sends a new message instead of steering the finished run, and queued messages are no
>   longer held back.
>
> ***
>
> ## 0.5.9 · 2026-09-29
>
> ### Added
>
> * The build-mode status line now reports `background=N`, the number of active background tasks in
>   the current root session. Bash still owned by its foreground tool call is not counted, and the
>   count holds at `1` after a turn settles until a fresh task list arrives, so a command that has
>   just moved to the background is not reported as `0`.
>
> ### Improved
>
> * BYOK requests now apply byte limits to large media and accumulated history context, reducing
>   failures caused by oversized requests.
> * Long conversations load their file list and history navigation with less data, making browsing
>   them faster.
>
> ### Fixed
>
> * Editing and rewinding a message now works after an interrupt that left only a background
>   reminder behind.
> * Terminal errors from a failed run are cleared when the next run starts, so a successful retry no
>   longer shows the earlier error again.
>
> ***
>
> ## 0.5.8 · 2026-09-28
>
> ### Improved
>
> * Plugin Hook messages appear in the active conversation and restored history, making Hook results
>   visible without adding them to model context.
>
> ### Fixed
>
> * Stopping a session also stops its background tasks and prevents their completion notifications
>   from restarting the conversation. Switching sessions and `/clear` continue to preserve background tasks.
> * Restoring a session clears terminal scrollback left by the previous process before replaying
>   history, avoiding duplicate content. Normal startup preserves shell history.
> * Improved output queuing on slow terminals and waits for pending output before exiting, suspending,
>   or opening an external editor.
>
> ***
>
> ## 0.5.7 · 2026-09-28
>
> ### Added
>
> * Custom provider setup can import models from `/models` with the API key entered during setup.
>   Search and select a model, then save the imported models after a successful connection test;
>   retry discovery or enter a model ID manually when needed.
> * Added M3.1-Flash-Preview to the built-in fallback model catalog.
>
> ### Fixed
>
> * Bash tool descriptions are displayed as plain text instead of receiving shell command syntax
>   highlighting; actual commands retain syntax highlighting.
>
> ***
>
> ## 0.5.6 · 2026-09-27
>
> ### Fixed
>
> * Token speed now uses actual provider output tokens and the generation window, excluding the wait
>   for the first token and tool execution. Streaming text estimates are no longer shown; confirmed
>   speed remains visible while waiting for subsequent requests or tools.
> * History reloads preserve generation timing. Older messages without timing are excluded from
>   speed statistics, and speeds below 10 token/s retain one decimal place.
>
> ***
>
> ## 0.5.5 · 2026-09-25
>
> ### Improved
>
> * Bash commands that automatically move to the background now have a one-hour default and maximum
>   total timeout. Explicit background tasks also default to one hour when no timeout is specified.
>   Foreground calls may return a task ID after 60 seconds without resetting the command timer.
>
> * Reduced the dependencies loaded at startup to keep the startup bundle smaller.
>
> * Improved automatic context compaction reliability: large-context models reserve room for replies
>   and start compacting earlier, and adaptive-thinking models at high reasoning effort no longer fail
>   repeatedly when reasoning consumes the output budget.
>
> ***
>
> ## 0.5.4 · 2026-09-24
>
> ### Added
>
> * Press `Ctrl+S` in `/model` to add or remove a favorite. Favorites appear in a separate group,
>   retain their insertion order, and persist across sessions.
>
> ### Improved
>
> * Bash tools describe the selected shell and the current turn's background capabilities. Managed
>   foreground commands wait up to 60 seconds before returning a task ID, with one command deadline
>   covering foreground and background execution.
> * Large Bash results preserve the beginning and end of the output, report process outcomes and
>   output persistence separately, and keep task receipts bounded.
>
> ### Fixed
>
> * Proxy routing remains active after loading tools that use different Undici versions, and updates
>   follow the same proxy settings as the TUI.
> * Scrolling back through chat remains detached from the latest output when the viewport grows or
>   content shrinks. Closing the permission picker restores table rendering correctly.
> * Goal tool calls outside a bound Goal turn return a recoverable error without ending the user turn.
> * Windows managed updates validate the installed package through its Node entry point, including
>   installation paths containing spaces and shell metacharacters.
>
> ***
>
> ## 0.5.3 · 2026-09-23
>
> ### Added
>
> * Type `@` to select an installed Plugin. Its source identity is preserved when sending, queueing,
>   restoring drafts, and editing history, so plugins with the same name cannot replace one another.
> * Custom Provider credentials support whole-value `${NAME}` environment variable references. The
>   configuration stores only the reference, and missing variables produce a clear error.
> * Provider presets now include OpenRouter and the MiniMax provider family.
>
> ### Improved
>
> * `/theme` uses the left and right arrow keys to select light, automatic, or dark appearance. Custom
>   theme watching reconciles once at startup to catch edits that could otherwise be missed.
> * Saving model and Provider configuration preserves YAML comments.
> * External Skill directories support symbolic links to other locations and watch linked directories
>   for additions and changes.
>
> ### Fixed
>
> * Pressing `Esc` before the model has produced an answer or used a tool restores the submitted
>   message to the composer, preserving attachments and text entered while stopping.
> * Closing autocomplete, history search, settings, or multiline input restores the released chat
>   area correctly. Sending a message resumes following the latest output.
> * Editing or rewinding history clears todos from discarded turns and stale duration indicators.
>   Entering the complete `/rewind` command while editing still runs the local command.
> * Large-file edit previews now bound diff size and computation time. Omitted previews show a clear
>   notice instead of incorrectly reporting no changes.
> * Fixed overly small context-compaction budgets. Failed automatic compaction keeps the original
>   history and lets the model service decide whether the request fits. Compaction requests retry
>   once when the model service returns an error.
>
> ***
>
> ## 0.5.2 · 2026-09-22
>
> ### Added
>
> * `/theme` opens a theme panel with live preview. Pick from the built-in `minimax`, `midnight`,
>   `graphite`, and `aurora` themes, or write your own theme file under `tui/themes/*.json`. Each theme
>   provides both a dark and a light palette, and the appearance follows your terminal's background
>   until you lock it to light or dark.
> * Custom theme files support partial overrides, color aliases, syntax palettes, and hot reload, so
>   editing a theme you are already using takes effect without restarting MCode.
> * The theme choice is stored in `tui/tui-settings.json` alongside `tuiMode` and can also be set as
>   `<theme-id>/light` or `<theme-id>/dark` to pin one appearance. An unrecognized value falls back to
>   the default theme instead of blocking startup.
> * When the `build-mode` status line is enabled, `session` and `turn` now report the original Runtime
>   IDs, so sessions and turns can be correlated directly. `request` remains a 6-character opaque token.
> * In sessions that can read background task output, `task` now runs in the background by default and
>   reports progress through the task output tools.
> * `session send` now returns as soon as the message is accepted. A busy target Session queues the
>   message or steers the running turn based on your sending preference; only `sync: true` waits for
>   the target to finish. Use `force_steer` to always steer a running turn.
>
> ### Improved
>
> * Subagents report progress as they hit results, change direction, or hit blockers, and separate
>   read-only investigation, code review, acceptance, and implementation more clearly.
> * Turning off data contribution now takes effect without restarting MCode, and turning it back on
>   applies on the next run.
> * A failed optional Provider preset sync no longer blocks startup as long as the existing
>   configuration stays intact.
> * Long conversations stay responsive by reusing verified history and avoiding repeated token
>   estimation.
>
> ### Fixed
>
> * Fixed the transcript jumping back to the start of a conversation when a long turn ended after you
>   had scrolled up. Previously visible content now stays in place and the composer remains at the
>   bottom.
> * Fixed failed commands being reported as successful when Bash ran through the Windows PowerShell
>   wrapper; the native exit code is now preserved.
> * Attachment paths are resolved automatically in WSL, so Windows drive letters, UNC paths, and
>   `file://` URLs can be attached directly.
> * A finished or terminated Goal no longer offers a meaningless continuation.
> * Repeatedly polling the same background task now raises a stop-and-wait reminder instead of
>   spinning silently.
> * Rewriting private configuration files on Windows no longer interrupts startup.
> * Code review, audit, and acceptance requests are routed to Verifier instead of Explore.
> * Product usage Skills no longer trigger for ordinary development work in the product source repo.
> * Skills bound to the primary Agent alias are discovered and invoked correctly again.
> * Custom Providers that only expose limited reasoning levels now start from a supported default.
> * Fixed style-only redraws leaving a stale composer, status bar, or duplicated body text behind in
>   Apple Terminal. Visible-region repaints now erase in place instead of scrolling old lines into the
>   terminal's native scrollback.
>
> ***
>
> ## 0.5.1 · 2026-09-21
>
> ### Improved
>
> * Reduced repeated history processing and token estimation in long conversations.
> * Provider setup now displays the Base URL and supports editing it with `ctrl+e` before testing.
>   Failed connection tests clearly indicate that changes were not saved.
>
> ### Fixed
>
> * Fixed `/btw` side conversations failing to open while tools are running.
> * Fixed multiline text pasted by terminals without bracketed-paste framing being submitted line by line.
> * Kept the input method candidate window anchored to the composer during redraws and prevented
>   stale history rows after content changes.
> * Local sessions using custom providers or API keys no longer require a managed login for title handling.
>
> ***
>
> ## 0.5.0 · 2026-09-20
>
> ### Added
>
> * Interactive sessions support `mcode -m <provider/model>` to select a model for that session.
> * Provider setup supports explicit context and output limits, image input capability, and testing
>   before saving with `--use`.
> * ACP clients can discover enabled Skills for the attached session's Agent and workspace alongside
>   native slash commands.
> * Fullscreen Transcript supports clicking and dragging the scrollbar. An optional `context-meter`
>   status line item shows remaining context capacity.
>
> ### Improved
>
> * Reduced repeated history processing and token estimation during long conversations.
>
> ### Fixed
>
> * Preserved terminal scrollback during redraws and kept collapsed thinking summaries and the
>   composer visible when content shrinks.
> * Settings updates now reject malformed configuration files without overwriting their contents.
> * Invalid attachment markup is removed from assistant messages even when no valid attachment remains.
>
> ***
>
> ## 0.4.12 · 2026-09-18
>
> ### Improved
>
> * The default status line shows context capacity before usage is available, then switches to the
>   remaining percentage as usage updates, avoiding duplicate context indicators.
>
> ### Fixed
>
> * Terminal scrollback is preserved when session status updates trigger a redraw, preventing the
>   history from being cleared or Windows Terminal from jumping to the beginning.
>
> ***
>
> ## 0.4.11 · 2026-09-17
>
> ### Fixed
>
> * Pasted image paths on macOS and Linux now support escaped spaces, including long filenames and
>   filenames containing both backslashes and spaces.
> * The top login status now refreshes immediately after signing in or out.
>
> ***
>
> ## 0.4.10 · 2026-09-17
>
> ### Improved
>
> * The default status line shows the current context capacity, such as `Context 1M` or `Context 512K`.
>   Users with a custom status line can enable `context-window` in `/statusline`.
>
> ### Fixed
>
> * New sessions and default-model updates now preserve the selected context capacity.
> * Messages submitted during context compaction now enter the waiting queue instead of failing to send.
> * Completed Shell command results no longer reappear in subsequent conversation turns.
>
> ***
>
> ## 0.4.9 · 2026-09-16
>
> ### Added
>
> * `mcode exec` and `mcode exec review` support `--effort` to choose reasoning effort for a single run.
>   Unsupported levels fail before execution, and the override does not change the session's saved effort.
>
> ### Fixed
>
> * Fixed saving and restoring the default reasoning effort, so new sessions and submitted requests use
>   the same level shown in the model picker and status line.
> * Model selection now respects configured effort defaults and fixed levels while preserving the
>   Thinking Off setting.
>
> ***
>
> ## 0.4.8 · 2026-09-16
>
> ### Added
>
> * Explore subagents can run foreground Bash commands to inspect code and Git state, with a
>   read-only filesystem policy when sandboxing is available.
>
> ### Improved
>
> * Improved content review handling with guided response regeneration and fixed replies when
>   applicable, while retracting blocked drafts.
> * Improved responsiveness when previewing very long thinking output, while keeping the full text
>   available in expanded details.
> * Unified elapsed time in the running status, turn summary, and Goal display using `s`, `min`, and
>   `h`, retaining seconds for runs longer than an hour.
>
> ### Fixed
>
> * Restored the thinking toggle for capable custom provider models without changing their existing
>   effective thinking defaults.
> * Fixed startup failures when custom agents conflict with built-in agent names, preserving custom
>   configuration during migration.
> * Improved cancellation of streaming responses from compatible providers so interrupted reads can finish
>   promptly.
> * Restored editable image labels when editing a previous message with double Esc or `/edit`.
>   Images can be removed, restored with undo, previewed when a local file is available, and resent.
> * Fixed attachment validation errors when sending images or files during an active run, and
>   prevented accepted attachments from being lost when temporary draft files are cleaned up.
>
> ***
>
> ## 0.4.7 · 2026-09-15
>
> ### Added
>
> * Choose terminal, coding, or general work instructions for non-interactive runs with
>   `mcode exec --prompt-mode tui|coding|work`; terminal mode remains the default.
>
> ### Improved
>
> * New custom provider models enable switchable thinking by default when supported. Existing model
>   settings and explicit thinking choices are preserved.
> * Discover models from compatible gateways that expose an OpenAI-style model list. Connection tests
>   now use the model's configured output limit.
>
> ### Fixed
>
> * Improved MCP compatibility for server and tool names, isolated connections across sessions, and
>   prevented connection tests from continuing tool discovery after a timeout.
> * Fixed background Shell results being lost in subtasks and cleaned up remaining background work
>   when a subtask ends.
> * Prevented retries from replaying custom provider responses after visible output has begun.
> * Preserved messages sent during an active run when the run ends abnormally, keeping conversation
>   history consistent.
>
> ***
>
> ## 0.4.6 · 2026-09-14
>
> ### Improved
>
> * Preview pasted images above the input, including format, dimensions, file size, and filename. Move
>   the cursor back to an image label to view it again. Terminals without image support still show
>   image details.
> * Press Esc to dismiss an image preview; Enter continues to send. Preview failures do not prevent
>   sending the original image.
>
> ### Fixed
>
> * Removed extra per-message arrows and command highlights in terminals such as iTerm2, and avoided
>   terminal markers interfering with cursor positioning during redraws.
>
> ***
>
> ## 0.4.5 · 2026-09-14
>
> ### Improved
>
> * Web search now uses a built-in tool without waiting for a separate search MCP service to start.
>   User-configured MCP servers continue to work as before.
> * Removed the search service component that is no longer needed in the installation package.
>
> ***
>
> ## 0.4.3 · 2026-09-13
>
> ### Improved
>
> * Configure model-level `compat` in `config.yaml` for custom providers to declare upstream message
>   roles, token parameters, and thinking formats when using a gateway. Explicit configuration is
>   required for these overrides to take effect.
>
> ### Fixed
>
> * Removed the duplicate, truncated original title from the session rename panel. The input retains
>   the complete title and scrolls as you move the cursor to edit it.
>
> ***
>
> ## 0.4.2 · 2026-09-11
>
> ### Added
>
> * Automatically load project MCP servers from `.mcp.json` in the session's main working directory,
>   with configuration sources and connection status visible in `/mcp`.
> * Switch supported model context sizes, including M3 512K / 1M, with Tab / Shift+Tab in `/model`;
>   save the selection for the current session and future use.
> * Where OpenAI Codex login is available, choose browser or device code login, with cancellation and
>   retry for expired codes.
>
> ### Improved
>
> * Refresh a third-party connection's model list in `/provider` with `r`, and edit its API Key, Base
>   URL, models, or alias with `e`.
> * Reuse an existing provider connection when adding models without entering the API Key again; add
>   another account explicitly when needed.
>
> ### Fixed
>
> * Fixed mismatched tool arguments when multiple OpenAI Responses tool calls stream concurrently.
> * The side-conversation shortcut now clearly warns when no side conversation exists and directs you
>   to run `/btw` first.
>
> ***
>
> ## 0.4.1 · 2026-09-11
>
> ### Improved
>
> * Switching models in an existing conversation warns that prompt cache reuse may be lost and
>   additional costs may apply.
> * Goal displays its current wait reason, including result verification.
> * Goal pauses after three consecutive rounds without tool calls to prevent continued idle execution.
>
> ### Fixed
>
> * Restored the terminal-specific system prompt, with capability instructions following the enabled
>   features.
> * Fixed Goal continuation after user intervention and late usage settlement, and allowed queued user
>   messages to proceed while a Goal waits on dependencies.
> * Shortcut hints follow custom keybindings, including aliases and disabled bindings.
> * Background task details show the full command and error, wrapping long and multiline content.
>
> ***
>
> ## 0.4.0 · 2026-09-11
>
> ### Added
>
> * Review local changes with `/review` or `mcode exec review`, with findings linked to file locations.
> * Run Shell commands with `!`, keep results local with `!!`, and use Tab to complete commands and paths.
> * Customize the status line interactively with `/statusline`, apply changes immediately, and display output from a custom command.
>
> ### Improved
>
> * Slash commands support argument hints and continued completion; command panels use consistent titles, borders, and action bars.
> * Headless tasks provide structured output validation and clearer progress and failure diagnostics.
>
> ### Fixed
>
> * Improved recovery when context compaction encounters oversized input, and preserved history consistency when forking conversations.
> * Diagnostic reports retain available files when part of the collection fails.
>
> ***
>
> ## 0.3.11 · 2026-09-09
>
> ### Fixed
>
> * Fixed long-running tasks stopping with a 401 error after repeated sign-in credential renewals.
>
> ***
>
> ## 0.3.10 · 2026-09-08
>
> ### Improved
>
> * Selected options use consistent blue highlighting across TUI menus and pickers.
> * Command descriptions consistently use English across the command menu.
>
> ***
>
> ## 0.3.9 · 2026-09-07
>
> ### Fixed
>
> * `/btw` and `/side` sessions now follow the parent session permission mode without an extra
>   confirmation step. Full access needs no additional approval; other modes retain their normal checks.
> * Draft recovery cleanup skips missing files, preventing repeated no-op deletions from exhausting
>   the safety budget and disrupting later operations.
>
> ***
>
> ## 0.3.8 · 2026-09-07
>
> ### Improved
>
> * `/status` now shows the running version, account and plan, instruction file sources,
>   Default/Plan mode transitions, and remaining 5-hour and weekly quotas with reset countdowns.
> * The compact status panel wraps long paths and keeps local configuration visible while account
>   details load or when the account request fails.
> * `/logout` and `mcode logout` print a complete browser sign-out link and open the page for the
>   current account region and environment. On remote or headless machines, copy the link to your
>   browser; command completion does not wait for the browser or page result.
>
> ### Fixed
>
> * Fixed authentication when uploading automatic error reports from a signed-in account.
>
> ***
>
> ## 0.3.7 · 2026-09-07
>
> ### Improved
>
> * Long sessions search and render more smoothly, with cached search indexes and stable Markdown,
>   fewer history replays during terminal resizing, and clearer tool retry summaries.
> * The default status line warns when remaining context reaches 25% or less. Explicitly configuring
>   `context-remaining` keeps valid usage visible; narrow terminals prioritize essential status.
> * Terminal notifications support focus-aware policies and configurable delivery methods, with improved
>   compatibility for cmux. Composer keyboard hints follow the current platform.
>
> ### Fixed
>
> * Improved shared login recovery when switching accounts, cancelling login, or starting offline,
>   including concurrent credential renewal and delayed logout synchronization.
> * Installation and repair guidance now preserves the selected package, version, and registry and
>   explains how to restore native SQLite dependencies when npm 12 blocks installation scripts.
>
> ***
>
> ## 0.3.6 · 2026-09-07
>
> ### Fixed
>
> * When MCode shares its data directory with MiniMax Desktop, official model endpoints are now
>   resolved in memory for the current environment: reading configuration or first-run
>   initialization no longer writes new official endpoints into the shared config file, so older
>   Desktop versions keep working alongside the TUI. Custom (BYOK) endpoints behave as before.
> * Legacy model recovery now also covers numbered model aliases and retired default models, and
>   applies consistently to the model list, Goal model checks, and login checks: selections
>   pointing at the legacy official gateway resolve to the same-name official model, then the
>   configured default model, then the current official default. Shared default models, session
>   model references, and migration records are preserved; only explicit user selections are
>   written back to configuration.
> * Installing or updating with npm 12 no longer breaks the native SQLite module: install and
>   update authorize the MCode and `better-sqlite3` lifecycle scripts and keep optional native
>   dependencies. When native SQLite fails to load, startup prints a repair command matching the
>   install registry, and early startup errors are reported instead of failing silently.
>
> ***
>
> ## 0.3.5 · 2026-09-07
>
> ### Fixed
>
> * Legacy model repair now also covers resuming sessions and queued messages, not just startup:
>   selections from the legacy custom provider switch to the same model on the official MiniMax
>   provider, or to the official default model when the same model is unavailable, and the repair
>   is saved to the session or default configuration. The model list no longer shows legacy
>   entries.
> * After a response fails or is stopped, queued messages that have not run yet are kept and shown
>   as paused. Run `/queue` and press `c` to continue from the front of the queue; pending
>   messages can also be edited, restored, or deleted. Sending a new message while paused offers
>   to send it first and then continue the original queue, or to clear pending messages first;
>   cancelling keeps your draft. Reopening the session shows the paused queue and waits for you to
>   continue.
> * In-TUI updates now run npm with MCode's own Node runtime and validate the new version's native
>   modules with that exact runtime before activation, fixing startup failures after updating on
>   machines whose system Node version differs. If validation fails, the previous version stays
>   active.
> * The macOS/Linux installer resolves the selected Node to its real path for install, launcher,
>   and receipt, and re-checks native modules with that runtime on reruns. Broken same-version
>   installations now enter a repair install automatically instead of being reported as healthy.
>
> ***
>
> ## 0.3.4 · 2026-09-06
>
> ### Improved
>
> * On startup, when the selected model comes from the legacy custom provider, the TUI
>   automatically switches to the same model on the official MiniMax provider.
>
> ### Fixed
>
> * `/login` and `/logout` are always available. `/login` refreshes credentials with the server
>   even when already signed in and keeps you signed in if a transient refresh fails; `/logout`
>   safely does nothing when already signed out.
> * When the server permanently rejects saved credentials, the TUI clears them and falls back to
>   device authorization instead of looping on `/login` errors. Temporary or configuration errors
>   no longer discard valid credentials.
> * Service or resource failures now report the actual failure instead of asking you to sign in
>   again; sign-in prompts appear only when signing in is really required.
> * Domestic accounts sign in through the updated authentication endpoint.
> * Draft recovery failures no longer interfere with typing or other user actions.
> * Duplicate session history manifests are recovered automatically so session history keeps
>   loading.
>
> ***
>
> ## 0.3.3 · 2026-09-05
>
> ### Improved
>
> * Side conversation footers now name the view that the switch shortcut opens. Terminal.app on
>   macOS displays the supported `Ctrl+-` shortcut for switching between main and side views.
>
> ### Fixed
>
> * Signing in and out now synchronizes the running session's credentials immediately, including
>   repeated sign-out requests, instead of waiting for background credential notifications.
> * Content review can recover from an expired credential and retry once with a new credential.
>   If recovery fails, the request remains blocked and prompts you to sign in again.
>
> ***
>
> ## 0.3.2 · 2026-09-04
>
> ### Added
>
> * Added `/btw [question]` and `/side [question]` to ask follow-up questions in a temporary side
>   conversation while the main task keeps running. Use `Ctrl+/` to switch views, `/parent` to return
>   to the main view, or `Ctrl+C` in an empty side Composer to discard the side conversation.
> * Side conversations inherit the main conversation's committed context and show its current task
>   status. Tools that can modify data require explicit confirmation in every permission mode.
> * Internal packages support a global `--env test|staging|prod` option for the current launch, with
>   `pre` as an alias for `staging`. The selection survives login and update restarts without changing
>   saved configuration or the package's update channel. Public packages do not expose this option.
>
> ### Improved
>
> * Markdown headings, inline code, and links have clearer visual distinctions, with more readable
>   syntax highlighting in terminals limited to 16 colors.
>
> ### Fixed
>
> * Fixed input-method candidate window positioning in side conversations.
> * Queue hints now follow custom keyboard shortcuts, including multiple or unbound shortcuts.
> * Markdown links preserve nested formatting and restore the surrounding text style correctly.
> * PR and MR links are now associated with the Session's actual workspace, avoiding links from
>   another checkout.
>
> ***
>
> ## 0.3.1 · 2026-09-04
>
> ### Added
>
> * TUI and Desktop now use the Shared OAuth Core for the same account session; Runtime and embedded
>   `mcode-tools` consume short-lived access-token leases without reading refresh credentials.
> * Managed `mcode-tools` packaging validates its version lock, package identity, lease protocol, and
>   CLI SHA-256 before enabling the launcher, and remains fail-closed when validation fails.
> * Added a unified `/tasks` center for Agent Team and Runtime background work, with a compact
>   severity-aware summary above the Composer and drill-down into child Session transcripts.
> * Added an opt-in machine-readable `[V]` status line and terminal result records for automation. The
>   regular status line can also show the GitHub PR or GitLab MR for the current branch.
> * Built-in Subagents can retain an explicitly enabled Web Search capability across Runtime startup
>   and recovery.
>
> ### Improved
>
> * Internal test and staging builds accept an explicit global `--lane <name>` for OAuth integration
>   testing. Production builds reject the option, and MCode does not infer a lane from environment
>   variables.
> * The Composer now identifies Prompt, Command, and Skill input before submission, shows a localized
>   empty-state hint, and treats text following no-argument slash commands as a regular prompt.
> * Provider setup offers broader models.dev search, clearer model browsing, and safer API-key edits.
> * Queue and Steer presentation now stays aligned with the active Turn through pauses, cancellation,
>   recovery, and follow-up delivery.
> * Model retries, Goal completion, and compaction report clearer progress and actual Provider token
>   usage. Plan Review content remains scrollable in the Transcript.
> * Installing MCode now exposes the managed `mcode-tools` command without requiring a TUI startup and
>   keeps package-owned launchers clean across updates.
>
> ### Fixed
>
> * Invalid grep regular expressions now return a structured, actionable Search failure instead of
>   exposing ripgrep's raw parser error, including guidance for literal matching.
> * Editing a Custom Provider invalidates stale connection-test status, so changed URLs, credentials,
>   headers, and API formats are re-evaluated before their status is shown.
> * Fixed Plugin Manager search results ignoring the Space toggle while preserving literal search
>   spaces through `Shift+Space`.
> * Fixed paused queues rejecting follow-up input, failed Steer cleanup overriding an already-started
>   Turn, and pending Steer messages appearing at the wrong time.
> * Fixed `/compact` autocomplete occasionally disappearing after Session creation, hidden model retry
>   progress, and incomplete Goal completion or security-review guidance.
> * Fixed new installs exposing the package-private Node runtime on `PATH` and tightened Windows
>   delete command checks when shell redirection is present.
>
> ***
>
> ## 0.2.7 · 2026-08-28
>
> ### Improvements
>
> * Installer-managed updates now publish a complete versioned release and atomically switch new Sessions to it, so running Sessions can continue on the previous version without blocking activation. Update output also shows each stage and a heartbeat while the package manager is still working.
> * While a response is running, `Alt+Enter` queues a follow-up and `Tab` remains dedicated to Composer completion; `Enter` continues to steer the active Turn.
> * Welcome highlights and `/changelog` now select the packaged English or Simplified Chinese changelog from the system locale, with a deterministic English fallback.
> * TUI Sessions now use a dedicated terminal prompt profile and no longer load Desktop `user.md` profile content, keeping terminal behavior isolated from Desktop-only instructions.
>
> ### Fixes
>
> * Regular and Fullscreen rendering now preserve native scrollback and scroll positions when transient rows collapse, history is remeasured, or interaction chrome changes, avoiding cleared history, large blank gaps, replayed lines, and duplicate footer frames.
> * Permission and Questionnaire panels remain fully visible above Goal and background-task rows, and large expanded Transcript histories only format the visible viewport plus overscan.
> * User prompts keep their full-width highlight, compact first-message spacing, and terminal semantic markers without shifting the first rendered row.
>
> ***
>
> ## 0.2.6 · 2026-08-27
>
> ### Improvements
>
> * Bash approval prompts and transcripts now extract and highlight the actual command instead of rendering JSON wrappers and escaped characters as shell scripts.
> * The `/checkin` hint now appears in the startup Tips rotation instead of the version highlights.
>
> ### Fixes
>
> * Remaining usage credits are now displayed as whole numbers, matching the underlying credit unit.
>
> ***
>
> ## 0.2.5 · 2026-08-27
>
> ### New Features
>
> * `/sessions` is now the Session Center, with workspace or global search, switching, renaming, archiving, and restoration. Filters include `id:`, `path:`, `type:`, `status:`, and `model:`.
> * Added `/history` for browsing the current Session input history, previewing and creating a branch, editing an earlier prompt, rewinding only the conversation, or rewinding both the conversation and files. It remains read-only while a response is running.
> * Welcome randomly shows three highlights from the installed version. Added `/changelog` for viewing the complete packaged history in a read-only panel.
> * Added a task panel above the Composer for live Agent Team and Runtime background-task status without rewriting Transcript history.
> * Added `/checkin` for daily check-ins, streaks, total check-in days, and reward results inside the TUI.
> * `/model` now lists and selects models from third-party Providers and guides users through Provider setup when needed.
>
> ### Improvements
>
> * `/context`, `/usage`, and `/status` now open as closable interaction panels without leaving entries in the Transcript or Session history.
> * The status bar and usage panel can show the current Session cache-read ratio and avoid misleading ratios when the available statistics are incomplete.
> * Queue and Steer status, targets, and recovery feedback are clearer. Queued messages can be selected as Steer targets, and queue ownership remains consistent across Session switches, cancellation, and recovery.
> * While a response is running, commands that create, switch, rename, archive, branch, rewind, edit, or compact Sessions are hidden and rejected. Safe read-only history, Queue, Steer, and Stop actions remain available.
> * Approval prompts and Tool summaries use consistent shell-semantic command highlighting for easier reading of long commands.
> * Coding and Work modes preserve Markdown link labels and targets as clickable links instead of incorrectly rendering them as inline code.
> * Regular-mode streaming updates, theme changes, and Surface switches perform fewer full redraws. Long-Session Inspector formatting is limited to content near the current viewport.
> * Production bundles split startup code and defer nonessential resources, reducing version-query, first-frame, and message-ready latency.
> * Long Sessions consistently compact accumulated ToolResult content while retaining recoverable original output, reducing context usage and repeated trimming.
> * The TUI keeps a bounded, redacted local record of abnormal exits and lifecycle failures and uploads it after sign-in. Collection or upload failures never block startup, shutdown, or normal interaction.
>
> ### Fixes
>
> * Fixed Regular mode replaying the full Transcript during live updates, which could damage native terminal scrollback or make history jump.
> * Fixed duplicate redraws and premature cleanup completion during shutdown, updates, returns from an external editor, and terminal restoration.
> * Fixed terminal or autocomplete subprocess EOF incorrectly terminating the TUI or losing the first stop reason.
> * Fixed Session history actions, queued messages, and background tasks being projected into the wrong context after asynchronous responses, recovery, or Session switches.
> * Fixed built-in Agents without an explicit model failing to inherit the current Session model, and explicit routing for Goal verifiers and other subtasks being overwritten by Agent configuration.
> * Fixed legacy `main` or `mavis` Agent data preventing Runtime startup.
> * Fixed `/fork` offering worktree isolation when the current repository could not safely create it and failing only after selection.
> * Fixed MiniMax Plugin Hooks receiving incorrect Tool names or input shapes, which broke Hook matching and input rewriting.
> * Fixed built-in Matrix tools using the wrong authentication method for managed services.
> * Fixed interrupted, repeated, or failed install/update attempts leaving incomplete versions, with recovery from the transaction record.
>
> ***
>
> ## 0.2.4 · 2026-08-24
>
> ### New Features
>
> * `mcode acp` now expands the Session control plane with Session fork, mode and configuration switching, queue/Steer, Goal, and delegation support, while preserving consistent state ownership across connection rebinding, cancellation, and Permission/Questionnaire interactions.
> * Installed Plugin Skills can now be searched and invoked directly with `/`.
> * Added support for Plugin-compatible lifecycle Hooks, with corresponding Runtime compatibility handling.
> * Goals now support runtime budgets, automatic settlement, and independent verification; Ask waits that continue automatically now show a countdown.
> * `mcode exec` now provides structured events and output for automation scenarios.
> * Press Ctrl+U to resume the most recent Codex Session.
>
> ### Improvements
>
> * Startup now shows a Server loading state and blocks message submission until Runtime is ready; startup animations and feature pages follow the current TUI mode layout correctly.
> * Composer now shows action Tips while idle.
> * Absolute image paths paste as short placeholders; Agent Team subtask rows remain stable as status updates, and progress indicators for long-running Bash and background tasks are clearer.
> * During long Sessions, context compaction now prioritizes trimming tool results that save at least 70% of context, reducing low-value trimming; background-task reminder deduplication and read counts are more stable.
>
> ### Fixes
>
> * Limited retained Tool Transcript content per Tool input/detail. When limits are exceeded, the beginning and end are preserved with the original byte count, preventing large payloads from occupying memory over long periods.
> * Fixed legacy BYOK Provider, Session, and historical Custom Agent configurations interfering with migration or blocking Runtime during TUI startup.
> * Permission Core now has a deterministic policy owner. Command-level denials remain fail-closed; Windows literal delete commands that can be safely reclaimed run against fixed targets, while complex or unverifiable commands continue to be denied.
> * Fixed pending updates being unable to resume in npm prefixes.
> * Fixed Session canonical history paths changing when the local timezone changes, as well as history retention boundary issues during Host failures and Fork.
> * Fixed compaction failures after model context changes and Compact checkpoints losing Subagent state.
>
> ***
>
> ## 0.2.3 · 2026-08-22
>
> ### New Features
>
> * Added `/export [path.md]`, which exports the complete history of the current Session to Markdown. It supports workspace-relative paths, automatic suffixes for conflicting files, credential redaction, 0600 file permissions, and clickable local file links.
> * The model selector now groups models by Provider, supports real-time search across Provider, model name, display name, variant, and `provider/model`, and supports Backspace, Delete, left/right cursor movement, and retaining the full model catalog.
>
> ### Improvements
>
> * `/rename` without arguments opens Session Manager with the current Session preselected. Permission, Plan Review, and Questionnaire interactions now share nested-input focus, cancellation, failure feedback, and recovery paths.
> * Ctrl+C exit confirmation now uses an armed “press again to exit” state. Cleared Drafts can be restored with Ctrl+Z, without a fixed 500 ms window.
> * Improved startup performance by lazy-loading dependencies that are not needed at startup.
> * The MiniMax Code product knowledge Skill is now a top-level route with trusted region context and topic-specific reference loading for account, Agent, extension, and workflow topics.
>
> ### Fixes
>
> * Fixed history finalization after compaction within a Turn continuing to reference a stale identity, which could cause state reconciliation errors in long-running Sessions.
> * Fixed `tool_trim` persistence rewriting the user message and causing the Turn to fail; original user payloads are now preserved.
> * Fixed `mcode update` parsing when npm returns a single-element version array.
> * Fixed inconsistent settlement of run results, Agent Team, and Runtime events when reconnects, duplicates, or out-of-order events arrive.
>
> ***
>
> ## 0.2.2 · 2026-08-21
>
> ### New Features
>
> * Added `/rewind` and `/edit`, which let you select a rollback range from history, preview the changes, edit them, and resubmit. `/fork`, attachments, and Draft recovery now consistently reuse the Runtime Session contract.
>
> ### Improvements
>
> * When multiple MCode Sessions are running, `/update` shows the actual number of blocking processes and waits for old processes to exit safely before activating the update, instead of stopping midway at a fixed timeout.
> * When the context budget is insufficient, Slash Review now switches automatically to a compact Git self-discovery Prompt while preserving review results and the recovery path, making long Sessions less likely to fail because of oversized input.
>
> ### Fixes
>
> * Fixed completed subtasks accumulating additional elapsed time after an Agent Team was restored from a historical Session.
> * Fixed terminal EOF being reported as an abnormal exit, and fixed shared cleanup timeouts leaving later resources open.
> * Fixed an old Turn lease remaining attached to a Session after a process restart and blocking later operations.
>
> ***
>
> ## 0.2.1 · 2026-08-20
>
> ### Improvements
>
> * `/settings` now shows the actual layout differences between Regular and Fullscreen. Arrow keys only move focus; the selected mode is applied after confirmation.
>
> ### Fixes
>
> * Fixed the Fullscreen input box lagging by one frame, which made each keypress appear only after the next key was pressed.
>
> ***
>
> ## 0.2.0 · 2026-08-20
>
> ### New Features
>
> * Rebuilt the terminal rendering and input foundation to unify Regular and Fullscreen behavior across Markdown, Unicode, images, keyboards, mice, search, and window resizing.
> * Permission requests now use complete approval cards that clearly show commands, files, matching rules, and risks, with separate options for one-time approval, session approval, and rejection. The approval stays open until Runtime confirms the result.
> * `/copy` in SSH sessions can write to the local clipboard through the terminal protocol. Task-completion notifications are also deduplicated according to terminal capabilities.
> * Added the `sessionTitle.enabled` setting to disable Runtime requests for Session title generation.
>
> ### Improvements
>
> * Redesigned `/context`, `/usage`, and `/status` to present context composition, Token usage, model, reasoning effort, Compaction, and runtime status through capacity, proportions, and status hierarchy.
> * Runtime now adjusts the output budget and Compact threshold dynamically based on the remaining context. Long sessions no longer compact too early because of the model's full output limit, while preserving safe space for a single-turn response.
> * When a long-running task has unfinished Todo items, the Agent checks progress again on the assistant iteration cadence, reducing the chance of remaining steps being missed.
> * Project-level Skills now appear in TUI Slash Command completion. MCP Servers remain in a starting state during cold start instead of being incorrectly reported as failed after the first status check times out.
> * Fullscreen scrolling, search, selection, and tail-follow are managed by one viewport. Switching between Regular and Fullscreen no longer rebuilds Runtime or loses Sessions, Drafts, attachments, or blocked interactions.
>
> ### Fixes
>
> * Fixed the input box being clipped when Slash Command completion or a feature list was expanded in Fullscreen, and fixed the need to press an extra key before the input recovered after exiting.
> * Fixed Fullscreen AskUser covering recent messages and namespaced AskUser Tool completion states leaking into the Transcript.
> * Fixed the viewport jumping back to the top when Tool details were toggled during streaming. On Windows, image pasting now prefers `Alt+V`, while `Ctrl+Z` provides Editor/Draft undo without conflicting with Windows Terminal zoom.
> * Fixed the Composer failing to accept input after an external editor launched with `Ctrl+G` in PowerShell exited.
> * Fixed Runtime state refreshes in Regular mode interrupting Slash Command candidates, so the first `/` could show no candidates and later input could lag behind the list.
> * Fixed long AskUser, Queue, and Plan viewer panels being clipped in Regular mode, hiding the question, current option, or document content.
> * Unified how Settings, AskUser, and other interactions replace the Composer with Pi's mounted-state semantics, preventing empty-frame flicker, blocked input, and stale content after an interaction ends.
> * Fixed completed background Subagents reusing the previous Query's collapsed state and timing, and fixed `/review` queued-message sources and bubbles failing to reconcile correctly.
> * Fixed an invalid Workspace with accelerated indexing enabled from blocking the current Session from sending messages.
> * Fixed Read-Before-Write path identity mismatches for local Windows file tools, and fixed the installer misidentifying PowerShell's `mcode.ps1` launcher resolution as a failure.
> * Fixed `/update` overwriting files in place inside an npm prefix and locking native modules. Updates now use isolated staging followed by an atomic switch.
>
> ***
>
> ## 0.1.6 · 2026-08-19
>
> ### Fixes
>
> * Fixed Matrix long-running tools such as image generation, image search and downloads, reverse image search, video, and audio failing with `fetch failed` under Node.js 26.
>
> ***
>
> ## 0.1.5 · 2026-08-19
>
> ### New Features
>
> * Added `/retry`, which resends a preserved message after a Provider or network failure. Unfinished requests can also continue when restoring a historical Session, and blocked Goals can be resumed directly.
> * Added configurable status-bar sections and ordering for directory, Session, Git, model, reasoning effort, context, and other information, including the current run state.
>
> ### Improvements
>
> * Provider, network, authentication, and rate-limit errors now explain the cause and next steps more clearly. Retry progress is shown during automatic retries, and failed-request context is preserved when switching or restoring Sessions.
> * MCP Servers remain in a starting state during cold start instead of being incorrectly reported as failed when the first status check times out.
> * Models and reasoning effort now take effect correctly before the first request. BYOK connectivity tests and the Codex OAuth proxy behave more accurately.
> * The installer safely reuses a compatible system Node.js when possible, preserves the existing PATH, and supports explicitly selecting a verified download mirror for mainland China.
>
> ### Fixes
>
> * Fixed the input Draft being cleared when selecting and copying messages in PowerShell and Windows Terminal.
> * Fixed `/quit` being restored as an input Draft, and fixed Session restoration incorrectly triggering Queue sends.
> * Fixed duplicate message display after pasting images, Goal inline attachments failing to start, and elapsed execution time being lost after history pagination.
> * Fixed Windows launcher path escaping and compatibility issues in some installation and update scenarios.
>
> ***
>
> ## 0.1.4 · 2026-08-18
>
> ### New Features
>
> * Added `/goal` for creating, viewing, and managing a Goal in the current TUI Session, including its status, progress, and elapsed time. Goal semantics are aligned with Desktop and Runtime.
> * Added Plugin management: `mcode plugin` and the interactive Plugin manager can browse official and local sources, install, enable, disable, and remove Plugins.
> * Improved `/provider` and `/model`: view and test Providers, switch between MiniMax OAuth and API Key, and select models and reasoning effort. The active model and effort are also shown in the status bar and `/status`.
> * Improved ACP and ongoing collaboration: persistent Sessions can be listed, loaded, resumed, and closed; while a task is running, you can Queue follow-up messages and steer the current Draft or the next queued message. `/new` no longer breaks Session identity.
>
> ### Improvements
>
> * Unified mouse scrolling, `PgUp` / `PgDn`, text selection, and copy behavior. Selections stay anchored as content scrolls and support automatic scrolling while dragging; non-TTY and compatible terminals continue to use native terminal scrollback.
> * Added visual information for `/context` and `/usage`, including the context window, Token breakdown, session usage, and Compaction status.
> * Tool calls, Skill completion, and Queue messages now appear more promptly. Generated-file receipts now use clear, clickable paths that open the corresponding file or directory.
> * Permission, Questionnaire, and Compaction requests now consistently follow the Runtime contract, reducing lost or duplicated pending-request states.
>
> ### Fixes
>
> * Fixed copy offsets while scrolling a dragged selection and delayed rendering of Queue messages.
> * Fixed built-in Matrix tools being incorrectly removed when the `mcode-tools` switch was enabled.
> * Fixed image pasting on Windows and WSL, along with compatibility issues in TUI generated-file path display.
>
> ***
>
> ## 0.1.3 · 2026-08-17
>
> ### New Features
>
> * ACP editor connections can reopen or continue previous Sessions after a restart. Also fixed Session mismatches that could be caused by `/new`.
> * JSON output from `mcode exec` now includes the model actually used, making usage reporting easier.
> * Added `/copy`, which copies the latest Assistant response to the system clipboard while preserving Markdown. If there is no response to copy or the clipboard is unavailable, MCode provides a clear explanation and a manual-copy path.
>
> ### Improvements
>
> * Session titles are more accurate, and tool calls and Skill completion are clearer.
> * macOS scroll shortcut hints now use `Fn` combinations that better match the actual keyboard.
>
> ### Fixes
>
> * Conversations can now start while using a MiniMax API Key without being signed in.
> * Fixed extra text being appended to delivered-file paths, and fixed frequent flicker in the input cursor and borders.
> * Improved WSL sign-in and Windows PowerShell installer compatibility.

> [tab] Web
>
> ## 2026-04-16
>
> ### Feature
>
> **MaxHermes Launch**: A cloud-based AI assistant built on Hermes Agent with self-evolution capabilities — the more you use it, the better it understands you.
>
> * **Self-Evolving Skills**: Automatically extracts reusable Skills from complex tasks, loaded on demand and continuously refined.
> * **Persistent Cross-Session Memory**: Agent remembers feedback across sessions and improves over time.
> * **Natural Language Scheduled Tasks**: Create scheduled tasks using natural language for 24/7 automated execution.
> * **Parallel Subagents**: Multiple subagents run in parallel to accelerate complex task processing.
> * **MiniMax M2.7 Model**: Improved tool-calling accuracy, Skills adherence, and Agent harness compatibility.
>
> ### Improvements
>
> * **Zero Setup**: No server or API key required — works out of the box.
> * **Multi-Channel Support**: Integrated with Feishu (Lark) for 24/7 real-time conversations.
>
> ## 2026-04-11
>
> ### Feature
>
> * **MaxClaw Settings Panel**: The MaxClaw settings panel is now live, addressing the frequently reported difficulty of managing scheduled tasks. It also supports convenient management of MaxClaw's connection channels, persona configurations, and associated skills.
>
> ### Improvements
>
> * **Personal Companion & Productivity Enhancements**: Added visual shortcut buttons above the input box for one-click creation of PPTs, PDFs, and other files, as well as quick connections to platforms like WeChat and Feishu (Lark), enhancing both productivity and personalized companion experiences.
>
> ## 2026-02-11
>
> ### Feature
>
> * **Assets**: All your uploaded files and AI deliverables, now organized in one place on the web. Access websites, documents, Excels, PPTs, images, and videos with ease. Download any asset, attach files to new tasks, or jump directly to the conversation where they were created.
>
> ### Improvements
>
> * **Expert**: Track changes with version history and restore previous configurations. Add conversation starters for quick onboarding. Rate and discover quality experts from the community.
> * **Final deliverable**: Polished the styling of all deliverables to help you find and review results faster.
>
> ## 2026-02-06
>
> ### Desktop Feature
>
> * **Scheduled Tasks on Desktop**: Create recurring workflows in natural language from the query bar, or set them up via the Schedules page.
> * **Quick Launch**: Summon MiniMax Code anytime with Alt+A (Windows) / Option+A (Mac) to start a new chat or pick up where you left off.
>
> ### Improvements
>
> * Browser Expert now works seamlessly even when the window is minimized.
> * General UI polish across the board.
>
> ## 2026-01-19
>
> ### Feature
>
> * **Desktop Application**: MiniMax Code now available on Mac and Windows. Select a workspace and let AI read, analyze, and batch-process local files. Describe your task and let AI navigate, click, and submit in your browser.
> * **Experts**: Create and save reusable configurations for recurring tasks with customizable instructions, models, and subagents.
>
> ## 2026-01-07
>
> ### Feature
>
> * **Custom Instructions**: Set project-level instructions to guide MiniMax Code's behavior across all chats for consistent responses.
>
> ![Custom Instructions](https://cdn.hailuoai.video/open-hailuo-video-web/public_assets/f45cbdec-0a0a-4a6b-887c-5c418232a74c.png)
>
> * **Multi-Model Support**: Assign different models to Main Agent and Subagents in Custom Mode for optimized performance.
>
> ![Multi-Model Support](https://cdn.hailuoai.video/open-hailuo-video-web/public_assets/34a38cd7-505c-4e8c-b5c0-c15a2cbb4e58.png)
>
> * **Generative UI**: Automatically rendered UI elements in Pro and Custom modes for design selections and step-by-step tasks.
>
> ### Improvements
>
> * URLs in the chatbox now display as styled links for easier identification.
> * Right-side viewport can now be expanded or collapsed as needed.
>
> ## 2025-12-11
>
> ### Feature
>
> * **Scheduled Task**: Create recurring workflows using natural language, allowing the Agent to handle tasks like information gathering or website updates while you rest.
>
> ![Scheduled Task](https://file.cdn.minimax.io/public/f708cf11-f436-4847-b1b9-d921590ee4b3.png)
>
> * **Dark Mode**: Switch between Light, Dark, and System themes for reduced eyestrain.
>
> ![Dark Mode](https://file.cdn.minimax.io/public/596314c3-7905-413d-af51-d0b5dee0e919.png)
>
> * **Preset Query**: Access example queries to better understand MiniMax Code's capabilities.
>
> ![Preset Query](https://file.cdn.minimax.io/public/1474f86e-602e-4bad-8a9d-2c9faae78214.png)
>
> ## 2025-12-03
>
> ### Feature
>
> * **Custom Mode**: Configure Agent behavior through custom settings to match specific workflows. Introduces subagents: specialized agents that operate independently with their own context.
>
> ![Custom Mode](https://file.cdn.minimax.io/public/e0c35a48-d89c-480e-a301-34a8b56020b5.png)
>
> ## 2025-11-14
>
> ### Feature
>
> * **Subscription Management Page**: Easily view account information, manage subscription plans, and check task credit consumption records.
>
> ![Subscription Management](https://cdn.hailuoai.video/open-hailuo-video-web/public_assets/7b6f74f3-fd51-4340-9d37-7d3b9710b54d.png)
>
> * **Custom Title**: Edit the names of Tasks or Branch Sessions to better organize past tasks.
> * **Title Search**: Quickly search by Task or Branch Session titles.
>
> ### Improvements
>
> * Improved PPT and PDF export performance, significantly faster for large files.
>
> ## 2025-09-30
>
> ### Feature
>
> * **Project Settings**: Pro Mode now supports pre-configuration and runtime configuration of Supabase and API keys.
>
> ![Project Settings](https://file.cdn.minimax.io/public/a7f90599-93ee-43d7-9152-dd4c880b24b2.jpeg)
>
> * **Share Chat**: Now supports previewing, downloading, and packaging files.
>
> ### Improvements
>
> * Optimized browser memory usage.
> * Improved file preview functionality.
>
> ## 2025-09-20
>
> ### Feature
>
> **Create Branch Sessions**: Pro mode supports creating branch sessions for existing projects and sharing current project files to new sessions.
>
> ![Branch Sessions](https://file.cdn.minimax.io/public/c5f6e369-636b-44cc-bb37-ce48b24fef8d.png)
>
> * **Complex bug fix**: Branch sessions only retain project files to avoid interference from historical session information.
> * **Adding new web features**: Use branch sessions to manage different features independently.
> * **Context limit**: Create a new branch session to continue modifying the project when approaching the context limit.
>
> ## 2025-09-12
>
> ### Feature
>
> **Lightning Mode**: A free mode that handles simple tasks at a faster speed, such as online information retrieval and data analysis. Supports displaying the model's "thinking" process with streaming output.
>
> ![Lightning Mode](https://cdn.hailuoai.video/open-hailuo-video-web/public_assets/84002998-71be-42d0-b1de-8d76553f21b7.png)
>
> ### Improvements — File Management
>
> * Supports previewing files at any time with clickable Agent references.
> * Supports file editing and downloading at any level of granularity.
> * Optimized file preview access speed.
>
> ## 2025-09-05
>
> ### Feature
>
> * **Team Plan**: Shared credit pool and centralized member and billing management.
>
> ![Team Plan](https://file.cdn.minimax.io/public/bd32cb87-023f-48b9-8ce6-224c3742e3f8.png)
>
> * **Enhanced PPT Editing**: Now supports editing every detail of PPT.
> * **Direct Code Editing**: Direct code editing via click selection, enabling technical users to modify code without agent prompts.
>
> ![Direct Code Editing](https://file.cdn.minimax.io/public/343ae102-b7b6-42fe-adc1-4543a12cd761.png)
>
> ## 2025-08-29
>
> ### Feature
>
> * **Conversational Help**: Ask questions about how to use features and get instant help in chat.
>
> ![Conversational Help](https://file.cdn.minimax.io/public/dde0543b-f4cf-46e8-9ad8-e5995975df32.png)
>
> ## 2025-08-23
>
> ### Feature
>
> * **Image Editing**: Support for image editing with natural language prompts and intelligent object modification.
>
> ![Image Editing](https://file.cdn.minimax.io/public/cae6ec96-5816-43a9-ab56-decfb062318b.png)
>
> ## 2025-08-15
>
> ### Feature
>
> * **PPT Live Preview**: See real-time previews as PPT is being generated.
>
> ![PPT Live Preview](https://file.cdn.minimax.io/public/4da8887f-53e8-484f-a559-13beffb2512d.png)
>
> * **Instant Export**: Export presentations to PDF or PPTX while the Agent continues working.
> * **Yahoo Finance Integration**: Instant access to stock prices, market news, and financial analysis.
>
> ## 2025-08-08
>
> ### Feature
>
> * **Selector Editing**: Click any element on complex web pages and tell Agent how to improve it.
>
> ![Selector Editing](https://file.cdn.minimax.io/public/e94b0fa9-0893-4eb1-8c54-6e0d477a8ae2.png)
>
> * **Persistent File Directory**: Fixed file directory available at all stages of your workflow.
> * **Parallel Tasks**: Tasks now run in parallel — less waiting time and lower credit costs.
>
> ### Improvements
>
> * Optimized loading speed for large chat pages.
> * Enhanced image search and understanding capabilities.
> * Improved visual quality in reports and websites.
>
> ## 2025-08-01
>
> ### Feature
>
> * **Custom Domain**: Connect your own domain to websites built by MiniMax Code.
> * **Custom MiniMax Subdomain**: Set a custom subdomain for your MiniMax space.
> * **Delete Website**: Unbind or completely delete a deployed website.
>
> ![Website Settings](https://file.cdn.minimax.io/public/37dd81b9-c5ce-4e54-bdba-b4211ec9c89a.png)
>
> ## 2025-07-26
>
> ### Feature
>
> **Publish to Gallery & Remix**: Publish projects to Gallery for increased visibility, and remix published projects from other users without starting from scratch.
>
> ![Gallery & Remix](https://file.cdn.minimax.io/public/da24724f-1779-4db8-bd3d-ca481cd44df1.png)
>
> ### Improvements
>
> * Stripe monthly auto-billing subscription support.
> * Enhanced long conversation summarization.
> * Optimized research efficiency to prevent redundant API calls.
> * Added Mermaid diagram rendering support.
>
> ## 2025-07-18
>
> ### Feature — Enhanced Task Control
>
> * **Requirement Clarification**: Complex tasks now include plan confirmation before execution.
> * **Testing Confirmation**: Choose between Agent-performed testing vs user self-confirmation.
> * **Web Version History & Settings**: Historical web pages display and watermark removal on Basic/Pro Plan.
>
> ### Improvements
>
> * PPT cost optimization with lower-cost models and batch mode.
> * Browser Agent upgraded for lower credit consumption.
> * Dynamic tool loading based on task requirements.
>
> ## 2025-07-15
>
> ### Feature
>
> * **Version Control**: Introduced version control for agent tasks.
>   * **Restore Checkpoint**: Reverts the agent to a previous state.
>   * **Edit & Regenerate**: Re-executes the task from a checkpoint with modified instructions.
>
> ![Version Control](https://file.cdn.minimax.io/public/1b43de1d-6ba3-4225-b289-f2e07e314ad5.png)
>
> ## 2025-07-10
>
> ### Feature
>
> * **Stripe Integration**: Seamlessly build websites with robust payment solutions.
>
> ![Stripe Integration](https://file.cdn.minimax.io/public/7cd86c0a-8b1a-4ce6-84cb-61a26824ac29.jpeg)
>
> ## 2025-07-09
>
> ### Improvements
>
> * Reduced average execution time by 30% and token usage by 23%.
> * Accelerated tasks with parallel tool call support.
> * Added a Python linter for pre-execution error checking.
> * **Browser Agent switched to self-developed solution**: Enhanced long-term memory, lowered credit consumption, improved multi-turn interactions.
> * **Enhanced PPTX Export Quality**: State-of-the-art HTML-to-PPTX visual fidelity.
>
> ![PPTX Export Quality](https://file.cdn.minimax.io/public/98a1fad3-8f6e-4656-9d95-0084a022bdc5.jpeg)
>
> ## 2025-07-02
>
> ### Feature
>
> * **Backend Services**: Supabase integration for database, authentication, and APIs. Built-in Cron job capabilities. Automated testing for bug-free delivery.
>
> ![Backend Services](https://file.cdn.minimax.io/public/f10a7307-0036-417f-975f-ad3c1c405d70.jpg)
>
> * **MCP Builder**: Build custom MCPs from scratch or by wrapping existing tools. Add completed MCPs to the marketplace for reuse.
>
> ![MCP Builder](https://file.cdn.minimax.io/public/3171bbcf-a37f-45bb-87b3-4766f89405fd.png)
>
> ## 2025-06-23
>
> ### Improvements
>
> * Optimized image generation and external API call stability.
> * Enhanced understanding of images, videos, and voice for large batches.
>
> ### Fix
>
> * Fixed edge cases in content concatenation tasks.
> * Browser Agent now uses a new model with larger context window at lower cost.
> * Fixed browser use and PDF reading issues with large files.
>
> ## 2025-06-16
>
> ### Improvements
>
> * Enhanced web development task execution efficiency and reduced credits consumption.
> * Improved Agent's first response speed.
> * Optimized MCP calls for more stable invocation, especially for MiniMax Audio/Video.
>
> ## 2025-06-12
>
> ### Feature
>
> **Brand-new PPT Agent**: Generates presentations through a new model, reducing costs while improving performance and stability.
>
> ![PPT Agent](https://file.cdn.minimax.io/public/28afd3c2-9ba0-42fa-971a-e33a21d30037.png)
>
> ### Improvements
>
> * Improved multi-turn performance, retains sub-Agent conversation history.
> * Optimized MCP initialization, faster first response.
>
> ### Fix
>
> * Fixed various tool errors (file, image search, download).
> * Fixed message concatenation issues.
>
> ## 2025-06-09
>
> ### Feature
>
> * **Document Export**: Supports PDF and Docx formats.
> * **PPT Export**: Supports PDF and PPTX formats (beta).
>
> ### Improvements
>
> * Significantly improved image search relevance.
> * Tasks with strong visualization needs now generate HTML pages.
> * Long task optimization with reflection process for higher completion rate.
> * Improved web scraping success rate (anti-crawling optimized).
> * Python visualization charts now support CJK fonts.
