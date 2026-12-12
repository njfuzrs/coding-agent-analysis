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

# Create Your First Task

> Start from the composer, attach context, and let MiniMax Code begin working.

A task is the basic unit of collaboration in MiniMax Code. You can describe what you need directly, or attach a local project so the Agent can work with code context.

![Home task composer](https://mintcdn.com/agent-en/yEQNl2mVInzXN9Xt/images/code/first-task-composer.png?fit=max\&auto=format\&n=yEQNl2mVInzXN9Xt\&q=85\&s=28524819ebe405a76badfe66d12dac5c)

## Create a Task

**1. Start a new task**

Click New Task in the sidebar, or type directly in the home composer.

**2. Describe the outcome**

Ask for the result you want: fix a bug, build a page, summarize files, research a topic, or prepare a report.

**3. Add context**

Drag in files, select a workspace, mention project files with @, or invoke skills with /.

**4. Send and follow up**

Once the Agent starts, you can add more requirements or respond to permission prompts.

## Better Prompts

* Describe the desired outcome, not only the steps.
* For coding tasks, include stack, constraints, and validation criteria.
* For design tasks, attach references or screenshots.
* For research tasks, specify the output format and source requirements.

## Voice Input

Speak your request and see it appear as text in the message box in real time. You can edit it before sending, or send it as soon as you are done. Voice input is useful when you want to describe a task, add context, or ask for changes using your microphone, especially when you have a lot to say.

![Voice input in the message box](https://mintcdn.com/agent-en/Oyv_kdAZLmHKIw9C/images/code/voice-input.png?fit=max\&auto=format\&n=Oyv_kdAZLmHKIw9C\&q=85\&s=5198e633048ea0b54d60ca77df63a678)

Click the microphone in the bottom-right corner of the message box to start dictating. The first time you use it, allow MiniMax Code to access your microphone. Your words appear in the message box as you speak; if there is already text in the box, dictated text is added at the end. Stop recording, review or edit the text, then send it. To send it right away, click **Transcribe and send** while recording.

### Microphone and Shortcuts

Choose an input device in **Settings → Voice → Microphone**. You can also hover over the microphone button in the message box and use the dropdown next to it to switch devices. MiniMax Code uses your system's default microphone unless you choose another device. It remembers your selection and falls back to the system default if that device is unavailable.

Configure dictation shortcuts in **Settings → Voice → Dictation**:

| Action | How it works |
| - | - |
| Hold to dictate | Hold the shortcut to start dictating. Release it to stop. |
| Toggle dictation | Press the shortcut once to start dictating, then press it again to stop. |

Neither shortcut is assigned by default. Set them to whatever works best for you.
