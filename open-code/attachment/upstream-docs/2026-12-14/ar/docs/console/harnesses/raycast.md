---
url: https://opencode.ai/ar/docs/console/harnesses/raycast/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 598a813929b3247dda19a8e689230f7621ce8d7f52320a2dc6d51c7a095b2cc0
---
# Raycast

استخدم نماذج Console وGo في Raycast AI Chat وQuick AI وAI Commands عبر
[امتداد OpenCode](https://www.raycast.com/vimtor/opencode). والنماذج التي توفّرها الامتدادات تتطلب
[Raycast Pro](https://www.raycast.com/pro).

## الإعداد

يحمّل الامتداد النماذج المفعّلة في مساحة عملك، ويُحتسب استخدامها على مساحة العمل. اختر نماذج مدفوعة أو نماذج Go؛
إذ تتطلّب نماذج المحادثة المجانية استخدام OpenCode، وتُرفض طلباتها من Raycast برمز HTTP `403`.

1. ثبّت الامتداد من Raycast Store.
2. أنشئ [مفتاح API شخصيًا](/ar/docs/console/harnesses#get-an-api-key) والصقه في إعداد **API Key** في الامتداد.
3. اسمح للامتداد بإظهار نماذجه في قائمة اختيار النماذج في Raycast.

شغّل **Refresh Models** بعد تفعيل النماذج أو تعطيلها في Console.

```text
Refresh Models
```

## Go

استخدم مفتاحًا من مساحة عمل لديها اشتراك [Go](/ar/docs/console/go). عندئذٍ يعرض الامتداد نماذج Go في قائمة
اختيار النماذج.

## Console MCP

أضف خادم [Console MCP](/ar/docs/console/harnesses#console-mcp) بأمر **Install MCP Server**.

| الحقل      | القيمة                            |
| ---------- | --------------------------------- |
| Transport  | HTTP                              |
| URL        | `https://opencode.ai/console/mcp` |
| OAuth Type | Dynamic                           |

ويطلب Raycast منك تسجيل الدخول عند أول استخدام للخادم.