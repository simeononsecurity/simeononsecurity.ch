---
title: "Windows Server 2019 ও 2022-এর তুলনা এবং কখন 2025 মূল্যায়ন করবেন"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Windows Server 2019 ও 2022 তুলনা করুন, সমর্থনের সময়সীমা দেখুন এবং কাজের চাপ অনুযায়ী সমর্থিত আপগ্রেড বা স্থানান্তরের পথ বেছে নিন।"
tags: ["Windows Server 2022", "আপগ্রেড", "ব্যবসা", "নিরাপত্তা", "ব্যবস্থাপনা", "অটোমেশন", "কর্মক্ষমতা", "স্কেলযোগ্যতা", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "সারিবদ্ধ Windows Server 2022 সার্ভারসহ একটি সার্ভার কক্ষ। সার্ভারগুলো পরিপাটি ও উজ্জ্বলভাবে সাজানো, যা রক্ষণাবেক্ষণ করা দক্ষ IT অবকাঠামোর ইঙ্গিত দেয়।"
coverCaption: ""
---

## ভূমিকা

প্রতিটি কাজের চাপের জন্য লক্ষ্য সংস্করণ ঠিক করুন। কোনো নথিভুক্ত নির্ভরতা আপগ্রেড আটকে দিলে সাময়িকভাবে Windows Server 2019 রাখুন। সরবরাহকারী 2022 সমর্থন করলে এবং এখনও 2025 প্রত্যয়িত না করলে 2022-এ যান। নতুন স্থাপনা বা সমর্থন নিশ্চিত হওয়া কাজের চাপের জন্য প্রথমে 2025 মূল্যায়ন করুন।

## 2019, 2022 ও 2025-এর মধ্যে বেছে নিন

| সিদ্ধান্ত | কখন নেবেন | Microsoft-এর বর্ধিত সমর্থন শেষ |
| --- | --- | --- |
| [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019)-এ থাকুন | প্রয়োজনীয় অ্যাপ্লিকেশন বা ড্রাইভার স্থানান্তর আটকে দেয়। প্যাচ দিতে থাকুন ও স্থানান্তরের তারিখ স্থির করুন। | 9 জানুয়ারি 2029 |
| [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022)-এ যান | সরবরাহকারী 2022 সমর্থন করে এবং 2025 এখনও প্রত্যয়িত করেনি। | 14 অক্টোবর 2031 |
| [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) মূল্যায়ন করুন | কাজ, হার্ডওয়্যার ও সরবরাহকারী নতুন সংস্করণ সমর্থন করে অথবা নতুন স্থাপনার পরিকল্পনা করছেন। | 14 নভেম্বর 2034 |

[Microsoft-এর প্রকাশিত Windows Server সার্ভিসিংয়ের তারিখ](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## উন্নত নিরাপত্তা বৈশিষ্ট্য

Windows Server 2022 প্রোটোকল স্তরে ডিফল্টভাবে TLS 1.3 চালু রাখে। অ্যাপ্লিকেশনগুলোকেও এটি সমর্থন করতে হবে। Secured-core সুরক্ষা নির্ভর করে সামঞ্জস্যপূর্ণ হার্ডওয়্যার, ফার্মওয়্যার, ড্রাইভার ও কনফিগারেশনের ওপর। [Windows Server 2022-এ নতুন কী](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022) দেখুন।

## উন্নত ব্যবস্থাপনা ও অটোমেশন

Windows Admin Center দিয়ে Server 2019-ও পরিচালনা করা যায়। Server 2022-এর জন্য Microsoft উপলব্ধ Secured-core বৈশিষ্ট্য পরীক্ষা ও চালুর নিয়ন্ত্রণ যোগ করেছে। লক্ষ্য সংস্করণে স্বয়ংক্রিয় আপডেট, ব্যাকআপ ও পুনরুদ্ধারের মহড়া দিন।

## উন্নত কর্মক্ষমতা ও স্কেলযোগ্যতা

Microsoft অনুযায়ী সমর্থিত হার্ডওয়্যারে Server 2022 হোস্টে সর্বোচ্চ 48 TB মেমরি ও 2,048 লজিক্যাল কোর থাকে। কর্মক্ষমতা বাড়বে ধরে নেওয়ার আগে নিজের কাজের থ্রুপুট ও লেটেন্সি মাপুন।

## ভূমিকা ও স্থাপনার ধরন অনুযায়ী আপগ্রেডের পথ যাচাই

ক্লাস্টারের বাইরে Microsoft ইনস্টলেশন মিডিয়া দিয়ে 2019 থেকে সরাসরি 2022 বা 2025-এ ইন-প্লেস আপগ্রেডের পথ দেখায়। ভূমিকা, সংস্করণ, ইনস্টলেশনের ধরন ও ভাষা [আপগ্রেডের তালিকা](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) থেকে যাচাই করুন।

ফেইলওভার ক্লাস্টারের রোলিং OS আপগ্রেড একবারে এক সংস্করণ এগোয়। ক্রমটি 2019, 2022, তারপর 2025। প্রযোজ্য প্রক্রিয়ার জন্য [ভূমিকা ও ফিচারের তালিকা](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features) দেখুন। ক্লাস্টারভুক্ত Hyper-V বা Scale-Out File Server-এর মতো যোগ্য কাজেই রোলিং আপগ্রেড ব্যবহার করুন। Azure Local-এ ফেইলওভার ক্লাস্টারের জন্য Lifecycle Manager ব্যবহার করুন।

ভূমিকার তালিকায় DNS Server, DHCP Server ও Web Server (IIS)-এর জন্য ইন-প্লেস আপগ্রেড ও স্থানান্তর দুটোই আছে। ভূমিকা অন্য হোস্টে নিতে হলে স্থানান্তর বেছে নিন।

Active Directory Domain Services-এর জন্য Microsoft [নতুন ডোমেইন কন্ট্রোলার যোগ করে পুরোনোটির ভূমিকা সরানো](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers) পছন্দ করে। Azure VM-এর জন্য [Azure VM আপগ্রেডের ধাপ](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) অনুসরণ করুন এবং ম্যানেজড ডিস্কের শর্ত যাচাই করুন।

## উপসংহার

সমর্থিত কাজে প্রথমে 2025 মূল্যায়ন করুন। সামঞ্জস্যের প্রয়োজনে 2022 নিন। 2019 রেখে দেওয়ার প্রতিটি ব্যতিক্রমের শেষ তারিখ ঠিক করুন। পরিবর্তন নির্ধারণের আগে পথ যাচাই, পুনরুদ্ধার পরীক্ষা এবং ফিরে যাওয়ার শর্ত নথিভুক্ত করুন।
