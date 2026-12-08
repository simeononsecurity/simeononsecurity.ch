---
title: "التعدين الفعّال لـ Spacemesh باستخدام عدة وحدات GPU"
date: 2023-08-18
lastmod: 2026-12-08
toc: true
draft: false
description: "تعرّف على كيفية تحسين تعدين Spacemesh باستخدام عدة وحدات GPU مع خوارزمية PoST الصديقة للبيئة وتعظيم مكافآتك."
genre: ["العملات الرقمية", "سلسلة الكتل", "التعدين", "التقنية", "لامركزي", "تعدين GPU", "إثبات المساحة والزمن", "صديق للبيئة", "نصائح العملات الرقمية", "الأصول الرقمية"]
tags: ["Spacemesh", "التعدين", "وحدات GPU", "إثبات المساحة والزمن", "العملات الرقمية", "سلسلة الكتل", "صديق للبيئة", "لامركزي", "خوارزمية PoST", "دليل التعدين", "نصائح العملات الرقمية", "المكافآت", "التحسين", "موفّر للطاقة", "تعدين GPU", "الأصول الرقمية", "التقنية", "اللامركزية", "إثبات المساحة", "تعدين المساحة والزمن", "تعظيم كفاءة التعدين", "عملة رقمية صديقة للبيئة", "شبكة Spacemesh", "إعداد تعدين GPU", "التعدين بعدة وحدات GPU", "تعدين لامركزي على سلسلة الكتل", "نصائح تعدين العملات الرقمية", "تعدين فعّال بوحدات GPU", "خوارزمية إثبات المساحة والزمن", "مكافآت العملات الرقمية"]
cover: "/img/cover/spacemesh-mining-gpus.webp"
coverAlt: "رسم توضيحي بأسلوب الكرتون يُظهر عدة وحدات GPU تعمل معًا لتعدين Spacemesh."
coverCaption: "عدّن بذكاء، وعدّن بشكل أنظف للبيئة!"
ref: ["/other/spacemesh-mining-eco-friendly-decentralized-rewards"]
---

## مقدمة

Spacemesh منصة عملات رقمية رائدة تستخدم خوارزمية توافق موفّرة للطاقة تُعرف باسم "إثبات المساحة والزمن" (PoST) للتعدين، وتقدّم بديلاً صديقًا للبيئة لعملات إثبات العمل (PoW) التقليدية مثل Bitcoin. إذا كانت لديك عدة وحدات GPU وكنت مهتمًا بتعدين Spacemesh، فسيرشدك هذا الدليل الشامل عبر عملية تعظيم إمكانات التعدين لديك باستخدام تطبيق postcli القوي.

{{< youtube id="_-OLJi3-038" >}}

## مراحل تعدين SpaceMesh ومتطلباتها

### المرحلة الأولى لتعدين SpaceMesh: رسم مساحة التخزين

*تبدأ رحلة تعدين Spacemesh برسم مساحة التخزين، وهي خطوة أولى حاسمة.*

- *المتطلبات:* لا غنى عن **وحدة GPU عالية الأداء** للحصول على رسم مثالي، وأسرع خيار هو GTX 4090. **لاحظ** أن الأمر يستغرق عادةً نحو **يومين لرسم 1 تيرابايت**. لا يُدعم الرسم بعدة وحدات GPU بشكل أصلي، لكن نصوصًا مبتكرة من المجتمع مكّنت من ذلك.

### المرحلة الثانية لتعدين SpaceMesh: العثور على إثبات داخل التخزين الموجود

*كل 14 يومًا، يحصل المعدّنون على فرصة لاكتشاف إثبات داخل التخزين الموجود، وهي عملية تتطلب اهتمامًا دقيقًا بجوانب محددة من العتاد.*

- *نظرة عامة على العملية:* يُقرأ القرص، ويجب أن يجد المعالج إثباتًا داخل التخزين للتأهل للمشاركة والمكافآت اللاحقة في الفترة القادمة. تشمل العوامل الحاسمة **تخصيص المعالج**، إضافة إلى **سرعات قراءة القرص**.

- *العتاد الأمثل:* يتيح استخدام **نواة Ryzen** حديثة التعامل بكفاءة مع هذه العملية، مع تحقيق حد أدنى من الإثبات قدره **256 غيغابايت** خلال ساعة واحدة. تسمح النافذة الكاملة بـ 12 × 256 غيغابايت لكل نواة معالج. من الضروري التأكد من أن نظامك يمتلك **سرعات كتابة** كافية.

- *توقعات الأداء:* في نظام Ryzen بثماني أنوية، توقّع القدرة على تقديم **12 تيرابايت في 12 ساعة** لتجربة تعدين سلسة.


## المتطلبات المسبقة

قبل الخوض في عملية التعدين، تأكد من توفر المتطلبات المسبقة التالية:

1. **عدة وحدات GPU:** تأكد من أن لديك وحدتين GPU على الأقل قادرتين على التعامل مع تعدين Spacemesh بفعالية. من المثالي أن تكون كل وحدات GPU التي تستخدمها متطابقة. لا يُدعم استخدام عدد فردي من وحدات GPU إلا عند تشغيل النصوص أدناه يدويًا.

| الاسم                                                    | الوصف                                                             |
|---------------------------------------------------------|-------------------------------------------------------------------------|
| {{< centerbutton href="https://amzn.to/3NgmefN" >}}NVIDIA GeForce RTX 3060 Ti{{< /centerbutton >}} | وحدة GPU قوية من الفئة المتوسطة بأداء ممتاز مقابل سعرها.  6 أيام لكل تيرابايت     |
| {{< centerbutton href="https://amzn.to/3R6FM7k" >}}NVIDIA GeForce RTX 3080 Ti{{< /centerbutton >}} | وحدة GPU من الفئة العليا بأداء من الطراز الأول، مثالية لعشاق الألعاب. 3,5 أيام لكل تيرابايت |
| {{< centerbutton href="https://amzn.to/3GvHYR1" >}}NVIDIA GeForce RTX 3090{{< /centerbutton >}}    | وحدة GPU رائدة تقدّم أداءً لا مثيل له للألعاب والمهام.   3 أيام لكل تيرابايت |
| {{< centerbutton href="https://amzn.to/3ReYzxe" >}}NVIDIA GeForce RTX 4060 Ti{{< /centerbutton >}} | أحدث وحدة GPU وتقدّم أداءً أفضل بنحو 20% من RTX 3060 Ti، بقيمة ممتازة. 5 أيام لكل تيرابايت |

2. **التخزين:** 

- [محركات USB 3.0 SATA](https://amzn.to/41aZlzY) (100Mb/Sec)
- [محركات SATA داخلية](https://amzn.to/3uNSAbj) (200Mb/Sec)
- [محركات SSD](https://amzn.to/47NSVcu) (500Mb/Sec)
- [محركات NVME SSD](https://amzn.to/3Nh5WTY) (3000-7000Mb/sec)

4. **تطبيق postcli:** نزّل تطبيق postcli من [هنا](https://github.com/spacemeshos/post/) وتأكد من تثبيته بشكل صحيح وأنه متاح في مسار بيئة نظامك.

## تعدين Spacemesh بعدة وحدات GPU

لبدء تعدين Spacemesh بعدة وحدات GPU، اتبع هذه الخطوات البسيطة:

______

### الخطوة 1: تهيئة المتغيرات

{{< youtube id="dHFNG7SyuqM" >}}

افتح محرر نصوص أو محرر نصوص PowerShell واضبط المتغيرات القابلة للتهيئة وفقًا لمتطلباتك. 

يتضمن النص المرفق بعض المتغيرات التي يمكنك تعديلها، ويمكن الحصول على الباقي من ملف json أو ملف key.bin الذي تحصل عليه عند بدء التعدين في تطبيق spacemech GUI:

- **قيم خاصة**:
  يمكن الحصول على هذه القيم من ملف `postdata_metadata.json` في المجلد عند استخدامك go-spacemesh أو تطبيق GUI.

  يمكن الحصول على هذه القيم من ملف metadata.json في المجلد عند استخدامك go-spacemesh أو تطبيق GUI. لكننا نحتاج إلى تغيير ترميزها. 
  1. استخرج القيم المشفرة بـ base64 من ملف json وانتقل إلى [مفكك ترميز base64](https://cryptii.com/pipes/text-to-base64) هذا.
  2. في أداة الترميز، ستحوّل مُعرّفات العقدة والالتزام واحدًا تلو الآخر من metadata.json باستخدام text > base64 decode > bytes, hexadecimal, none. ناتج هذا التحويل هو القيمة التي تحتاجها.

  > **ملاحظة**: *نقوم الآن بتحويلها لك في نسخة Windows من النص. إذا كانت لديك النسخة القديمة، أو نسخة Linux، أو كنت ترغب في معرفة المزيد، فيرجى مشاهدة الفيديو أعلاه.*

  - `$commitmentAtxId`: استبدل هذا بمعرّف ATX للالتزام الخاص بك، وهو معرّف فريد لالتزامك بالمشاركة في شبكة Spacemesh. 
  *يجب تحويله من ملف `postdata_metadata.json` الخاص بك باستخدام التعليمات أعلاه إذا كنت تستخدم Linux، وإلا فيرجى نسخه مباشرة من ملف json.*

  - `$nodeId`: استبدل هذا بمعرّف العقدة الخاص بك.
  *يجب تحويله من ملف `postdata_metadata.json` الخاص بك باستخدام التعليمات أعلاه إذا كنت تستخدم Linux أو باستخدام آخر 64 حرفًا في ملف `key.bin`، وإلا فيرجى نسخه مباشرة من ملف json.*

- **قيم قياسية**
  يمكن تغيير هذه القيم يدويًا إلى ما تريد. استخدم الحس السليم. حدد عدد وحدات GPU وانسخ القيم والصقها إذا كانت مختلفة عن ملف `postdata_metadata.json`.

  - `$numGpus`: اضبط عدد وحدات GPU التي تريد استخدامها للتعدين. على سبيل المثال، `2` لوحدتين.

  - `$LabelsPerUnit`: اضبط عدد التسميات لكل وحدة تخزين. القيمة الافتراضية هي `4294967296`.

  - `$MaxFileSize`: اضبط الحد الأقصى لحجم الملف. القيمة الافتراضية هي `2147483648`.

  - `$numUnits`: اضبط عدد وحدات التخزين المراد تعدينها. القيمة الافتراضية هي `16`. كل `num` يعادل **64 غيغابايت** من مساحة الرسم.

  - `$datadir`: اضبط مسار دليل البيانات حيث ستُخزّن بيانات التعدين.

  - `$postcliPath`: اضبط المسار الدقيق لملف `postcli.exe` القابل للتنفيذ.

______

### الخطوة 2: تنفيذ النص

احفظ النص مع المتغيرات المحددة ونفّذه في PowerShell. سيقسّم النص عبء التعدين تلقائيًا بين وحدات GPU المحددة، مما يحسّن كفاءة التعدين.

#### Windows

{{< youtube id="OdqIK7N0loE" >}}

```powershell
## المتغيرات القابلة للتهيئة
$numGpus = 2
$commitmentAtxId = ""
$nodeId = ""
$LabelsPerUnit = 4294967296
$MaxFileSize = 2147483648
$numUnits = 16
$datadir = "C:\root\post\data"
$postcliPath = "S:\postcli.exe" #يجب أن يكون هذا المسار الكامل إلى ملف postcli.exe القابل للتنفيذ.

####################################
# تحويل البيانات المنسوخة من postdata_metadata.json. لا تعدّل
try{
    # فك ترميز Base64 إلى بايتات
    $commitmentAtxIdBytes = [System.Convert]::FromBase64String($commitmentAtxId)
    # تحويل البايتات إلى ست عشري
    $commitmentAtxIdHex = -join ($commitmentAtxIdBytes | ForEach-Object { $_.ToString("X2") })
    # أخذ أول 64 حرفًا (32 بايت)
    $commitmentAtxId = $commitmentAtxIdHex.Substring(0, 64)
    # عرض نتائج التحويل
    Write-Output "CommitmentAtxId بعد التحويل: $commitmentAtxId"
}
Catch{
    Write-Output "تعذّر تحويل CommitmentAtxId، تتم محاولة تمريره كما هو..."
    $commitmentAtxId = $commitmentAtxId
}

try{
    # تحويل NodeId من ست عشري إلى بايتات
    $nodeIdBytes = [System.Convert]::FromBase64String($nodeId)
    # تحويل البايتات إلى ست عشري
    $nodeIdHex = -join ($nodeIdBytes | ForEach-Object { $_.ToString("X2") })
    # أخذ أول 64 حرفًا (32 بايت)
    $nodeId = $nodeIdHex.Substring(0, 64)
    # عرض نتائج التحويل
    Write-Output "NodeId بعد التحويل: $nodeId"
    ####################################
}
Catch{
    Write-Output "تعذّر تحويل nodeId، تتم محاولة تمريره كما هو..."
    $nodeId = $nodeId
}

$countBy = ($numUnits * 32) / $numGpus
$rangeCount = $numGpus
Write-Output "إذا تم الأمر يدويًا، فيمكنك استخدام النطاقات التالية"

for ($i = 1; $i -le $rangeCount; $i++) `
{
    $rangeStart = ($i - 1) * $countBy
    $rangeEnd = $rangeStart + $countBy - 1

    Write-Output "النطاق $i fromFile = $rangeStart, toFile = $rangeEnd"
}

foreach ($gpuIndex in 0..($numGpus - 1)) {
    # حساب نطاق الملفات لكل وحدة GPU مع الإزاحة المكتملة
    $fromFile = [int][math]::floor(($gpuIndex * ($numUnits * 32 / $numGpus)) + $completedOffset)
    $toFile = [int][math]::floor((($gpuIndex + 1) * ($numUnits * 32 / $numGpus)) - 1 + $completedOffset)

    Start-Process -FilePath "$postcliPath" -ArgumentList "-provider $gpuIndex", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", $fromFile, "-toFile", $toFile
}
```

##### تعديل نص Spacemesh اليدوي على Windows

إذا أردت حساب النطاقات يدويًا لاستكشاف الأخطاء والحصول على رؤية أكبر، فيمكنك تعطيل حلقة foreach في النص أعلاه أو حذفها، وسيطبع النطاقات لك فقط لتشغيل النص أعلاه يدويًا.

ما ينبغي أن يعطيك شيئًا مثل:

```txt
إذا تم الأمر يدويًا، فيمكنك استخدام النطاقات التالية                                                         
النطاق 1 fromFile = 0, toFile = 511                                                                        
النطاق 2 fromFile = 512, toFile = 1023                                                                     
```   

يمكنك بعد ذلك أخذ أمر start-process من حلقة foreach وقصه من كتلة الحلقة foreach، 
وتعيين رقم `provider` وقيم `fromFile` و`toFile` المطلوبة يدويًا ولصقها يدويًا في نوافذ طرفية مختلفة.
يتيح لك هذا أيضًا رسم مساحة على عدة أنظمة إذا استفدت من التخزين الشبكي.

```bash
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 0", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 0, "-toFile", 511
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 1", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 512, "-toFile", 1023
```


#### Linux
```bash
#!/bin/bash

# المتغيرات القابلة للتهيئة
numGpus=2
commitmentAtxId=""
nodeId=""
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=16
datadir="\root\post\data"

# النص
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```

### الخطوة 2.5: متقدمة اختيارية - تنفيذ النص

#### Linux متقدم

##### نص Linux المتقدم

```bash
#!/bin/bash

# المتغيرات القابلة للتهيئة
desiredSizeGiB=1024 # 1 TiB
datadir="/root/post/data"
commitmentAtxId=""
nodeId=""

## قيم تلقائية
desiredSizeBytes=$(($desiredSizeGiB * 1024 * 1024 * 1024))
numGpus=$(nvidia-smi --query-gpu=name --format=csv,noheader | wc -l)
numGpus=$(($numGpus + 0)) # التحويل إلى عدد صحيح
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=$(($desiredSizeGiB / 64))           # 64 GiB لكل وحدة
numUnits=$(($numUnits + 0))                  # التحويل إلى عدد صحيح

# نص لتشغيل postcli لكل وحدة GPU
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```
______

### الخطوة 3: مراقبة تقدّم التعدين

بعد تشغيل النص، يمكنك مراقبة تقدّم التعدين. سيبدأ تطبيق postcli في استخدام وحدات GPU المحددة لتعدين Spacemesh بخوارزمية PoST. ستُخصّص لكل وحدة GPU مجموعة محددة من وحدات التخزين لضمان توزيع العمل بعدالة.

______

## حاسبة Spacemesh: تعظيم إمكانات التعدين لديك

{{< figure src="sos-spacemesh-calculator.webp" alt="صورة لموقع spacemeshcalculator.com" link="https://www.spacemeshcalculator.com/" >}}


تعد [**حاسبة Spacemesh**](https://www.spacemeshcalculator.com/) أداة لا غنى عنها لمن يبدأون في تعدين Spacemesh (SMH). صُممت هذه الحاسبة لتبسيط تجربة التعدين، وتتيح للمستخدمين إدخال مساحة القرص التي اختاروها والحصول على تقديرات مفصّلة للأرباح الشهرية واليومية المحتملة بعملة SMH. وبمراعاة بيانات حاسمة مثل Netspace الحالي وترتيب Smesher وCoinbases، تقدّم الحاسبة رؤية للمشهد التنافسي في تعدين Spacemesh. والجدير بالذكر أنها تراعي مواصفات العتاد، فتقدم توصيات بشأن اختيار وحدات GPU وأوقات الرسم. تؤدي هذه الأداة الديناميكية دورًا محوريًا في إعداد المعدّنين المحتملين للمشهد المتطوّر للعملات الرقمية اللامركزية، وتقدّم رؤى قيّمة عن الأرباح المحتملة داخل شبكة Spacemesh.

______

## الخاتمة

تعدين Spacemesh بعدة وحدات GPU طريقة فعّالة للمساهمة في الشبكة مع تعظيم إمكانات عتادك. وباستخدام نص PowerShell المرفق مع تطبيق postcli، يمكنك تعدين Spacemesh بخوارزمية PoST بسلاسة دون الحسابات المستهلكة للطاقة التي تتطلبها العملات القائمة على PoW.

تذكّر دائمًا بإبقاء تطبيق postcli محدّثًا والبقاء على اطلاع بأي تغييرات أو تحديثات على شبكة Spacemesh. تعدين سعيد!

## المراجع

1. [موقع Spacemesh الرسمي](https://spacemesh.io/)
2. [مستودع Spacemesh على GitHub](https://github.com/spacemeshos/)
3. [تطبيق Spacemesh POST CLI](https://github.com/spacemeshos/post)
4. [بدء استخدام Spacemesh](https://spacemesh.io/start/)
5. [الأسئلة الشائعة عن Spacemesh](https://spacemesh.io/resources/)
6. [منشور SpaceMeshOS GPU](https://github.com/spacemeshos/gpu-post)
