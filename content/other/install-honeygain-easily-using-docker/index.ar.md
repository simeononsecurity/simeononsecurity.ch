---
title: "كيفية تشغيل Honeygain باستخدام Docker"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "شغّل Honeygain باستخدام Docker. راجع حدود الأجهزة وتحقق من التسجيل وأوقف المشاركة."
tags: ["Honeygain", "Docker", "مشاركة اتصال الإنترنت", "عنوان IP سكني", "عرض النطاق الترددي"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "رسم توضيحي لشخص يوصل موجّه الإنترنت برزمة من النقود."
coverCaption: ""
---

يشارك Honeygain اتصالك بالإنترنت مع عملائه ويضيف رصيدًا إلى حسابك مقابل حركة البيانات المؤهلة. تتغير الأرباح تبعًا للطلب في منطقتك. استخدم صورة Docker الرسمية لتشغيل حاوية واحدة، وتحقق من تسجيل جهازك في Honeygain، وأوقف المشاركة متى شئت. [لماذا تتغير أرباح Honeygain](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "قم-بتثبيت-honey-gain-اكسب-دخلا-سلبيا-بمشاركة-الإنترنت-الخاص-بك" "تعليمات-بديلة-لـ-raspberry-pi" >}}

## المنصات المدعومة وحدود الأجهزة

تعمل صورة Honeygain الرسمية في حاويات Linux. يسرد الوسم `latest` المعماريات `linux/amd64` و`linux/386` و`linux/arm64` و`linux/arm/v7`. تحقّق من معمارية المضيف الذي يشغّل Docker قبل سحب الصورة. على Windows أو macOS، استخدم Docker Desktop مع حاويات Linux. على Raspberry Pi، تحقّق من معمارية نظام التشغيل المثبّت إلى جانب معمارية اللوحة. [الصورة الرسمية](https://hub.docker.com/r/honeygain/honeygain) · [وسوم الصورة المنشورة](https://hub.docker.com/r/honeygain/honeygain/tags)

يسمح Honeygain بـ **جهاز واحد يشارك بنشاط لكل عنوان IP عام** و**بما يصل إلى 10 أجهزة تشارك في الوقت نفسه لكل حساب**. يسري الحد نفسه على الحاويات والتطبيقات التي تستخدم الاتصال نفسه. شغّل Honeygain على اتصال لديك إذن بمشاركته فقط. [حدود الأجهزة في Honeygain](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "أنشئ-حساب-honey-gain" >}}

## إنشاء حساب Honeygain

أنشئ حسابًا إن لم يكن لديك حساب. تحتاج الحاوية إلى عنوان البريد الإلكتروني لحسابك وكلمة مرور Honeygain. إذا سجلت باستخدام Google أو Facebook، فعيّن كلمة مرور أولًا عبر إجراء إعادة تعيين كلمة المرور في Honeygain. [سجّل عبر رابط الإحالة الخاص بنا](https://r.honeygain.me/HONEY9149D) · [تعليمات إعادة تعيين كلمة مرور Honeygain](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## تثبيت Docker

ثبّت Docker Engine على Linux أو Docker Desktop على مضيف يعمل بإصدار مدعوم من Windows أو macOS. اسحب الصورة واقرأ الشروط قبل قبولها. [تعليمات تثبيت Docker](https://docs.docker.com/get-started/get-docker/) · [إعداد Honeygain على Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "تثبيت-الحاوية-docker" "فيديو-تعليمي" >}}

## تشغيل الحاوية

إذا وافقت على الشروط، فنفّذ كتلة الأوامر أدناه في Bash. استبدل `ACCOUNT_EMAIL` بعنوان بريدك الإلكتروني و`DEVICE_NAME` باسم لا يستخدمه أي جهاز آخر في حسابك. أدخل كلمة مرور Honeygain عند ظهور مطالبة الإدخال المخفي. يشغّل هذا المثال الحاوية في الخلفية دون إعادة تشغيل تلقائية.

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

تتيح لك مطالبة الإدخال المخفي كتابة الأمر دون تضمين كلمة المرور نفسها فيه. مع ذلك، يخزّن Docker وسائط التطبيق في إعدادات الحاوية، ويطّلع عليها كل من يملك صلاحية فحص هذه الحاوية عبر Docker. استخدم كلمة مرور خاصة بحساب Honeygain ومضيف Docker موثوقًا. لا تُدرج بيانات الاعتماد أو مخرجات الفحص التي لم تُحجب منها المعلومات الحساسة في النصوص البرمجية أو لقطات الشاشة أو تذاكر الدعم. [وثائق فحص Docker](https://docs.docker.com/engine/cli/formatting/)

## تأكيد تسجيل الجهاز

```bash
docker ps --filter 'name=^/honeygain$'
```

تحقّق من ظهور الحالة `Up` (قيد التشغيل). سجّل الدخول إلى لوحة تحكم Honeygain وابحث في قائمة الأجهزة عن الاسم المطابق تمامًا للقيمة `DEVICE_NAME`. تشغيل حاوية Docker وحده لا يؤكد التسجيل. إذا لم تجد الجهاز، افحص سجلات الحاوية محليًا بحثًا عن أخطاء تسجيل الدخول أو الشبكة. إذا أظهر Honeygain الرسالة `Network overused` (تجاوز حد استخدام الشبكة)، فأوقف جهاز Honeygain الآخر الذي يشارك عبر عنوان IP العام نفسه قبل إعادة المحاولة. [لوحة تحكم Honeygain](https://dashboard.honeygain.com/) · [المساعدة في حل مشكلة تجاوز حد استخدام الشبكة](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "الخلاصة" >}}

## إيقاف المشاركة

أوقف الحاوية ثم أعد تشغيل أمر التحقق من الحالة أعلاه. يُفترض ألا يظهر أي صف لـ Honeygain في قائمة الحاويات قيد التشغيل.

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

إذا انتهيت من استخدام هذا الإعداد، فأزل الحاوية المتوقفة للتخلّص من إعداداتها المحفوظة. يزيل Honeygain الأجهزة غير النشطة من لوحة التحكم بعد 14 يومًا. [إدارة Honeygain على Docker](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [سياسة إزالة الأجهزة](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[كيفية تأمين تطبيقات مشاركة اتصال الإنترنت](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
