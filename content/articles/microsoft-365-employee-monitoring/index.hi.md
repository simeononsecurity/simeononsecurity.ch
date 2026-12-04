---
title: "Microsoft 365 में आपका नियोक्ता क्या देख सकता है: Teams, फ़ाइलें और Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "जानें कि Microsoft 365 में Teams की उपस्थिति, काम की फ़ाइलें, हटाई गई चैट और Copilot प्रॉम्प्ट कौन देख सकता है, और प्रबंधित डिवाइस पर क्या बदलता है।"
genre: ["गोपनीयता", "साइबर सुरक्षा"]
tags: ["Microsoft 365", "कर्मचारी निगरानी", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "लैपटॉप का संपादकीय चित्र, जिसमें गतिविधि, मीटिंग और दस्तावेज़ के अलग-अलग पैनल दिखते हैं"
coverCaption: ""
---

आपके नियोक्ता के पास **आपके Microsoft 365 कार्य खाते की गतिविधि और सामग्री** देखने के कई तरीके हैं। Teams मीटिंग का आयोजक देख सकता है कि आप कब शामिल हुए। रिपोर्टिंग भूमिका वाला व्यक्ति आपके संदेशों की संख्या देख सकता है, और उचित अनुमतियों वाला अनुपालन जाँचकर्ता अवधारण नीति के तहत सुरक्षित संदेश प्राप्त कर सकता है। हर दृश्य का उद्देश्य अलग है। क्या दिखेगा, यह **किसे पहुँच मिली है, कौन-सी सेटिंग लागू है और कौन-सा डेटा अभी मौजूद है** इस पर निर्भर करता है। [Microsoft 365 उपयोग रिपोर्ट](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Teams उपस्थिति रिपोर्ट नीति](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Microsoft 365 में कौन क्या देखता है?

शुरुआत **व्यक्ति की भूमिका और उस प्रश्न से करें जिसका वह उत्तर जानना चाहता है**। मीटिंग आयोजित करने वाले प्रबंधक को आयोजक की भूमिका से पहुँच मिलती है। नाम सहित उपयोग रिपोर्ट देखने या सुरक्षित सामग्री खोजने के लिए उसी प्रबंधक को अलग अनुमतियाँ चाहिए।

| Microsoft 365 सुविधा | आमतौर पर किसे पहुँच मिलती है | सुविधा क्या दिखाती है |
|---|---|---|
| **Adoption Score** (अपनाने का स्कोर) | पात्र व्यवस्थापक और पाठक भूमिकाएँ | संगठन-स्तरीय उपयोग और वैकल्पिक समूह समेकन |
| **उपयोग रिपोर्ट** | असाइन की गई रिपोर्टिंग और पात्र व्यवस्थापक भूमिकाएँ | गतिविधियों की संख्या और अंतिम गतिविधि की तारीखें, नाम डिफ़ॉल्ट रूप से छिपे रहते हैं |
| **Teams उपस्थिति** | मीटिंग आयोजक और पात्र सह-आयोजक | नीति अनुमति दे तो उपस्थिति और समय |
| **Viva Insights** | सक्षम प्रबंधक और नेता | गोपनीयता सीमाओं के अधीन सहयोग के समेकित पैटर्न |
| **Purview Audit** | अधिकृत ऑडिट उपयोगकर्ता | समर्थित घटनाओं के रिकॉर्ड |
| **Purview eDiscovery** | अधिकृत जाँचकर्ता | जाँच के दायरे में खोजी जा सकने वाली सामग्री |

*किसी खास घटना में संख्या, समयचिह्न या खोज परिणाम के आधार पर निष्कर्ष निकालने से पहले पूछें कि रिकॉर्ड किस सुविधा ने बनाया।*

## Teams गतिविधि और उपस्थिति रिपोर्ट कैसे पढ़ें

### Adoption Score और नाम वाली उपयोग रिपोर्ट

**Adoption Score** बताता है कि कोई संगठन Microsoft 365 का उपयोग कैसे करता है। Microsoft विभाग या क्षेत्र जैसे समूह-स्तरीय वैकल्पिक रिपोर्ट भी देता है। **Teams User Activity रिपोर्ट** अलग उपयोग रिपोर्ट है। इसमें प्रत्येक उपयोगकर्ता के निजी चैट संदेशों, चैनल पोस्ट और जवाबों, कॉल और मीटिंग की संख्या दिखाई जाती है। [Adoption Score का परिचय](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Adoption Score गोपनीयता नियंत्रण](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Teams User Activity रिपोर्ट](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Microsoft उपयोग रिपोर्ट में **उपयोगकर्ता, समूह और साइट पहचानकर्ता** डिफ़ॉल्ट रूप से छिपाता है। ग्लोबल एडमिन यह सेटिंग बदल सकता है। **Usage Summary Reports Reader** भूमिका को फिर भी उपयोगकर्ता विवरण के बिना सारांश मिलते हैं। Microsoft के अनुसार रिपोर्ट आमतौर पर 24 से 72 घंटों में उपलब्ध होती है। [उपयोग रिपोर्ट की भूमिकाएँ और गोपनीयता सेटिंग](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Teams रिपोर्ट में **ऑडियो अवधि** पर ध्यान दें। Microsoft इस फ़ील्ड को उन कॉल या मीटिंग में भाग लेने के समय के रूप में परिभाषित करता है, जिनमें उपयोगकर्ता ने ऑडियो भेजा या प्राप्त किया। 45 मिनट की प्रविष्टि से यह पता नहीं चलता कि व्यक्ति कितनी देर बोला। [Teams मेट्रिक की परिभाषाएँ](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### मीटिंग उपस्थिति और कॉल गुणवत्ता

**उपस्थिति रिपोर्ट** अलग-अलग मीटिंग के लिए होती हैं। Teams एडमिन तय करता है कि रिपोर्ट बंद रहें, हमेशा चालू रहें या आयोजक के नियंत्रण में हों। रिपोर्ट उपलब्ध होने पर आयोजक और पात्र सह-आयोजक उसे देख सकते हैं। [मीटिंग उपस्थिति नीति](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [आयोजक और सह-आयोजक की पहुँच](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

दो अलग नीति सेटिंग **उपस्थित लोगों को शामिल करना** और **उनकी जानकारी दिखाना** नियंत्रित करती हैं। **Identify me in attendance reports** से उपस्थित लोग चुन सकते हैं कि वे रिपोर्ट में दिखें या नहीं, यदि उनकी नीति उन्हें यह विकल्प देती है। विवरण सेटिंग तय करती है कि रिपोर्ट में शामिल होने का समय, निकलने का समय और अवधि दिखेगी या केवल उपस्थित लोगों के नाम। [उपस्थिति नीति के विकल्प](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

कॉल टूटने पर सहायता दल व्यापक गुणवत्ता रुझान देखने के लिए **Call Quality Dashboard** और अलग-अलग कॉल या मीटिंग की जाँच के लिए **Call Analytics** इस्तेमाल करता है। पहुँच Teams भूमिका पर निर्भर करती है। ये उपकरण खराब कनेक्शन की जाँच में मदद करते हैं। उपस्थिति रिपोर्ट बताती है कि मीटिंग में कौन शामिल हुआ। [Call Quality Dashboard की स्थापना और भूमिकाएँ](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**उदाहरण:** एक काल्पनिक परियोजना मीटिंग की रिपोर्ट में दिखता है कि एक सहभागी 10:04 पर जुड़ा और 10:26 पर चला गया। यह पंक्ति दिखाए गए सत्र के **22 मिनट के कनेक्शन समय** को दर्ज करती है। आगे का काम किसने स्वीकार किया, यह जानने के लिए मीटिंग नोट्स या कार्य रिकॉर्ड देखें। उपस्थिति रिपोर्ट एक अलग प्रश्न का उत्तर देती है।

### Viva Insights में प्रबंधक क्या देखता है

**Viva Insights** सक्षम प्रबंधकों और नेताओं को मीटिंग में बिताए समय जैसे समेकित सहयोग पैटर्न दिखाता है। Microsoft **न्यूनतम टीम आकार** को अलग रखता है, जो प्रबंधक की पात्रता तय करने में मदद करता है, और **न्यूनतम समूह आकार** को अलग, जो लागू दृश्यों में सीमा से छोटे समूहों के परिणाम छिपाता है। इन सेटिंग का न्यूनतम मान पाँच है और इससे ऊँची सीमाएँ भी रखी जा सकती हैं। प्रबंधक की पहुँच कॉन्फ़िगरेशन पर भी निर्भर करती है। [Viva Insights प्रबंधक सेटिंग](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Viva Insights गोपनीयता सुरक्षा](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**उदाहरण:** यदि संगठन न्यूनतम समूह आकार आठ रखता है और एक सप्ताह में समूह के केवल छह लोग Outlook और Teams में सक्रिय हैं, तो Viva उन दृश्यों में संगठन संबंधी जानकारी छिपा देता है जहाँ यह सीमा लागू है। बड़े सक्रिय समूह का समेकित डेटा नियमित मीटिंग पर चर्चा में मदद कर सकता है। व्यक्ति के योगदान का आकलन **काम के नतीजों और कर्मचारियों से बातचीत** के आधार पर करें।

## फ़ाइलों और हटाए गए संदेशों का क्या होता है?

### ऑडिट रिकॉर्ड और खोजी जा सकने वाली सामग्री

**Microsoft Purview Audit** समर्थित कार्रवाइयों को दर्ज करता है। उदाहरण के लिए, ऑडिट अनुमति वाला जाँचकर्ता SharePoint डाउनलोड खोजकर दर्ज की गई कार्रवाई, उपयोगकर्ता, समयचिह्न और आइटम देख सकता है। **eDiscovery** समर्थित स्थानों में संदेश या दस्तावेज़ जैसी सामग्री खोजता है। पहुँच असाइन की गई अनुमतियों और मामले के दायरे पर निर्भर है। [ऑडिट गतिविधियाँ](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [ऑडिट रिकॉर्ड के गुण](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [eDiscovery अनुमतियाँ](https://learn.microsoft.com/en-us/purview/edisc-permissions)

**Audit (Standard)** की डिफ़ॉल्ट अवधि 180 दिन है। **Audit (Premium)** में पात्र उपयोगकर्ताओं के Exchange Online, SharePoint, OneDrive और Microsoft Entra ऑडिट रिकॉर्ड डिफ़ॉल्ट रूप से एक साल रखे जाते हैं। अन्य गतिविधियाँ आमतौर पर 180 दिनों तक रखी जाती हैं। लागू होने पर कस्टम ऑडिट अवधारण नीतियाँ प्राथमिकता लेती हैं। [Purview ऑडिट अवधारण नीतियाँ](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

ये अवधि **घटना रिकॉर्ड** पर लागू होती हैं। मूल दस्तावेज़ या चैट पर अलग अवधारण नियम लागू होते हैं।

{{< figure src="purview-audit-retention-comparison.webp" alt="बार चार्ट में Audit Standard की डिफ़ॉल्ट 180-दिन अवधि और Premium के पात्र कार्यभार के लिए डिफ़ॉल्ट एक वर्ष की तुलना" caption="ऑडिट रिकॉर्ड की लागू अवधारण अवधि कार्यभार, उपयोगकर्ता लाइसेंस और कस्टम नीतियों पर निर्भर करती है" >}}

### SharePoint संस्करण और पूर्व कर्मचारी का OneDrive

**संस्करण इतिहास** SharePoint और OneDrive की संस्करण सीमाओं के भीतर किसी फ़ाइल के पुराने संस्करण रखता है। इससे पूछा जा सकता है, “इस बदलाव से पहले फ़ाइल में क्या था?” **ऑडिट लॉग** इस सवाल में मदद करता है, “किस खाते ने इस फ़ाइल पर समर्थित कार्रवाई की?” फ़ाइल तक पहुँच साझा करने की अनुमतियों और प्रशासनिक प्रक्रियाओं के अधीन है। [SharePoint और OneDrive संस्करण इतिहास की सीमाएँ](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

कर्मचारी के जाने पर, खाता हटने के बाद **OneDrive तक पहुँच सौंपने** से प्रबंधक को पहुँच मिल सकती है। Microsoft बताता है कि सुविधा कॉन्फ़िगर होने पर नामित प्रबंधक को स्वतः पहुँच देना डिफ़ॉल्ट है, और दूसरा मालिक चुनने का विकल्प भी है। खाता हटने के बाद OneDrive की डिफ़ॉल्ट अवधारण अवधि 30 दिन है और इसे बदला जा सकता है। [OneDrive अवधारण और हटाना](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### हटाई गई Teams चैट

संदेश हटाने से उसकी दिखाई देने वाली कॉपी Teams से हट जाती है। **अवधारण नीति या eDiscovery संरक्षण आदेश** अनुपालन कॉपी सुरक्षित रख सकता है, जिसे अधिकृत जाँचकर्ता अभी भी खोज सकते हैं। कॉपी कितने समय तक रहती है, यह लागू नीति या संरक्षण आदेश पर निर्भर है। Teams में साझा की गई फ़ाइल SharePoint या OneDrive में अपना अलग जीवनचक्र रखती है। [Teams अवधारण](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [eDiscovery में Teams सामग्री खोजना](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="चित्र में हटाया गया Teams संदेश चैट से गायब होता है, जबकि संरक्षण आदेश खोजी जा सकने वाली अनुपालन कॉपी रखता है" >}}

## Microsoft 365 Copilot के प्रॉम्प्ट कौन देखता है?

**Microsoft 365 Copilot** संगठन की सामग्री पर साइन-इन किए उपयोगकर्ता की पहुँच का सम्मान करता है। उदाहरण के लिए, यदि SharePoint नीति का मसौदा संगठन के सभी लोगों के साथ साझा है, तो पहुँच वाला कोई व्यक्ति उसे Copilot में देख सकता है। अनपेक्षित परिणाम की जाँच करते समय **फ़ाइल खोलने की अनुमति किसके पास है** यह देखें। [Microsoft Copilot डेटा गोपनीयता और पहुँच अनुमतियाँ](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

**Copilot संवाद रिकॉर्ड** अलग नियमों का पालन करते हैं। ऑडिट रिकॉर्ड गतिविधि और उपयोग किए गए संसाधन बताते हैं। Microsoft के अनुसार प्रॉम्प्ट और जवाब का पाठ उपयोगकर्ता के Exchange मेलबॉक्स के छिपे फ़ोल्डर में रखा जाता है। अधिकृत जाँचकर्ता eDiscovery से पात्र सामग्री खोजते हैं। **अवधारण नीतियाँ** लागू संवादों को सुरक्षित रखने और हटाने को नियंत्रित करती हैं। [Copilot ऑडिट आर्किटेक्चर](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [eDiscovery में Copilot डेटा](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Copilot अवधारण नीतियाँ](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## क्या निजी लैपटॉप से नियोक्ता की दृश्यता बदलती है?

व्यक्तिगत डिवाइस पर साइन इन कर Teams, OneDrive या अन्य कार्य सेवाएँ इस्तेमाल करने पर भी **कार्य खाते की गतिविधि** बनती है। Microsoft Entra साइन-इन लॉग में प्रमाणीकरण की जानकारी होती है, जैसे उपयोगकर्ता, एप्लिकेशन और साइन-इन की स्थिति। [Microsoft Entra साइन-इन लॉग](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

**Intune नामांकन** से अधिकृत कर्मचारी डिवाइस का मॉडल और सीरियल नंबर जैसे पहचानकर्ता देख सकते हैं। Microsoft कहता है कि नामांकन से दिखने वाली जानकारी में निजी ब्राउज़िंग इतिहास शामिल नहीं है। यह केवल नामांकन की दृश्यता बताता है। निजी डिवाइस पर कार्यस्थल की नीतियों के बारे में [अपने डिवाइस के उपयोग की नीति मार्गदर्शिका](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/) पढ़ें। [Intune नामांकन में दिखने वाली जानकारी](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

**Microsoft Defender for Endpoint** से कवर डिवाइस पर आवश्यक अनुमतियों वाले सुरक्षा विश्लेषक नेटवर्क कनेक्शन घटनाएँ देख सकते हैं। प्रलेखित `DeviceNetworkEvents` तालिका में दूरस्थ URL या डोमेन का फ़ील्ड होता है। दर्ज कनेक्शन किसी ऐप या पृष्ठभूमि प्रक्रिया से आया हो सकता है। उसे किसी व्यक्ति की ब्राउज़िंग गतिविधि मानने से पहले शुरू करने वाली प्रक्रिया देखें। [Defender नेटवर्क इवेंट फ़ील्ड](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Defender Advanced Hunting पहुँच](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams आप पर नज़र रखता है | वे क्या देखते हैं" enable="true" >}}

## IT या HR से क्या पूछें

1. **अपने कार्यस्थल की गोपनीयता सूचना खोजें।** पूछें कि कौन-सी Microsoft 365 सेवाएँ और डिवाइस टूल डेटा इकट्ठा करते हैं, संगठन उसका उपयोग क्यों करता है और नाम वाले रिकॉर्ड कौन देख सकता है।
2. **खास कार्रवाई के बारे में पूछें।** Teams मीटिंग के लिए उपस्थिति नीति और आयोजक की पहुँच देखें। हटाई गई चैट या Copilot संवाद के लिए अवधारण और संरक्षण आदेश के बारे में पूछें।
3. **डिवाइस नामांकन अलग से जाँचें।** Intune में नामांकित होने पर **Company Portal → Device Details** खोलकर देखें कि संगठन डिवाइस को किस श्रेणी में रखता है। IT से पूछें कि कौन-से सुरक्षा टूल या कार्य प्रोफ़ाइल लागू हैं।
4. **प्रबंधक हों तो पहले निर्णय पर ध्यान दें।** समस्या के लिए पर्याप्त सबसे कम विस्तृत दृश्य का उपयोग करें। नाम वाले उपस्थिति रिकॉर्ड माँगने से पहले देखें कि नियमित मीटिंग टीम का अपेक्षा से अधिक समय तो नहीं ले रही।

ब्रिटेन के कार्यस्थलों के लिए **Information Commissioner’s Office** कर्मचारी निगरानी मार्गदर्शन में वैध आधार, पारदर्शिता, आवश्यकता और अनुपातिकता पर चर्चा करता है। Microsoft Office 365 को लागू करने और इस्तेमाल करने के तरीकों का मूल्यांकन करने वाले संगठनों के लिए **डेटा सुरक्षा प्रभाव आकलन मार्गदर्शन** भी देता है। अपने कार्यस्थल पर लागू नियमों और सूचनाओं से शुरुआत करें। [कर्मचारी निगरानी पर ICO मार्गदर्शन](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Office 365 डेटा नियंत्रकों के लिए Microsoft मार्गदर्शन](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

जब कोई कहे कि Microsoft 365 गतिविधि ट्रैक करता है, तो **रिपोर्ट या नीति का नाम पूछें**। जवाब बताएगा कि किन भूमिकाओं को पहुँच है, रिकॉर्ड क्या मापता है और क्या संगठन मूल सामग्री अभी भी रखता है।

## संदर्भ

- [Microsoft 365 रिपोर्ट और पहचानकर्ता गोपनीयता सेटिंग](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Microsoft Teams उपस्थिति और भागीदारी नीति](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Microsoft Viva Insights गोपनीयता सुरक्षा](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) और [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Microsoft Copilot डेटा, गोपनीयता और सुरक्षा](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [डेटा सुरक्षा और कर्मचारी निगरानी, यूके Information Commissioner’s Office](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams आप पर नज़र रखता है | वे क्या देखते हैं, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
