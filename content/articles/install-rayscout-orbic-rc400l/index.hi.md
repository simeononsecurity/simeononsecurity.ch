---
title: "अनुमति प्राप्त USB एक्सेस के साथ Orbic RC400L पर RayScout इंस्टॉल करें"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "RayScout डेमो चलाएँ या अनुमति प्राप्त USB व्यवस्थापक एक्सेस वाले Orbic RC400L पर हब इंस्टॉल करें।"
genre: ["वायरलेस सुरक्षा", "गोपनीयता", "नेटवर्क निदान"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "इंस्टॉलेशन"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "USB से लैपटॉप से जुड़े एक छोटे हॉटस्पॉट का संपादकीय चित्र।"
coverCaption: ""
---

प्रोजेक्ट का ARMv7 हब Orbic RC400L पर कॉपी करके RayScout इंस्टॉल करें। **मौजूदा USB डिबगिंग सत्र में पहले से व्यवस्थापक एक्सेस होना चाहिए**। हब को अग्रभूमि में चलाएँ और USB के ज़रिए अग्रेषण से डैशबोर्ड खोलें। स्टॉक Orbic या पहले से व्यवस्थापक एक्सेस न रखने वाले डिवाइस पर नीचे दिए डेस्कटॉप डेमो से शुरुआत करें। इसमें नकली अवलोकनों वाला वही इंटरफ़ेस दिखेगा।

यह गाइड **v1.0.1** रिलीज़ के लिए है। डेस्कटॉप चलाने योग्य फ़ाइल अपने-अपने ऑपरेटिंग सिस्टम के इंस्टॉलर हैं। अलग `rayscout-linux-armv7` फ़ाइल यहाँ इस्तेमाल होने वाला हब बाइनरी है। इंस्टॉलर और टैग से चिह्नित README में मेनू विकल्प अलग हैं, और नेटवर्क स्थापना प्रोग्राम डिवाइस के विशेषाधिकार वाली पहुँच मार्ग पर निर्भर करता है। नीचे दी गई सीधे कॉपी करने की प्रक्रिया आपके मौजूदा USB सत्र का उपयोग करती है। इसे टैगयुक्त स्रोत से मिलाकर जाँचा गया। डिवाइस पर चलाकर जाँचना अभी बाकी है। [RayScout v1.0.1 रिलीज़](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## डिवाइस जाँचें और फ़ाइलें डाउनलोड करें

1. हार्डवेयर लेबल पढ़ें। काम करने वाले EFF Rayhunter के साथ **Orbic RC400L** उपयोग करें। देखने में मिलता-जुलता RC400LX या Rayhunter से समर्थित कोई दूसरा डिवाइस अपनी अलग अनुकूलता का प्रमाण माँगता है। [RayScout हार्डवेयर आवश्यकताएँ](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Rayhunter की ज़रूरी रिकॉर्डिंग निर्यात करके हॉटस्पॉट से अलग सुरक्षित रखें। डिवाइस चार्ज करें और डेटा भेजने वाली USB केबल से Android Debug Bridge (ADB) वाले कंप्यूटर से जोड़ें। [EFF रिकॉर्डिंग नियंत्रण](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Android Debug Bridge दस्तावेज़](https://developer.android.com/tools/adb)
3. टैग वाले संस्करण से `rayscout-linux-armv7` और [उसी टैग का `rules.json`](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json) डाउनलोड करें। macOS पर `shasum -a 256 rayscout-linux-armv7`, Linux पर `sha256sum rayscout-linux-armv7`, या PowerShell में `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` चलाकर बाइनरी का SHA-256 निकालें। [GitHub v1.0.1 रिलीज़ की जानकारी](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1) में ARMv7 फ़ाइल के `digest` से पूरा मान मिलाएँ। मेल होने पर डाउनलोड प्रकाशित फ़ाइल से मेल खाता है।

## USB से हब कॉपी करें और शुरू करें

कंप्यूटर पर USB सत्र जाँचें। इस प्रक्रिया के लिए केवल Orbic जोड़ें। ADB अपेक्षित डिवाइस को `device` दिखाए और मौजूदा shell `uid=0` बताए, तभी आगे बढ़ें। ADB `unauthorized` बताए या shell कोई दूसरा user ID लौटाए, तो फ़ाइलें कॉपी करने से पहले रुकें। [ADB डिवाइस और शेल की जानकारी](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

डाउनलोड की गई दोनों फ़ाइलों वाले फ़ोल्डर में अगली सामग्री को `config.json` नाम से सहेजें। दोनों सुनने वाले पोर्ट डिवाइस के लूपबैक इंटरफ़ेस से जुड़े हैं। यह उदाहरण अलग डेटा रखने की निर्देशिका का उपयोग करता है और डैशबोर्ड जाँचने तक GPS अग्रेषण बंद रखता है।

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

नई अस्थायी निर्देशिका बनाएँ। ये चरण बाइनरी की अलग copy इंस्टॉल करते हैं और शुरू करने तथा फ़ायरवॉल सेटिंग को नहीं बदलते। [RayScout कॉन्फ़िगरेशन कोड](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

ADB **Staging directory created** दिखाए, तभी आगे बढ़ें। नीचे दिए commands क्रम से चलाएँ और कोई स्थानांतरण या अनुमति में बदलाव विफल हो तो रुकें।

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Orbic की कमांड लाइन में हब को अग्रभूमि में शुरू करें।

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

वह टर्मिनल खुला रखें। दूसरे टर्मिनल में कंप्यूटर तक पोर्ट अग्रेषण सेट करें। `--no-rebind` ADB को computer port का मौजूदा forward बदलने से रोकता है। [ADB कमांड संदर्भ](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

पोर्ट अग्रेषण सफल होने के बाद जुड़े कंप्यूटर पर **`http://127.0.0.1:8090`** खोलें। ADB विरोध बताए, तो रुककर मौजूदा पोर्ट व्यवस्था जाँचें। पुष्टि करें कि डैशबोर्ड लोड होता है और Rayhunter की स्थिति दिखाता है। इसकी तुलना हॉटस्पॉट के Wi-Fi पर Rayhunter डैशबोर्ड से करें। आपके पहुँच बिंदु का नया अवलोकन डेटा संग्रह मार्ग की जाँच करता है। संग्रहकों को अद्यतन होने दें और समस्या का निदान करने के लिए अग्रभूमि लॉग देखें।

काम पूरा होने पर RayScout चल रहे टर्मिनल में **Ctrl+C** दबाएँ। ऊपर बनाया पोर्ट अग्रेषण हटाने के लिए `adb forward --remove tcp:8090` चलाएँ। तैयार की गई फ़ाइलें और कोई सहेजा हुआ सत्र `/data/rayscout-local` में रहेगा। इस प्रक्रिया में डिवाइस फिर से चालू होने के बाद हब को हाथ से शुरू करना पड़ता है। Wi-Fi से पहुँच के लिए बनी स्थापना डिफ़ॉल्ट रूप से **`http://192.168.1.1:8090`** उपयोग करती है। यह USB विन्यास कंप्यूटर के अग्रेषित पते का उपयोग करता है। [RayScout आरंभ करने का कोड](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [RayScout डैशबोर्ड दस्तावेज़](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Orbic के बिना डैशबोर्ड आज़माएँ

macOS या Linux पर समर्थित Go औज़ार श्रृंखला इंस्टॉल करें। मॉड्यूल को कम-से-कम Go 1.22 चाहिए। v1.0.1 स्रोत नए फ़ोल्डर में डाउनलोड करके खोलें, `orbic-hub` में जाएँ और हब चलाने योग्य फ़ाइल बनाएँ। अलग विन्यास उपयोग करें, ताकि डेमो HTTP, GPS डेटा इनपुट और सत्र की फ़ाइलें स्थानीय रखे। [Go इंस्टॉल करें](https://go.dev/doc/install) · [RayScout मॉड्यूल](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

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

**`http://127.0.0.1:8090`** खोलें और अनुकरण किए गए अवलोकन आने दें। Apple Silicon Mac पर डेस्कटॉप परीक्षण ने डेमो डैशबोर्ड और नमूना अवलोकन की पुष्टि की। Tagged v1.0.1 स्रोत internally `1.0.0` बताता है, इसलिए डाउनलोड को टैग या प्रकाशित हैश से पहचानें। Demo रोकने के लिए **Ctrl+C** दबाएँ। [RayScout डेमो शुरू करने का तरीका](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## सही हार्डवेयर से शुरुआत करें

STS Collective [फर्मवेयर चुनने की सुविधा वाले तैयार Orbic उपकरण](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition) देता है। सूची में DagShell हो तो RayScout खोजें। खुद हब स्थापित करने की योजना है, तो ऑर्डर से पहले RC400L का उपकरण लेबल और मौजूदा USB प्रशासनिक पहुँच की पुष्टि करें। पात्र वस्तुओं पर 20% तक छूट के लिए **SIMEONONSECURITY** उपयोग करें।

सेंसर या निर्यात जोड़ने से पहले [RayScout, Rayhunter में क्या जोड़ता है](/articles/rayscout-orbic-rc400l-rf-monitoring/) पढ़ें। तीनों सेवाएँ जाँचने के लिए [Orbic गोपनीयता प्रयोगशाला मार्गदर्शिका](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) उपयोग करें, या रिकॉर्डिंग और डिवाइस की जाँच के लिए [Rayhunter समस्या निवारण मार्गदर्शिका](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) पढ़ें।
