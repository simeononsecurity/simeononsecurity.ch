---
title: "Windows Server 2019 और 2022 की तुलना और 2025 कब जाँचें"
date: 2023-02-08
lastmod: 2026-12-29
toc: true
draft: false
description: "Windows Server 2019 और 2022 की तुलना करें, समर्थन की तारीखें जाँचें और अपने वर्कलोड के लिए अपग्रेड या माइग्रेशन का समर्थित रास्ता चुनें।"
tags: ["Windows Server 2022", "अपग्रेड", "व्यवसाय", "सुरक्षा", "प्रबंधन", "ऑटोमेशन", "प्रदर्शन", "स्केलेबिलिटी", "Windows Server 2019"]
cover: "/img/cover/An_image_of_a_server_room_with_rows_of_servers_running.webp"
coverAlt: "Windows Server 2022 चलाने वाले सर्वरों की कतारों वाला सर्वर कक्ष। सर्वर सुव्यवस्थित और अच्छी रोशनी में हैं, जो अच्छी तरह रखरखाव किए गए IT ढाँचे का संकेत देते हैं।"
coverCaption: ""
---

## परिचय

हर वर्कलोड के लिए लक्ष्य संस्करण चुनें। किसी दर्ज की गई निर्भरता के कारण अपग्रेड रुके तो अस्थायी रूप से Windows Server 2019 रखें। यदि विक्रेता 2022 को समर्थन देता है और 2025 को अभी प्रमाणित नहीं किया है तो 2022 पर जाएँ। नई तैनाती या पुष्टि किए गए समर्थन वाले वर्कलोड के लिए पहले 2025 जाँचें।

## 2019, 2022 और 2025 में से चुनें

| फ़ैसला | कब चुनें | Microsoft का विस्तारित समर्थन समाप्त |
| --- | --- | --- |
| [2019](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2019) पर रहें | ज़रूरी ऐप या ड्राइवर माइग्रेशन रोक रहा है। पैच लगाते रहें और माइग्रेशन की तारीख तय करें। | 9 जनवरी 2029 |
| [2022](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2022) पर जाएँ | विक्रेता 2022 को समर्थन देता है और 2025 को अभी प्रमाणित नहीं किया है। | 14 अक्टूबर 2031 |
| [2025](https://learn.microsoft.com/en-us/lifecycle/products/windows-server-2025) का मूल्यांकन करें | वर्कलोड, हार्डवेयर और विक्रेता नए संस्करण का समर्थन करते हैं या आप नई तैनाती की योजना बना रहे हैं। | 14 नवंबर 2034 |

[Microsoft की प्रकाशित Windows Server सर्विसिंग तिथियाँ](https://learn.microsoft.com/en-us/windows/release-health/windows-server-release-info#windows-server-major-versions-by-servicing-option)

## बेहतर सुरक्षा सुविधाएँ

Windows Server 2022 प्रोटोकॉल स्तर पर TLS 1.3 डिफ़ॉल्ट रूप से चालू करता है। अनुप्रयोगों को भी इसका समर्थन करना होगा। Secured-core सुरक्षा संगत हार्डवेयर, फ़र्मवेयर, ड्राइवर और कॉन्फ़िगरेशन पर निर्भर करती है। [Windows Server 2022 के बदलाव](https://learn.microsoft.com/en-us/windows-server/get-started/whats-new-in-windows-server-2022) देखें।

## बेहतर प्रबंधन और ऑटोमेशन

Windows Admin Center से Server 2019 भी प्रबंधित होता है। Server 2022 के लिए Microsoft ने उपलब्ध Secured-core सुविधाओं को जाँचने और चालू करने के नियंत्रण जोड़े। लक्ष्य संस्करण पर स्वचालित अपडेट, बैकअप और रिकवरी का अभ्यास करें।

## बेहतर प्रदर्शन और स्केलेबिलिटी

Microsoft के अनुसार समर्थित हार्डवेयर पर Server 2022 की होस्ट सीमा 48 TB मेमोरी और 2,048 लॉजिकल कोर तक है। प्रदर्शन सुधार मानने से पहले अपने वर्कलोड का थ्रूपुट और विलंब मापें।

## भूमिका और तैनाती के प्रकार के अनुसार अपग्रेड का रास्ता जाँचें

गैर-क्लस्टर सर्वर के लिए Microsoft इंस्टॉलेशन मीडिया से 2019 से सीधे 2022 या 2025 के इन-प्लेस अपग्रेड सूचीबद्ध करता है। [अपग्रेड तालिका](https://learn.microsoft.com/en-us/windows-server/get-started/install-upgrade-migrate) में भूमिका, संस्करण, इंस्टॉलेशन का प्रकार और भाषा जाँचें।

फ़ेलओवर क्लस्टर का रोलिंग OS अपग्रेड एक बार में एक संस्करण आगे बढ़ता है। क्रम 2019, 2022, फिर 2025 है। उपयुक्त प्रक्रिया के लिए [भूमिकाओं और सुविधाओं की तालिका](https://learn.microsoft.com/en-us/windows-server/get-started/upgrade-migrate-roles-features) देखें। रोलिंग अपग्रेड सिर्फ़ योग्य वर्कलोड पर करें, जैसे क्लस्टर वाला Hyper-V या Scale-Out File Server। Azure Local पर फ़ेलओवर क्लस्टर के लिए Lifecycle Manager का उपयोग करें।

भूमिका तालिका के अनुसार DNS Server, DHCP Server और Web Server (IIS) के लिए इन-प्लेस अपग्रेड और माइग्रेशन दोनों समर्थित हैं। भूमिका दूसरे होस्ट पर ले जानी हो तो माइग्रेशन चुनें।

Active Directory Domain Services के लिए Microsoft [नया डोमेन कंट्रोलर जोड़ने और पुराने की भूमिका हटाने](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/upgrade-domain-controllers) को प्राथमिकता देता है। Azure VM के लिए [Azure VM अपग्रेड प्रक्रिया](https://learn.microsoft.com/en-us/azure/virtual-machines/windows-in-place-upgrade) अपनाएँ और प्रबंधित डिस्क की शर्त देखें।

## निष्कर्ष

समर्थित वर्कलोड के लिए पहले 2025 का मूल्यांकन करें। संगतता की ज़रूरत होने पर 2022 चुनें। 2019 पर बने रहने के हर अपवाद की अंतिम तारीख तय करें। बदलाव की तारीख से पहले रास्ता जाँचें, रिस्टोर का परीक्षण करें और रोलबैक की शर्तें दर्ज करें।
