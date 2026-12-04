---
title: "مختبر خصوصية Orbic RC400L باستخدام Rayhunter وDagShell وRayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "أعد مختبر خصوصية على Orbic RC400L واختبر لوحات Rayhunter وDagShell وRayScout المحلية."
genre: ["أمن الشبكات اللاسلكية", "الخصوصية", "تشخيص الشبكات"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "مختبر الخصوصية"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "رسم تحريري لنقطة اتصال صغيرة في وسط ثلاث لوحات معلومات منفصلة."
coverCaption: ""
---

يجمع Orbic RC400L ثلاث وظائف في نقطة اتصال LTE بحجم الجيب. يرصد **EFF Rayhunter** إشارات خلوية غير معتادة. ويعرض **DagShell** الواجهات والمسارات وحالة اتصال نقطة الاتصال. ويضيف **RayScout** ملاحظات عن Wi-Fi والخلية التي تخدم الجهاز، ويلخص تنبيهات Rayhunter. تساعدك هذه العروض الثلاثة في مختبر اختبار اختراق خاص على توثيق أجهزتك وفهم الطبقة التي أصدرت النتيجة.

ابدأ بوحدة مجهزة أو بوصول مصرح به مسبقاً. افحص خدمة واحدة في كل مرة وسجل ما يعمل بعد إعادة التشغيل. يوثق مطور RayScout تشغيله جنباً إلى جنب مع Rayhunter وDagShell اختيارياً. تمت مقارنة الإعداد الثلاثي الموصوف هنا بوثائق المشاريع وشيفرتها المصدرية. ما زال الأداء والاستقرار على وحدة واحدة بحاجة إلى اختبار على الجهاز نفسه. [وثائق RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## ثلاث أدوات وثلاث لوحات محلية

اتصل بشبكة Wi-Fi الخاصة بنقطة Orbic وأدخل العنوان كاملاً، بما في ذلك المخطط والمنفذ. تفترض العناوين أدناه استخدام البوابة الافتراضية لنقطة الاتصال ومنفذ الاستماع الافتراضي لكل خدمة.

| الأداة | لوحة المعلومات | الاستخدام |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | ابدأ تسجيلاً خلوياً أو راجعه، وافحص الاستدلالات، ونزّل التقاطاً. |
| DagShell | `https://192.168.1.1:8443/` | افحص مدة التشغيل وواجهات نقطة الاتصال والمسارات والاتصالات النشطة. |
| RayScout | `http://192.168.1.1:8090` | اعرض ملاحظات Wi-Fi والخلية وحالة Rayhunter وصدّر جلسة محلية. |

يعرض Rayhunter وRayScout لوحتيهما عبر HTTP. يستخدم DagShell بروتوكول HTTPS مع شهادة محلية. يعني تحذير المتصفح أنه لم يثبت الثقة في الشهادة. راجع الشهادة أو جهة التصديق التي وقعتها في سجل تجهيز الجهاز قبل الوثوق بلوحة المعلومات. أبقِ واجهات الإدارة على رابط إدارة خاص. [وثائق EFF لواجهة الويب](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [الوصول إلى لوحة DagShell](https://github.com/dagnazty/DagShell#accessing) · [الوصول إلى لوحة RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## شغّل خدمة واحدة في كل مرة

1. **ابدأ بـ Rayhunter.** تحقق من أن ملصق الجهاز يحمل RC400L. أدخل شريحة SIM متوافقة لمراقبة الشبكة الخلوية. تذكر EFF أن Rayhunter لا يحتاج إلى خطة خدمة مدفوعة. يخضع استخدام نقطة الاتصال للإنترنت المعتاد لمتطلبات منفصلة من شركة الاتصالات. افتح Rayhunter وتحقق من وجود تسجيل يحمل طابعاً زمنياً معقولاً. احفظ التقاطاً أساسياً صغيراً. [أسئلة EFF الشائعة عن Rayhunter](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [دعم Verizon لأجهزة Orbic](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **تحقق من DagShell على وحدة مجهزة أو مُدارة مسبقاً.** افتح لوحة HTTPS، وافحص مدة التشغيل، وقارن عرضي IP والتوجيه بإعداد المختبر المعروف. راجع ملاحظات التجهيز لمعرفة الإصدار المثبت والشهادة. اجعل الفحص تشخيصاً للقراءة فقط. [وثائق مشروع DagShell](https://dagnazty.github.io/DagShell/) · [دليل DagShell وRayhunter](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#إمكانات-متكاملة)
3. **أضف RayScout عبر وصول إدارة USB مصرح به وموجود مسبقاً.** استخدم [دليل تثبيت RayScout](/articles/install-rayscout-orbic-rc400l/) لموزع ARMv7 ولوحة تعمل عبر USB فقط. يفتح هذا الإعداد على الكمبيوتر المتصل عبر `http://127.0.0.1:8090`. تستخدم خدمة RayScout العادية المرتبطة بشبكة Wi-Fi العنوان الوارد في الجدول. اقرأ [نظرة عامة على RayScout](/articles/rayscout-orbic-rc400l-rf-monitoring/) قبل إضافة مستشعر Bluetooth أو مصدر GPS.
4. **أعد التشغيل وكرر الفحوصات.** تحقق من صفحة الإدارة الأصلية وتسجيل Rayhunter وحالة DagShell. أعد تشغيل RayScout يدوياً إذا استخدمت دليل USB فقط. يثبت الوصول إلى لوحة المعلومات أن خدمة الويب تستجيب. اختبر مسارات البيانات الثلاثة عبر وقت تسجيل أحدث وحالة شبكة محدثة وملاحظات جديدة.

**حدد نطاق التثبيت بوضوح.** تستخدم خطوات المشاريع الموثقة مسارات وصول مميزة إلى Orbic. توفر وحدة مجهزة مسبقاً بـ Rayhunter وDagShell خط أساس للوحتي المعلومات الأوليين. يفترض إجراء RayScout عبر USB وجود وصول إدارة USB مسبقاً. ابدأ بالعرض التجريبي المحاكى إذا لم تتوفر هذه الصلاحية على وحدتك.

## افحص الخدمات بحمل منخفض

استخدم نقطة الوصول الخاصة بك وتخطيط شبكة معروفاً. ابحث في RayScout عن ملاحظة حديثة لنقطة الوصول. افحص مسار نقطة الاتصال وحالتها في DagShell. سجل وقت التسجيل النشط وأي تحذيرات استدلالية مسماة في Rayhunter. قارن النتائج بالإعداد المعروف من دون تغيير الإعدادات أثناء الاختبار.

**اختلاف المنافذ لا يعزل أجهزة الراديو.** يستطلع RayScout واجهات AT للمودم ويقرأ Rayhunter عبر واجهة HTTP المحلية. تتداخل بعض واجهات المودم مع DagShell. إذا توقفت النتائج أو أصبحت غير متسقة، أوقف استطلاع المودم الإضافي وأعد فحص Rayhunter وحده. قارن بعد كل تغيير وسجل الإصدارات والأعراض. [جامع البيانات الخلوية في RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [إعداد جهاز DagShell](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

إذا تعطلت اللوحات الثلاث، فأعد فتح صفحة إدارة Orbic الأصلية على `http://192.168.1.1` وافحص اتصال Wi-Fi والبوابة. إذا تعطلت لوحة واحدة فقط، فتحقق من المخطط والمنفذ ثم تأكد من تشغيل الخدمة. [تعليمات Verizon للإدارة الأصلية](https://www.verizon.com/support/knowledge-base-232789/)

استخدم [الأسئلة الشائعة عن توافق أجهزة Rayhunter](/articles/how-to-flash-rayhunter-devices-complete-guide/#أسئلة-الأجهزة-والتوافق) لتحديد نقطة الاتصال، و[دليل استكشاف أعطال Rayhunter](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) عند تعطل التسجيل، و[دليل تحليل أمان Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) لتفسير النتائج. التنبيه إشارة تستحق التحقيق. ولا يستبعد التشغيل الهادئ وجود مراقبة. [نتائج EFF من عمليات النشر الأولى](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## اطلب وحدة خط أساس مجهزة عند الحاجة

تعرض STS Collective ثلاثة خيارات مناسبة لطلب جهاز Orbic. اختر RayScout عندما يتوفر خيار DagShell، وتأكد من اختيار البرنامج الثابت وملصق الجهاز والملحقات المضمنة قبل الطلب. استخدم **SIMEONONSECURITY** للحصول على خصم يصل إلى 20% على المنتجات المؤهلة.

- [Orbic RC400L مجهز بـ Rayhunter وDagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic مع اختيار الحالة والبرنامج الثابت](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Orbic RC400L مفتوح الصندوق مع خيارات البرنامج الثابت](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

أنشئ خط أساس حول أول سؤال تريد الإجابة عنه. استخدم Rayhunter لإشارات الشبكة الخلوية، وDagShell لإعداد نقطة الاتصال، وRayScout لمراقبة الشبكات اللاسلكية القريبة. احتفظ بالتسجيلات وبيانات الموقع محلياً إلى أن تراجع محتواها.
