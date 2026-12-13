---
url: https://opencode.ai/ar/docs/build/sdk/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 5c6523c8bf4631c83e69c91db494326d8f4ec7c0bc26dbbff3949b221f3f147e
---
# نظرة عامة على SDK

يستضيف `@opencode/sdk` تطبيق OpenCode مباشرةً داخل تطبيقك. وخلافًا
[لعميل الشبكة](/ar/docs/build/client)، فإنه يجمّع خادم OpenCode ويوجّه
استدعاءات API عبر موجّه HTTP في الذاكرة، من دون فتح مستمع HTTP أو تمرير الاتصالات
بين العميل والخادم عبر الشبكة.

ولـCloudflare Durable Objects، راجع [دليل Cloudflare](/ar/docs/build/sdk/cloudflare).

ثبّت SDK:

```sh
bun add @opencode/sdk
```

## إنشاء مضيف

يعيد `OpenCode.create()` مضيفًا تقع مسؤولية إغلاقه على المستدعي. استخدم `await using`
لتحرير الموجّه وخدمات Location ووحدات التنفيذ الخفيفة (fibers) وتسجيلات الملحقات المرتبطة بالنطاق:

```ts
import { OpenCode } from "@opencode/sdk"

await using opencode = await OpenCode.create()
const session = await opencode.sessions.create({
  location: { directory: "/workspace" },
})

await opencode.sessions.prompt({
  sessionID: session.id,
  text: "Review the current changes",
})
```

واستدعِ `await opencode.close()` صراحةً عندما لا تتوفر إدارة الموارد
الصريحة.

ويستخدم المضيف المضمّن قيم Promise نفسها والأخطاء المعلنة وخيارات
الطلب وتدفقات `AsyncIterable` التي يستخدمها `@opencode/client`. ويعرض
العميل المولّد كاملًا ويضيف الاسمين الميسّرين `sessions` و`events`
لمجموعتي الجلسات والأحداث.

## Worktrees

وتشترط عمليات worktree `projectID`. ويحمّل الإنشاء والتحديث الإعداد والملحقات من النسخة الأساسية
المحفوظة للمشروع. أما السرد فيقرأ الجرد المحفوظ وحده؛ والإزالة تفعّل الملحقات الأساسية وتستخدم الاستراتيجية المسجّلة،
وتفشل إذا لم تكن تلك الاستراتيجية متاحة.

```ts
const projectID = session.projectID
const worktree = await opencode.worktree.create({ projectID, name: "task" })
await opencode.worktree.refresh({ projectID })
await opencode.worktree.remove({ projectID, directory: worktree.directory, force: false })
```

تكتشف عملية التحديث أشجار worktree في المجلدات الجذرية المعروفة للنسخ المحلية، باستخدام كل الاستراتيجيات المتاحة. يمكنك تسجيل استراتيجية مخصّصة
عبر [تحويل worktree في ملحق](/ar/docs/build/plugins/server#worktrees).

## بثّ الأحداث

```ts
for await (const event of opencode.events.subscribe()) {
  console.log(event.type)
}
```

لإلغاء جسم الاستجابة، مرّر `AbortSignal` في خيارات الطلب المولّدة،
أو أوقف التكرار.

## التخصيص

خصّص نسخة OpenCode بتسجيل الملحقات. ومرّر الملحقات إلى
`OpenCode.create()` لتخصيص الوكلاء والنماذج والأدوات وغيرها من السلوك عند
بدء المضيف المضمّن:

```ts
import { Plugin } from "@opencode/plugin"
import { OpenCode } from "@opencode/sdk"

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

await using opencode = await OpenCode.create({ plugins: [plugin] })
```

واستدعِ `await opencode.plugin(plugin)` لتسجيل ملحق آخر بعد بدء التشغيل.

راجع [وثائق الملحقات الكاملة](/ar/docs/build/plugins/server) لخطافات الملحقات
وتحويلاتها وأدواتها وسياق الملحق الكامل.