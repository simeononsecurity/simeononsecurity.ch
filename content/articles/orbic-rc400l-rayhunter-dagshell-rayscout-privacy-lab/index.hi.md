---
title: "Rayhunter, DagShell और RayScout के साथ Orbic RC400L गोपनीयता लैब"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Orbic RC400L पर गोपनीयता लैब तैयार करें और Rayhunter, DagShell तथा RayScout के स्थानीय डैशबोर्ड जाँचें।"
genre: ["वायरलेस सुरक्षा", "गोपनीयता", "नेटवर्क निदान"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "गोपनीयता लैब"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "तीन अलग डैशबोर्ड पैनलों के बीच एक छोटे हॉटस्पॉट का संपादकीय चित्र।"
coverCaption: ""
---

Orbic RC400L जेब में आने वाले LTE हॉटस्पॉट में तीन काम जोड़ता है। **EFF Rayhunter** असामान्य सेलुलर सिग्नलिंग को चिह्नित करता है। **DagShell** हॉटस्पॉट के इंटरफ़ेस, रूट और कनेक्शन की स्थिति दिखाता है। **RayScout** Wi-Fi और सेवा देने वाले सेल के अवलोकन जोड़ता है और Rayhunter अलर्ट का सार देता है। निजी पेनिट्रेशन-टेस्ट बेंच पर ये तीनों दृश्य आपके उपकरणों का रिकॉर्ड रखने और निष्कर्ष का स्रोत समझने में मदद करते हैं।

तैयार यूनिट या पहले से अधिकृत पहुँच से शुरू करें। एक समय में एक सेवा जाँचें और रीबूट के बाद काम करने वाली चीज़ें दर्ज करें। RayScout का अनुरक्षक Rayhunter और वैकल्पिक DagShell के साथ-साथ चलाने की विधि बताता है। यहाँ वर्णित तीनों टूल का सेटअप परियोजनाओं के दस्तावेज़ों और स्रोत कोड से मिलाकर जाँचा गया है। एक ही यूनिट पर प्रदर्शन और स्थिरता के लिए हार्डवेयर परीक्षण अभी आवश्यक है। [RayScout v1.0.1 दस्तावेज़](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## तीन टूल और तीन स्थानीय डैशबोर्ड

Orbic के निजी Wi-Fi से जुड़ें और स्कीम तथा पोर्ट सहित पूरा पता दर्ज करें। नीचे दिए पते हॉटस्पॉट के डिफ़ॉल्ट गेटवे और हर सेवा के डिफ़ॉल्ट लिसनर पोर्ट पर आधारित हैं।

| टूल | डैशबोर्ड | उपयोग |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | सेलुलर रिकॉर्डिंग शुरू या देखें, ह्यूरिस्टिक्स जाँचें और कैप्चर डाउनलोड करें। |
| DagShell | `https://192.168.1.1:8443/` | अपटाइम, हॉटस्पॉट इंटरफ़ेस, रूट और सक्रिय कनेक्शन जाँचें। |
| RayScout | `http://192.168.1.1:8090` | Wi-Fi और सेवा देने वाले सेल के अवलोकन, Rayhunter की स्थिति देखें और स्थानीय सत्र निर्यात करें। |

Rayhunter और RayScout HTTP के माध्यम से डैशबोर्ड देते हैं। DagShell स्थानीय प्रमाणपत्र के साथ HTTPS का उपयोग करता है। ब्राउज़र की चेतावनी बताती है कि प्रमाणपत्र पर भरोसा स्थापित नहीं हुआ। डैशबोर्ड पर भरोसा करने से पहले डिवाइस तैयारी रिकॉर्ड में प्रमाणपत्र या हस्ताक्षर करने वाले प्रमाणन प्राधिकरण की जाँच करें। प्रशासनिक इंटरफ़ेस निजी प्रबंधन लिंक पर रखें। [EFF वेब UI दस्तावेज़](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [DagShell डैशबोर्ड पहुँच](https://github.com/dagnazty/DagShell#accessing) · [RayScout डैशबोर्ड पहुँच](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## एक समय में एक सेवा शुरू करें

1. **Rayhunter से शुरू करें।** देखें कि हार्डवेयर लेबल पर RC400L लिखा है। सेलुलर निगरानी के लिए संगत SIM डालें। EFF के अनुसार Rayhunter के लिए भुगतान वाला सेवा प्लान आवश्यक नहीं है। हॉटस्पॉट से सामान्य इंटरनेट उपयोग पर कैरियर की अलग शर्तें लागू होती हैं। Rayhunter खोलें और उचित समयचिह्न वाली रिकॉर्डिंग देखें। एक छोटा आधारभूत कैप्चर सहेजें। [EFF Rayhunter FAQ](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Verizon Orbic सहायता](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **तैयार या पहले से प्रबंधित यूनिट पर DagShell जाँचें।** HTTPS डैशबोर्ड खोलें, अपटाइम देखें और IP तथा रूटिंग दृश्य की तुलना बेंच की ज्ञात व्यवस्था से करें। स्थापित बिल्ड और प्रमाणपत्र के लिए तैयारी नोट देखें। अभ्यास को केवल-पठन निदान तक सीमित रखें। [DagShell परियोजना दस्तावेज़](https://dagnazty.github.io/DagShell/) · [DagShell और Rayhunter गाइड](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#एक-दसर-क-परक-कषमतए)
3. **मौजूदा अधिकृत USB प्रशासनिक पहुँच से RayScout जोड़ें।** ARMv7 हब और केवल-USB डैशबोर्ड के लिए [RayScout इंस्टॉलेशन गाइड](/articles/install-rayscout-orbic-rc400l/) का उपयोग करें। यह व्यवस्था जुड़े कंप्यूटर पर `http://127.0.0.1:8090` से खुलती है। Wi-Fi से जुड़ी सामान्य RayScout सेवा तालिका वाला पता उपयोग करती है। Bluetooth सेंसर या GPS स्रोत जोड़ने से पहले [RayScout परिचय](/articles/rayscout-orbic-rc400l-rf-monitoring/) पढ़ें।
4. **रीबूट करके जाँच दोहराएँ।** मूल प्रशासनिक पृष्ठ, Rayhunter रिकॉर्डिंग और DagShell स्थिति देखें। केवल-USB गाइड इस्तेमाल की हो तो RayScout को हाथ से फिर शुरू करें। डैशबोर्ड खुलना केवल वेब सेवा की प्रतिक्रिया साबित करता है। नई रिकॉर्डिंग का समय, अद्यतन नेटवर्क स्थिति और ताज़ा अवलोकन तीन डेटा मार्गों की जाँच करते हैं।

**इंस्टॉलेशन का दायरा स्पष्ट रखें।** परियोजनाओं की दस्तावेज़ित कार्यविधियाँ Orbic तक विशेषाधिकारयुक्त पहुँच का उपयोग करती हैं। Rayhunter और DagShell के साथ पहले से कॉन्फ़िगर यूनिट पहले दो डैशबोर्ड के लिए आधार देती है। RayScout की USB प्रक्रिया मानती है कि प्रशासनिक USB पहुँच पहले से उपलब्ध है। अगर यूनिट में यह पहुँच नहीं है, तो सिम्युलेटेड डेमो से शुरू करें।

## कम भार में सेवाएँ जाँचें

अपना एक्सेस पॉइंट और ज्ञात नेटवर्क व्यवस्था उपयोग करें। RayScout में उस एक्सेस पॉइंट का नया अवलोकन खोजें। DagShell में हॉटस्पॉट का रूट और स्थिति देखें। Rayhunter में सक्रिय रिकॉर्डिंग का समय और नाम वाले ह्यूरिस्टिक अलर्ट दर्ज करें। जाँच के दौरान सेटिंग बदले बिना परिणामों की तुलना ज्ञात व्यवस्था से करें।

**अलग-अलग पोर्ट रेडियो को अलग नहीं करते।** RayScout मॉडेम के AT इंटरफ़ेस पर पूछताछ करता है और Rayhunter के स्थानीय HTTP इंटरफ़ेस से डेटा पढ़ता है। कुछ मॉडेम इंटरफ़ेस DagShell से साझा होते हैं। परिणाम रुकें या असंगत हों, तो अतिरिक्त मॉडेम पूछताछ रोकें और Rayhunter को अकेले फिर जाँचें। हर बदलाव के बाद तुलना करें और संस्करण तथा लक्षण लिखें। [RayScout सेलुलर कलेक्टर](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [DagShell डिवाइस कॉन्फ़िगरेशन](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

तीनों डैशबोर्ड बंद हों, तो `http://192.168.1.1` पर Orbic का मूल प्रशासनिक पृष्ठ फिर खोलें और Wi-Fi कनेक्शन तथा गेटवे जाँचें। केवल एक डैशबोर्ड विफल हो, तो स्कीम और पोर्ट जाँचें, फिर देखें कि सेवा चल रही है या नहीं। [Verizon की मूल प्रशासनिक हिदायतें](https://www.verizon.com/support/knowledge-base-232789/)

हॉटस्पॉट की पहचान के लिए [Rayhunter डिवाइस संगतता FAQ](/articles/how-to-flash-rayhunter-devices-complete-guide/#डवइस-और-सगतत-स-जड-सवल), रिकॉर्डिंग विफलताओं के लिए [Rayhunter समस्या निवारण गाइड](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) और निष्कर्ष समझने के लिए [Rayhunter सुरक्षा विश्लेषण गाइड](/articles/rayhunter-security-analysis-best-practices-2026/) देखें। अलर्ट जाँच का संकेत है। शांत परिणाम निगरानी न होने का प्रमाण नहीं है। [शुरुआती तैनाती से EFF के निष्कर्ष](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## ज़रूरत पड़ने पर तैयार आधार यूनिट मँगाएँ

STS Collective Orbic मँगाने के तीन उपयोगी विकल्प देता है। DagShell विकल्प उपलब्ध हो तो RayScout चुनें और ऑर्डर से पहले फ़र्मवेयर, हार्डवेयर लेबल तथा साथ मिलने वाली सामग्री की पुष्टि करें। पात्र उत्पादों पर 20% तक छूट के लिए **SIMEONONSECURITY** इस्तेमाल करें।

- [Rayhunter और DagShell के साथ तैयार Orbic RC400L](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [स्थिति और फ़र्मवेयर चुनने के विकल्प वाला Orbic](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [फ़र्मवेयर विकल्पों वाला खुला-बॉक्स Orbic RC400L](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

पहले जिस प्रश्न का उत्तर चाहिए, उसके आधार पर आधार व्यवस्था बनाएँ। सेलुलर सिग्नलिंग के लिए Rayhunter, हॉटस्पॉट कॉन्फ़िगरेशन देखने के लिए DagShell और आसपास के वायरलेस नेटवर्क देखने के लिए RayScout उपयोग करें। रिकॉर्डिंग और स्थान डेटा की सामग्री जाँचने तक उन्हें स्थानीय रखें।
