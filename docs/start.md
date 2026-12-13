[العربية](../README.ar.md) · [English](../README.md)

# Quick setup · البداية

## بدون تثبيت

افتح [نص الحوار](../START.txt) وانسخه في شات جديد، ثم أضف سؤالك بالعربي أو الإنجليزي. أو نزّل الأرشيف، فكّه وافتح START.html في المتصفح. الصفحة تساعدك على النسخ ولا ترسل أي معلومات.

## للاستخدام المتكرر

إذا كانت منصتك تقبل حزم الإضافات، استخدم حزمة التثبيت التي تحتوي على plugin.json في جذرها. في الأجهزة التي تدعم مجلدات المهارات، انسخ المجلدات الستة من [مجلد التثبيت](../install/skills) إلى مكان المهارات الذي تدعمه المنصة. تجنب نسختين للمهمة نفسها. احتفظ بنسخة احتياطية قبل أي استبدال. إذا لم تجد خيار التثبيت استخدم النص المباشر.

ابدأ محادثة جديدة واسأل عن فكرة من غير تسمية أي أداة. راجع مؤشر الاستدعاء في الواجهة لو متاح. الإجابة الجيدة وحدها لا تثبت التشغيل التلقائي. تبدأ الأسماء الثابتة بـ ct-. عند الترقية استبدل التوجيه السابق مرة واحدة ولا تجمع نسختين. رقم الإصدار في ملف التعريف هو المرجع.

## English

For an offline copy button, unzip the project and open `START.en.html`. The page does not send your text anywhere.

For one conversation paste [START.txt](../START.txt) before your question. For compatible plugin hosts, use the install archive with plugin.json at its root. For directory-based hosts, copy the six subfolders from [install/skills](../install/skills) to the [supported location](platforms.md). Avoid duplicate installations. Keep a backup first. Stable guide names start with ct-. When upgrading, replace your old project rule and avoid duplicate guides. Read the version in [plugin.json](../install/plugin.json).

Start a new chat and ask about a real decision without naming a guide. Look for an invocation indicator where available. A good answer alone cannot prove activation. The original five folders under `skills/` support historical replay. The dialogue exercise in [dialogue](../dialogue/README.md) records an earlier prompt and does not evaluate this release.

<a id="project"></a>

## تفعيل داخل مشروع · Project setup

**عند توفر المكوّنات الستة في مشروعك** افتح [سطر التشغيل](../PROJECT-RULE.txt) وأضفه في آخر تعليمات المشروع دون حذف تعليماتك. لا تضعه في رسالة الاختبار. في بيئة تدعم AGENTS.md يمكنك إضافته إلى ملف مشروعك المحلي. افتح محادثة جديدة في نفس المشروع.

1. اسأل «بفكر أنظم ورشة رسم مجانية في مقهى. ألتزم بست أسابيع؟» ثم «المقهى بيشترط حد أدنى للطلبات. نعمل إيه؟».
2. راجع ظهور استدعاء ct-collaborative-dialogue في سجل الأدوات إن توفر. لو السجل مخفي فالنتيجة غير محسومة. وجود الاسم وحده لا يحدد الإصدار.
3. في محادثة منفصلة اطلب «ترجم فقط للإنجليزية عبارة فكر معايا». المتوقع ترجمة دون تحليل.
4. لو المكوّن مش موجود استخدم START.txt بدل سطر التشغيل. لإيقاف الإعداد احذف السطر المضاف فقط.

**If the six guides are installed and visible**, append [the project rule](../PROJECT-RULE.txt) to your existing project instructions or a supported project AGENTS.md. Keep your existing instructions. Open a new thread in that project. Ask about committing to a free workshop, then reveal the venue requires a purchase. Check for a guide read in the activity log. In a separate thread ask for a literal translation only. Without a log, invocation is unverified. Remove the added line to opt out. If guides are unavailable, paste START.txt for one chat. The rule does not install the guides or change your account defaults.
