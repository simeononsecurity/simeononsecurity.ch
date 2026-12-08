---
title: "कई GPU के साथ कुशल Spacemesh माइनिंग"
date: 2023-08-18
lastmod: 2026-12-08
toc: true
draft: false
description: "पर्यावरण-अनुकूल PoST एल्गोरिदम के साथ कई GPU का उपयोग करके अपनी Spacemesh माइनिंग को अनुकूलित करना और इनाम बढ़ाना सीखें।"
genre: ["क्रिप्टोकरेंसी", "ब्लॉकचेन", "माइनिंग", "प्रौद्योगिकी", "विकेंद्रीकृत", "GPU माइनिंग", "स्थान-समय का प्रमाण", "पर्यावरण-अनुकूल", "क्रिप्टो सुझाव", "डिजिटल संपत्ति"]
tags: ["Spacemesh", "माइनिंग", "GPU", "स्थान-समय का प्रमाण", "क्रिप्टोकरेंसी", "ब्लॉकचेन", "पर्यावरण-अनुकूल", "विकेंद्रीकृत", "PoST एल्गोरिदम", "माइनिंग गाइड", "क्रिप्टो सुझाव", "इनाम", "अनुकूलन", "ऊर्जा-कुशल", "GPU माइनिंग", "डिजिटल संपत्ति", "प्रौद्योगिकी", "विकेंद्रीकरण", "स्थान का प्रमाण", "स्थान-समय माइनिंग", "माइनिंग दक्षता अधिकतम करना", "पर्यावरण-अनुकूल क्रिप्टोकरेंसी", "Spacemesh नेटवर्क", "GPU माइनिंग सेटअप", "कई GPU के साथ माइनिंग", "विकेंद्रीकृत ब्लॉकचेन माइनिंग", "क्रिप्टो माइनिंग सुझाव", "कुशल GPU माइनिंग", "स्थान-समय का प्रमाण एल्गोरिदम", "क्रिप्टोकरेंसी इनाम"]
cover: "/img/cover/spacemesh-mining-gpus.webp"
coverAlt: "कार्टून शैली का एक चित्र जिसमें कई GPU मिलकर Spacemesh माइन करते हुए दिखाए गए हैं।"
coverCaption: "समझदारी से माइन करें, अधिक हरा-भरा माइन करें!"
ref: ["/other/spacemesh-mining-eco-friendly-decentralized-rewards"]
---

## परिचय

Spacemesh एक अभूतपूर्व क्रिप्टोकरेंसी प्लेटफ़ॉर्म है जो माइनिंग के लिए "स्थान-समय का प्रमाण" (PoST) नामक ऊर्जा-कुशल सहमति एल्गोरिदम का उपयोग करता है और Bitcoin जैसी पारंपरिक कार्य के प्रमाण (PoW) क्रिप्टोकरेंसी का पर्यावरण-अनुकूल विकल्प प्रस्तुत करता है। यदि आपके पास कई GPU हैं और आपको Spacemesh माइनिंग में रुचि है, तो यह विस्तृत गाइड शक्तिशाली postcli एप्लिकेशन का उपयोग करके अपनी माइनिंग क्षमता अधिकतम करने की प्रक्रिया में आपका मार्गदर्शन करेगा।

{{< youtube id="_-OLJi3-038" >}}

## SpaceMesh माइनिंग के चरण और उनकी आवश्यकताएँ

### SpaceMesh का पहला माइनिंग चरण: स्टोरेज की प्लॉटिंग

*Spacemesh माइनिंग की यात्रा स्टोरेज की प्लॉटिंग से शुरू होती है, जो एक महत्वपूर्ण पहला कदम है।*

- *आवश्यकताएँ:* अनुकूल प्लॉटिंग के लिए एक **उच्च-प्रदर्शन GPU** आवश्यक है, और GTX 4090 सबसे तेज़ विकल्प है। **ध्यान दें** कि **1TB प्लॉट करने में आमतौर पर लगभग 2 दिन** लगते हैं। कई GPU से प्लॉटिंग मूल रूप से समर्थित नहीं है, लेकिन समुदाय की नवीन स्क्रिप्ट ने यह क्षमता सक्षम कर दी है।

### SpaceMesh का दूसरा माइनिंग चरण: मौजूदा स्टोरेज में प्रमाण खोजना

*हर 14 दिन में स्मेशरों को मौजूदा स्टोरेज के भीतर प्रमाण खोजने का अवसर मिलता है, ऐसी प्रक्रिया जिसके लिए हार्डवेयर के विशिष्ट पहलुओं पर सूक्ष्म ध्यान आवश्यक है।*

- *प्रक्रिया का अवलोकन:* डिस्क पढ़ी जाती है, और आगामी अवधि में भागीदारी तथा बाद के इनामों के लिए योग्य होने हेतु CPU को स्टोरेज के भीतर प्रमाण खोजना होता है। महत्वपूर्ण कारकों में **CPU आवंटन** और **डिस्क पढ़ने की गति** शामिल हैं।

- *इष्टतम हार्डवेयर:* हाल के **Ryzen कोर** का उपयोग इस प्रक्रिया को कुशलता से संभालने देता है और एक घंटे के भीतर न्यूनतम **256GB** प्रमाण प्राप्त होता है। पूरी अवधि प्रति CPU कोर 12 x 256GB की अनुमति देती है। यह सुनिश्चित करना महत्वपूर्ण है कि आपके सिस्टम में पर्याप्त **लिखने की गति** हो।

- *प्रदर्शन की अपेक्षाएँ:* 8-कोर Ryzen सिस्टम में सहज माइनिंग अनुभव के लिए **12 घंटे में 12TB** जमा करने की क्षमता की अपेक्षा करें।


## पूर्वापेक्षाएँ

माइनिंग प्रक्रिया में उतरने से पहले सुनिश्चित करें कि आपके पास निम्नलिखित पूर्वापेक्षाएँ मौजूद हैं:

1. **कई GPU:** सुनिश्चित करें कि आपके पास Spacemesh माइनिंग को प्रभावी ढंग से संभालने में सक्षम कम से कम दो GPU हैं। आदर्श रूप में आपके द्वारा उपयोग किए जाने वाले सभी GPU एक जैसे हों। GPU की विषम संख्या केवल तब समर्थित है जब आप नीचे दी गई स्क्रिप्ट मैन्युअल रूप से चलाते हैं।

| नाम                                                    | विवरण                                                             |
|---------------------------------------------------------|-------------------------------------------------------------------------|
| {{< centerbutton href="https://amzn.to/3NgmefN" >}}NVIDIA GeForce RTX 3060 Ti{{< /centerbutton >}} | अपनी कीमत के लिए उत्कृष्ट प्रदर्शन वाला शक्तिशाली मध्य-श्रेणी का GPU।  प्रति TB 6 दिन     |
| {{< centerbutton href="https://amzn.to/3R6FM7k" >}}NVIDIA GeForce RTX 3080 Ti{{< /centerbutton >}} | शीर्ष-स्तरीय प्रदर्शन वाला उच्च-श्रेणी का GPU, गेमिंग प्रेमियों के लिए आदर्श। प्रति TB 3,5 दिन |
| {{< centerbutton href="https://amzn.to/3GvHYR1" >}}NVIDIA GeForce RTX 3090{{< /centerbutton >}}    | गेमिंग और कार्यों के लिए बेजोड़ प्रदर्शन देने वाला फ्लैगशिप GPU।   प्रति TB 3 दिन |
| {{< centerbutton href="https://amzn.to/3ReYzxe" >}}NVIDIA GeForce RTX 4060 Ti{{< /centerbutton >}} | RTX 3060 Ti की तुलना में लगभग 20% बेहतर प्रदर्शन देने वाला नवीनतम GPU, बेहतरीन मूल्य। प्रति TB 5 दिन |

2. **स्टोरेज:** 

- [USB 3.0 SATA ड्राइव](https://amzn.to/41aZlzY) (100Mb/Sec)
- [आंतरिक SATA ड्राइव](https://amzn.to/3uNSAbj) (200Mb/Sec)
- [SSD ड्राइव](https://amzn.to/47NSVcu) (500Mb/Sec)
- [NVME SSD ड्राइव](https://amzn.to/3Nh5WTY) (3000-7000Mb/sec)

4. **postcli एप्लिकेशन:** postcli एप्लिकेशन [यहाँ](https://github.com/spacemeshos/post/) से डाउनलोड करें और सुनिश्चित करें कि यह ठीक से इंस्टॉल है तथा आपके सिस्टम के एनवायरनमेंट पाथ में उपलब्ध है।

## कई GPU के साथ Spacemesh माइनिंग

कई GPU के साथ Spacemesh माइनिंग शुरू करने के लिए इन सरल चरणों का पालन करें:

______

### चरण 1: वेरिएबल कॉन्फ़िगर करें

{{< youtube id="dHFNG7SyuqM" >}}

एक टेक्स्ट एडिटर या PowerShell स्क्रिप्ट एडिटर खोलें और अपनी आवश्यकताओं के अनुसार कॉन्फ़िगर करने योग्य वेरिएबल सेट करें। 

दी गई स्क्रिप्ट में पहले से कुछ वेरिएबल हैं जिन्हें आप समायोजित कर सकते हैं, बाकी उन json या key.bin फ़ाइलों से लिए जा सकते हैं जो आपको spacemech GUI एप्लिकेशन पर स्मेशिंग शुरू करते समय मिलती हैं:

- **विशेष मान**:
  ये मान उस फ़ोल्डर की `postdata_metadata.json` फ़ाइल से लिए जा सकते हैं जब आपने go-spacemesh या GUI एप्लिकेशन का उपयोग किया हो।

  ये मान उस फ़ोल्डर की metadata.json फ़ाइल से लिए जा सकते हैं जब आपने go-spacemesh या GUI एप्लिकेशन का उपयोग किया हो। हालाँकि हमें उनका एन्कोडिंग बदलना होगा। 
  1. json फ़ाइल से base64 एन्कोडेड मान निकालें और इस [base64 डिकोडर](https://cryptii.com/pipes/text-to-base64) पर जाएँ।
  2. एन्कोडर में आप एक बार में एक करके metadata.json से नोड और कमिटमेंट आईडी को text > base64 decode > bytes, hexadecimal, none का उपयोग करके बदलेंगे। इस रूपांतरण का आउटपुट वही मान है जिसकी आपको आवश्यकता है।

  > **नोट**: *अब हम स्क्रिप्ट के Windows संस्करण में इन्हें आपके लिए बदल देते हैं। यदि आपके पास पुराना संस्करण, Linux संस्करण है, या आप अधिक जानना चाहते हैं, तो कृपया ऊपर दिया गया वीडियो देखें।*

  - `$commitmentAtxId`: इसे अपनी कमिटमेंट ATX आईडी से बदलें, जो Spacemesh नेटवर्क में भाग लेने की आपकी प्रतिबद्धता का विशिष्ट पहचानकर्ता है। 
  *यदि आप Linux का उपयोग कर रहे हैं तो इसे ऊपर दिए निर्देश के साथ अपनी `postdata_metadata.json` फ़ाइल से बदलना होगा, अन्यथा कृपया सीधे json फ़ाइल से कॉपी करें।*

  - `$nodeId`: इसे अपनी नोड आईडी से बदलें।
  *यदि आप Linux का उपयोग कर रहे हैं तो इसे ऊपर दिए निर्देश के साथ अपनी `postdata_metadata.json` फ़ाइल से, या अपनी `key.bin` फ़ाइल के अंतिम 64 अक्षरों का उपयोग करके बदलना होगा, अन्यथा कृपया सीधे json फ़ाइल से कॉपी करें।*

- **मानक मान**
  इन मानों को आप अपनी इच्छा के अनुसार मैन्युअल रूप से बदल सकते हैं। सामान्य समझ का उपयोग करें। GPU की संख्या चुनें और यदि मान `postdata_metadata.json` फ़ाइल से भिन्न हों तो उन्हें कॉपी और पेस्ट करें।

  - `$numGpus`: माइनिंग के लिए उपयोग किए जाने वाले GPU की संख्या सेट करें। उदाहरण के लिए, दो GPU के लिए `2`।

  - `$LabelsPerUnit`: प्रति स्टोरेज इकाई लेबल की संख्या सेट करें। डिफ़ॉल्ट मान `4294967296` है।

  - `$MaxFileSize`: अधिकतम फ़ाइल आकार सेट करें। डिफ़ॉल्ट मान `2147483648` है।

  - `$numUnits`: माइन किए जाने वाले स्टोरेज इकाइयों की संख्या सेट करें। डिफ़ॉल्ट मान `16` है। प्रत्येक `num` प्लॉट स्पेस में **64 गीगाबाइट** के बराबर है।

  - `$datadir`: उस डेटा निर्देशिका का पाथ सेट करें जहाँ आपका माइनिंग डेटा संग्रहीत होगा।

  - `$postcliPath`: अपनी `postcli.exe` एक्ज़ीक्यूटेबल का सटीक पाथ सेट करें।

______

### चरण 2: स्क्रिप्ट निष्पादित करें

निर्धारित वेरिएबल के साथ स्क्रिप्ट सहेजें और इसे PowerShell में निष्पादित करें। स्क्रिप्ट माइनिंग का कार्यभार स्वचालित रूप से निर्दिष्ट GPU के बीच विभाजित करेगी और माइनिंग दक्षता का अनुकूलन करेगी।

#### Windows

{{< youtube id="OdqIK7N0loE" >}}

```powershell
## कॉन्फ़िगर करने योग्य वेरिएबल
$numGpus = 2
$commitmentAtxId = ""
$nodeId = ""
$LabelsPerUnit = 4294967296
$MaxFileSize = 2147483648
$numUnits = 16
$datadir = "C:\root\post\data"
$postcliPath = "S:\postcli.exe" #यह postcli.exe एक्ज़ीक्यूटेबल का पूरा पाथ होना चाहिए।

####################################
# postdata_metadata.json से कॉपी किए गए डेटा को बदलें। इसे न बदलें
try{
    # Base64 को बाइट्स में डिकोड करें
    $commitmentAtxIdBytes = [System.Convert]::FromBase64String($commitmentAtxId)
    # बाइट्स को हेक्स में बदलें
    $commitmentAtxIdHex = -join ($commitmentAtxIdBytes | ForEach-Object { $_.ToString("X2") })
    # पहले 64 अक्षर लें (32 बाइट)
    $commitmentAtxId = $commitmentAtxIdHex.Substring(0, 64)
    # रूपांतरण के परिणाम दिखाएँ
    Write-Output "रूपांतरण के बाद CommitmentAtxId: $commitmentAtxId"
}
Catch{
    Write-Output "CommitmentAtxId बदला नहीं जा सका, जैसा है वैसा पास करने का प्रयास किया जा रहा है..."
    $commitmentAtxId = $commitmentAtxId
}

try{
    # NodeId को हेक्साडेसिमल से बाइट्स में बदलें
    $nodeIdBytes = [System.Convert]::FromBase64String($nodeId)
    # बाइट्स को हेक्स में बदलें
    $nodeIdHex = -join ($nodeIdBytes | ForEach-Object { $_.ToString("X2") })
    # पहले 64 अक्षर लें (32 बाइट)
    $nodeId = $nodeIdHex.Substring(0, 64)
    # रूपांतरण के परिणाम दिखाएँ
    Write-Output "रूपांतरण के बाद NodeId: $nodeId"
    ####################################
}
Catch{
    Write-Output "nodeId बदला नहीं जा सका, जैसा है वैसा पास करने का प्रयास किया जा रहा है..."
    $nodeId = $nodeId
}

$countBy = ($numUnits * 32) / $numGpus
$rangeCount = $numGpus
Write-Output "यदि मैन्युअल रूप से किया जाए, तो आप निम्नलिखित रेंज का उपयोग कर सकते हैं"

for ($i = 1; $i -le $rangeCount; $i++) `
{
    $rangeStart = ($i - 1) * $countBy
    $rangeEnd = $rangeStart + $countBy - 1

    Write-Output "रेंज $i fromFile = $rangeStart, toFile = $rangeEnd"
}

foreach ($gpuIndex in 0..($numGpus - 1)) {
    # पूर्ण ऑफ़सेट के साथ प्रत्येक GPU के लिए फ़ाइलों की रेंज की गणना करें
    $fromFile = [int][math]::floor(($gpuIndex * ($numUnits * 32 / $numGpus)) + $completedOffset)
    $toFile = [int][math]::floor((($gpuIndex + 1) * ($numUnits * 32 / $numGpus)) - 1 + $completedOffset)

    Start-Process -FilePath "$postcliPath" -ArgumentList "-provider $gpuIndex", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", $fromFile, "-toFile", $toFile
}
```

##### Windows पर Spacemesh स्क्रिप्ट में मैन्युअल बदलाव

यदि आप समस्या निवारण और अधिक दृश्यता के लिए रेंज की गणना मैन्युअल रूप से करना चाहते हैं, तो आप ऊपर दी गई स्क्रिप्ट में foreach लूप को कमेंट आउट या हटा सकते हैं और यह केवल रेंज प्रिंट करेगी ताकि आप ऊपर दी गई स्क्रिप्ट मैन्युअल रूप से चला सकें।

जो आपको कुछ ऐसा देगा:

```txt
यदि मैन्युअल रूप से किया जाए, तो आप निम्नलिखित रेंज का उपयोग कर सकते हैं                                                         
रेंज 1 fromFile = 0, toFile = 511                                                                        
रेंज 2 fromFile = 512, toFile = 1023                                                                     
```   

फिर आप foreach लूप में start-process कमांड ले सकते हैं और उसे foreach ब्लॉक से काट सकते हैं, 
आवश्यक `provider` संख्या तथा `fromFile` और `toFile` मान मैन्युअल रूप से सेट कर सकते हैं और उन्हें अलग-अलग टर्मिनलों में मैन्युअल रूप से पेस्ट कर सकते हैं।
यह आपको नेटवर्क स्टोरेज का लाभ उठाते हुए कई सिस्टम पर एक प्लॉट प्लॉट करने की भी सुविधा देता है।

```bash
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 0", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 0, "-toFile", 511
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 1", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 512, "-toFile", 1023
```


#### Linux
```bash
#!/bin/bash

# कॉन्फ़िगर करने योग्य वेरिएबल
numGpus=2
commitmentAtxId=""
nodeId=""
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=16
datadir="\root\post\data"

# स्क्रिप्ट
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```

### चरण 2.5: वैकल्पिक उन्नत - स्क्रिप्ट निष्पादित करें

#### उन्नत Linux

##### उन्नत Linux स्क्रिप्ट

```bash
#!/bin/bash

# कॉन्फ़िगर करने योग्य वेरिएबल
desiredSizeGiB=1024 # 1 TiB
datadir="/root/post/data"
commitmentAtxId=""
nodeId=""

## स्वचालित मान
desiredSizeBytes=$(($desiredSizeGiB * 1024 * 1024 * 1024))
numGpus=$(nvidia-smi --query-gpu=name --format=csv,noheader | wc -l)
numGpus=$(($numGpus + 0)) # पूर्णांक में बदलें
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=$(($desiredSizeGiB / 64))           # प्रति इकाई 64 GiB
numUnits=$(($numUnits + 0))                  # पूर्णांक में बदलें

# प्रत्येक GPU के लिए postcli चलाने की स्क्रिप्ट
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```
______

### चरण 3: माइनिंग की प्रगति की निगरानी करें

स्क्रिप्ट चलने के बाद आप माइनिंग की प्रगति की निगरानी कर सकते हैं। postcli एप्लिकेशन PoST एल्गोरिदम का उपयोग करके Spacemesh माइन करने के लिए निर्दिष्ट GPU का उपयोग शुरू करेगा। कार्य का निष्पक्ष वितरण सुनिश्चित करने के लिए प्रत्येक GPU को स्टोरेज इकाइयों की एक विशिष्ट रेंज सौंपी जाएगी।

______

## Spacemesh कैलकुलेटर: अपनी माइनिंग क्षमता का अनुकूलन

{{< figure src="sos-spacemesh-calculator.webp" alt="spacemeshcalculator.com वेबसाइट की एक छवि" link="https://www.spacemeshcalculator.com/" >}}


[**Spacemesh कैलकुलेटर**](https://www.spacemeshcalculator.com/) Spacemesh (SMH) माइनिंग में उतरने वालों के लिए एक अनिवार्य उपकरण है। माइनिंग अनुभव को सरल बनाने के लिए बनाया गया यह कैलकुलेटर उपयोगकर्ताओं को अपना चुना हुआ डिस्क स्पेस दर्ज करने और SMH में संभावित मासिक तथा दैनिक कमाई के विस्तृत अनुमान प्राप्त करने देता है। वर्तमान Netspace, Smesher रैंकिंग और Coinbases जैसे महत्वपूर्ण आंकड़ों को ध्यान में रखते हुए कैलकुलेटर Spacemesh माइनिंग के प्रतिस्पर्धी परिदृश्य की जानकारी देता है। उल्लेखनीय है कि यह हार्डवेयर विनिर्देशों को भी ध्यान में रखता है और GPU चयन तथा प्लॉटिंग समय पर सुझाव देता है। यह गतिशील उपकरण विकेंद्रीकृत क्रिप्टोकरेंसी के बदलते परिदृश्य के लिए संभावित माइनरों को तैयार करने में केंद्रीय भूमिका निभाता है और Spacemesh नेटवर्क के भीतर संभावित कमाई की बहुमूल्य जानकारी देता है।

______

## निष्कर्ष

कई GPU के साथ Spacemesh माइनिंग करना नेटवर्क में योगदान देने और साथ ही अपने हार्डवेयर की क्षमता अधिकतम करने का एक कुशल तरीका है। दिए गए PowerShell स्क्रिप्ट को postcli एप्लिकेशन के साथ उपयोग करके आप PoW-आधारित क्रिप्टोकरेंसी की आवश्यकता वाली ऊर्जा-गहन गणनाओं के बिना PoST एल्गोरिदम से Spacemesh सहजता से माइन कर सकते हैं।

अपने postcli एप्लिकेशन को हमेशा अद्यतन रखना और Spacemesh नेटवर्क में किसी भी बदलाव या अपडेट की जानकारी रखना याद रखें। शुभ माइनिंग!

## संदर्भ

1. [Spacemesh की आधिकारिक वेबसाइट](https://spacemesh.io/)
2. [Spacemesh GitHub रिपॉज़िटरी](https://github.com/spacemeshos/)
3. [Spacemesh POST CLI एप्लिकेशन](https://github.com/spacemeshos/post)
4. [Spacemesh की शुरुआत करें](https://spacemesh.io/start/)
5. [Spacemesh सामान्य प्रश्न](https://spacemesh.io/resources/)
6. [SpaceMeshOS GPU पोस्ट](https://github.com/spacemeshos/gpu-post)
