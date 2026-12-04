---
title: "Orbic RC400L-এ RayScout: Wi-Fi ও সেলুলার পর্যবেক্ষণ"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "RayScout কীভাবে Orbic RC400L-এর Wi-Fi ও সেলুলার পর্যবেক্ষণের সঙ্গে EFF Rayhunter-এর সতর্কতা একত্র করে তা জানুন।"
genre: ["ওয়্যারলেস নিরাপত্তা", "গোপনীয়তা", "নেটওয়ার্ক নির্ণয়"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Wi-Fi পর্যবেক্ষণ", "সেলুলার নিরাপত্তা"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "একটি ছোট হটস্পটের পাশে পৃথক Wi-Fi ও সেলুলার সিগন্যালের নকশাসহ সম্পাদকীয় চিত্র।"
coverCaption: ""
---
RayScout Orbic RC400L-কে Wi-Fi ও সেলুলার পর্যবেক্ষণের জন্য স্থানীয় ড্যাশবোর্ডে পরিণত করে। AnubisDarkwatch-এর স্বতন্ত্র Go প্রকল্পটি EFF Rayhunter-এর পাশাপাশি চলে এবং Rayhunter-এর নির্বাচিত সতর্কতা সংগ্রহ করে। এর প্রধান সুবিধা হলো প্রেক্ষাপট। কাছের বেতার পরিবেশ ও Rayhunter-এর ফল এক জায়গায় দেখুন, তারপর মূল সেলুলার রেকর্ডিং পরীক্ষা করতে Rayhunter খুলুন। [RayScout প্রকল্প](https://github.com/anubisdarkwatch/RayScout)

শুধু সেলুলার নজরদারি নিয়ে গবেষণা করলে Rayhunter দিয়ে শুরু করুন। নির্দিষ্ট প্রশ্নের উত্তর পেতে Wi-Fi পর্যবেক্ষণ, অবস্থান-সংযুক্ত এক্সপোর্ট বা ঐচ্ছিক Bluetooth সেন্সর সহায়ক হলে RayScout যোগ করুন। এই পর্যালোচনায় ২ ডিসেম্বর ২০২৬-এ প্রকাশিত RayScout 1.0.1 সংস্করণ রয়েছে। নিচের বৈশিষ্ট্যগুলো ট্যাগ করা সোর্স কোড ও প্রকল্পের নথি থেকে নেওয়া। [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## RayScout কী দেখে

| ইনপুট | সাধারণ RC400L | কী আশা করবেন |
| --- | --- | --- |
| Wi-Fi | আছে | ২.৪ ও ৫ GHz অ্যাক্সেস পয়েন্টের পর্যবেক্ষণ, MAC ঠিকানার উপসর্গ থেকে বিক্রেতা সম্পর্কে ধারণাসহ। |
| সেলুলার | আছে | মডেম থেকে সেল তথ্য এবং Rayhunter সতর্কতার আলাদা সারাংশ। |
| Bluetooth Low Energy | সেন্সর যোগ করুন | নথিভুক্ত XIAO ESP32-S3 সহচর ডিভাইসটি হাবে Bluetooth পর্যবেক্ষণ পাঠায়। |
| GPS | অবস্থানের উৎস যোগ করুন | ফোন বা সামঞ্জস্যপূর্ণ সহচর ভৌগোলিক লগিংয়ের জন্য অবস্থান দেয়। |
| LoRa | সামঞ্জস্যপূর্ণ হার্ডওয়্যার যোগ করুন | ঐচ্ছিক Wio-SX1262 রিলে রেডিওতে সতর্কতা পাঠায়। |

RayScout হটস্পটের Wi-Fi স্ক্যানিং সরঞ্জাম ব্যবহার করে এবং সেল তথ্যের জন্য নিয়মিত মডেমকে জিজ্ঞাসা করে। Wi-Fi স্ক্যান স্বাভাবিক probe ট্রাফিক পাঠাতে পারে। সতর্কতার জন্য ব্যবহার করলে LoRa রিলে সম্প্রচার করে। RC400L একটি LTE হটস্পট। নতুন সেলুলার ফিল্ড পড়ার RayScout-এর সমর্থন Orbic-এ 5G রেডিও যোগ করে না। [ট্যাগ করা RayScout নথি](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Orbic Speed 4G নির্দেশিকা](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Rayhunter কেন ইনস্টল রাখা উচিত

**Rayhunter হটস্পটের নিজস্ব সেলুলার সিগন্যালিং বিশ্লেষণ করে** এবং সেল-সাইট সিমুলেটরের সঙ্গে যুক্ত প্যাটার্ন খোঁজে। **RayScout Rayhunter-এর নির্বাচিত ফল সংক্ষেপে দেখায়** এবং নিজের পর্যবেক্ষণের পাশে রাখে। হিউরিস্টিকের নাম, সময় বা ক্যাপচার দরকার হলে Rayhunter-এ মূল রেকর্ডিং খুলুন। RayScout-এ সেল বদল এবং Rayhunter-এর সতর্কতা আলাদা প্রমাণ। কোনোটিই কাছের ট্রান্সমিটার কে চালায় তা শনাক্ত করে না। [EFF-এর Rayhunter পরিচিতি](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [প্রাথমিক ব্যবহারে EFF-এর পর্যবেক্ষণ](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

ধরা যাক, mesh নোড যোগ করার পর আপনার অ্যাক্সেস পয়েন্ট দ্বিতীয় রেডিও ঠিকানায় দেখা যাচ্ছে। RayScout পর্যবেক্ষণ তুলনা করার জায়গা দেয়। নতুন এন্ট্রিটিকে অপ্রত্যাশিত বলার আগে রাউটারের রেডিও তালিকা দেখুন। একই সময়ে Rayhunter সেলুলার ঘটনা চিহ্নিত করলে সেটি আলাদাভাবে পরীক্ষা ও নথিভুক্ত করুন। শুধু একই সময় হওয়া দুটি ঘটনাকে যুক্ত করার ভিত্তি নয়।

## ড্যাশবোর্ড পড়ুন এবং এক্সপোর্ট সামলান

Orbic-এর ব্যক্তিগত Wi-Fi-তে RayScout-এর জন্য **`http://192.168.1.1:8090`** এবং Rayhunter-এর জন্য **`http://192.168.1.1:8080`** খুলুন। দুটিই HTTP ব্যবহার করে। হটস্পটের Wi-Fi-কে প্রবেশের সীমানা হিসেবে ধরুন এবং শেয়ার করা বা পাবলিক নেটওয়ার্কে ইন্টারফেসগুলো উন্মুক্ত করবেন না। পর্যবেক্ষণের পাশাপাশি RayScout সার্ভারে সেটিংস ও এক্সপোর্টের কাজও আছে। [RayScout ড্যাশবোর্ড নথি](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Rayhunter ওয়েব UI নির্দেশিকা](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout **WiGLE CSV, GeoJSON ও KML** এক্সপোর্ট দেয় এবং চাইলে তৃতীয় পক্ষের কাছে আপলোড করে। স্থানীয় এক্সপোর্ট দিয়ে শুরু করুন। শেয়ার করার আগে স্থানাঙ্ক ও রেডিও শনাক্তকারী পর্যালোচনা করুন। নিজের যন্ত্রপাতির কাছে তৈরি ট্রেসেও আশপাশের নেটওয়ার্ক থাকতে পারে বা পর্যবেক্ষণ আপনার বাড়ি কিংবা ভ্রমণপথের সঙ্গে যুক্ত হতে পারে। [ট্যাগ করা RayScout নথি](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

**শুধু স্থানীয় কাজে**, আপলোডের পরিচয়পত্র ফাঁকা রাখুন এবং **Live Map & Radar (লাইভ মানচিত্র ও রাডার)** খোলার আগে ইন্টারনেট বন্ধ করুন। ট্যাবটি ডিফল্টভাবে Street Map (রাস্তার মানচিত্র) দেখায় এবং অবস্থান থাকলে বাইরের মানচিত্রের টাইল চায়। RSSI রাডার ভিউ অফলাইনে চলে। [RayScout মানচিত্র ও রাডারের সোর্স](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## পরের ধাপ বেছে নিন

একটি সিমুলেটেড ড্যাশবোর্ড চালাতে বা আগে থেকেই পরিচালিত RC400L-এ হাব যোগ করতে [RayScout সেটআপ নির্দেশিকা](/articles/install-rayscout-orbic-rc400l/) দিয়ে শুরু করুন। DagShell-এর ভূমিকা ও প্রতিটি পরিষেবা যাচাইয়ের ক্রম জানতে [তিন ড্যাশবোর্ডের Orbic গোপনীয়তা ল্যাব](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) দেখুন। [Rayhunter ডিভাইস তুলনা](/articles/rayhunter-device-comparison-2026-complete-review/) হার্ডওয়্যার পছন্দ নিয়ে আলোচনা করে। [Rayhunter নিরাপত্তা বিশ্লেষণ নির্দেশিকা](/articles/rayhunter-security-analysis-best-practices-2026/) রেকর্ডিং পর্যালোচনা ব্যাখ্যা করে।

**দোকানের ঘোষণা।** প্রস্তুত Orbic কিনতে [ফার্মওয়্যার বেছে নেওয়ার সুবিধাসহ STS Collective তালিকা](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition) দেখুন। DagShell বিকল্পসহ তালিকায় RayScout খুঁজুন এবং অর্ডারের আগে ফার্মওয়্যার নিশ্চিত করুন। যোগ্য পণ্যে সর্বোচ্চ ২০% ছাড় পেতে **SIMEONONSECURITY** ব্যবহার করুন।
