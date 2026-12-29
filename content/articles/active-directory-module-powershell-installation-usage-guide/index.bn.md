---
title: "PowerShell দিয়ে অ্যাক্টিভ ডিরেক্টরি প্রশাসন"
date: 2023-07-25
toc: true
draft: false
description: আপনার উইন্ডোজ অ্যাক্টিভ ডিরেক্টরি প্রশাসন কাজগুলো সহজ করার জন্য PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল কীভাবে কার্যকরভাবে ইনস্টল এবং ব্যবহার করবেন তা আবিষ্কার করুন।
genre:
- প্রযুক্তি
- উইন্ডোজ
- PowerShell
- অ্যাক্টিভ ডিরেক্টরি
- প্রশাসন
- স্ক্রিপ্টিং
- আইটি
- স্বয়ংক্রিয়করণ
- উইন্ডোজ সার্ভার
- মাইক্রোসফট
tags:
- PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল
- PowerShell এ অ্যাক্টিভ ডিরেক্টরি মডিউল ইম্পোর্ট করুন
- উইন্ডোজ PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল
- অ্যাক্টিভ ডিরেক্টরি PowerShell ইনস্টল
- অ্যাক্টিভ ডিরেক্টরি PowerShell ইনস্টল করুন
- PowerShell এ উইন্ডোজ 10 এ অ্যাক্টিভ ডিরেক্টরি মডিউল ইনস্টল করুন
- উইন্ডোজ 10 এ অ্যাক্টিভ ডিরেক্টরি PowerShell মডিউল ইনস্টল করুন
- অ্যাক্টিভ ডিরেক্টরি PowerShell মডিউল পান
- AD প্রশাসন
- উইন্ডোজ অ্যাক্টিভ ডিরেক্টরি
- PowerShell cmdlet
- AD তথ্য পুনরুদ্ধার করুন
- AD অবজেক্ট তৈরি করুন
- AD অবজেক্ট পরিবর্তন করুন
- AD নিরাপত্তা পরিচালনা করুন
- AD ব্যবহারকারী ব্যবস্থাপনা
- AD গ্রুপ ব্যবস্থাপনা
- AD OU ব্যবস্থাপনা
- PowerShell স্ক্রিপ্টিং
- উইন্ডোজ সার্ভার প্রশাসন
- মাইক্রোসফট PowerShell
- AD কাজ স্বয়ংক্রিয় করুন
- PowerShell মডিউল ইনস্টলেশন
- AD প্রশাসন গাইড
- অ্যাক্টিভ ডিরেক্টরি ব্যবস্থাপনা
- AD নিরাপত্তা ব্যবস্থাপনা
- PowerShell স্বয়ংক্রিয়করণ
- অ্যাক্টিভ ডিরেক্টরি PowerShell কমান্ড
- PowerShell cmdlet রেফারেন্স
cover: /img/cover/active-directory-module-powershell-installation-usage-guide.webp
coverAlt: একটি কম্পিউটার স্ক্রিনের চিত্র যেখানে একটি PowerShell কনসোল রঙিন cmdlet সহ দেখানো হয়েছে, চারপাশে ব্যবহারকারী অ্যাকাউন্ট এবং গ্রুপের বিমূর্ত প্রতিনিধিত্ব, একটি গা dark ় পটভূমির বিরুদ্ধে।
coverCaption: PowerShell দিয়ে অ্যাক্টিভ ডিরেক্টরি প্রশাসনের শক্তি উন্মুক্ত করুন।
lastmod: 2026-12-29
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

প্রথম বার্তার অর্থ PowerShell কমান্ডটি খুঁজে পায়নি। মডিউল, শেল ও ডোমেইন সংযোগ পর্যায়ক্রমে যাচাই করুন। ইম্পোর্ট ত্রুটি জানায় যে বর্তমান শেল বৈধ মডিউল ফাইল খুঁজে পায়নি।

যে কম্পিউটারে cmdlet ব্যবহার করবেন সেখানে Windows PowerShell 5.1 (`powershell.exe`) খুলুন। তালিকা খালি হলে সাধারণত RSAT অনুপস্থিত অথবা মডিউলটি শেলের অনুসন্ধানপথে নেই।

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

মডিউল অনুপস্থিত হলে ইম্পোর্টের আগে নিচের প্রযোজ্য ইনস্টলেশনের ধাপ অনুসরণ করুন।

একই শেলে মডিউল ইম্পোর্ট করে কমান্ডটি পরীক্ষা করুন। `Get-ADDomain`-এর উৎস `ActiveDirectory` হওয়া উচিত। ইম্পোর্টের জন্য স্থানীয় প্রশাসকের অধিকার লাগে না।

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

ইম্পোর্ট Windows PowerShell 5.1-এ সফল হলেও PowerShell 7 (`pwsh.exe`)-এ ব্যর্থ হলে Windows ও RSAT সংস্করণের জন্য [Microsoft-এর মডিউল সামঞ্জস্য তালিকা](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) দেখুন। শেল বা মডিউল পাথের পার্থক্য মেটানো পর্যন্ত 5.1 সেশন ব্যবহার করুন।

## ডোমেইন কন্ট্রোলারের সঙ্গে সংযোগ পরীক্ষা করুন

কমান্ডটি থাকলেও Active Directory Web Services (ADWS) চালানো ডিফল্ট সার্ভার না পেলে প্রতিষ্ঠানের নেটওয়ার্ক বা VPN, AD DNS এবং পরিচিত ডোমেইন কন্ট্রোলারের TCP 9389 পরীক্ষা করুন। উদাহরণের হোস্টনাম বদলান। `TcpTestSucceeded : True` TCP সংযোগ নিশ্চিত করে। কোয়েরির জন্য বৈধ পরিচয়পত্র ও পড়ার অনুমতি দরকার।

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## পরিচিতি

আজকের দিনে উইন্ডোজ অ্যাক্টিভ ডিরেক্টরি (AD) পরিবেশে ব্যবহারকারী অ্যাকাউন্ট, নিরাপত্তা গ্রুপ এবং অন্যান্য সম্পদ পরিচালনা ও রক্ষণাবেক্ষণ করার জন্য দক্ষ এবং সরলীকৃত প্রক্রিয়া প্রয়োজন। মাইক্রোসফট দ্বারা উন্নত একটি শক্তিশালী স্ক্রিপ্টিং ভাষা PowerShell, AD প্রশাসন কাজগুলো সহজ করার জন্য **অ্যাক্টিভ ডিরেক্টরি মডিউল** প্রদান করে। এই মডিউলটি অনেক cmdlet সরবরাহ করে যা প্রশাসকদের বিভিন্ন অপারেশন স্বয়ংক্রিয় করতে এবং AD কার্যকরভাবে পরিচালনা করতে সক্ষম করে। এই নিবন্ধে, আমরা PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল ইনস্টলেশন এবং ব্যবহারের বিষয়ে আলোচনা করব।

## PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল ইনস্টলেশন

PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল ব্যবহার শুরু করার জন্য, আপনাকে নিশ্চিত করতে হবে যে এটি আপনার সিস্টেমে ইনস্টল করা আছে। ইনস্টলেশন প্রক্রিয়া আপনার অপারেটিং সিস্টেমের উপর নির্ভর করে পরিবর্তিত হতে পারে। এখানে **উইন্ডোজ 10**, **উইন্ডোজ 11**, এবং **উইন্ডোজ সার্ভার** এ মডিউল ইনস্টল করার ধাপগুলো দেওয়া হলো:

### উইন্ডোজ 10 এবং উইন্ডোজ 11 - PowerShell

সমর্থিত Windows 10 বা 11 Pro বা Enterprise সংস্করণে উচ্চতর অধিকারসহ Windows PowerShell সেশনে অবস্থা দেখুন। `NotPresent` দেখা গেলে AD DS ও AD LDS টুলের জন্য [Microsoft-এর RSAT ইনস্টলেশনের ধাপ](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) অনুসরণ করুন। পরে `Installed` দেখা উচিত।

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

ফিচার অনুপস্থিত হলেই নিচের কমান্ড চালান, তারপর আবার অবস্থা যাচাই করুন।

1. প্রশাসনিক অধিকার সহ **উইন্ডোজ PowerShell** খুলুন।
2. মডিউল ইনস্টল করতে নিম্নলিখিত কমান্ডটি চালান:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. ইনস্টলেশন সম্পন্ন হওয়া পর্যন্ত অপেক্ষা করুন। শেষ হলে, আপনি অ্যাক্টিভ ডিরেক্টরি মডিউল ব্যবহার শুরু করতে পারবেন।

### উইন্ডোজ সার্ভার

Windows Server-এ উচ্চতর অধিকারসহ Windows PowerShell সেশনে ফিচারটি পরীক্ষা করুন। দরকার হলে [Windows Server-এর RSAT নির্দেশনা](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) অনুযায়ী AD PowerShell ফিচার ইনস্টল করুন।

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

ফিচার অনুপস্থিত হলেই নিচের কমান্ড চালান, তারপর আবার অবস্থা যাচাই করুন।

1. প্রশাসনিক অধিকার সহ **উইন্ডোজ PowerShell** খুলুন।
2. মডিউল ইনস্টল করতে নিম্নলিখিত কমান্ডটি চালান:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. ইনস্টলেশন সম্পন্ন হওয়া পর্যন্ত অপেক্ষা করুন। শেষ হলে, আপনি অ্যাক্টিভ ডিরেক্টরি মডিউল ব্যবহার শুরু করতে পারবেন।

### অফলাইন সিস্টেম

অফলাইন কম্পিউটারে Windows রিলিজের সঙ্গে মেলে এমন অনুমোদিত Features on Demand উৎস বা Windows Server-এর অনুমোদিত ফিচার উৎস ব্যবহার করুন।

ঐচ্ছিক কমিউনিটি স্ক্রিপ্টটি পর্যালোচনা করুন এবং প্রতিষ্ঠানের অনুমোদন পেলেই ব্যবহার করুন।
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## PowerShell এ অ্যাক্টিভ ডিরেক্টরি মডিউল ইম্পোর্ট করা

PowerShell এ অ্যাক্টিভ ডিরেক্টরি মডিউল ব্যবহার করার আগে, আপনাকে এটি আপনার বর্তমান সেশনে ইম্পোর্ট করতে হবে। মডিউল ইম্পোর্ট করার জন্য নিচের ধাপগুলো অনুসরণ করুন:

1. RSAT ইনস্টলের পর সাধারণ **Windows PowerShell** সেশন খুলুন।
2. মডিউল ইম্পোর্ট করতে নিম্নলিখিত কমান্ডটি চালান:

```powershell
Import-Module ActiveDirectory
```

3. অ্যাক্টিভ ডিরেক্টরি মডিউল ইম্পোর্ট হয়ে যাবে, এবং এখন আপনি এর cmdlet এবং ফাংশনগুলো অ্যাক্সেস করতে পারবেন।

## PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল ব্যবহার

অ্যাক্টিভ ডিরেক্টরি মডিউল ইম্পোর্ট করার পর, আপনি এর সমৃদ্ধ cmdlet সেট ব্যবহার করে বিভিন্ন প্রশাসনিক কাজ করতে পারবেন। এখানে কিছু সাধারণ ব্যবহৃত cmdlet এবং তাদের কার্যকারিতা দেখানো হলো:

### অ্যাক্টিভ ডিরেক্টরি তথ্য পুনরুদ্ধার

একটি কার্যকর অ্যাক্টিভ ডিরেক্টরি (AD) পরিবেশ পরিচালনার জন্য, আপনাকে বিভিন্ন AD অবজেক্ট যেমন ব্যবহারকারী, গ্রুপ, এবং অর্গানাইজেশনাল ইউনিট (OU) সম্পর্কে তথ্য পুনরুদ্ধার করতে হবে। PowerShell শক্তিশালী cmdlet সরবরাহ করে যা পুনরুদ্ধার প্রক্রিয়াকে সহজ করে।

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps): এই cmdlet আপনাকে AD ব্যবহারকারীদের বিস্তারিত তথ্য পুনরুদ্ধার করতে দেয়। আপনি ব্যবহারকারীর নাম, প্রদর্শন নাম, ইমেইল ঠিকানা এবং আরও অনেক বৈশিষ্ট্য পেতে পারেন। উদাহরণস্বরূপ, "johndoe" দিয়ে শুরু হওয়া সমস্ত ব্যবহারকারী পুনরুদ্ধার করতে নিম্নলিখিত কমান্ডটি চালাতে পারেন:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  এই কমান্ডটি নির্দিষ্ট ফিল্টারের সাথে মেলে এমন ব্যবহারকারী অবজেক্টের একটি তালিকা প্রদান করবে।

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps): Get-ADGroup cmdlet দিয়ে আপনি AD গ্রুপ সম্পর্কে তথ্য পেতে পারেন। এটি গ্রুপের নাম, সদস্য, বিবরণ এবং আরও অনেক কিছু সম্পর্কে তথ্য দেয়। উদাহরণস্বরূপ, AD পরিবেশের সমস্ত নিরাপত্তা গ্রুপ পুনরুদ্ধার করতে নিম্নলিখিত কমান্ডটি চালান:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  এটি অ্যাক্টিভ ডিরেক্টরির নিরাপত্তা গ্রুপগুলোর একটি তালিকা প্রদান করবে।

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps): Get-ADOrganizationalUnit cmdlet AD OU সম্পর্কে তথ্য পুনরুদ্ধার করতে ব্যবহৃত হয়। এটি OU নাম, বিবরণ, প্যারেন্ট OU এবং আরও অনেক বৈশিষ্ট্য অ্যাক্সেস করতে দেয়। ডোমেইনের সমস্ত OU পুনরুদ্ধার করতে নিম্নলিখিত কমান্ডটি ব্যবহার করুন:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  এই কমান্ডটি চালালে অ্যাক্টিভ ডিরেক্টরির সমস্ত OU এর একটি তালিকা প্রদর্শিত হবে।

এই শক্তিশালী cmdlet গুলো ব্যবহার করে, আপনি AD ব্যবহারকারী, গ্রুপ এবং OU সম্পর্কে নির্দিষ্ট তথ্য সহজেই পুনরুদ্ধার করতে পারবেন, যা আপনার অ্যাক্টিভ ডিরেক্টরি পরিবেশের দক্ষ প্রশাসন এবং ব্যবস্থাপনা সক্ষম করে।


এই cmdlet গুলো আপনাকে নির্দিষ্ট বৈশিষ্ট্য পুনরুদ্ধার করতে, ফলাফল ফিল্টার করতে এবং কাঙ্ক্ষিত তথ্য পেতে উন্নত অনুসন্ধান করতে দেয়।

অনুমোদিত ল্যাব ডোমেইন এবং শুধু প্রয়োজনীয় অর্পিত অনুমতিসহ অ্যাকাউন্ট ব্যবহার করুন। বিদ্যমান পরীক্ষামূলক পরিচয় ও প্যারেন্ট টেস্ট OU ব্যবহার করুন। লেখার উদাহরণগুলোতে `-WhatIf` দিয়ে পরিবর্তনের পূর্বরূপ দেখা যায়। লক্ষ্য নিশ্চিত করে পরিবর্তনের অনুমতি পাওয়ার পরেই একটি নির্দিষ্ট কমান্ড থেকে প্যারামিটারটি বাদ দিন। নতুন ব্যবহারকারী নিষ্ক্রিয় অবস্থায় তৈরি হয়। উদাহরণের নাম ও পাথের জায়গায় আপনার ল্যাবের মান দিন।

### অ্যাক্টিভ ডিরেক্টরি অবজেক্ট তৈরি এবং পরিচালনা

অ্যাক্টিভ ডিরেক্টরি (AD) নিয়ে কাজ করার সময়, PowerShell এর অ্যাক্টিভ ডিরেক্টরি মডিউল AD অবজেক্ট তৈরি এবং পরিচালনার জন্য শক্তিশালী cmdlet সরবরাহ করে। এখানে AD ব্যবহারকারী, গ্রুপ এবং অর্গানাইজেশনাল ইউনিট (OU) তৈরি করার জন্য কিছু গুরুত্বপূর্ণ cmdlet দেখানো হলো।

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps): এই cmdlet দিয়ে আপনি একটি নতুন AD ব্যবহারকারী তৈরি করতে পারেন। আপনি ব্যবহারকারীর নাম, পাসওয়ার্ড, ইমেইল ঠিকানা এবং আরও অনেক বৈশিষ্ট্য নির্দিষ্ট করতে পারেন। উদাহরণস্বরূপ, "john.doe" ব্যবহারকারীর নাম এবং "John Doe" প্রদর্শন নাম সহ একটি নতুন ব্যবহারকারী তৈরি করতে নিম্নলিখিত কমান্ডটি ব্যবহার করুন:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  এই কমান্ডটি অ্যাক্টিভ ডিরেক্টরিতে একটি নতুন ব্যবহারকারী তৈরি করবে।

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps): New-ADGroup cmdlet দিয়ে আপনি একটি নতুন AD গ্রুপ তৈরি করতে পারেন। আপনি গ্রুপের নাম, বিবরণ, গ্রুপ স্কোপ এবং আরও অনেক বৈশিষ্ট্য নির্ধারণ করতে পারেন। উদাহরণস্বরূপ, "Marketing" নামের একটি নতুন গ্রুপ এবং একটি বিবরণ তৈরি করতে নিম্নলিখিত কমান্ডটি চালান:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  এই কমান্ডটি অ্যাক্টিভ ডিরেক্টরিতে একটি নতুন গ্রুপ তৈরি করবে।

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps): New-ADOrganizationalUnit cmdlet ব্যবহার করে আপনি একটি নতুন AD OU তৈরি করতে পারেন। আপনি OU নাম, প্যারেন্ট OU এবং আরও অনেক গুণাবলী নির্দিষ্ট করতে পারেন। উদাহরণস্বরূপ, "Departments" OU এর অধীনে "Sales" নামে একটি নতুন OU তৈরি করতে, আপনি নিম্নলিখিত কমান্ডটি চালাতে পারেন:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  এই কমান্ডটি Active Directory হায়ারার্কিতে একটি নতুন OU তৈরি করবে।

এই cmdlet গুলো ব্যবহার করে, আপনি সহজেই নতুন AD ব্যবহারকারী, গ্রুপ এবং OU তৈরি করতে পারেন আপনার কাঙ্ক্ষিত গুণাবলী ও কনফিগারেশন সহ, যা আপনার Active Directory পরিবেশের কার্যকর ব্যবস্থাপনা সক্ষম করে।


### Active Directory অবজেক্ট পরিবর্তন করা

বিদ্যমান Active Directory (AD) অবজেক্টের গুণাবলী ও বৈশিষ্ট্য পরিবর্তনের ক্ষেত্রে, PowerShell এর Active Directory মডিউল বেশ কিছু উপযোগী cmdlet প্রদান করে। এখানে AD ব্যবহারকারী, গ্রুপ এবং অর্গানাইজেশনাল ইউনিট (OU) পরিবর্তনের জন্য এই cmdlet গুলোর একটি পর্যালোচনা দেওয়া হলো।

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps): Set-ADUser cmdlet আপনাকে একটি AD ব্যবহারকারীর গুণাবলী পরিবর্তন করতে দেয়। আপনি ডিসপ্লে নাম, ইমেইল ঠিকানা, টেলিফোন নম্বর এবং আরও অনেক বৈশিষ্ট্য আপডেট করতে পারেন। উদাহরণস্বরূপ, "john.doe" ইউজারনেমের ব্যবহারকারীর টেলিফোন নম্বর পরিবর্তন করতে, আপনি নিম্নলিখিত কমান্ডটি ব্যবহার করতে পারেন:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  এই কমান্ডটি নির্দিষ্ট ব্যবহারকারীর টেলিফোন নম্বর Active Directory-তে পরিবর্তন করবে।

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps): Set-ADGroup cmdlet ব্যবহার করে আপনি একটি AD গ্রুপের গুণাবলী পরিবর্তন করতে পারেন। আপনি গ্রুপের বর্ণনা, সদস্যপদ, গ্রুপ স্কোপ এবং আরও অনেক বৈশিষ্ট্য আপডেট করতে পারেন। উদাহরণস্বরূপ, "Marketing" নামের একটি গ্রুপের বর্ণনা "Marketing Team" এ পরিবর্তন করতে, আপনি নিম্নলিখিত কমান্ডটি চালাতে পারেন:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  এই কমান্ডটি নির্দিষ্ট গ্রুপের বর্ণনা Active Directory-তে আপডেট করবে।

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps): Set-ADOrganizationalUnit cmdlet আপনাকে একটি AD OU এর গুণাবলী পরিবর্তন করতে দেয়। আপনি OU নাম, বর্ণনা এবং আরও অনেক বৈশিষ্ট্য পরিবর্তন করতে পারেন। উদাহরণস্বরূপ, "Sales" নামের একটি OU এর বর্ণনা "Sales Department" এ পরিবর্তন করতে, আপনি নিম্নলিখিত কমান্ডটি চালাতে পারেন:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  এই কমান্ডটি নির্দিষ্ট OU এর বর্ণনা Active Directory হায়ারার্কিতে আপডেট করবে।

এই cmdlet গুলো ব্যবহার করে, আপনি সহজেই AD অবজেক্টের গুণাবলী ও বৈশিষ্ট্য পরিবর্তন করতে পারেন, প্রয়োজনীয় আপডেট ও সমন্বয় করে আপনার প্রতিষ্ঠানের চাহিদা পূরণ করতে পারেন।


### Active Directory নিরাপত্তা পরিচালনা

Active Directory (AD) অবজেক্ট ব্যবস্থাপনা ও প্রশাসনের পাশাপাশি, PowerShell এর Active Directory মডিউল নিরাপত্তা-সম্পর্কিত দিকগুলো পরিচালনার জন্য বিশেষ cmdlet প্রদান করে। এই cmdlet গুলো প্রশাসকদের AD পরিবেশে ব্যবহারকারীর প্রবেশাধিকার, গ্রুপ সদস্যপদ এবং পাসওয়ার্ড সম্পর্কিত কাজগুলো দক্ষতার সাথে পরিচালনা করতে সাহায্য করে।

নিম্নলিখিত কিছু সাধারণ নিরাপত্তা-সম্পর্কিত cmdlet রয়েছে:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps): এই cmdlet আপনাকে একটি AD গ্রুপে সদস্য যোগ করতে দেয়। AD গ্রুপ এবং যোগ করতে চান এমন ব্যবহারকারী অ্যাকাউন্ট বা গ্রুপ নির্দিষ্ট করে, আপনি সহজেই প্রবেশাধিকার নিয়ন্ত্রণ করতে পারেন। উদাহরণস্বরূপ, "JohnDoe" নামে একটি ব্যবহারকারীকে "Managers" গ্রুপে যোগ করতে, আপনি নিম্নলিখিত কমান্ডটি ব্যবহার করতে পারেন:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps): এই cmdlet ব্যবহার করে আপনি একটি AD গ্রুপ থেকে সদস্য অপসারণ করতে পারেন। AD গ্রুপ এবং অপসারণ করতে চান এমন ব্যবহারকারী অ্যাকাউন্ট বা গ্রুপ নির্দিষ্ট করে, আপনি গ্রুপ সদস্যপদ কার্যকরভাবে পরিচালনা করতে পারেন। উদাহরণস্বরূপ, "JaneSmith" নামে একটি ব্যবহারকারীকে "Developers" গ্রুপ থেকে অপসারণ করতে, আপনি নিম্নলিখিত কমান্ডটি ব্যবহার করতে পারেন:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps): এই cmdlet আপনাকে একটি AD ব্যবহারকারীর পাসওয়ার্ড সেট করতে দেয়। ব্যবহারকারী অ্যাকাউন্ট নির্দিষ্ট করে এবং একটি নতুন পাসওয়ার্ড প্রদান করে, আপনি পাসওয়ার্ড নীতি প্রয়োগ করতে এবং নিরাপদ ব্যবহারকারী প্রমাণীকরণ নিশ্চিত করতে পারেন। এখানে "AmyJohnson" নামে একটি ব্যবহারকারীর জন্য নতুন পাসওয়ার্ড সেট করার উদাহরণ দেওয়া হলো:

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

এই নিরাপত্তা-সম্পর্কিত cmdlet গুলো ব্যবহার করে, প্রশাসকরা Active Directory পরিবেশে ব্যবহারকারীর প্রবেশাধিকার, গ্রুপ সদস্যপদ এবং পাসওয়ার্ড নীতি কার্যকরভাবে পরিচালনা করতে পারেন।

## PowerShell এর জন্য উদাহরণ Active Directory মডিউল স্ক্রিপ্ট

স্ক্রিপ্ট প্রতিটি উদাহরণের আলাদা পূর্বরূপ দেখায়। পূর্বরূপ অবজেক্ট তৈরি করে না, তাই পরের উদাহরণে ল্যাবে বিদ্যমান লক্ষ্য অবজেক্ট প্রয়োজন। একবারে একটি কমান্ড পরীক্ষা করুন।

```powershell
# Active Directory মডিউল আমদানি করুন
Import-Module ActiveDirectory

# Active Directory-এর তথ্য সংগ্রহ করুন
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# নতুন Active Directory ব্যবহারকারী তৈরি করুন
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# নতুন Active Directory গ্রুপ তৈরি করুন
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# নতুন Active Directory সাংগঠনিক ইউনিট তৈরি করুন
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# Active Directory অবজেক্ট পরিবর্তন করুন
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# Active Directory নিরাপত্তা পরিচালনা করুন
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## বর্তমান RSAT ও PowerShell যাচাই

Microsoft এখন Remote Server Administration Tools (RSAT)-এর মাধ্যমে Active Directory মডিউল বিতরণ করে। সমর্থিত Windows ক্লায়েন্ট সংস্করণে প্রশাসনিক অধিকারসহ PowerShell সেশন থেকে অন-ডিমান্ড ফিচারটি ইনস্টল করুন:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Windows Server-এ Microsoft-নথিভুক্ত সার্ভার ফিচার পদ্ধতি ব্যবহার করুন:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

প্রশাসনিক কমান্ড চালানোর আগে মডিউলটি যাচাই করুন:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

[ActiveDirectory মডিউল রেফারেন্স](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) জানায় RSAT মডিউলটি সরবরাহ করে এবং উপলভ্য cmdlet-গুলোর তালিকা দেয়। হোস্ট অপারেটিং সিস্টেমের সঙ্গে মেলে এমন সংস্করণ ব্যবহার করুন। PowerShell 7-এ সামঞ্জস্যের কিছু বিষয় আছে, তাই প্রতিষ্ঠিত প্রশাসনিক কর্মপ্রবাহ বদলানোর আগে নন-প্রোডাকশন ওয়ার্কস্টেশনে মডিউল পরীক্ষা করুন।

কাজের পরামর্শ হিসেবে, cmdlet সমর্থন করলে `-WhatIf` ব্যবহার করুন, নির্দিষ্ট ডোমেইন কন্ট্রোলার গুরুত্বপূর্ণ হলে `-Server` দিয়ে কোয়েরির সীমা নির্ধারণ করুন এবং কাজটির জন্য যতটুকু অনুমতি দরকার ততটুকুই নিন। PowerShell [সাধারণ প্যারামিটার](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters)-এ `-WhatIf` নথিভুক্ত করেছে। কমান্ডের ইতিহাস বা স্ক্রিপ্টে পাসওয়ার্ড রাখবেন না। নিরাপদ [Get-Credential প্রম্পট](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential), সুরক্ষিত সিক্রেট স্টোর বা নথিভুক্ত রোটেশন প্রক্রিয়াসহ নির্ধারিত সার্ভিস অ্যাকাউন্ট ব্যবহার করুন।

## উপসংহার

সংক্ষেপে, **PowerShell এর জন্য Active Directory মডিউল** একটি শক্তিশালী টুল যা Windows Active Directory এর কার্যকর ও সুবিধাজনক ব্যবস্থাপনা সক্ষম করে। মডিউল ইনস্টল ও ইমপোর্ট করার মাধ্যমে, আপনি একটি বিস্তৃত **cmdlet** সেটে প্রবেশাধিকার পান যা বিভিন্ন AD-সম্পর্কিত কাজ সহজ করে।

Active Directory মডিউল ব্যবহার করে, আপনি AD অবজেক্ট সম্পর্কে তথ্য সংগ্রহ, নতুন অবজেক্ট তৈরি, গুণাবলী পরিবর্তন এবং নিরাপত্তা পরিচালনার মতো অনেক অপারেশন করতে পারেন। এই মডিউল প্রশাসকদের প্রশাসনিক কাজগুলো স্বয়ংক্রিয় করতে, ওয়ার্কফ্লো সহজ করতে এবং Active Directory পরিবেশের সুষ্ঠু কার্যকারিতা নিশ্চিত করতে সাহায্য করে।

**PowerShell** এবং **Active Directory মডিউল** ব্যবহার করে, আপনি আপনার AD প্রশাসন দক্ষতা বৃদ্ধি করতে এবং AD ব্যবস্থাপনা প্রক্রিয়াগুলোর কার্যকারিতা উন্নত করতে পারেন। আপনি হোন সিস্টেম প্রশাসক, IT পেশাজীবী বা Active Directory ম্যানেজার, Active Directory মডিউল আপনাকে আপনার AD অবকাঠামো কার্যকরভাবে পরিচালনার জন্য প্রয়োজনীয় সরঞ্জাম প্রদান করে।

**PowerShell** এবং **Active Directory মডিউল** এর শক্তি গ্রহণ করুন আপনার AD প্রশাসন কাজগুলো সহজ করতে, উৎপাদনশীলতা বাড়াতে এবং একটি নিরাপদ ও সুসংগঠিত Active Directory পরিবেশ বজায় রাখতে।

## রেফারেন্সসমূহ

- [Install-WindowsFeature cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Active Directory cmdlets in PowerShell - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## একটি শুধু-পঠন কোয়েরি দিয়ে অ্যাক্সেস নিশ্চিত করুন

ডোমেইন পড়ার অনুমতি আছে এমন অ্যাকাউন্ট দিয়ে [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) চালান। `example.com`-এর জায়গায় ডোমেইনের DNS নাম এবং `dc01.example.com`-এর জায়গায় ডোমেইন কন্ট্রোলারের নাম দিন। আউটপুটের দুইটি মান আপনার ডোমেইন অনুযায়ী বদলাবে। কোয়েরিটি ডোমেইন থেকেই ডিরেক্টরি অ্যাক্সেস যাচাই করে।

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
