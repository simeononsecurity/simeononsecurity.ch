---
title: "PowerShell দিয়ে অ্যাক্টিভ ডিরেক্টরি প্রশাসন"
date: 2023-07-25
toc: true
draft: false
description: "RSAT ইনস্টল বা যাচাই করুন, অনুপস্থিত Active Directory কমান্ড ও ডোমেইন সংযোগের সমস্যা শনাক্ত করুন এবং শুধু-পঠন কোয়েরি দিয়ে অ্যাক্সেস নিশ্চিত করুন।"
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

## PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল ইনস্টলেশন

যে কম্পিউটারে cmdlet ব্যবহার করবেন সেখানে Windows PowerShell 5.1 (`powershell.exe`) খুলুন। তালিকা খালি হলে সাধারণত RSAT অনুপস্থিত অথবা মডিউলটি শেলের অনুসন্ধানপথে নেই।

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### উইন্ডোজ 10 এবং উইন্ডোজ 11 - PowerShell

সমর্থিত Windows 10 বা 11 Pro বা Enterprise সংস্করণে উচ্চতর অধিকারসহ Windows PowerShell সেশনে অবস্থা দেখুন। `NotPresent` দেখা গেলে AD DS ও AD LDS টুলের জন্য [Microsoft-এর RSAT ইনস্টলেশনের ধাপ](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) অনুসরণ করুন। পরে `Installed` দেখা উচিত।

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

ফিচার অনুপস্থিত হলেই নিচের কমান্ড চালান, তারপর আবার অবস্থা যাচাই করুন।

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### উইন্ডোজ সার্ভার

Windows Server-এ উচ্চতর অধিকারসহ Windows PowerShell সেশনে ফিচারটি পরীক্ষা করুন। দরকার হলে [Windows Server-এর RSAT নির্দেশনা](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) অনুযায়ী AD PowerShell ফিচার ইনস্টল করুন।

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

ফিচার অনুপস্থিত হলেই নিচের কমান্ড চালান, তারপর আবার অবস্থা যাচাই করুন।

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### অফলাইন সিস্টেম

অফলাইন কম্পিউটারে Windows রিলিজের সঙ্গে মেলে এমন অনুমোদিত Features on Demand উৎস বা Windows Server-এর অনুমোদিত ফিচার উৎস ব্যবহার করুন।

## PowerShell এ অ্যাক্টিভ ডিরেক্টরি মডিউল ইম্পোর্ট করা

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

## PowerShell এর জন্য অ্যাক্টিভ ডিরেক্টরি মডিউল ব্যবহার

প্রয়োজনীয় অধিকারসহ একটি ডোমেইন অ্যাকাউন্ট ব্যবহার করুন। Microsoft-এর মডিউল রেফারেন্সে অবজেক্ট তৈরি, পরিবর্তন ও গ্রুপ সদস্যপদও রয়েছে।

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

## রেফারেন্সসমূহ

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## একটি শুধু-পঠন কোয়েরি দিয়ে অ্যাক্সেস নিশ্চিত করুন

ডোমেইন পড়ার অনুমতি আছে এমন অ্যাকাউন্ট দিয়ে [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) চালান। `example.com`-এর জায়গায় ডোমেইনের DNS নাম এবং `dc01.example.com`-এর জায়গায় ডোমেইন কন্ট্রোলারের নাম দিন। আউটপুটের দুইটি মান আপনার ডোমেইন অনুযায়ী বদলাবে। কোয়েরিটি ডোমেইন থেকেই ডিরেক্টরি অ্যাক্সেস যাচাই করে।

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
