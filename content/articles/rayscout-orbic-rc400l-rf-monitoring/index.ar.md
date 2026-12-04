---
title: "RayScout على Orbic RC400L: مراقبة Wi-Fi والشبكات الخلوية"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "تعرّف على طريقة جمع RayScout بين رصد Wi-Fi والشبكات الخلوية على Orbic RC400L وتنبيهات EFF Rayhunter."
genre: ["أمن الشبكات اللاسلكية", "الخصوصية", "تشخيص الشبكات"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "مراقبة Wi-Fi", "أمن الشبكات الخلوية"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "رسم توضيحي تحريري لنقطة اتصال صغيرة بجانب أنماط منفصلة لإشارات Wi-Fi والشبكات الخلوية."
coverCaption: ""
---
يحوّل RayScout جهاز Orbic RC400L إلى لوحة محلية لرصد Wi-Fi والشبكات الخلوية. يعمل مشروع Go المستقل من AnubisDarkwatch إلى جانب EFF Rayhunter ويجلب تنبيهات محددة من Rayhunter. فائدته الأساسية هي توفير السياق. ترى البيئة اللاسلكية القريبة ونتائج Rayhunter في مكان واحد، ثم تفتح Rayhunter لمراجعة تسجيل الإشارات الخلوية الأصلي. [مشروع RayScout](https://github.com/anubisdarkwatch/RayScout)

إذا كان بحثك يقتصر على مراقبة الشبكات الخلوية، فابدأ بـ Rayhunter. أضف RayScout عندما تساعدك ملاحظات Wi-Fi أو عمليات التصدير المرتبطة بالموقع أو مستشعرات Bluetooth الاختيارية على الإجابة عن سؤال محدد. يستعرض هذا الدليل الإصدار 1.0.1 من RayScout، الصادر في 2 ديسمبر 2026. تستند الميزات أدناه إلى المصدر المعلّم ووثائق المشروع. [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## ما الذي يرَصده RayScout

| المُدخل | RC400L بإعداداته الافتراضية | ما تتوقعه |
| --- | --- | --- |
| Wi-Fi | نعم | رصد نقاط الوصول على النطاقين 2.4 و5 غيغاهرتز، مع تلميحات إلى الشركة المصنّعة اعتمادًا على بادئات عناوين MAC. |
| الشبكة الخلوية | نعم | معلومات الخلية من المودم وملخص منفصل لتنبيهات Rayhunter. |
| Bluetooth Low Energy | أضف مستشعرًا | يرسل الجهاز المرافق XIAO ESP32-S3 الموثّق ملاحظات Bluetooth إلى المركز. |
| GPS | أضف مصدرًا للموقع | يوفّر هاتف أو جهاز مرافق متوافق الموقع للتسجيل الجغرافي. |
| LoRa | أضف أجهزة متوافقة | يرسل مرحّل Wio-SX1262 الاختياري التنبيهات عبر الراديو. |

يستخدم RayScout أدوات فحص Wi-Fi في نقطة الاتصال ويستطلع المودم دوريًا للحصول على معلومات الخلية. قد يرسل فحص Wi-Fi حركة الاستكشاف المعتادة. ويرسل مرحّل LoRa عندما تستخدمه للتنبيهات. جهاز RC400L نقطة اتصال LTE. دعم RayScout لقراءة حقول خلوية أحدث لا يضيف راديو 5G إلى جهاز Orbic. [وثائق RayScout للإصدار](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [دليل Orbic Speed 4G](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## لماذا تُبقي Rayhunter مثبتًا

**يحلل Rayhunter إشارات الشبكة الخلوية الخاصة بنقطة الاتصال** بحثًا عن أنماط مرتبطة بمحاكيات أبراج الاتصالات. **يلخّص RayScout بعض نتائج Rayhunter** ويعرضها إلى جانب ملاحظاته الخاصة. افتح التسجيل الأصلي في Rayhunter عندما تحتاج إلى اسم الاستدلال أو التوقيت أو الالتقاط. تغيّر الخلية في RayScout وتحذير Rayhunter دليلان مختلفان. ولا يحدد أي منهما مشغّل جهاز إرسال قريب. [مقدمة EFF عن Rayhunter](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [نتائج EFF من الاستخدامات المبكرة](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

لنفترض أن نقطة الوصول الخاصة بك ظهرت بعنوان راديو ثانٍ بعد إضافة عقدة شبكية mesh. يتيح لك RayScout مقارنة الملاحظات. تحقّق من قائمة أجهزة الراديو في الموجّه قبل اعتبار الإدخال الجديد غير متوقع. وإذا أبلغ Rayhunter عن حدث خلوي في الوقت نفسه، فافحصه وسجّله بشكل منفصل. لا يكفي تزامن الوقت وحده لربط الحدثين.

## قراءة لوحة المعلومات والتعامل مع عمليات التصدير

على شبكة Wi-Fi الخاصة بنقطة Orbic، افتح **`http://192.168.1.1:8090`** لـ RayScout و **`http://192.168.1.1:8080`** لـ Rayhunter. يستخدم كلاهما HTTP. اعتبر شبكة نقطة الاتصال حدًا للوصول، ولا تعرض الواجهتين على شبكات مشتركة أو عامة. يوفّر خادم RayScout إعدادات وخيارات تصدير إلى جانب الملاحظات. [وثائق لوحة RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [دليل واجهة Rayhunter على الويب](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

يوفّر RayScout عمليات تصدير **WiGLE CSV وGeoJSON وKML** مع إمكانية رفع البيانات إلى جهات خارجية. ابدأ بتصدير محلي. راجع الإحداثيات ومعرّفات الراديو قبل المشاركة. قد يتضمن السجل الملتقط قرب أجهزتك شبكات قريبة أو يربط ملاحظاتك بمنزلك أو مسار سفرك. [وثائق RayScout للإصدار](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

لعمل **محلي فقط**، اترك بيانات اعتماد الرفع فارغة واحظر الوصول إلى الإنترنت قبل فتح **Live Map & Radar (الخريطة المباشرة والرادار)**. تعرض علامة التبويب Street Map (خريطة الشوارع) افتراضيًا، وتطلب مربعات خرائط خارجية عند توفر موقع. يعمل عرض رادار RSSI دون اتصال. [مصدر خريطة RayScout والرادار](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## اختيار الخطوة التالية

ابدأ بـ [دليل إعداد RayScout](/articles/install-rayscout-orbic-rc400l/) لتشغيل لوحة محاكاة أو إضافة المركز إلى RC400L تديره بالفعل. راجع [مختبر خصوصية Orbic بثلاث لوحات](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) لمعرفة دور DagShell وترتيب التحقق من كل خدمة. تتناول [مقارنة أجهزة Rayhunter](/articles/rayhunter-device-comparison-2026-complete-review/) خيارات الأجهزة. ويشرح [دليل تحليل أمان Rayhunter](/articles/rayhunter-security-analysis-best-practices-2026/) مراجعة التسجيلات.

**إفصاح المتجر.** لشراء جهاز Orbic مجهز، راجع [قائمة STS Collective مع اختيار البرنامج الثابت](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). ابحث عن RayScout في القوائم التي تتضمن خيار DagShell وتأكد من اختيار البرنامج الثابت قبل الطلب. استخدم **SIMEONONSECURITY** للحصول على خصم يصل إلى 20% على المنتجات المؤهلة.
