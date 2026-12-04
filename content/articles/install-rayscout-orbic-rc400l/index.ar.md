---
title: "تثبيت RayScout على Orbic RC400L باستخدام وصول USB مصرّح به"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "شغّل العرض التجريبي لـ RayScout أو ثبّت المحور على Orbic RC400L مع صلاحية إدارية مصرّح بها عبر USB."
genre: ["أمن الشبكات اللاسلكية", "الخصوصية", "تشخيص الشبكات"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "التثبيت"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "رسم توضيحي تحريري لنقطة اتصال صغيرة موصولة بحاسوب محمول عبر USB."
coverCaption: ""
---

ثبّت RayScout بنسخ محور ARMv7 الخاص بالمشروع إلى Orbic RC400L، على أن **تكون جلسة تصحيح USB الحالية مخوّلة مسبقًا بصلاحيات المسؤول**. شغّل المحور في المقدمة وافتح لوحة المعلومات عبر إعادة توجيه USB. إذا كان جهاز Orbic بإعداداته الأصلية أو لم يكن الجهاز يملك صلاحية إدارية مسبقة، فابدأ بعرض سطح المكتب التجريبي أدناه. يعرض الواجهة نفسها مع ملاحظات محاكاة.

يتناول هذا الدليل الإصدار **v1.0.1**. ملفات سطح المكتب التنفيذية هي مثبتات لأنظمة التشغيل الخاصة بها. الملف المنفصل `rayscout-linux-armv7` هو ملف المحور الثنائي المستخدم هنا. تختلف خيارات القوائم بين المثبّت وملف README المرتبط بالوسم، ويعتمد مثبّت الشبكة على مسار وصول ذي امتيازات إلى الجهاز. تستخدم خطوات النسخ المباشر أدناه جلسة USB الحالية. تمت مراجعتها مقابل المصدر المرتبط بالوسم. لم يُتحقق بعد من التشغيل على الجهاز. [إصدار RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## تحقّق من الجهاز ونزّل الملفات

1. اقرأ ملصق الجهاز. استخدم **Orbic RC400L** يعمل عليه EFF Rayhunter. يحتاج RC400LX المشابه في الشكل أو أي جهاز آخر يدعمه Rayhunter إلى أدلة توافق خاصة به. [متطلبات RayScout للأجهزة](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. صدّر تسجيلات Rayhunter التي تحتاج إليها واحفظها بعيدًا عن نقطة الاتصال. اشحن الجهاز وصله بحاسوب عبر كابل USB يدعم نقل البيانات، مع تثبيت Android Debug Bridge ‏(ADB) على الحاسوب. [أدوات التحكم بالتسجيل لدى EFF](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [وثائق Android Debug Bridge](https://developer.android.com/tools/adb)
3. نزّل `rayscout-linux-armv7` من الإصدار المرتبط بالوسم وملف [`rules.json` من الوسم نفسه](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). احسب SHA-256 للملف الثنائي باستخدام `shasum -a 256 rayscout-linux-armv7` على macOS أو `sha256sum rayscout-linux-armv7` على Linux أو `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` في PowerShell. قارن القيمة كاملةً مع `digest` الخاص بملف ARMv7 في [بيانات إصدار GitHub v1.0.1](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). يؤكد التطابق أن التنزيل يطابق الملف المنشور.

## انقل المحور وشغّله عبر USB

تحقّق من جلسة USB على حاسوبك. صِل جهاز Orbic وحده لهذا الإجراء. تابع عندما يعرض ADB الجهاز المتوقع بالحالة `device` وتعرض الواجهة الحالية `uid=0`. إذا أظهر ADB الحالة `unauthorized` أو أعادت الواجهة معرّف مستخدم مختلفًا، فتوقف قبل نسخ الملفات. [وثائق أجهزة ADB والواجهة الطرفية](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

في المجلد الذي يحتوي على الملفين اللذين نزّلتهما، احفظ النص التالي باسم `config.json`. يرتبط المستمعان بواجهة loopback على الجهاز. يستخدم المثال مجلد بيانات مستقلًا ويبقي إعادة توجيه GPS متوقفة أثناء فحص لوحة المعلومات.

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

أنشئ مجلد تجهيز جديدًا. تثبّت هذه الخطوات نسخة مستقلة من الملف الثنائي وتُبقي إعدادات بدء التشغيل والجدار الناري كما هي. [مصدر إعداد RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

تابع فقط إذا طبع ADB **Staging directory created**. نفّذ الأوامر أدناه بالترتيب وتوقف إذا فشل نقل ملف أو تغيير صلاحية.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

في واجهة Orbic الطرفية، شغّل المحور في المقدمة.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

اترك هذه النافذة مفتوحة. في نافذة طرفية ثانية، أعد توجيه المنفذ إلى الحاسوب. يمنع الخيار `--no-rebind` أداة ADB من استبدال إعادة توجيه موجودة لمنفذ الحاسوب. [مرجع أوامر ADB](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

بعد نجاح إعادة التوجيه، افتح **`http://127.0.0.1:8090`** على الحاسوب المتصل. إذا أبلغ ADB عن تعارض، فتوقف وافحص التعيين الموجود. تحقّق من تحميل لوحة المعلومات وعرضها لحالة Rayhunter. قارن الحالة بلوحة Rayhunter عبر Wi-Fi لنقطة الاتصال. يختبر ظهور رصد جديد لنقطة الوصول الخاصة بك مسار الجمع. انتظر تحديث أدوات الجمع واستخدم سجل المقدمة لتشخيص المشكلات.

عند الانتهاء، اضغط **Ctrl+C** في النافذة التي يعمل فيها RayScout. إذا أنشأت إعادة التوجيه أعلاه، فأزلها بالأمر `adb forward --remove tcp:8090`. تبقى ملفات التجهيز وأي جلسة محفوظة في `/data/rayscout-local`. يتطلب هذا الإجراء تشغيل المحور يدويًا بعد إعادة التشغيل. يستخدم التثبيت المُعد للوصول عبر Wi-Fi العنوان **`http://192.168.1.1:8090`** افتراضيًا. تستخدم تهيئة USB هذه عنوان الحاسوب الذي أعادت ADB توجيهه. [مصدر بدء RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [وثائق لوحة RayScout](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## جرّب لوحة المعلومات دون جهاز Orbic

على macOS أو Linux، ثبّت سلسلة أدوات Go مدعومة. يشترط هذا المكوّن Go 1.22 كحد أدنى. نزّل مصدر v1.0.1 وفك ضغطه في مجلد جديد، ثم انتقل إلى `orbic-hub` وابنِ الملف التنفيذي للمحور. استخدم إعدادًا منفصلًا كي تحتفظ النسخة التجريبية باتصالات HTTP ومدخل GPS وملفات الجلسة محليًا. [تثبيت Go](https://go.dev/doc/install) · [مكوّن RayScout](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

افتح **`http://127.0.0.1:8090`** وانتظر الملاحظات المحاكاة. أكد اختبار على حاسوب Mac بمعالج Apple Silicon عمل لوحة العرض التجريبي وملاحظات العينة. يذكر المصدر المرتبط بالوسم v1.0.1 داخليًا الإصدار `1.0.0`، لذا حدّد ملف التنزيل باستخدام الوسم أو قيمة digest المنشورة. أوقف العرض التجريبي بالضغط على **Ctrl+C**. [بدء عرض RayScout التجريبي](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## ابدأ بالعتاد المناسب

تقدم STS Collective [أجهزة Orbic مجهزة مع محدد للبرنامج الثابت](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). ابحث عن RayScout عندما يذكر العرض DagShell. إذا كنت تخطط لتثبيت المحور بنفسك، فتحقّق من ملصق RC400L والوصول الإداري الحالي عبر USB قبل الطلب. استخدم **SIMEONONSECURITY** للحصول على خصم يصل إلى 20% على المنتجات المؤهلة.

اقرأ [ما الذي يضيفه RayScout إلى Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/) قبل إضافة مستشعرات أو تصديرات. استخدم [دليل مختبر خصوصية Orbic](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) لفحص الخدمات الثلاث، أو [دليل استكشاف أخطاء Rayhunter وإصلاحها](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) لتشخيص التسجيلات والجهاز.
