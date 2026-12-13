---
url: https://opencode.ai/ar/docs/console/harnesses/claude-code/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: cc72e05e94d53ca0a2da56f0d89acd11acd008a3f70275f9841e83deaac26a09
---
# Claude Code

يستخدم Claude Code واجهة Anthropic Messages API. اربطه بـ Console باستخدام متغيّرَي بيئة لتستخدم أي نموذج مدفوع أو نموذج Go،
بما في ذلك GPT وGemini والنماذج المفتوحة. وتترجم Console الطلب للنماذج التي لا تقبل Anthropic
Messages.

<Callout>
يتيح لك [Console CLI](/ar/docs/console/harnesses#console-cli) إعداد Claude Code بأمر واحد، بما يشمل سياسات مساحة العمل
  وخوادم MCP والمهارات والتعليمات. شغّل `npx @opencode/console setup claude-code`. والخطوات أدناه تعدّه
  يدويًا.
</Callout>

```bash
export ANTHROPIC_BASE_URL="https://opencode.ai/inference/anthropic"
export ANTHROPIC_AUTH_TOKEN="oc_sk_..."
claude --model claude-sonnet-5-5
```

استبدل `oc_sk_...` بـ[مفتاح API شخصي](/ar/docs/console/harnesses#get-an-api-key).

## الإعداد

اضبط المتغيّرات في `~/.claude/settings.json` لاستخدام Console في كل جلسة. واربط الأسماء المستعارة `opus` و`sonnet` و`haiku`
بنماذج Console حتى يستخدمها `/model` والمهام الخلفية.

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

يضيف Claude Code المسار `/v1/messages` إلى عنوان URL الأساسي، فلا تضفه بنفسك. شغّل `/status`
للتأكد من أن عنوان URL الأساسي والرمز نشطان.

<Callout>
  استخدم `ANTHROPIC_AUTH_TOKEN`، لا `ANTHROPIC_API_KEY`. وإذا كنت مسجّلًا بحساب Claude، فشغّل `/logout` أولًا حتى
لا يرسل Claude Code بيانات تسجيل دخولك إلى Console.
</Callout>

## Go

استخدم عنوان URL الأساسي لـ Go ومفتاحًا من مساحة عمل لديها اشتراك [Go](/ar/docs/console/go).

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/go/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "minimax-m3",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

## النماذج

استخدم أي معرّف نموذج من جدول [Console](/ar/docs/console/models#endpoints) أو [Go](/ar/docs/console/go#endpoints). وبدّل النماذج في
جلسة بـ `/model`، أو اختر نموذجًا لتشغيل واحد.

```bash
claude --model gpt-6.1-sol
```

## Console MCP

أضف خادم [Console MCP](/ar/docs/console/harnesses#console-mcp) لكل مشاريعك.

```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```

شغّل `/mcp` في Claude Code، واختر `opencode-console`، وسجّل الدخول من المتصفح.