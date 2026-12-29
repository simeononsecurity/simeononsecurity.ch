---
title: "कुशल और सुरक्षित Docker कंटेनर बनाना"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "Docker से nginx कंटेनर बनाएँ और जाँचें। स्थानीय पोर्ट प्रकाशित करें, HTTP जाँचें और परीक्षण के संसाधन हटाएँ।"
tags: ["Docker", "कंटेनर", "कंटेनरीकरण", "DevOps", "डिप्लॉयमेंट", "पोर्टेबिलिटी", "दक्षता", "सुरक्षा", "सर्वोत्तम तरीके", "Dockerfile", "बेस इमेज", "एनवायरनमेंट वेरिएबल", "वॉल्यूम माउंट", "रूट उपयोगकर्ता", "अप-टू-डेट इमेज", "सॉफ़्टवेयर विकास", "कंटेनर इमेज", "Docker Hub", "कंटेनर ऑर्केस्ट्रेशन", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "Docker लोगो वाला एक सुरक्षित और सुव्यवस्थित कंटेनर दिखाती 3D एनिमेटेड छवि, जिसके चारों ओर सॉफ़्टवेयर इंजीनियरिंग और DevOps से जुड़े विभिन्न उपकरण और सामग्री हैं।"
coverCaption: ""
---

**Docker कंटेनर कैसे बनाएँ**

Docker एक शक्तिशाली टूल है, जिसका उपयोग पोर्टेबल और आसानी से डिप्लॉय होने वाले एप्लिकेशन बनाने के लिए किया जा सकता है। इस मार्गदर्शिका में हम Docker कंटेनर बनाने और बिल्ड करने के मूल चरण बताएँगे। हम कुछ सर्वोत्तम तरीके और सुझाव भी देंगे, ताकि आपके Docker कंटेनर कुशल, सुरक्षित और उपयोग में आसान रहें।

## Docker को समझना

Docker कंटेनर बनाना शुरू करने से पहले यह समझना ज़रूरी है कि Docker क्या है और यह कैसे काम करता है।

Docker इमेज में संगत ऑपरेटिंग सिस्टम और प्रोसेसर आर्किटेक्चर के लिए कोड और निर्भरताएँ होती हैं। कंटेनर इमेज से चलता है। Linux कंटेनर एक Linux कर्नेल साझा करते हैं। चलाने से पहले माउंट और अनुमतियाँ जाँचें।

कंटेनर हल्के होते हैं और आसानी से डिप्लॉय किए जा सकते हैं, इसलिए एप्लिकेशन बनाने और डिप्लॉय करने के लिए लोकप्रिय हैं। Docker के साथ आप एक सरल कमांड-लाइन इंटरफ़ेस से कंटेनर बना, प्रबंधित और चला सकते हैं।

## Docker इमेज बनाना

Docker इमेज बनाने के मूल चरण ये हैं:

1. **Dockerfile बनाएँ**
2. **इमेज बनाएँ**
3. **कंटेनर चलाएँ**

स्थानीय Docker Engine 28 या नया, या Linux कंटेनर मोड में मौजूदा Docker Desktop इस्तेमाल करें। Windows पर Docker इंटीग्रेशन वाला WSL टर्मिनल लें। इंटरनेट, Bash या Zsh और curl चाहिए।

### चरण 1: Dockerfile बनाएँ

देखें कि Docker क्लाइंट और सर्वर दोनों दिखाता है। खाली डायरेक्टरी बनाएँ। नाम पहले से है तो दूसरा नाम चुनें। उसी डायरेक्टरी में पेज को `index.html` और बिल्ड निर्देशों को `Dockerfile` नाम से सहेजें।

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="hi">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>nginx परीक्षण चल रहा है।</p>
</html>
```

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

आइए इस Dockerfile को समझें:

- `FROM ubuntu:24.04`.
- `RUN` पैकेज सूची अपडेट करता है और nginx वेब सर्वर इंस्टॉल करता है।
- `COPY index.html /var/www/html/` index.html फ़ाइल को कंटेनर की वेब रूट डायरेक्टरी में कॉपी करता है।
- `EXPOSE 80`. यह निर्देश कंटेनर के पोर्ट 80 को दर्ज करता है। यह होस्ट पर पोर्ट प्रकाशित नहीं करता। [Dockerfile संदर्भ](https://docs.docker.com/reference/dockerfile/#expose) देखें।
- `CMD ["nginx", "-g", "daemon off;"]` nginx सर्वर शुरू करता है और उसे फ़ोरग्राउंड में चलाता है।

### चरण 2: इमेज बनाएँ

दोनों फ़ाइलों वाली डायरेक्टरी से बिल्ड करें। बिंदु मौजूदा डायरेक्टरी चुनता है, `-t` इमेज को नाम देता है और `--pull` मौजूदा बेस इमेज की जाँच करता है।

```bash
docker build --pull -t sos-nginx-lab:local .
```

### चरण 3: चलाएँ, जाँचें और हटाएँ

कंटेनर चलाएँ और HTTP अनुरोध भेजें। `--pull=never` के लिए स्थानीय इमेज चाहिए। HTTP 200 और सहेजा हुआ पेज मिलने चाहिए। डिफ़ॉल्ट नेटवर्क में पोर्ट IPv4 लूपबैक पर प्रकाशित होता है। पुराने संस्करणों के लिए [Docker पोर्ट प्रकाशन का संदर्भ](https://docs.docker.com/engine/network/port-publishing/) देखें।

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

पोर्ट 8080 व्यस्त हो तो होस्ट का कोई खाली पोर्ट चुनें और URL बदलें। पेज न खुले तो `docker logs sos-nginx-lab` देखें। जाँच के बाद कंटेनर रोकें और कंटेनर व परीक्षण इमेज हटाएँ।

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## सर्वोत्तम तरीके

अब आप Docker कंटेनर बनाना जानते हैं। उन्हें कुशल, सुरक्षित और उपयोग में आसान रखने के लिए कुछ सर्वोत्तम तरीके देखते हैं।

### छोटी बेस इमेज का उपयोग करें

Docker कंटेनर छोटे रखने और तेज़ी से डिप्लॉय करने के लिए ऐसी छोटी बेस इमेज उपयोग करना बेहतर है जिसमें केवल आपके एप्लिकेशन की निर्भरताएँ हों। Ubuntu या CentOS जैसे पूरे ऑपरेटिंग सिस्टम की जगह Alpine Linux या BusyBox जैसी छोटी इमेज उपयोग की जा सकती है।

### लेयर कम करें

कैश में पड़ा पुराना इंडेक्स इस्तेमाल होने से बचाने के लिए एक ही RUN निर्देश में पैकेज इंडेक्स अपडेट करें और पैकेज इंस्टॉल करें।

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
के बजाय
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### एनवायरनमेंट वेरिएबल का उपयोग करें

ऐप के पोर्ट जैसी गैर-गोपनीय सेटिंग के लिए एनवायरनमेंट वेरिएबल इस्तेमाल करें। तीनों Node.js उदाहरण Yarn Classic लॉकफ़ाइल और स्टार्ट स्क्रिप्ट मानते हैं।

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# कार्यशील डायरेक्टरी सेट करें
WORKDIR /app

# package.json और yarn.lock को कंटेनर में कॉपी करें
COPY package.json yarn.lock ./

# निर्भरताएँ इंस्टॉल करें
RUN yarn install --frozen-lockfile

# एप्लिकेशन कोड को कंटेनर में कॉपी करें
COPY . .

# एप्लिकेशन पोर्ट उपलब्ध कराएँ
ENV PORT=3000
EXPOSE 3000

# एप्लिकेशन शुरू करें
CMD ["yarn", "start"]
```

### वॉल्यूम माउंट का उपयोग करें

वॉल्यूम माउंट से होस्ट सिस्टम और Docker कंटेनर के बीच डेटा साझा किया जा सकता है। इससे डेटा प्रबंधित करना आसान होता है और Docker कंटेनर का आकार घटता है। उदाहरण के लिए, होस्ट सिस्टम और कंटेनर के बीच डेटाबेस फ़ाइल साझा करने के लिए वॉल्यूम माउंट किया जा सकता है।

उदाहरण:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# कार्यशील डायरेक्टरी सेट करें
WORKDIR /app

# package.json और yarn.lock फ़ाइलों को कंटेनर में कॉपी करें
COPY package.json yarn.lock ./

# निर्भरताएँ इंस्टॉल करें
RUN yarn install --frozen-lockfile

# एप्लिकेशन का बाकी कोड कंटेनर में कॉपी करें
COPY . .

# एप्लिकेशन पोर्ट उपलब्ध कराएँ
ENV PORT=3000
EXPOSE 3000

# एप्लिकेशन शुरू करें
CMD ["yarn", "start"]

# एप्लिकेशन डेटा के लिए वॉल्यूम माउंट करें
VOLUME ["/app/data"]
```

### रूट के रूप में चलाने से बचें

इमेज में उपयुक्त गैर-रूट खाता न हो तो उसे बनाएँ और USER से चुनें। nginx परीक्षण पैकेज की डिफ़ॉल्ट सेटिंग इस्तेमाल करता है। परीक्षण के बाहर ऐप गैर-रूट खाते से चलाएँ।

```Dockerfile
FROM node:22-bookworm

# कंटेनर चलाने के लिए नया उपयोगकर्ता बनाएँ
RUN useradd --user-group --create-home --shell /bin/false app

# कार्यशील डायरेक्टरी को app उपयोगकर्ता की होम डायरेक्टरी पर बदलें
WORKDIR /home/app

# app उपयोगकर्ता के रूप में निर्भरताएँ इंस्टॉल करें
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# app उपयोगकर्ता के रूप में एप्लिकेशन कोड कॉपी करें
COPY --chown=app:app . .

# पोर्ट उपलब्ध कराएँ
ENV PORT=3000
EXPOSE 3000

# app उपयोगकर्ता के रूप में एप्लिकेशन शुरू करें
CMD ["yarn", "start"]
```

### इमेज को अप-टू-डेट रखें

समर्थित बेस और मौजूदा पैकेज इंडेक्स के साथ दोबारा बिल्ड करें। नई इमेज जाँचकर पुराना कंटेनर बदलें। बेस अपडेट करने से चलता हुआ कंटेनर अपडेट नहीं होता। ऐप की निर्भरताएँ अलग से जाँचें।

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## आगे पढ़ें
### Docker दस्तावेज़
[Docker](https://www.docker.com/) कंटेनर में एप्लिकेशन बनाने, भेजने और चलाने का ओपन-सोर्स प्लेटफ़ॉर्म है। Docker दस्तावेज़ वेबसाइट में विभिन्न ऑपरेटिंग सिस्टम और उपयोग के मामलों के लिए Docker इंस्टॉल, कॉन्फ़िगर और उपयोग करने की विस्तृत जानकारी है। इसमें Docker API, Docker CLI कमांड और समस्या निवारण सुझाव भी शामिल हैं।

Docker दस्तावेज़ के कुछ उपयोगी अनुभाग:

- [Docker के साथ शुरुआत करें](https://docs.docker.com/get-started/)
- [Docker CLI संदर्भ](https://docs.docker.com/engine/reference/commandline/cli/)
- [Docker API संदर्भ](https://docs.docker.com/engine/api/v1.41/)
- [Docker Compose संदर्भ](https://docs.docker.com/compose/compose-file/)
- [Dockerfile संदर्भ](https://docs.docker.com/engine/reference/builder/)

Docker का उपयोग सीखने और आने वाली समस्याओं के समाधान के लिए Docker दस्तावेज़ एक उपयोगी संसाधन है।

### Docker Hub

[Docker Hub](https://hub.docker.com/) क्लाउड-आधारित रिपॉज़िटरी है, जहाँ Docker इमेज संग्रहीत, साझा और प्रबंधित की जा सकती हैं। इसमें सार्वजनिक और निजी रिपॉज़िटरी के साथ स्वचालित बिल्ड और वर्कफ़्लो भी हैं। आप अपनी Docker इमेज संग्रहीत करने के साथ-साथ लोकप्रिय सॉफ़्टवेयर एप्लिकेशन और टूल के पहले से बने इमेज भी खोज सकते हैं।

Docker Hub की कुछ उपयोगी सुविधाएँ:

- [Docker इमेज खोजें](https://hub.docker.com/search?type=image)
- [रिपॉज़िटरी में इमेज संग्रहीत और प्रबंधित करें](https://hub.docker.com/repositories)
- Docker Hub की अपने-आप बिल्ड करने वाली सुविधा अप्रचलित है और 1 अप्रैल 2027 को बंद होगी। समर्थित बिल्ड प्रक्रिया के लिए [स्थानांतरण मार्गदर्शिका](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) देखें।

Docker के साथ काम करने के लिए Docker Hub एक ज़रूरी टूल है। इमेज प्रबंधित और साझा करते समय यह आपका बहुत समय और मेहनत बचा सकता है।

## निष्कर्ष

Docker एक शक्तिशाली टूल है, जो एप्लिकेशन को अधिक पोर्टेबल, कुशल और आसानी से डिप्लॉय करने योग्य बना सकता है। इन सर्वोत्तम तरीकों और सुझावों का पालन करके आप सुरक्षित, उपयोग में आसान और तेज़ी से डिप्लॉय होने वाले Docker कंटेनर बना सकते हैं। चाहे आप नया एप्लिकेशन बना रहे हों या किसी मौजूदा एप्लिकेशन को Docker में माइग्रेट कर रहे हों, ये चरण Docker कंटेनर बनाना शुरू करने में आपकी मदद करेंगे।
