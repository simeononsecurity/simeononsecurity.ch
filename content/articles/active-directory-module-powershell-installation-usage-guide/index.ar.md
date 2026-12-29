---
title: "إدارة Active Directory باستخدام PowerShell"
date: 2023-07-25
toc: true
draft: false
description: "ثبّت RSAT أو تحقق منه، وشخّص غياب أوامر Active Directory ومشكلات اتصال المجال، ثم أكّد الوصول باستعلام للقراءة فقط."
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

## تثبيت وحدة Active Directory لـ PowerShell

افتح Windows PowerShell 5.1 (`powershell.exe`) على الجهاز الذي ستستخدم عليه الأوامر. تعني القائمة الفارغة غالبًا أن مكوّن RSAT غير مثبت أو أن الوحدة خارج مسار بحث البيئة الحالية.

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### ويندوز 10 وويندوز 11 - PowerShell

في إصدارات Pro أو Enterprise المدعومة من Windows 10 و11، افحص الحالة من جلسة Windows PowerShell بصلاحيات مرتفعة. إذا ظهرت `NotPresent`، فاتبع [خطوات Microsoft لتثبيت RSAT](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) لأدوات AD DS وAD LDS. الحالة المتوقعة بعد التثبيت هي `Installed`.

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

شغّل الأمر التالي فقط إذا كانت الميزة غائبة، ثم أعد فحص الحالة.

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### خادم ويندوز

على Windows Server، افحص الميزة من جلسة Windows PowerShell بصلاحيات مرتفعة. إذا لزم الأمر، ثبّت ميزة PowerShell الخاصة بـ AD عبر [تعليمات RSAT لخادم Windows](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools).

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

شغّل الأمر التالي فقط إذا كانت الميزة غائبة، ثم أعد فحص الحالة.

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### الأنظمة غير المتصلة بالإنترنت

للجهاز غير المتصل، استخدم مصدرًا معتمدًا للميزات عند الطلب يطابق إصدار Windows أو مصدر الميزات المعتمد لـ Windows Server.

## استيراد وحدة Active Directory في PowerShell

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

## استخدام وحدة Active Directory لـ PowerShell

استخدم حساب مجال لديه الصلاحيات المطلوبة. يغطي مرجع Microsoft أيضًا إنشاء الكائنات وتعديلها وعضوية المجموعات.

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

## المراجع

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## التحقق من الوصول باستعلام للقراءة فقط

شغّل [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) بحساب مسموح له بقراءة المجال. استبدل `example.com` باسم DNS للمجال، و`dc01.example.com` باسم وحدة تحكم المجال. تعكس القيمتان في النتيجة مجالَك. يتحقق الاستعلام من الوصول إلى الدليل عبر المجال نفسه.

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
