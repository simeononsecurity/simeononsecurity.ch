---
title: "Docker पर Honeygain कैसे चलाएँ"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Docker पर Honeygain चलाएँ। डिवाइस की सीमाएँ देखें, पंजीकरण की पुष्टि करें और साझाकरण बंद करें।"
tags: ["Honeygain", "Docker", "इंटरनेट साझाकरण", "घरेलू कनेक्शन का IP पता", "बैंडविड्थ"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "चित्र में एक व्यक्ति इंटरनेट राउटर को नोटों की गड्डी से जोड़ रहा है।"
coverCaption: ""
---

Honeygain आपका इंटरनेट कनेक्शन अपने ग्राहकों के साथ साझा करता है और पात्र ट्रैफ़िक के लिए आपके खाते में कमाई जमा करता है। कमाई आपके क्षेत्र की माँग पर निर्भर करती है। आधिकारिक Docker इमेज से एक कंटेनर शुरू करें, जाँचें कि Honeygain ने डिवाइस पंजीकृत किया है, और जब चाहें साझाकरण बंद करें। [Honeygain की कमाई क्यों बदलती है](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "honey-gain-इसटल-कर-अपन-इटरनट-सझ-करक-नषकरय-आय-कमए" "raspberry-pi-क-लए-वकलपक-नरदश" >}}

## समर्थित प्लेटफ़ॉर्म और डिवाइस की सीमाएँ

Honeygain की आधिकारिक इमेज Linux कंटेनर में चलती है। `latest` टैग में `linux/amd64`, `linux/386`, `linux/arm64` और `linux/arm/v7` सूचीबद्ध हैं। इमेज डाउनलोड करने से पहले अपने Docker होस्ट की आर्किटेक्चर जाँचें। Windows या macOS पर Linux कंटेनर के साथ Docker Desktop इस्तेमाल करें। Raspberry Pi पर बोर्ड और इंस्टॉल किए गए ऑपरेटिंग सिस्टम, दोनों की आर्किटेक्चर जाँचें। [आधिकारिक इमेज](https://hub.docker.com/r/honeygain/honeygain) · [इमेज के प्रकाशित टैग](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain **हर सार्वजनिक IP पते पर एक डिवाइस से सक्रिय साझाकरण** और **एक खाते से एक समय में अधिकतम 10 डिवाइस से साझाकरण** की अनुमति देता है। एक ही कनेक्शन इस्तेमाल करने वाले ऐप और कंटेनर पर यही सीमा मिलकर लागू होती है। Honeygain उसी कनेक्शन पर चलाएँ जिसे साझा करने की आपको अनुमति है। [Honeygain पर डिवाइस की सीमाएँ](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "honey-gain-खत-बनए" >}}

## Honeygain खाता बनाएँ

अगर आपका खाता नहीं है, तो एक बनाएँ। कंटेनर के लिए खाते का ईमेल पता और Honeygain का पासवर्ड ज़रूरी है। अगर आपने Google या Facebook से पंजीकरण किया है, तो पहले Honeygain की पासवर्ड रीसेट प्रक्रिया से पासवर्ड बनाएँ। [हमारे रेफ़रल लिंक से पंजीकरण करें](https://r.honeygain.me/HONEY9149D) · [Honeygain का पासवर्ड रीसेट करने के निर्देश](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Docker इंस्टॉल करें

Linux पर Docker Engine इंस्टॉल करें या समर्थित Windows या macOS होस्ट पर Docker Desktop इंस्टॉल करें। इमेज डाउनलोड करें और शर्तें स्वीकार करने से पहले उन्हें पढ़ें। [Docker इंस्टॉल करने के निर्देश](https://docs.docker.com/get-started/get-docker/) · [Docker पर Honeygain सेट अप करने का तरीका](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "docker-कटनर-इसटल-कर" "वडय-टयटरयल" >}}

## कंटेनर शुरू करें

अगर आप शर्तें स्वीकार करते हैं, तो नीचे दिए गए कोड को Bash में चलाएँ। `ACCOUNT_EMAIL` की जगह अपना ईमेल पता और `DEVICE_NAME` की जगह ऐसा नाम लिखें जो आपके खाते के किसी और डिवाइस का न हो। जहाँ टाइप किए गए अक्षर नहीं दिखते, वहाँ अपना Honeygain पासवर्ड डालें। इस उदाहरण में कंटेनर बैकग्राउंड में चलता है और अपने आप दोबारा शुरू नहीं होता।

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

छिपे हुए इनपुट में दिया गया पासवर्ड आपके टाइप किए हुए कमांड में सीधे नहीं लिखा जाता। Docker फिर भी ऐप्लिकेशन के आर्ग्युमेंट कंटेनर के कॉन्फ़िगरेशन में रखता है। Docker से इस कंटेनर की जाँच करने की अनुमति रखने वाले व्यक्ति को इन आर्ग्युमेंट तक पहुँच है। Honeygain के लिए अलग पासवर्ड और भरोसेमंद Docker होस्ट इस्तेमाल करें। साइन-इन की जानकारी या संवेदनशील जानकारी छिपाए बिना मिला जाँच आउटपुट स्क्रिप्ट, स्क्रीनशॉट और सहायता अनुरोध में शामिल न करें। [Docker में जाँच के दस्तावेज़](https://docs.docker.com/engine/cli/formatting/)

## डिवाइस पंजीकरण की पुष्टि करें

```bash
docker ps --filter 'name=^/honeygain$'
```

देखें कि स्थिति `Up` (चल रहा है) दिख रही है। Honeygain के डैशबोर्ड में साइन इन करें और डिवाइस की सूची में वही नाम खोजें जो आपने `DEVICE_NAME` के लिए दिया था। केवल Docker कंटेनर का चलना पंजीकरण की पुष्टि नहीं करता। अगर डिवाइस सूची में नहीं है, तो साइन-इन या नेटवर्क की गड़बड़ियों के लिए अपने होस्ट पर कंटेनर के लॉग देखें। अगर Honeygain `Network overused` (नेटवर्क उपयोग की सीमा पार) दिखाता है, तो फिर कोशिश करने से पहले उसी सार्वजनिक IP पते से साझा कर रहे दूसरे Honeygain डिवाइस को बंद करें। [Honeygain का डैशबोर्ड](https://dashboard.honeygain.com/) · [नेटवर्क उपयोग की सीमा वाली त्रुटि के लिए सहायता](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "नषकरष" >}}

## साझाकरण बंद करें

कंटेनर बंद करें और ऊपर दी गई स्थिति जाँच फिर से चलाएँ। चल रहे कंटेनरों की सूची में Honeygain की पंक्ति नहीं दिखनी चाहिए।

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

अगर आगे इस सेटअप की ज़रूरत नहीं है, तो सहेजा हुआ कॉन्फ़िगरेशन हटाने के लिए बंद कंटेनर को हटा दें। Honeygain निष्क्रिय डिवाइस को 14 दिन बाद डैशबोर्ड से हटा देता है। [Docker पर Honeygain का प्रबंधन](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [डिवाइस हटाने की नीति](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[इंटरनेट साझाकरण वाले ऐप्लिकेशन कैसे सुरक्षित करें](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
