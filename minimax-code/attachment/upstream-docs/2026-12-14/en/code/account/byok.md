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

# Custom Models / BYOK

> Add a custom model provider with base URL, API key, API format, and model names.

BYOK stands for "bring your own key." It lets you connect a model provider using your own API key, choose a preset provider or manually configure a compatible service, and then select those models from the MiniMax Code model menu.

![Custom Model create or edit modal](https://mintcdn.com/agent-en/Oyv_kdAZLmHKIw9C/images/code/byok-custom-model.png?fit=max\&auto=format\&n=Oyv_kdAZLmHKIw9C\&q=85\&s=4620171338aac122bee82b3e33827b14)

## Add a Provider

**1. Open custom models**

Go to **Settings → Usage & model**, then select Add model under Custom model.

**2. Choose a preset or other provider**

Search for a preset provider, select it, and enter your API key. The preset supplies the base URL, API format, and model configuration. If your provider is not listed, select Others and enter the provider name, base URL, API key, and API format.

**3. Add models**

Enter a model ID, or select Fetch to choose models from the provider's list. The model ID must match the ID in the provider's documentation.

**4. Save and switch**

Select Save. Return to the message box and choose the newly added model from the model menu. For models that support thinking settings, you can also adjust them in the parameters menu.

The base URL is the address MiniMax Code sends requests to. The API format determines how those requests and responses are structured. Use the values listed in your provider's setup guide.

## Save and Test Connections

| Action | What it does |
| - | - |
| Fetch | Retrieves the provider's model list so you can choose which models to add. It does not save your configuration. |
| Connectivity test | Uses the test button next to a model to check whether it responds with the settings you entered. |
| Save | Saves your provider and model configuration. It does not automatically test the connection or switch the model used by the current task. |

## Recommendation

Run a connection test before using a model for your work. A successful test confirms that the test request went through. Support for images, video, and other input types should still be checked with examples from your intended use case.

> [!WARNING]
>
> Custom model availability, context length, multimodal support, and cost depend on the provider you configure.

To have an agent edit the configuration file and verify a real model response, follow [Configure BYOK Models with an Agent](https://agent.minimax.io/docs/code/account/byok-agent-setup.md).
