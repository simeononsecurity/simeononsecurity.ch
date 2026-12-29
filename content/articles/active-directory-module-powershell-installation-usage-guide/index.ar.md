---
title: "إدارة Active Directory باستخدام PowerShell"
date: 2023-07-25
toc: true
draft: false
description: اكتشف كيفية تثبيت واستخدام وحدة Active Directory لـ PowerShell بفعالية لتبسيط مهام إدارة Active Directory في Windows.
genre:
- تكنولوجيا
- ويندوز
- PowerShell
- Active Directory
- الإدارة
- البرمجة النصية
- تكنولوجيا المعلومات
- الأتمتة
- خادم ويندوز
- مايكروسوفت
tags:
- وحدة Active Directory لـ PowerShell
- استيراد وحدة Active Directory في PowerShell
- وحدة Active Directory لـ Windows PowerShell
- تثبيت Active Directory PowerShell
- تثبيت Active Directory PowerShell
- تثبيت وحدة Active Directory PowerShell على Windows 10
- تثبيت وحدة Active Directory PowerShell على Windows 10
- الحصول على وحدة Active Directory PowerShell
- إدارة AD
- Active Directory في ويندوز
- أوامر PowerShell
- استرجاع معلومات AD
- إنشاء كائنات AD
- تعديل كائنات AD
- إدارة أمان AD
- إدارة مستخدمي AD
- إدارة مجموعات AD
- إدارة وحدات تنظيمية AD
- البرمجة النصية في PowerShell
- إدارة خادم ويندوز
- Microsoft PowerShell
- أتمتة مهام AD
- تثبيت وحدة PowerShell
- دليل إدارة AD
- إدارة Active Directory
- إدارة أمان AD
- أتمتة PowerShell
- أوامر Active Directory PowerShell
- مرجع أوامر PowerShell
cover: /img/cover/active-directory-module-powershell-installation-usage-guide.webp
coverAlt: رسم توضيحي لشاشة كمبيوتر تعرض وحدة تحكم PowerShell مع أوامر ملونة، محاطة بتمثيلات مجردة لحسابات المستخدمين والمجموعات، على خلفية داكنة.
coverCaption: افتح قوة إدارة Active Directory باستخدام PowerShell.
lastmod: 2026-12-29
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

تعني الرسالة الأولى أن PowerShell لم يعثر على الأمر. افحص الوحدة ثم بيئة الأوامر ثم الاتصال بالمجال. يعني خطأ الاستيراد أن بيئة الأوامر الحالية لم تجد ملف وحدة صالحًا.

افتح Windows PowerShell 5.1 (`powershell.exe`) على الجهاز الذي ستستخدم عليه الأوامر. تعني القائمة الفارغة غالبًا أن مكوّن RSAT غير مثبت أو أن الوحدة خارج مسار بحث البيئة الحالية.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

إذا كانت الوحدة غائبة، فاتبع خطوات التثبيت المناسبة أدناه قبل استيرادها.

استورد الوحدة وتحقق من الأمر في البيئة نفسها. يُتوقع ظهور `Get-ADDomain` ومصدره `ActiveDirectory`. لا يتطلب الاستيراد صلاحيات المسؤول المحلي.

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

إذا نجح الاستيراد في Windows PowerShell 5.1 وفشل في PowerShell 7 (`pwsh.exe`)، فتحقق من إصدار Windows وRSAT في [جدول توافق الوحدات من Microsoft](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility). استخدم جلسة 5.1 العاملة حتى تعالج اختلاف البيئة أو مسار الوحدة.

## التحقق من الاتصال بوحدة تحكم المجال

إذا توفر الأمر ولم يجد خادمًا افتراضيًا يشغّل Active Directory Web Services (ADWS)، فافحص شبكة المؤسسة أو VPN وخادم DNS الخاص بـ AD والمنفذ TCP 9389 لوحدة تحكم معروفة. استبدل اسم المضيف في المثال. تؤكد `TcpTestSucceeded : True` اتصال TCP. يتطلب الاستعلام أيضًا بيانات اعتماد سارية وإذن قراءة.

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## المقدمة

اليوم، إدارة وصيانة حسابات المستخدمين، مجموعات الأمان، والموارد الأخرى في بيئة Active Directory (AD) على Windows تتطلب عمليات فعالة ومبسطة. يوفر PowerShell، لغة البرمجة النصية القوية التي طورتها مايكروسوفت، **وحدة Active Directory** لتسهيل مهام إدارة AD. تقدم هذه الوحدة العديد من الأوامر التي تمكن المسؤولين من أتمتة العمليات المختلفة وإدارة AD بفعالية. في هذه المقالة، سنستعرض كيفية تثبيت واستخدام وحدة Active Directory لـ PowerShell.

## تثبيت وحدة Active Directory لـ PowerShell

لبدء استخدام وحدة Active Directory لـ PowerShell، يجب التأكد من تثبيتها على نظامك. قد تختلف عملية التثبيت حسب نظام التشغيل. فيما يلي خطوات تثبيت الوحدة على **Windows 10**، **Windows 11**، و**Windows Server**:

### ويندوز 10 وويندوز 11 - PowerShell

في إصدارات Pro أو Enterprise المدعومة من Windows 10 و11، افحص الحالة من جلسة Windows PowerShell بصلاحيات مرتفعة. إذا ظهرت `NotPresent`، فاتبع [خطوات Microsoft لتثبيت RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) لأدوات AD DS وAD LDS. الحالة المتوقعة بعد التثبيت هي `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

شغّل الأمر التالي فقط إذا كانت الميزة غائبة، ثم أعد فحص الحالة.

1. افتح **Windows PowerShell** بصلاحيات المسؤول.
2. نفذ الأمر التالي لتثبيت الوحدة:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. انتظر حتى تكتمل عملية التثبيت. بمجرد الانتهاء، يمكنك البدء في استخدام وحدة Active Directory.

### خادم ويندوز

على Windows Server، افحص الميزة من جلسة Windows PowerShell بصلاحيات مرتفعة. إذا لزم الأمر، ثبّت ميزة PowerShell الخاصة بـ AD عبر [تعليمات RSAT لخادم Windows](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools).

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

شغّل الأمر التالي فقط إذا كانت الميزة غائبة، ثم أعد فحص الحالة.

1. افتح **Windows PowerShell** بصلاحيات المسؤول.
2. نفذ الأمر التالي لتثبيت الوحدة:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. انتظر حتى تكتمل عملية التثبيت. بمجرد الانتهاء، يمكنك البدء في استخدام وحدة Active Directory.

### الأنظمة غير المتصلة بالإنترنت

للجهاز غير المتصل، استخدم مصدرًا معتمدًا للميزات عند الطلب يطابق إصدار Windows أو مصدر الميزات المعتمد لـ Windows Server.

راجع سكربت المجتمع الاختياري واستخدمه فقط إذا وافقت مؤسستك عليه.
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## استيراد وحدة Active Directory في PowerShell

قبل أن تتمكن من استخدام وحدة Active Directory في PowerShell، تحتاج إلى استيرادها في الجلسة الحالية. اتبع الخطوات التالية لاستيراد الوحدة:

1. افتح جلسة **Windows PowerShell** عادية بعد تثبيت RSAT.
2. نفذ الأمر التالي لاستيراد الوحدة:

```powershell
Import-Module ActiveDirectory
```

3. سيتم استيراد وحدة Active Directory، ويمكنك الآن الوصول إلى أوامرها ووظائفها.

## استخدام وحدة Active Directory لـ PowerShell

بعد استيراد وحدة Active Directory، يمكنك الاستفادة من مجموعة الأوامر الغنية لأداء مهام إدارية مختلفة. إليك نظرة على بعض الأوامر الشائعة ووظائفها:

### استرجاع معلومات Active Directory

لإدارة بيئة Active Directory (AD) بفعالية، تحتاج إلى استرجاع معلومات حول كائنات AD المختلفة، مثل المستخدمين، المجموعات، والوحدات التنظيمية (OUs). يوفر PowerShell أوامر قوية تبسط عملية الاسترجاع.

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps): يتيح لك هذا الأمر استرجاع معلومات مفصلة عن مستخدمي AD. يمكنك الحصول على خصائص مثل اسم المستخدم، اسم العرض، عنوان البريد الإلكتروني، والمزيد. على سبيل المثال، لاسترجاع جميع المستخدمين الذين تبدأ أسماؤهم بـ "johndoe"، يمكنك تنفيذ الأمر التالي:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  سيُرجع هذا الأمر قائمة بكائنات المستخدمين التي تطابق الفلتر المحدد.

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps): باستخدام أمر Get-ADGroup، يمكنك جلب معلومات عن مجموعات AD. يوفر الوصول إلى تفاصيل مثل اسم المجموعة، الأعضاء، الوصف، والمزيد. على سبيل المثال، لاسترجاع جميع مجموعات الأمان في بيئة AD، يمكنك تنفيذ الأمر التالي:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  سيعرض هذا قائمة بمجموعات الأمان في Active Directory.

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps): يستخدم أمر Get-ADOrganizationalUnit لاسترجاع معلومات عن الوحدات التنظيمية (OUs) في AD. يسمح بالوصول إلى خصائص مثل اسم الوحدة التنظيمية، الوصف، الوحدة التنظيمية الأم، والمزيد. لاسترجاع جميع الوحدات التنظيمية في النطاق، يمكنك استخدام الأمر التالي:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  عند تنفيذ هذا الأمر، ستظهر قائمة بجميع الوحدات التنظيمية في Active Directory.

باستخدام هذه الأوامر القوية، يمكنك بسهولة استرجاع معلومات محددة عن مستخدمي AD، المجموعات، والوحدات التنظيمية، مما يتيح إدارة فعالة وفعالة لبيئة Active Directory الخاصة بك.


تتيح لك هذه الأوامر استرجاع خصائص محددة، تصفية النتائج، وإجراء استعلامات متقدمة لجلب المعلومات المطلوبة.

استخدم مجال اختبار معتمَدًا وحسابًا مفوّضًا بأقل الصلاحيات المطلوبة. استخدم هويات اختبار موجودة ووحدة تنظيمية أصلية للاختبار. تستخدم أمثلة الكتابة `-WhatIf` لمعاينة التغيير. لا تحذف المعلَمة من أمر بعينه إلا بعد تأكيد الهدف والحصول على موافقة. يُنشأ حساب المستخدم الجديد في حالة تعطيل. استبدل الأسماء والمسارات في الأمثلة بقيم بيئة الاختبار.

### إنشاء وإدارة كائنات Active Directory

عند العمل مع Active Directory (AD)، توفر وحدة Active Directory في PowerShell أوامر قوية لإنشاء وإدارة كائنات AD. إليك نظرة على بعض الأوامر الأساسية لإنشاء مستخدمي AD، المجموعات، والوحدات التنظيمية (OUs).

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps): يتيح لك هذا الأمر إنشاء مستخدم جديد في AD. يمكنك تحديد خصائص مثل اسم المستخدم، كلمة المرور، عنوان البريد الإلكتروني، والمزيد. على سبيل المثال، لإنشاء مستخدم جديد باسم المستخدم "john.doe" واسم العرض "John Doe"، يمكنك استخدام الأمر التالي:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  سينشئ هذا الأمر مستخدمًا جديدًا في Active Directory.

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps): يمكّنك أمر New-ADGroup من إنشاء مجموعة جديدة في AD. يمكنك تعيين خصائص مثل اسم المجموعة، الوصف، نطاق المجموعة، والمزيد. لإنشاء مجموعة جديدة باسم "Marketing" مع وصف، يمكنك تنفيذ الأمر التالي:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  سينشئ هذا الأمر مجموعة جديدة في Active Directory.

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps): باستخدام الأمر New-ADOrganizationalUnit، يمكنك إنشاء وحدة تنظيمية جديدة في Active Directory. يمكنك تحديد خصائص مثل اسم الوحدة التنظيمية، الوحدة التنظيمية الأصل، والمزيد. على سبيل المثال، لإنشاء وحدة تنظيمية جديدة باسم "المبيعات" تحت وحدة "الأقسام"، يمكنك تشغيل الأمر التالي:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  سيقوم هذا الأمر بإنشاء وحدة تنظيمية جديدة في هيكل Active Directory.

باستخدام هذه الأوامر، يمكنك بسهولة إنشاء مستخدمين جدد في AD، مجموعات، ووحدات تنظيمية بالخصائص والتكوينات المطلوبة، مما يتيح إدارة فعالة لبيئة Active Directory الخاصة بك.


### تعديل كائنات Active Directory

عندما يتعلق الأمر بتعديل خصائص وسمات كائنات Active Directory (AD) الموجودة، يوفر لك موديل Active Directory في PowerShell عدة أوامر مفيدة. فيما يلي نظرة على هذه الأوامر لتعديل مستخدمي AD، المجموعات، والوحدات التنظيمية (OUs).

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps): يتيح لك الأمر Set-ADUser تعديل خصائص مستخدم AD. يمكنك تحديث سمات مثل اسم العرض، عنوان البريد الإلكتروني، رقم الهاتف، والمزيد. على سبيل المثال، لتغيير رقم هاتف مستخدم باسم المستخدم "john.doe"، يمكنك استخدام الأمر التالي:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  سيقوم هذا الأمر بتعديل رقم الهاتف للمستخدم المحدد في Active Directory.

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps): باستخدام الأمر Set-ADGroup، يمكنك تعديل خصائص مجموعة AD. يمكنك تحديث سمات مثل وصف المجموعة، العضوية، نطاق المجموعة، والمزيد. لتغيير وصف مجموعة باسم "التسويق" إلى "فريق التسويق"، يمكنك تنفيذ الأمر التالي:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  سيقوم هذا الأمر بتحديث وصف المجموعة المحددة في Active Directory.

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps): يتيح لك الأمر Set-ADOrganizationalUnit تعديل خصائص وحدة تنظيمية في AD. يمكنك تغيير سمات مثل اسم الوحدة التنظيمية، الوصف، والمزيد. على سبيل المثال، لتعديل وصف وحدة تنظيمية باسم "المبيعات" إلى "قسم المبيعات"، يمكنك تشغيل الأمر التالي:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  سيقوم هذا الأمر بتحديث وصف الوحدة التنظيمية المحددة في هيكل Active Directory.

باستخدام هذه الأوامر، يمكنك بسهولة تعديل خصائص وسمات كائنات AD، وإجراء التحديثات والتعديلات اللازمة لتلبية متطلبات مؤسستك.


### إدارة أمان Active Directory

بالإضافة إلى إدارة كائنات Active Directory (AD)، يوفر لك موديل Active Directory في PowerShell أوامر مخصصة للتعامل مع الجوانب الأمنية في AD. تساعد هذه الأوامر المسؤولين على إدارة وصول المستخدمين، عضويات المجموعات، والمهام المتعلقة بكلمات المرور بكفاءة داخل بيئة AD.

فيما يلي بعض الأوامر الشائعة المتعلقة بالأمان:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps): يتيح لك هذا الأمر إضافة أعضاء إلى مجموعة AD. من خلال تحديد المجموعة وحسابات المستخدمين أو المجموعات التي تريد إضافتها، يمكنك إدارة التحكم في الوصول بسهولة. على سبيل المثال، لإضافة مستخدم باسم "JohnDoe" إلى مجموعة "المديرون"، يمكنك استخدام الأمر التالي:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps): باستخدام هذا الأمر، يمكنك إزالة أعضاء من مجموعة AD. من خلال تحديد المجموعة وحسابات المستخدمين أو المجموعات التي تريد إزالتها، يمكنك إدارة عضويات المجموعات بفعالية. على سبيل المثال، لإزالة مستخدم باسم "JaneSmith" من مجموعة "المطورون"، يمكنك استخدام الأمر التالي:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps): يتيح لك هذا الأمر تعيين كلمة مرور لمستخدم AD. من خلال تحديد حساب المستخدم وتوفير كلمة مرور جديدة، يمكنك فرض سياسات كلمات المرور وضمان مصادقة المستخدم بشكل آمن. إليك مثالاً على تعيين كلمة مرور جديدة لمستخدم باسم "AmyJohnson":

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

باستخدام هذه الأوامر المتعلقة بالأمان، يمكن للمسؤولين إدارة وصول المستخدمين، عضويات المجموعات، وسياسات كلمات المرور بفعالية داخل بيئة Active Directory.

## مثال على سكربت لموديل Active Directory في PowerShell

يعاين السكربت كل مثال على حدة. تحتاج الأمثلة اللاحقة إلى كائنات اختبار موجودة لأن المعاينة لا تنشئها. اختبر أمرًا واحدًا في كل مرة.

```powershell
# استيراد وحدة Active Directory
Import-Module ActiveDirectory

# استرداد معلومات Active Directory
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# إنشاء مستخدم جديد في Active Directory
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# إنشاء مجموعة جديدة في Active Directory
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# إنشاء وحدة تنظيمية جديدة في Active Directory
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# تعديل كائنات Active Directory
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# إدارة أمان Active Directory
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## فحوصات RSAT وPowerShell الحالية

توزّع Microsoft الآن وحدة Active Directory عبر أدوات إدارة الخوادم عن بُعد (RSAT). في إصدارات Windows العميلة المدعومة، ثبّت الميزة عند الطلب من جلسة PowerShell بصلاحيات مرتفعة:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

في Windows Server، استخدم سير عمل ميزات الخادم الذي توثقه Microsoft:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

تحقق من الوحدة قبل تشغيل الأوامر الإدارية:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

يوضح [مرجع وحدة ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) أن RSAT يوفّر الوحدة ويسرد أوامر cmdlet المتاحة. استخدم الإصدار الموافق لنظام التشغيل المضيف. يتطلب PowerShell 7 مراعاة التوافق، لذلك اختبر الوحدة على محطة عمل غير إنتاجية قبل تغيير سير عمل إداري قائم.

كتوصية تشغيلية، استخدم `-WhatIf` عندما يدعمه الأمر، وقيّد الاستعلامات باستخدام `-Server` عندما يكون لوحدة تحكم مجال محددة أهمية، واطلب أقل قدر من الأذونات اللازمة للمهمة. توثّق PowerShell الوسيط `-WhatIf` ضمن [المعاملات العامة](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters). تجنب وضع كلمات المرور في سجل الأوامر أو السكربتات. استخدم مطالبة آمنة عبر [Get-Credential](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential)، أو مخزن أسرار محميًا، أو حساب خدمة مفوضًا مع إجراء موثق لتدوير بيانات الاعتماد.

## الخاتمة

في الختام، يُعد **موديل Active Directory لـ PowerShell** أداة قوية تتيح إدارة فعالة ومريحة لـ Windows Active Directory. من خلال تثبيت واستيراد الموديل، تحصل على مجموعة شاملة من **الأوامر** التي تبسط مختلف المهام المتعلقة بـ AD.

مع موديل Active Directory، يمكنك تنفيذ العديد من العمليات مثل استرجاع المعلومات عن كائنات AD، إنشاء كائنات جديدة، تعديل الخصائص، وإدارة الأمان. يساعد هذا الموديل المسؤولين على أتمتة المهام الإدارية، تبسيط سير العمل، وضمان سير عمل سلس لبيئات Active Directory.

باستخدام **PowerShell** و**موديل Active Directory**، يمكنك تعزيز قدرات إدارة AD وتحسين كفاءة عمليات إدارة AD. سواء كنت مسؤول نظام، محترف تكنولوجيا معلومات، أو مدير Active Directory، يزودك موديل Active Directory بالأدوات اللازمة لإدارة بنية AD الخاصة بك بفعالية.

استفد من قوة **PowerShell** و**موديل Active Directory** لتبسيط مهام إدارة AD، زيادة الإنتاجية، والحفاظ على بيئة Active Directory آمنة ومنظمة بشكل جيد.

## المراجع

- [Install-WindowsFeature cmdlet - مستندات مايكروسوفت](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - مستندات مايكروسوفت](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [أوامر Active Directory في PowerShell - مستندات مايكروسوفت](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## التحقق من الوصول باستعلام للقراءة فقط

شغّل [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) بحساب مسموح له بقراءة المجال. استبدل `example.com` باسم DNS للمجال، و`dc01.example.com` باسم وحدة تحكم المجال. تعكس القيمتان في النتيجة مجالَك. يتحقق الاستعلام من الوصول إلى الدليل عبر المجال نفسه.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
