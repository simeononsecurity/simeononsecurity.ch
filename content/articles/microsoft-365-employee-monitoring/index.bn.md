---
title: "Microsoft 365-এ আপনার নিয়োগকর্তা কী দেখতে পান: Teams, ফাইল ও Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Microsoft 365-এ Teams-এর উপস্থিতি, কাজের ফাইল, মুছে ফেলা চ্যাট ও Copilot প্রম্পট কে দেখতে পারেন এবং পরিচালিত ডিভাইসে কী বদলায় তা জানুন।"
genre: ["গোপনীয়তা", "সাইবার নিরাপত্তা"]
tags: ["Microsoft 365", "কর্মী পর্যবেক্ষণ", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "ল্যাপটপে কার্যকলাপ, মিটিং ও নথির জন্য আলাদা প্যানেল দেখানো সম্পাদকীয় চিত্র"
coverCaption: ""
---

আপনার নিয়োগকর্তার **Microsoft 365 কর্ম-অ্যাকাউন্টের কার্যকলাপ ও বিষয়বস্তু** দেখার একাধিক উপায় রয়েছে। Teams মিটিংয়ের আয়োজক দেখতে পারেন আপনি কখন যোগ দিয়েছেন। নির্দিষ্ট রিপোর্টিং ভূমিকা পাওয়া কেউ আপনার বার্তার সংখ্যা দেখতে পারেন, আর যথাযথ অনুমতিসহ কমপ্লায়েন্স তদন্তকারী ধরে রাখার নীতিতে সংরক্ষিত বার্তা উদ্ধার করতে পারেন। প্রতিটি দৃশ্যের উদ্দেশ্য আলাদা। কী দেখা যাবে তা নির্ভর করে **কার প্রবেশাধিকার আছে, কোন সেটিং কার্যকর এবং কোন ডেটা এখনও আছে** তার ওপর। [Microsoft 365 ব্যবহারের রিপোর্ট](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Teams উপস্থিতি রিপোর্ট নীতি](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Microsoft 365-এ কে কী দেখতে পান?

শুরু করুন **ব্যক্তিটির ভূমিকা এবং তিনি যে প্রশ্নের উত্তর খুঁজছেন তা দিয়ে**। মিটিং আয়োজন করা ম্যানেজার আয়োজকের ভূমিকার মাধ্যমে প্রবেশাধিকার পান। একই ম্যানেজারের নামসহ ব্যবহার রিপোর্ট দেখা বা সংরক্ষিত বিষয়বস্তু খোঁজার জন্য আলাদা অনুমতি লাগে।

| Microsoft 365 বৈশিষ্ট্য | সাধারণত কারা প্রবেশাধিকার পান | বৈশিষ্ট্যটি কী দেখায় |
|---|---|---|
| **Adoption Score** (গ্রহণের স্কোর) | যোগ্য প্রশাসক ও পাঠক ভূমিকা | প্রতিষ্ঠানের সামগ্রিক ব্যবহার এবং ঐচ্ছিক গোষ্ঠীভিত্তিক সমষ্টি |
| **ব্যবহার রিপোর্ট** | নির্ধারিত রিপোর্টিং ও যোগ্য প্রশাসক ভূমিকা | কার্যকলাপের সংখ্যা এবং শেষ কার্যকলাপের তারিখ, ডিফল্টভাবে নাম গোপন থাকে |
| **Teams উপস্থিতি** | মিটিং আয়োজক ও যোগ্য সহ-আয়োজক | নীতি অনুমোদন করলে উপস্থিতি ও সময় |
| **Viva Insights** | সক্রিয় ম্যানেজার ও নেতা | গোপনীয়তার সীমা মেনে সমষ্টিগত সহযোগিতার ধরন |
| **Purview Audit** | অনুমোদিত অডিট ব্যবহারকারী | সমর্থিত ঘটনার রেকর্ড |
| **Purview eDiscovery** | অনুমোদিত তদন্তকারী | তদন্তের পরিধির মধ্যে অনুসন্ধানযোগ্য বিষয়বস্তু |

*নির্দিষ্ট কোনো ঘটনার ক্ষেত্রে সংখ্যা, সময়চিহ্ন বা অনুসন্ধানের ফল দেখে সিদ্ধান্ত নেওয়ার আগে জিজ্ঞাসা করুন কোন বৈশিষ্ট্যটি রেকর্ডটি তৈরি করেছে।*

## Teams-এর কার্যকলাপ ও উপস্থিতি কীভাবে বুঝবেন

### Adoption Score এবং নামসহ ব্যবহার রিপোর্ট

**Adoption Score** দেখায় একটি প্রতিষ্ঠান কীভাবে Microsoft 365 ব্যবহার করে। Microsoft বিভাগ বা অঞ্চল অনুযায়ী ঐচ্ছিক গোষ্ঠীভিত্তিক রিপোর্টও সমর্থন করে। **Teams User Activity রিপোর্ট** একটি আলাদা ব্যবহার রিপোর্ট। এতে ব্যবহারকারীভিত্তিক ব্যক্তিগত চ্যাট বার্তা, চ্যানেল পোস্ট ও উত্তর, কল এবং মিটিংয়ের সংখ্যা দেখা যায়। [Adoption Score পরিচিতি](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Adoption Score গোপনীয়তা নিয়ন্ত্রণ](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Teams User Activity রিপোর্ট](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoft ডিফল্টভাবে ব্যবহার রিপোর্টে **ব্যবহারকারী, গোষ্ঠী ও সাইটের পরিচয়** গোপন রাখে। গ্লোবাল অ্যাডমিন সেটিং বদলাতে পারেন। **Usage Summary Reports Reader** ভূমিকায় ব্যবহারকারীর বিবরণ ছাড়া সারসংক্ষেপ পাওয়া যায়। Microsoft জানায়, রিপোর্ট সাধারণত ২৪ থেকে ৭২ ঘণ্টার মধ্যে পাওয়া যায়। [ব্যবহার রিপোর্টের ভূমিকা ও গোপনীয়তা সেটিং](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Teams রিপোর্টের **অডিও সময়কাল** খেয়াল করুন। Microsoft এই ক্ষেত্রকে এমন কল বা মিটিংয়ে অংশগ্রহণের সময় হিসেবে সংজ্ঞায়িত করে, যেখানে ব্যবহারকারী অডিও পাঠিয়েছেন বা পেয়েছেন। ৪৫ মিনিটের একটি এন্ট্রি থেকে কেউ কতক্ষণ কথা বলেছেন তা বোঝা যায় না। [Teams মেট্রিকের সংজ্ঞা](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### মিটিংয়ে উপস্থিতি ও কলের মান

**উপস্থিতি রিপোর্ট** নির্দিষ্ট মিটিংয়ের জন্য তৈরি হয়। Teams অ্যাডমিন ঠিক করেন রিপোর্ট বন্ধ থাকবে, সবসময় চালু থাকবে, নাকি আয়োজক সিদ্ধান্ত নেবেন। রিপোর্ট পাওয়া গেলে আয়োজক ও যোগ্য সহ-আয়োজকেরা তা দেখতে পারেন। [মিটিং উপস্থিতি নীতি](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [আয়োজক ও সহ-আয়োজকের প্রবেশাধিকার](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

দুটি আলাদা নীতি সেটিং **অংশগ্রহণকারী অন্তর্ভুক্তি** এবং **অংশগ্রহণকারীর বিবরণ** নিয়ন্ত্রণ করে। **Identify me in attendance reports** সেটিং ব্যবহার করে অংশগ্রহণকারীরা রিপোর্টে দেখাবেন কি না বেছে নিতে পারেন, যদি নীতি তাদের সে সুযোগ দেয়। বিবরণ সেটিং নির্ধারণ করে রিপোর্টে যোগদান, চলে যাওয়া ও সময়কাল দেখাবে, নাকি শুধু কারা উপস্থিত ছিলেন তা দেখাবে। [উপস্থিতি নীতির বিকল্প](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

কল ভেঙে ভেঙে শোনা গেলে সহায়তা দল সামগ্রিক মানের প্রবণতা দেখতে **Call Quality Dashboard** এবং নির্দিষ্ট কল বা মিটিং বিশ্লেষণ করতে **Call Analytics** ব্যবহার করে। প্রবেশাধিকার Teams ভূমিকার ওপর নির্ভর করে। এসব টুল দুর্বল সংযোগ তদন্তে সাহায্য করে, আর উপস্থিতি রিপোর্ট বলে কে মিটিংয়ে যোগ দিয়েছেন। [Call Quality Dashboard সেটআপ ও ভূমিকা](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**উদাহরণ:** একটি কাল্পনিক প্রকল্প মিটিংয়ের রিপোর্টে দেখা গেল, একজন অংশগ্রহণকারী ১০:০৪-এ যোগ দিয়েছেন এবং ১০:২৬-এ চলে গেছেন। সারিটি দেখানো সেশনের **২২ মিনিট সংযোগের সময়** রেকর্ড করে। কে পরবর্তী কাজটি গ্রহণ করেছিলেন তা নিশ্চিত করতে মিটিংয়ের নোট বা কাজের রেকর্ড দেখুন। উপস্থিতি রিপোর্ট অন্য প্রশ্নের উত্তর দেয়।

### ম্যানেজার Viva Insights-এ কী দেখেন

**Viva Insights** সক্রিয় ম্যানেজার ও নেতাদের মিটিংয়ে ব্যয় করা সময়ের মতো সমষ্টিগত সহযোগিতার ধরন দেখায়। Microsoft **ন্যূনতম দলের আকার** আলাদা করে, যা ম্যানেজার যোগ্য কি না নির্ধারণে সাহায্য করে, এবং **ন্যূনতম গোষ্ঠীর আকার** আলাদা করে, যার নিচে প্রযোজ্য দৃশ্যে ফলাফল গোপন থাকে। এই সেটিংগুলোর ন্যূনতম মান পাঁচ এবং এর চেয়ে বড় সীমাও নির্ধারণ করা যায়। ম্যানেজারের প্রবেশাধিকার কনফিগারেশনের ওপরও নির্ভর করে। [Viva Insights ম্যানেজার সেটিং](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Viva Insights গোপনীয়তা সুরক্ষা](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**উদাহরণ:** প্রতিষ্ঠান ন্যূনতম গোষ্ঠীর আকার আট নির্ধারণ করলে এবং এক সপ্তাহে কোনো গোষ্ঠীর মাত্র ছয়জন Outlook ও Teams-এ সক্রিয় থাকলে, এই সীমা ব্যবহার করা দৃশ্যে Viva প্রতিষ্ঠানের অন্তর্দৃষ্টি গোপন করে। বড় সক্রিয় গোষ্ঠীর সমষ্টি বারবার হওয়া মিটিং নিয়ে আলোচনায় কাজে আসতে পারে। ব্যক্তিগত অবদান মূল্যায়নে **কাজের ফলাফল ও কর্মীদের সঙ্গে আলোচনা** ব্যবহার করুন।

## ফাইল ও মুছে ফেলা বার্তার কী হয়?

### অডিট রেকর্ড ও অনুসন্ধানযোগ্য বিষয়বস্তু

**Microsoft Purview Audit** সমর্থিত কাজ রেকর্ড করে। যেমন, অডিট অনুমতিসহ তদন্তকারী SharePoint ডাউনলোড খুঁজে রেকর্ড করা কাজ, ব্যবহারকারী, সময়চিহ্ন ও আইটেম পরীক্ষা করতে পারেন। **eDiscovery** সমর্থিত অবস্থানে বার্তা বা নথির মতো বিষয়বস্তু খোঁজে। প্রবেশাধিকার নির্ধারিত অনুমতি ও তদন্তের পরিধির ওপর নির্ভর করে। [অডিট কার্যকলাপ](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [অডিট রেকর্ডের বৈশিষ্ট্য](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [eDiscovery অনুমতি](https://learn.microsoft.com/en-us/purview/edisc-permissions)

**Audit (Standard)**-এর ডিফল্ট সময়কাল ১৮০ দিন। **Audit (Premium)**-এ যোগ্য ব্যবহারকারীর Exchange Online, SharePoint, OneDrive ও Microsoft Entra অডিট রেকর্ড ডিফল্টভাবে এক বছর থাকে। অন্যান্য কার্যকলাপের ডিফল্ট সময় সাধারণত ১৮০ দিন। প্রযোজ্য ক্ষেত্রে কাস্টম অডিট ধরে রাখার নীতি অগ্রাধিকার পায়। [Purview অডিট ধরে রাখার নীতি](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

এই সময়সীমা **ঘটনার রেকর্ডের** জন্য। মূল নথি বা চ্যাটের নিজস্ব ধরে রাখার নিয়ম রয়েছে।

{{< figure src="purview-audit-retention-comparison.webp" alt="বার চার্টে Audit Standard-এর ডিফল্ট ১৮০ দিনের সঙ্গে Premium-এর যোগ্য কাজের চাপের ডিফল্ট এক বছর তুলনা করা হয়েছে" caption="কাজের চাপ, ব্যবহারকারীর লাইসেন্স ও কাস্টম নীতি নির্ধারণ করে কোন অডিট ধরে রাখার সময়কাল কার্যকর হবে" >}}

### SharePoint সংস্করণ ও সাবেক কর্মীর OneDrive

**সংস্করণ ইতিহাস** SharePoint ও OneDrive-এর সংস্করণ সীমার মধ্যে ফাইলের আগের সংস্করণ রাখে। এটি উত্তর দেয়, “এই পরিবর্তনের আগে ফাইলে কী ছিল?” **অডিট লগ** উত্তর দিতে সাহায্য করে, “কোন অ্যাকাউন্ট ফাইলটিতে সমর্থিত কাজটি করেছে?” ফাইল দেখার অধিকার শেয়ারিং অনুমতি ও প্রশাসনিক পদ্ধতির ওপর নির্ভর করে। [SharePoint ও OneDrive সংস্করণ ইতিহাসের সীমা](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

কোনো কর্মী চলে গেলে, অ্যাকাউন্ট মুছে ফেলার পর **OneDrive-এ প্রবেশাধিকার অর্পণ** ম্যানেজারকে প্রবেশাধিকার দিতে পারে। কনফিগার করা থাকলে তালিকাভুক্ত ম্যানেজারের কাছে স্বয়ংক্রিয়ভাবে প্রবেশাধিকার দেওয়া ডিফল্ট বলে Microsoft জানায়। দ্বিতীয় মালিকও বেছে নেওয়া যায়। অ্যাকাউন্ট মুছে ফেলার পর OneDrive-এর ডিফল্ট ধরে রাখার সময় ৩০ দিন, যা বদলানো যায়। [OneDrive-এ ধরে রাখা ও মুছে ফেলা](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### মুছে ফেলা Teams চ্যাট

বার্তা মুছে ফেললে Teams-এ দেখা কপিটি সরে যায়। **ধরে রাখার নীতি বা eDiscovery সংরক্ষণ নির্দেশ** কমপ্লায়েন্সের কপি সংরক্ষণ করতে পারে, যা অনুমোদিত তদন্তকারীরা এখনও খুঁজে পেতে পারেন। সেই কপি কতদিন থাকবে তা প্রযোজ্য নীতি বা সংরক্ষণ নির্দেশের ওপর নির্ভর করে। Teams-এ শেয়ার করা ফাইল SharePoint বা OneDrive-এ আলাদা জীবনচক্র অনুসরণ করে। [Teams-এর জন্য ধরে রাখার নীতি](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [eDiscovery-তে Teams বিষয়বস্তু খোঁজা](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="চিত্রে দেখা যায় মুছে ফেলা Teams বার্তা চ্যাট থেকে সরে যায়, কিন্তু সংরক্ষণ নির্দেশ অনুসন্ধানযোগ্য কমপ্লায়েন্স কপি সংরক্ষণ করে" >}}

## Microsoft 365 Copilot প্রম্পট কে দেখতে পারেন?

**Microsoft 365 Copilot** প্রতিষ্ঠানের বিষয়বস্তুতে সাইন ইন করা ব্যবহারকারীর প্রবেশাধিকার মেনে চলে। যেমন, SharePoint-এর কোনো নীতির খসড়া প্রতিষ্ঠানের সবার সঙ্গে আগে থেকেই শেয়ার করা থাকলে, প্রবেশাধিকার আছে এমন কাউকে Copilot সেটি দেখাতে পারে। অপ্রত্যাশিত ফল তদন্তের সময় **কে ফাইলটি খোলার অনুমতি পান** তা দেখুন। [Microsoft Copilot ডেটা গোপনীয়তা ও প্রবেশাধিকার](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**Copilot কথোপকথনের রেকর্ড** আলাদা নিয়ম মেনে চলে। অডিট রেকর্ড কার্যকলাপ ও দেখা সম্পদের বিবরণ দেয়। Microsoft জানায়, প্রম্পট ও উত্তরের পাঠ্য ব্যবহারকারীর Exchange মেইলবক্সের একটি লুকানো ফোল্ডারে সংরক্ষিত থাকে। অনুমোদিত তদন্তকারীরা eDiscovery দিয়ে যোগ্য বিষয়বস্তু খোঁজেন। **ধরে রাখার নীতি** প্রযোজ্য কথোপকথন সংরক্ষণ ও মুছে ফেলা নিয়ন্ত্রণ করে। [Copilot অডিট স্থাপত্য](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [eDiscovery-তে Copilot ডেটা](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Copilot ধরে রাখার নীতি](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## ব্যক্তিগত ল্যাপটপে নিয়োগকর্তার দৃশ্যমান তথ্য কি বদলায়?

ব্যক্তিগত ডিভাইসে সাইন ইন করে Teams, OneDrive বা অন্য কাজের পরিষেবা ব্যবহার করলেও **কাজের অ্যাকাউন্টে কার্যকলাপ** তৈরি হয়। Microsoft Entra সাইন-ইন লগে ব্যবহারকারী, অ্যাপ্লিকেশন ও সাইন-ইনের অবস্থা সহ প্রমাণীকরণের তথ্য থাকে। [Microsoft Entra সাইন-ইন লগ](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

**Intune-এ নিবন্ধন** করলে অনুমোদিত কর্মীরা মডেল ও সিরিয়াল নম্বরের মতো ডিভাইস শনাক্তকারী দেখতে পারেন। Microsoft জানায়, ব্যক্তিগত ব্রাউজিং ইতিহাস নিবন্ধনের মাধ্যমে প্রকাশিত তথ্যের মধ্যে নেই। এটি শুধু নিবন্ধনের দৃশ্যমানতা বোঝায়। ব্যক্তিগত ডিভাইস নিয়ে কর্মস্থলের নীতি সম্পর্কে জানতে [নিজস্ব ডিভাইস ব্যবহারের নীতি নির্দেশিকা](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/) দেখুন। [Intune নিবন্ধনে কী দেখা যায়](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

**Microsoft Defender for Endpoint**-এর আওতায় থাকা ডিভাইসে প্রয়োজনীয় অনুমতিসহ নিরাপত্তা বিশ্লেষকরা নেটওয়ার্ক সংযোগের ঘটনা দেখতে পারেন। নথিভুক্ত `DeviceNetworkEvents` টেবিলে দূরবর্তী URL বা ডোমেইনের ক্ষেত্র রয়েছে। রেকর্ড করা সংযোগ কোনো অ্যাপ্লিকেশন বা ব্যাকগ্রাউন্ড প্রক্রিয়া থেকে আসতে পারে। ব্যক্তির ব্রাউজিং বলে ব্যাখ্যা করার আগে সংযোগ শুরু করা প্রক্রিয়াটি পরীক্ষা করুন। [Defender নেটওয়ার্ক ইভেন্ট ক্ষেত্র](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Defender Advanced Hunting প্রবেশাধিকার](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams আপনাকে দেখছে | তারা যা দেখতে পায়" enable="true" >}}

## IT বা HR-কে কী জিজ্ঞাসা করবেন

1. **কর্মস্থলের গোপনীয়তা বিজ্ঞপ্তি খুঁজুন।** কোন Microsoft 365 পরিষেবা ও ডিভাইস টুল তথ্য সংগ্রহ করে, প্রতিষ্ঠান তা কী কাজে ব্যবহার করে এবং নামসহ রেকর্ড কে দেখেন, জিজ্ঞাসা করুন।
2. **নির্দিষ্ট কাজটি সম্পর্কে জানুন।** Teams মিটিংয়ের ক্ষেত্রে উপস্থিতি নীতি ও আয়োজকের প্রবেশাধিকার দেখুন। মুছে ফেলা চ্যাট বা Copilot কথোপকথনের ক্ষেত্রে ধরে রাখা ও সংরক্ষণ নির্দেশ সম্পর্কে জিজ্ঞাসা করুন।
3. **ডিভাইস নিবন্ধন আলাদাভাবে পরীক্ষা করুন।** Intune-এ নিবন্ধিত হলে **Company Portal → Device Details** খুলে প্রতিষ্ঠান ডিভাইসটিকে কীভাবে শ্রেণিবদ্ধ করেছে দেখুন। কোন নিরাপত্তা টুল বা কাজের প্রোফাইল প্রযোজ্য তা IT-কে জিজ্ঞাসা করুন।
4. **ম্যানেজার হলে সিদ্ধান্ত থেকে শুরু করুন।** সমস্যার জন্য যতটা তথ্য দরকার, তার মধ্যে সবচেয়ে কম বিস্তারিত দৃশ্য ব্যবহার করুন। নামসহ উপস্থিতি রেকর্ড চাওয়ার আগে পুনরাবৃত্ত মিটিং দলের প্রত্যাশার চেয়ে বেশি সময় নিচ্ছে কি না দেখুন।

যুক্তরাজ্যের কর্মস্থলে **Information Commissioner’s Office** কর্মী পর্যবেক্ষণ নির্দেশিকায় বৈধ ভিত্তি, স্বচ্ছতা, প্রয়োজনীয়তা ও আনুপাতিকতা নিয়ে আলোচনা করে। Office 365 কীভাবে চালু ও ব্যবহার হবে তা পর্যালোচনা করা প্রতিষ্ঠানের জন্য Microsoft **ডেটা সুরক্ষা প্রভাব মূল্যায়নের নির্দেশিকা**ও দেয়। আপনার কর্মস্থলের নিয়ম ও বিজ্ঞপ্তি দিয়ে শুরু করুন। [কর্মী পর্যবেক্ষণে ICO নির্দেশিকা](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Office 365 ডেটা নিয়ন্ত্রকদের জন্য Microsoft নির্দেশিকা](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

Microsoft 365 কোনো কার্যকলাপ ট্র্যাক করে বলা হলে **রিপোর্ট বা নীতির নাম জিজ্ঞাসা করুন**। উত্তরটি জানাবে কোন ভূমিকার প্রবেশাধিকার আছে, রেকর্ডটি কী মাপে এবং মূল বিষয়বস্তু এখনও সংরক্ষিত কি না।

## তথ্যসূত্র

- [Microsoft 365 রিপোর্ট ও শনাক্তকারী গোপনীয়তা সেটিং](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Microsoft Teams উপস্থিতি ও অংশগ্রহণ নীতি](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Microsoft Viva Insights গোপনীয়তা সুরক্ষা](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) এবং [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Microsoft Copilot ডেটা, গোপনীয়তা ও নিরাপত্তা](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [ডেটা সুরক্ষা ও কর্মী পর্যবেক্ষণ, যুক্তরাজ্যের Information Commissioner’s Office](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams আপনাকে দেখছে | তারা যা দেখতে পায়, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
