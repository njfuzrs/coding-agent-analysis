---
url: https://opencode.ai/ar/docs/console/
snapshot_date: 2026-12-14
fetched_at: 2026-12-14T00:45:02+08:00
last_verified: 2026-12-14
source_sha256: 4770225755183c629af4f54c8397de88ac929e9a45809ba3557f60b83522c517
---
# مقدمة Console

[OpenCode Console](https://opencode.ai/console) خدمة اختيارية توفّر مزايا إضافية لاستخدام
OpenCode، سواء كنت وحدك أو ضمن فريق.

- [مساحات عمل](/ar/docs/console/workspaces) لمشاركة الوصول مع [فريقك](/ar/docs/console/members)
- [استدلال النماذج](/ar/docs/console/models)، سواء كانت مملوكة أو مفتوحة المصدر
- [مزوّدون](/ar/docs/console/providers) يمكنك ربط حساباتك لديهم عبر بوابة Console
- تتبّع الاستخدام وضوابط [الميزانية](/ar/docs/console/budgets)
- نشر سياسات على مستوى الفريق للتحكم في سلوك OpenCode
- [البحث على الويب](/ar/docs/console/websearch)
- [أدوات harness](/ar/docs/console/harnesses) لاستخدام نماذج Console في Claude Code وCodex ووكلاء آخرين
- [OpenCode Go وGo Plus وGo Teams](/ar/docs/console/go)، اشتراكات للوصول إلى النماذج المفتوحة المصدر بأسعار شهرية تبلغ $10 لـ Go، و$40 لـ Go Plus، و$20/member لـ Go Teams

## البدء

لا تحتاج إلى فريق لاستخدام Console. فكل حساب يبدأ بمساحة عمل **Personal** تكون أنت عضوها الوحيد.

1. سجّل الدخول إلى [Console](https://opencode.ai/console).
2. اشترك في [Go](/ar/docs/console/go)، أو أضف [رصيدًا](/ar/docs/console/billing#add-credits)، أو اربط [مزوّدًا](/ar/docs/console/providers).
3. شغّل `/connect` في OpenCode واختر مساحة العمل.
4. يمكنك [دعوة](/ar/docs/console/members#invite-members) فريقك إن أردت.

```text
/connect
```

## السياسات

تسري قواعد Providers وTools من صفحة Policies على كل عميل OpenCode
متصل بمساحة العمل. وتصل إليه في صورة بنود [سياسة](/ar/docs/policies#console)
لها أسبقية على إعدادات المستخدم والمشروع لدى العضو، وتسري خلال دقيقة تقريبًا.
وتظلّ للتفضيلات المُدارة وملف إعدادات النظام أسبقية على إعدادات مساحة العمل؛
راجع [الأسبقية](/ar/docs/policies#precedence).