---
title: "Docker দিয়ে Honeygain চালানোর পদ্ধতি"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Docker দিয়ে Honeygain চালান। ডিভাইসের সীমা দেখুন, নিবন্ধন যাচাই করুন এবং শেয়ার করা বন্ধ করুন।"
tags: ["Honeygain", "Docker", "ইন্টারনেট সংযোগ শেয়ার", "আবাসিক IP ঠিকানা", "ব্যান্ডউইথ"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "চিত্রে একজন ব্যক্তি ইন্টারনেট রাউটারকে এক বান্ডিল টাকার সঙ্গে সংযুক্ত করছেন।"
coverCaption: ""
---

Honeygain আপনার ইন্টারনেট সংযোগ তার গ্রাহকদের সঙ্গে শেয়ার করে এবং যোগ্য ডেটা ট্র্যাফিকের জন্য আপনার অ্যাকাউন্টে আয় যোগ করে। আপনার অঞ্চলের চাহিদা অনুযায়ী আয় বদলায়। অফিসিয়াল Docker ইমেজ দিয়ে একটি কনটেইনার চালু করুন, Honeygain ডিভাইসটি নিবন্ধন করেছে কি না যাচাই করুন এবং যখন চাইবেন তখন সংযোগ শেয়ার করা বন্ধ করুন। [Honeygain-এর আয় কেন বদলায়](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "হন-গইন-ইনসটল-করন-আপনর-ইনটরনট-শযর-কর-পযসভ-আয-অরজন-করন" "রযসপবর-পই-এর-জনয-বকলপ-নরদশবল" >}}

## সমর্থিত প্ল্যাটফর্ম ও ডিভাইসের সীমা

Honeygain-এর অফিসিয়াল ইমেজটি Linux কনটেইনারে চলে। `latest` ট্যাগে `linux/amd64`, `linux/386`, `linux/arm64` এবং `linux/arm/v7` তালিকাভুক্ত আছে। ইমেজ নামানোর আগে আপনার Docker হোস্টের আর্কিটেকচার যাচাই করুন। Windows বা macOS-এ Linux কনটেইনার মোডে Docker Desktop ব্যবহার করুন। Raspberry Pi-এ বোর্ডের পাশাপাশি ইনস্টল করা অপারেটিং সিস্টেমের আর্কিটেকচারও যাচাই করুন। [অফিসিয়াল ইমেজ](https://hub.docker.com/r/honeygain/honeygain) · [প্রকাশিত ইমেজ ট্যাগ](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain **প্রতি পাবলিক IP ঠিকানায় একটি ডিভাইস থেকে সক্রিয়ভাবে সংযোগ শেয়ার করার** এবং **প্রতি অ্যাকাউন্টে একসঙ্গে সর্বোচ্চ ১০টি ডিভাইস থেকে সংযোগ শেয়ার করার** অনুমতি দেয়। একই সংযোগ ব্যবহারকারী কনটেইনার ও অ্যাপের ক্ষেত্রে এই সীমা সম্মিলিতভাবে প্রযোজ্য। শুধু এমন সংযোগে Honeygain চালান যা শেয়ার করার অনুমতি আপনার আছে। [Honeygain-এর ডিভাইস সীমা](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "একট-হন-গইন-অযকউনট-তর-করন" >}}

## Honeygain অ্যাকাউন্ট তৈরি করুন

অ্যাকাউন্ট না থাকলে একটি তৈরি করুন। কনটেইনারের জন্য আপনার অ্যাকাউন্টের ইমেইল ঠিকানা ও Honeygain-এর পাসওয়ার্ড দরকার। Google বা Facebook দিয়ে নিবন্ধন করে থাকলে Honeygain-এর পাসওয়ার্ড রিসেট পদ্ধতি অনুসরণ করে আগে একটি পাসওয়ার্ড সেট করুন। [আমাদের রেফারেল লিংক দিয়ে নিবন্ধন করুন](https://r.honeygain.me/HONEY9149D) · [Honeygain-এর পাসওয়ার্ড রিসেটের নির্দেশনা](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Docker ইনস্টল করুন

Linux-এ Docker Engine অথবা সমর্থিত Windows বা macOS হোস্টে Docker Desktop ইনস্টল করুন। ইমেজটি নামান এবং শর্ত মেনে নেওয়ার আগে সেগুলো পড়ুন। [Docker ইনস্টল করার নির্দেশনা](https://docs.docker.com/get-started/get-docker/) · [Docker-এ Honeygain সেটআপ](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "ডকর-কনটইনর-ইনসটল-করন" "ডকর-ইনসটল-করন" "ভডও-টউটরযল" >}}

## কনটেইনার চালু করুন

শর্ত মেনে নিলে নিচের কোড Bash-এ চালান। `ACCOUNT_EMAIL`-এর জায়গায় আপনার ইমেইল ঠিকানা এবং `DEVICE_NAME`-এর জায়গায় আপনার অ্যাকাউন্টের অন্য কোনো ডিভাইসে ব্যবহার হয়নি এমন নাম দিন। যে প্রম্পটে টাইপ করা অক্ষর দেখা যায় না, সেখানে Honeygain-এর পাসওয়ার্ড দিন। এই উদাহরণে কনটেইনার পটভূমিতে চলে এবং নিজে থেকে আবার চালু হয় না।

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

প্রম্পটে পাসওয়ার্ড দিলে আপনার টাইপ করা কমান্ডে পাসওয়ার্ড সরাসরি লেখা হয় না। তবু Docker অ্যাপ্লিকেশনের আর্গুমেন্ট কনটেইনারের কনফিগারেশনে সংরক্ষণ করে। Docker দিয়ে এই কনটেইনার পরিদর্শনের অনুমতি থাকলে সেই আর্গুমেন্টগুলো পড়া যায়। Honeygain-এর জন্য আলাদা পাসওয়ার্ড ও বিশ্বস্ত Docker হোস্ট ব্যবহার করুন। লগইনের তথ্য বা সংবেদনশীল তথ্য আড়াল না করা পরিদর্শনের আউটপুট স্ক্রিপ্ট, স্ক্রিনশট বা সহায়তার টিকিটে দেবেন না। [Docker পরিদর্শনের নথি](https://docs.docker.com/engine/cli/formatting/)

## ডিভাইস নিবন্ধন নিশ্চিত করুন

```bash
docker ps --filter 'name=^/honeygain$'
```

অবস্থা `Up` (চালু আছে) দেখাচ্ছে কি না দেখুন। Honeygain ড্যাশবোর্ডে সাইন ইন করে ডিভাইসের তালিকায় `DEVICE_NAME`-এ দেওয়া নামটি হুবহু খুঁজুন। শুধু Docker কনটেইনার চালু থাকলেই নিবন্ধন নিশ্চিত হয় না। ডিভাইসটি তালিকায় না থাকলে সাইন ইন বা নেটওয়ার্কের ত্রুটি খুঁজতে নিজের হোস্টে কনটেইনারের লগ দেখুন। Honeygain যদি `Network overused` (নেটওয়ার্ক ব্যবহারের সীমা অতিক্রম করেছে) দেখায়, আবার চেষ্টা করার আগে একই পাবলিক IP ঠিকানা থেকে সংযোগ শেয়ার করা অন্য Honeygain ডিভাইসটি বন্ধ করুন। [Honeygain ড্যাশবোর্ড](https://dashboard.honeygain.com/) · [নেটওয়ার্ক ব্যবহারের সীমা অতিক্রমের ত্রুটি নিয়ে সহায়তা](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "উপসহর" >}}

## সংযোগ শেয়ার করা বন্ধ করুন

কনটেইনার বন্ধ করুন এবং উপরের অবস্থা যাচাইয়ের কমান্ড আবার চালান। চালু কনটেইনারের তালিকায় Honeygain-এর সারি আর থাকার কথা নয়।

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

এই সেটআপের আর দরকার না হলে, সংরক্ষিত কনফিগারেশন মুছে ফেলতে বন্ধ কনটেইনারটি সরান। Honeygain নিষ্ক্রিয় ডিভাইস ১৪ দিন পর ড্যাশবোর্ড থেকে সরিয়ে দেয়। [Docker-এ Honeygain ব্যবস্থাপনা](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [ডিভাইস সরানোর নীতি](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[ইন্টারনেট সংযোগ শেয়ার করার অ্যাপ কীভাবে সুরক্ষিত রাখবেন](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
