---
title: "مقارنة Windows Server 2019 و2022 ومتى تقيّم إصدار 2025"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "قارن Windows Server 2019 و2022، وراجع مواعيد الدعم، واختر مسار ترقية أو ترحيل يناسب حمل العمل."
tags: ["Windows Server 2022", "ترقية", "أعمال", "أمان", "إدارة", "أتمتة", "أداء", "قابلية التوسع", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "غرفة خوادم تضم صفوفاً من الخوادم التي تعمل بنظام Windows Server 2022. الخوادم مرتبة جيداً ومضاءة، بما يوحي ببنية تقنية مُدارة بكفاءة."
coverCaption: ""
---

## المقدمة

اختر إصدارًا لكل حمل عمل. أبقِ Windows Server 2019 مؤقتًا إذا منعت الترقية تبعية موثقة. انتقل إلى 2022 إذا كان المورّد يدعمه ولم يعتمد 2025 بعد. قيّم 2025 أولًا لعمليات النشر الجديدة أو لأحمال العمل التي تأكد توافقها.

## اختر بين 2019 و2022 و2025

| القرار | متى تختاره | نهاية الدعم الموسّع من Microsoft |
| --- | --- | --- |
| البقاء على [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) | يمنع تطبيق أو برنامج تشغيل ضروري الانتقال. واصل تثبيت التصحيحات وحدد موعدًا للترحيل. | 9 يناير 2029 |
| الانتقال إلى [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) | يدعم المورّد إصدار 2022 ولم يعتمد 2025 بعد. | 14 أكتوبر 2031 |
| تقييم [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) | يدعم حمل العمل والأجهزة والمورّد الإصدار الأحدث، أو تخطط لنشر جديد. | 14 نوفمبر 2034 |

[تواريخ خدمة Windows Server المنشورة من Microsoft](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## ميزات أمان محسّنة

يُفعّل Windows Server 2022 بروتوكول TLS 1.3 افتراضيًا في طبقة البروتوكول. يجب أن تدعمه التطبيقات أيضًا. تعتمد حماية النواة الآمنة على توافق الأجهزة والبرامج الثابتة وبرامج التشغيل والإعدادات. راجع [الميزات الجديدة في Windows Server 2022](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022).

## إدارة وأتمتة محسّنتان

تدير Windows Admin Center خوادم Server 2019 أيضًا. أضافت Microsoft أدوات لفحص ميزات النواة الآمنة المتاحة وتفعيلها في Server 2022. اختبر أتمتة التحديث والنسخ الاحتياطي والاستعادة على الإصدار المستهدف.

## أداء وقابلية توسع أفضل

تذكر Microsoft حدًا أقصى يبلغ 48 تيرابايت من الذاكرة و2048 نواة منطقية في Server 2022 على الأجهزة المدعومة. هذه حدود المضيف. قِس معدل النقل وزمن الاستجابة لحمل عملك قبل توقع تحسن في الأداء.

## تحقق من مسار الترقية حسب الدور ونوع النشر

للخوادم خارج نظام المجموعات، تذكر Microsoft مسار ترقية مباشرة في الموضع من 2019 إلى 2022 أو 2025 باستخدام وسائط التثبيت. تحقق من الدور والإصدار ونوع التثبيت واللغة في [جدول مسارات الترقية](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate).

تتقدم الترقية المتدرجة لنظام تشغيل مجموعة تجاوز الفشل إصدارًا واحدًا في كل مرة، من 2019 إلى 2022 ثم إلى 2025. راجع [جدول الأدوار والميزات](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features) لمعرفة الإجراء الملائم. استخدم الترقية المتدرجة فقط لأحمال العمل المؤهلة مثل Hyper-V ضمن مجموعة أو خادم الملفات القابل للتوسّع أفقيًا. استخدم Lifecycle Manager لمجموعات تجاوز الفشل على Azure Local.

يبيّن جدول الأدوار أن خادم DNS وخادم DHCP وخادم الويب (IIS) تدعم جميعها الترقية في الموضع والترحيل. اختر الترحيل لنقل الدور إلى مضيف آخر.

بالنسبة إلى Active Directory Domain Services، تفضّل Microsoft [إضافة وحدة تحكم مجال جديدة ثم إزالة دور وحدة التحكم القديمة](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers). للجهاز الظاهري على Azure، اتبع [إجراء ترقية الأجهزة الظاهرية في Azure](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) وتحقق من متطلبات الأقراص المُدارة.

## الخلاصة

ابدأ بتقييم 2025 لأحمال العمل المتوافقة. اختر 2022 إذا اقتضى التوافق ذلك. ضع موعدًا نهائيًا لكل استثناء يبقي 2019. تحقق من المسار واختبر الاستعادة وسجّل شروط التراجع قبل جدولة التغيير.
