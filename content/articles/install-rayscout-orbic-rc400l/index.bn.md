---
title: "অনুমোদিত USB অ্যাক্সেস দিয়ে Orbic RC400L-এ RayScout ইনস্টল করুন"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "RayScout ডেমো চালান অথবা অনুমোদিত USB প্রশাসনিক অ্যাক্সেসসহ Orbic RC400L-এ হাব ইনস্টল করুন।"
genre: ["ওয়্যারলেস নিরাপত্তা", "গোপনীয়তা", "নেটওয়ার্ক নির্ণয়"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "ইনস্টলেশন"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "USB দিয়ে ল্যাপটপে যুক্ত একটি ছোট হটস্পটের সম্পাদকীয় চিত্র।"
coverCaption: ""
---

প্রকল্পের ARMv7 হাবটি Orbic RC400L-এ কপি করে RayScout ইনস্টল করুন। **বিদ্যমান USB ডিবাগিং সেশনে আগে থেকেই প্রশাসনিক অ্যাক্সেস থাকতে হবে**। হাবটি সামনের-এ চালু করুন এবং USB-এর মাধ্যমে সংযোগ দিয়ে ড্যাশবোর্ড খুলুন। মূল সফটওয়্যার-সহ Orbic বা আগে থেকে প্রশাসনিক অ্যাক্সেস নেই এমন ডিভাইসে নিচের ডেস্কটপ ডেমো দিয়ে শুরু করুন। এতে অনুকরণ করা পর্যবেক্ষণসহ একই ইন্টারফেস পাবেন।

এই নির্দেশিকাটি **v1.0.1** রিলিজের জন্য। ডেস্কটপ চালানোর ফাইল-গুলো নিজ নিজ অপারেটিং সিস্টেমের ইনস্টলার। আলাদা `rayscout-linux-armv7` ফাইলটি এখানে ব্যবহৃত হাব বাইনারি। Installer ও ট্যাগযুক্ত README-তে মেনুর বিকল্প আলাদা, আর নেটওয়ার্ক স্থাপনের সফটওয়্যার ডিভাইসের বিশেষাধিকারযুক্ত প্রবেশাধিকার পথের ওপর নির্ভরশীল। নিচের সরাসরি কপি করার পদ্ধতিতে আপনার বিদ্যমান USB সংযোগ সেশন ব্যবহার করা হয়। Tagged উৎস-এর সঙ্গে মিলিয়ে এটি যাচাই করা হয়েছে। ডিভাইসে চালিয়ে দেখা এখনও যাচাই করা হয়নি। [RayScout v1.0.1 রিলিজ](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## ডিভাইস যাচাই করুন এবং ফাইল ডাউনলোড করুন

1. হার্ডওয়্যার লেবেল পড়ুন। কার্যকর EFF Rayhunter-সহ **Orbic RC400L** ব্যবহার করুন। দেখতে কাছাকাছি RC400LX বা Rayhunter-সমর্থিত অন্য ডিভাইসের জন্য আলাদা সামঞ্জস্যের প্রমাণ দরকার। [RayScout হার্ডওয়্যার প্রয়োজনীয়তা](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. প্রয়োজনীয় Rayhunter রেকর্ডিং রপ্তানি করে হটস্পটের বাইরে সংরক্ষণ করুন। ডিভাইস চার্জ করুন এবং তথ্য স্থানান্তর করতে পারে এমন USB তার দিয়ে Android Debug Bridge (ADB) থাকা কম্পিউটারে সংযুক্ত করুন। [EFF-এর রেকর্ডিং নিয়ন্ত্রণ](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Android Debug Bridge নথি](https://developer.android.com/tools/adb)
3. ট্যাগযুক্ত সংস্করণ থেকে `rayscout-linux-armv7` এবং [একই ট্যাগ-এর `rules.json`](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json) ডাউনলোড করুন। macOS-এ `shasum -a 256 rayscout-linux-armv7`, Linux-এ `sha256sum rayscout-linux-armv7`, অথবা PowerShell-এ `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` চালিয়ে বাইনারি-র SHA-256 হিসাব করুন। [GitHub v1.0.1 রিলিজের তথ্য](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1)-তে ARMv7 ফাইল-এর `digest`-এর সঙ্গে সম্পূর্ণ মান তুলনা করুন। মান মিললে ডাউনলোডটি প্রকাশিত ফাইল-এর সঙ্গে মেলে।

## USB দিয়ে হাব স্থানান্তর ও চালু করুন

কম্পিউটারে USB সংযোগ সেশন যাচাই করুন। এই পদ্ধতির জন্য কেবল Orbic সংযুক্ত করুন। ADB প্রত্যাশিত ডিভাইসটিকে `device` হিসেবে দেখালে এবং বিদ্যমান শেল `uid=0` জানালে এগিয়ে যান। ADB `unauthorized` দেখালে বা shell অন্য ব্যবহারকারীর পরিচয় জানালে ফাইল কপি করার আগে থামুন। [ADB ডিভাইস ও শেল ব্যবহারের নথি](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

দুটি ডাউনলোড করা ফাইলের ফোল্ডার-এ নিচের বিষয়বস্তু `config.json` নামে সংরক্ষণ করুন। দুটি লিসেনার ডিভাইসের লুপব্যাক ইন্টারফেস-এ যুক্ত হয়। উদাহরণটি আলাদা ডেটা সংরক্ষণের ডিরেক্টরি ব্যবহার করে এবং ড্যাশবোর্ড পরীক্ষা করার সময় GPS পাঠানো বন্ধ রাখে।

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

নতুন অস্থায়ী ডিরেক্টরি তৈরি করুন। এই ধাপগুলো বাইনারি-র আলাদা কপি ইনস্টল করে এবং চালু করার ও ফায়ারওয়াল সেটিংস অপরিবর্তিত রাখে। [RayScout কনফিগারেশনের কোড](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

ADB **Staging directory created** দেখালেই কেবল এগিয়ে যান। নিচের কমান্ড-গুলো ক্রমানুসারে চালান। কোনো স্থানান্তর বা অনুমতি পরিবর্তন ব্যর্থ হলে থামুন।

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Orbic-এর কমান্ড শেলে সামনের-এ হাব চালু করুন।

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

সেই টার্মিনাল খোলা রাখুন। দ্বিতীয় টার্মিনাল-এ কম্পিউটারে পোর্ট স্থানান্তর চালু করুন। `--no-rebind` ADB-কে কম্পিউটারের পোর্ট-এর বিদ্যমান forward প্রতিস্থাপন করা থেকে বিরত রাখে। [ADB কমান্ডের নির্দেশিকা](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Forwarding সফল হলে সংযুক্ত কম্পিউটারে **`http://127.0.0.1:8090`** খুলুন। ADB conflict জানালে থামুন এবং বিদ্যমান mapping পরীক্ষা করুন। ড্যাশবোর্ড লোড হয় এবং Rayhunter-এর অবস্থা দেখায় কি না যাচাই করুন। হটস্পটের Wi-Fi-এর মাধ্যমে Rayhunter-এর ড্যাশবোর্ড-এর অবস্থা-এর সঙ্গে তুলনা করুন। নিজের প্রবেশবিন্দু-এর নতুন পর্যবেক্ষণ সংগ্রহের পথ পরীক্ষা করে। তথ্য সংগ্রাহক হালনাগাদ হওয়ার জন্য অপেক্ষা করুন এবং সমস্যা নির্ণয়ে সামনের লগ ব্যবহার করুন।

শেষ হলে RayScout চলা টার্মিনাল-এ **Ctrl+C** চাপুন। উপরের forward তৈরি করে থাকলে `adb forward --remove tcp:8090` দিয়ে সরান। অস্থায়ী file ও সংরক্ষিত সেশন থাকলে সেগুলো `/data/rayscout-local`-এ থাকবে। এই পদ্ধতিতে পুনরায় চালুর পরে হাব হাতে চালু করতে হবে। Wi-Fi-তে প্রবেশ-এর জন্য কনফিগার করা ইনস্টলেশনে ডিফল্ট ঠিকানা **`http://192.168.1.1:8090`**। এই USB বিন্যাস-এ কম্পিউটারের স্থানান্তরিত ঠিকানা ব্যবহৃত হয়। [RayScout চালুর কোড](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [RayScout ড্যাশবোর্ডের নথি](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Orbic ছাড়া ড্যাশবোর্ড পরীক্ষা করুন

macOS বা Linux-এ সমর্থিত Go সরঞ্জাম-শৃঙ্খল ইনস্টল করুন। মডিউল-এর ন্যূনতম Go সংস্করণ 1.22। নতুন ডিরেক্টরি-তে v1.0.1 উৎস ডাউনলোড ও extract করুন, `orbic-hub`-এ যান, তারপর হাব চালানোর ফাইল তৈরি করুন। আলাদা বিন্যাস ব্যবহার করুন, যাতে ডেমো HTTP, GPS তথ্য ও সেশন file স্থানীয় রাখে। [Go ইনস্টল করুন](https://go.dev/doc/install) · [RayScout মডিউল](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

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

**`http://127.0.0.1:8090`** খুলে অনুকরণ করা observation আসা পর্যন্ত অপেক্ষা করুন। Apple Silicon Mac-এ ডেস্কটপ পরীক্ষা করে ডেমো ড্যাশবোর্ড ও sample observation যাচাই করা হয়েছে। Tagged v1.0.1 উৎস internally `1.0.0` জানায়, তাই ট্যাগ বা প্রকাশিত digest দিয়ে ডাউনলোড শনাক্ত করুন। **Ctrl+C** চাপলে ডেমো বন্ধ হবে। [RayScout ডেমো চালুর কোড](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## উপযুক্ত হার্ডওয়্যার দিয়ে শুরু করুন

STS Collective [ফার্মওয়্যার বাছাইয়ের সুবিধাসহ প্রস্তুত Orbic ইউনিট](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition) দেয়। তালিকায় DagShell থাকলে RayScout খুঁজুন। নিজে হাব স্থাপন করার পরিকল্পনা থাকলে অর্ডারের আগে RC400L-এর যন্ত্র-লেবেল ও বিদ্যমান USB প্রশাসনিক প্রবেশাধিকার নিশ্চিত করুন। যোগ্য পণ্যে সর্বোচ্চ 20% ছাড় পেতে **SIMEONONSECURITY** ব্যবহার করুন।

Sensor বা রপ্তানি যোগ করার আগে [RayScout Rayhunter-এ কী যোগ করে](/articles/rayscout-orbic-rc400l-rf-monitoring/) পড়ুন। তিনটি service যাচাই করতে [Orbic গোপনীয়তা পরীক্ষাগারের নির্দেশিকা](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) ব্যবহার করুন, অথবা রেকর্ডিং ও device diagnostics-এর জন্য [Rayhunter সমস্যাসমাধানের নির্দেশিকা](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) পড়ুন।
