---
title: "Orbic RC400L पर RayScout: Wi-Fi और सेलुलर निगरानी"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "जानें कि RayScout, Orbic RC400L के Wi-Fi और सेलुलर अवलोकनों को EFF Rayhunter अलर्ट के साथ कैसे जोड़ता है।"
genre: ["वायरलेस सुरक्षा", "गोपनीयता", "नेटवर्क निदान"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Wi-Fi निगरानी", "सेलुलर सुरक्षा"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "एक छोटे हॉटस्पॉट और अलग-अलग Wi-Fi तथा सेलुलर सिग्नल पैटर्न का संपादकीय चित्रण।"
coverCaption: ""
---
RayScout, Orbic RC400L को Wi-Fi और सेलुलर अवलोकनों के लिए स्थानीय डैशबोर्ड में बदलता है। AnubisDarkwatch का स्वतंत्र Go प्रोजेक्ट EFF Rayhunter के साथ चलता है और Rayhunter के चुने हुए अलर्ट लाता है। इसका मुख्य लाभ संदर्भ है। आप पास के वायरलेस वातावरण और Rayhunter के निष्कर्ष एक जगह देखते हैं, फिर मूल सेलुलर रिकॉर्डिंग देखने के लिए Rayhunter खोलते हैं। [RayScout प्रोजेक्ट](https://github.com/anubisdarkwatch/RayScout)

यदि आप केवल सेलुलर निगरानी का अध्ययन कर रहे हैं, तो Rayhunter से शुरू करें। जब Wi-Fi अवलोकन, स्थान से जुड़े निर्यात या वैकल्पिक Bluetooth सेंसर किसी खास सवाल का उत्तर देने में मदद करें, तब RayScout जोड़ें। यह परिचय 2 दिसंबर 2026 को जारी RayScout संस्करण 1.0.1 पर आधारित है। नीचे दी गई सुविधाएँ टैग किए गए स्रोत कोड और प्रोजेक्ट दस्तावेज़ों से ली गई हैं। [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## RayScout क्या देखता है

| इनपुट | सामान्य RC400L | क्या अपेक्षा करें |
| --- | --- | --- |
| Wi-Fi | हाँ | 2.4 और 5 GHz एक्सेस पॉइंट के अवलोकन, MAC पते के उपसर्गों से विक्रेता के संकेतों सहित। |
| सेलुलर | हाँ | मॉडेम से सेल की जानकारी और Rayhunter अलर्ट का अलग सारांश। |
| Bluetooth Low Energy | सेंसर जोड़ें | दस्तावेज़ित XIAO ESP32-S3 सहायक उपकरण Bluetooth अवलोकन हब तक भेजता है। |
| GPS | स्थान स्रोत जोड़ें | फ़ोन या संगत सहायक उपकरण भौगोलिक लॉगिंग के लिए स्थिति देता है। |
| LoRa | संगत हार्डवेयर जोड़ें | वैकल्पिक Wio-SX1262 रिले रेडियो पर अलर्ट भेजता है। |

RayScout हॉटस्पॉट के Wi-Fi स्कैनिंग साधनों का उपयोग करता है और सेल जानकारी के लिए मॉडेम से नियमित रूप से पूछता है। Wi-Fi स्कैन सामान्य probe ट्रैफ़िक भेज सकता है। अलर्ट के लिए इस्तेमाल करने पर LoRa रिले प्रसारण करता है। RC400L एक LTE हॉटस्पॉट है। नए सेलुलर फ़ील्ड पढ़ने की RayScout की क्षमता Orbic में 5G रेडियो नहीं जोड़ती। [टैग किए गए RayScout दस्तावेज़](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Orbic Speed 4G मैनुअल](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Rayhunter को इंस्टॉल क्यों रखें

**Rayhunter हॉटस्पॉट के अपने सेलुलर सिग्नलिंग का विश्लेषण करता है** और सेल-साइट सिम्युलेटर से जुड़े पैटर्न खोजता है। **RayScout Rayhunter के चुने हुए निष्कर्षों का सार देता है** और उन्हें अपने अवलोकनों के साथ रखता है। ह्यूरिस्टिक का नाम, समय या कैप्चर चाहिए तो Rayhunter में मूल रिकॉर्डिंग खोलें। RayScout में सेल बदलना और Rayhunter की चेतावनी अलग-अलग सबूत हैं। इनमें से कोई भी पास के ट्रांसमीटर का संचालक नहीं बताता। [EFF का Rayhunter परिचय](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [शुरुआती तैनाती से EFF के निष्कर्ष](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

मान लें कि mesh नोड जोड़ने के बाद आपका अपना एक्सेस पॉइंट दूसरे रेडियो पते के तहत दिखता है। RayScout आपको अवलोकनों की तुलना करने की जगह देता है। नई प्रविष्टि को अनपेक्षित मानने से पहले अपने राउटर की रेडियो सूची देखें। यदि Rayhunter उसी समय कोई सेलुलर घटना बताता है, तो उसे अलग से जाँचें और दर्ज करें। केवल समय का मेल दोनों घटनाओं को जोड़ने का आधार नहीं है।

## डैशबोर्ड पढ़ें और निर्यात संभालें

Orbic के निजी Wi-Fi पर RayScout के लिए **`http://192.168.1.1:8090`** और Rayhunter के लिए **`http://192.168.1.1:8080`** खोलें। दोनों HTTP इस्तेमाल करते हैं। हॉटस्पॉट Wi-Fi को पहुँच सीमा मानें और इंटरफ़ेस को साझा या सार्वजनिक नेटवर्क पर उपलब्ध न करें। RayScout सर्वर अवलोकनों के साथ सेटिंग और निर्यात विकल्प भी देता है। [RayScout डैशबोर्ड दस्तावेज़](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Rayhunter वेब UI मार्गदर्शिका](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout **WiGLE CSV, GeoJSON और KML** निर्यात देता है और वैकल्पिक रूप से तीसरे पक्ष को डेटा भेजता है। स्थानीय निर्यात से शुरू करें। साझा करने से पहले निर्देशांक और रेडियो पहचान जाँचें। अपने उपकरणों के पास एकत्र किया गया रिकॉर्ड आसपास के नेटवर्क शामिल कर सकता है या अवलोकनों को आपके घर अथवा यात्रा मार्ग से जोड़ सकता है। [टैग किए गए RayScout दस्तावेज़](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

**केवल स्थानीय काम** के लिए अपलोड क्रेडेंशियल खाली रखें और **Live Map & Radar (लाइव मानचित्र और रडार)** खोलने से पहले इंटरनेट पहुँच रोकें। टैब डिफ़ॉल्ट रूप से Street Map (सड़क मानचित्र) खोलता है और स्थान उपलब्ध होने पर बाहरी मानचित्र टाइल माँगता है। RSSI रडार दृश्य ऑफ़लाइन चलता है। [RayScout मानचित्र और रडार स्रोत](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## अगला कदम चुनें

सिम्युलेटेड डैशबोर्ड चलाने या पहले से प्रशासित RC400L में हब जोड़ने के लिए [RayScout सेटअप मार्गदर्शिका](/articles/install-rayscout-orbic-rc400l/) से शुरू करें। DagShell की भूमिका और हर सेवा की जाँच का क्रम जानने के लिए [तीन डैशबोर्ड वाला Orbic गोपनीयता लैब](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) देखें। [Rayhunter डिवाइस तुलना](/articles/rayhunter-device-comparison-2026-complete-review/) हार्डवेयर विकल्प बताती है। [Rayhunter सुरक्षा विश्लेषण मार्गदर्शिका](/articles/rayhunter-security-analysis-best-practices-2026/) रिकॉर्डिंग की समीक्षा समझाती है।

**स्टोर सूचना।** पहले से तैयार Orbic के लिए [फर्मवेयर चुनने वाले STS Collective ऑफ़र](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition) देखें। DagShell विकल्प वाले ऑफ़र में RayScout खोजें और ऑर्डर से पहले फर्मवेयर की पुष्टि करें। पात्र वस्तुओं पर 20% तक की छूट के लिए **SIMEONONSECURITY** उपयोग करें।
