---
url: https://opencode.ai/ar/docs/build/sdk/cloudflare/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 525963de21b7dc08ce12658a3bafc6403b0f069c69771c8845076769d89d4de3
---
# Cloudflare

استخدم `@opencode/sdk/workerd` داخل Cloudflare Durable Object. يستخدم هذا الإعداد مخزن SQLite الخاص بالكائن،
ويحفظ الأحداث الدائمة لاستعادتها بعد إخراج الكائن من الذاكرة، ويستعيض عن خدمات نظام الملفات والعمليات المحلية غير المتاحة.

```sh
bun add @opencode/sdk
```

أبقِ مضيفًا واحدًا طوال عمر نسخة Durable Object بدل إنشاء واحد لكل طلب.

```ts
import { OpenCodeWorkerd } from "@opencode/sdk/workerd"
import myPlugin from "./my-plugin"

export class OpenCodeDO {
  private readonly opencode: Promise<OpenCodeWorkerd.Interface>

  constructor(state: DurableObjectState) {
    this.opencode = state.blockConcurrencyWhile(() =>
      OpenCodeWorkerd.create({
        storage: state.storage,
        config: { default_agent: "build" },
        plugins: [myPlugin],
      }),
    )
  }

  async fetch() {
    const opencode = await this.opencode
    return Response.json(await opencode.server.info())
  }
}
```

ويمنع `blockConcurrencyWhile` كل أحداث Durable Object حتى يصبح المضيف جاهزًا، ويعيد ضبط الكائن إذا
فشلت التهيئة. ويمنح Promise المحفوظ معالجات الطلبات وصولًا مباشرًا إلى المضيف نفسه بعد بدء التشغيل.

```ts
constructor(state: DurableObjectState) {
  this.opencode = state.blockConcurrencyWhile(() =>
    OpenCodeWorkerd.create({ storage: state.storage }),
  )
}
```

يختار Wrangler تطبيقات OpenCode المتوافقة مع Workerd عبر شرط الحزمة `workerd`. وقد يُخرِج Cloudflare
كائن Durable Object من الذاكرة من دون تحرير موارده أولًا، لذا لا تعتمد سلامة التشغيل على استدعاء `close()`.

```jsonc title="wrangler.jsonc"
{
  "compatibility_flags": ["nodejs_compat"]
}
```

## توجيه الطلبات الصادرة

مرّر `fetch` لتوجيه طلبات HTTP الصادرة من OpenCode (إعدادات OpenCode Console وطلبات النماذج وجلب صفحات الويب
والبحث فيها وإعدادات well-known وخوادم MCP البعيدة) عبر معالج مخصّص مثل Service Binding. ويواصل كود الوكيل في
Code Mode استخدام `globalThis.fetch`.

```ts
OpenCodeWorkerd.create({
  storage: state.storage,
  fetch: (input, init) => {
    const request = new Request(input, init)
    return new URL(request.url).hostname === "console.example.com" ? env.CONSOLE.fetch(request) : fetch(request)
  },
})
```

## التخصيص

خصّص نسخة OpenCode بتسجيل ملحقات مضمنة مع
Worker الخاص بك. ومرّر الملحقات إلى `OpenCodeWorkerd.create()` لتخصيص الوكلاء والنماذج
والأدوات وغيرها من السلوك:

```ts
import { Plugin } from "@opencode/plugin"
import { OpenCodeWorkerd } from "@opencode/sdk/workerd"

const plugin = Plugin.define({
  id: "customize-agent",
  async setup(ctx) {
    await ctx.agent.transform((agents) => {
      agents.update("build", (agent) => {
        agent.description = "Builds features and fixes bugs for our team"
      })
    })
  },
})

await OpenCodeWorkerd.create({
  storage: state.storage,
  config: { default_agent: "build" },
  plugins: [plugin],
})
```

راجع [وثائق الملحقات الكاملة](/ar/docs/build/plugins/server) لخطافات الملحقات
وتحويلاتها وأدواتها وسياق الملحق الكامل.