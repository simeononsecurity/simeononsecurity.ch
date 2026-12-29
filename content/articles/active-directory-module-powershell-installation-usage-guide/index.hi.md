---
title: "PowerShell के साथ Active Directory प्रशासन"
date: 2023-07-25
toc: true
draft: false
description: "RSAT स्थापित करें या जाँचें, ग़ायब Active Directory कमांड और डोमेन कनेक्शन की समस्या पहचानें, फिर केवल-पठन PowerShell क्वेरी से पहुँच की पुष्टि करें।"
genre:
- प्रौद्योगिकी
- विंडोज़
- PowerShell
- Active Directory
- प्रशासन
- स्क्रिप्टिंग
- आईटी
- स्वचालन
- Windows Server
- Microsoft
tags:
- PowerShell के लिए Active Directory मॉड्यूल
- PowerShell में Active Directory मॉड्यूल आयात करें
- Windows PowerShell के लिए Active Directory मॉड्यूल
- Active Directory PowerShell इंस्टॉल
- Active Directory PowerShell इंस्टॉल करें
- PowerShell में Windows 10 के लिए Active Directory मॉड्यूल इंस्टॉल करें
- Windows 10 के लिए Active Directory PowerShell मॉड्यूल इंस्टॉल करें
- Active Directory PowerShell मॉड्यूल प्राप्त करें
- AD प्रशासन
- Windows Active Directory
- PowerShell cmdlets
- AD जानकारी प्राप्त करें
- AD ऑब्जेक्ट बनाएं
- AD ऑब्जेक्ट संशोधित करें
- AD सुरक्षा प्रबंधित करें
- AD उपयोगकर्ता प्रबंधन
- AD समूह प्रबंधन
- AD OU प्रबंधन
- PowerShell स्क्रिप्टिंग
- Windows Server प्रशासन
- Microsoft PowerShell
- AD कार्यों को स्वचालित करें
- PowerShell मॉड्यूल इंस्टॉलेशन
- AD प्रशासन गाइड
- Active Directory प्रबंधन
- AD सुरक्षा प्रबंधन
- PowerShell स्वचालन
- Active Directory PowerShell कमांड
- PowerShell cmdlet संदर्भ
cover: /img/cover/active-directory-module-powershell-installation-usage-guide.webp
coverAlt: एक कंप्यूटर स्क्रीन का चित्र जिसमें PowerShell कंसोल रंगीन cmdlets के साथ दिख रहा है, जिसके चारों ओर उपयोगकर्ता खाते और समूहों के सारगर्भित प्रतिनिधित्व हैं, और पृष्ठभूमि गहरे रंग की है।
coverCaption: PowerShell के साथ Active Directory प्रशासन की शक्ति को अनलॉक करें।
lastmod: 2026-12-29
---

```console
Get-ADUser : The term 'Get-ADUser' is not recognized ...
Import-Module : The specified module 'ActiveDirectory' was not loaded because no valid module file was found ...
```

पहली त्रुटि का अर्थ है कि PowerShell को कमांड नहीं मिली। मॉड्यूल, शेल और डोमेन कनेक्शन को इसी क्रम में जाँचें। आयात त्रुटि बताती है कि मौजूदा शेल को वैध मॉड्यूल फ़ाइल नहीं मिली।

## PowerShell के लिए Active Directory मॉड्यूल की स्थापना

जिस कंप्यूटर पर cmdlet चाहिए वहाँ Windows PowerShell 5.1 (`powershell.exe`) खोलें। खाली सूची का मतलब आम तौर पर RSAT की कमी या शेल के खोज पथ से बाहर का मॉड्यूल है।

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

### Windows 10 और Windows 11 - PowerShell

समर्थित Windows 10 या 11 के Pro या Enterprise संस्करण पर, उन्नत अधिकारों वाले Windows PowerShell सत्र में स्थिति जाँचें। `NotPresent` दिखे तो AD DS और AD LDS टूल के लिए [Microsoft के RSAT स्थापना निर्देश](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) अपनाएँ। स्थापना के बाद `Installed` दिखना चाहिए।

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

सुविधा ग़ायब होने पर ही अगली कमांड चलाएँ, फिर स्थिति दोबारा जाँचें।

```powershell
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

### Windows Server

Windows Server पर, उन्नत अधिकारों वाले Windows PowerShell सत्र में सुविधा जाँचें। ज़रूरत पड़ने पर [Windows Server के RSAT निर्देश](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) से AD PowerShell सुविधा स्थापित करें।

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

सुविधा ग़ायब होने पर ही अगली कमांड चलाएँ, फिर स्थिति दोबारा जाँचें।

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

### ऑफ़लाइन सिस्टम

ऑफ़लाइन कंप्यूटर के लिए Windows रिलीज़ से मिलता हुआ स्वीकृत ऑन-डिमांड सुविधा स्रोत या Windows Server के लिए स्वीकृत सुविधा स्रोत इस्तेमाल करें।

## PowerShell में Active Directory मॉड्यूल आयात करना

उसी शेल में मॉड्यूल आयात करके कमांड जाँचें। `Get-ADDomain` का स्रोत `ActiveDirectory` दिखना चाहिए। आयात के लिए स्थानीय व्यवस्थापक अधिकार ज़रूरी नहीं हैं।

```powershell
Import-Module ActiveDirectory
Get-Command Get-ADDomain | Select-Object Name, Source
```

आयात Windows PowerShell 5.1 में काम करे और PowerShell 7 (`pwsh.exe`) में विफल हो तो अपने Windows और RSAT संस्करण के लिए [Microsoft की मॉड्यूल संगतता तालिका](https://learn.microsoft.com/en-us/powershell/windows/module-compatibility) देखें। शेल या मॉड्यूल पथ की समस्या हल होने तक 5.1 सत्र इस्तेमाल करें।

## डोमेन कंट्रोलर से कनेक्शन जाँचें

कमांड मौजूद हो लेकिन Active Directory Web Services (ADWS) चलाने वाला डिफ़ॉल्ट सर्वर न मिले तो संगठन का नेटवर्क या VPN, AD का DNS और ज्ञात डोमेन कंट्रोलर का TCP पोर्ट 9389 जाँचें। उदाहरण का होस्टनाम बदलें। `TcpTestSucceeded : True` TCP कनेक्शन की पुष्टि करता है। क्वेरी के लिए वैध क्रेडेंशियल और पढ़ने की अनुमति भी चाहिए।

```powershell
Test-NetConnection -ComputerName dc01.example.com -Port 9389
```

## PowerShell के लिए Active Directory मॉड्यूल का उपयोग

ज़रूरी अनुमतियों वाला डोमेन खाता इस्तेमाल करें। नीचे दिए Microsoft संदर्भ में ऑब्जेक्ट बनाने, बदलने और समूह सदस्यता की जानकारी भी है।

### Active Directory जानकारी प्राप्त करना

Active Directory (AD) वातावरण का प्रभावी प्रबंधन करने के लिए, आपको विभिन्न AD ऑब्जेक्ट्स जैसे उपयोगकर्ता, समूह, और संगठनात्मक इकाइयों (OUs) की जानकारी प्राप्त करनी होती है। PowerShell शक्तिशाली cmdlets प्रदान करता है जो जानकारी प्राप्त करने की प्रक्रिया को सरल बनाते हैं।

- [**Get-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser?view=windowsserver2022-ps): यह cmdlet आपको AD उपयोगकर्ताओं के बारे में विस्तृत जानकारी प्राप्त करने की अनुमति देता है। आप उपयोगकर्ता नाम, डिस्प्ले नाम, ईमेल पता, और अन्य गुण प्राप्त कर सकते हैं। उदाहरण के लिए, उन सभी उपयोगकर्ताओं को प्राप्त करने के लिए जिनके उपयोगकर्ता नाम "johndoe" से शुरू होते हैं, आप निम्न कमांड चला सकते हैं:

  ```powershell
  Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
  ```

  यह कमांड निर्दिष्ट फ़िल्टर से मेल खाने वाले उपयोगकर्ता ऑब्जेक्ट्स की सूची लौटाएगा।

- [**Get-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroup?view=windowsserver2022-ps): Get-ADGroup cmdlet के साथ, आप AD समूहों की जानकारी प्राप्त कर सकते हैं। यह समूह नाम, सदस्य, विवरण, और अन्य विवरणों तक पहुँच प्रदान करता है। उदाहरण के लिए, AD वातावरण में सभी सुरक्षा समूहों को प्राप्त करने के लिए, आप निम्न कमांड चला सकते हैं:

  ```powershell
  Get-ADGroup -Filter 'GroupCategory -eq "Security"'
  ```

  यह Active Directory में सुरक्षा समूहों की सूची प्रदान करेगा।

- [**Get-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adorganizationalunit?view=windowsserver2022-ps): Get-ADOrganizationalUnit cmdlet का उपयोग AD OUs की जानकारी प्राप्त करने के लिए किया जाता है। यह OU नाम, विवरण, पैरेंट OU, और अन्य गुणों तक पहुँच प्रदान करता है। डोमेन में सभी OUs प्राप्त करने के लिए, आप निम्न कमांड का उपयोग कर सकते हैं:

  ```powershell
  Get-ADOrganizationalUnit -Filter *
  ```

  इस कमांड को चलाने पर Active Directory में सभी OUs की सूची प्रदर्शित होगी।

इन शक्तिशाली cmdlets का उपयोग करके, आप AD उपयोगकर्ताओं, समूहों, और OUs के बारे में विशिष्ट जानकारी आसानी से प्राप्त कर सकते हैं, जिससे आपके Active Directory वातावरण का कुशल प्रशासन और प्रबंधन संभव होता है।


ये cmdlets आपको विशिष्ट गुण प्राप्त करने, परिणामों को फ़िल्टर करने, और वांछित जानकारी प्राप्त करने के लिए उन्नत क्वेरी करने की अनुमति देते हैं।

## संदर्भ

- [ActiveDirectory](https://learn.microsoft.com/en-us/powershell/module/activedirectory/)

## एक केवल-पठन क्वेरी से पहुँच की पुष्टि करें

डोमेन पढ़ने की अनुमति वाले खाते से [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) चलाएँ। `example.com` की जगह डोमेन का DNS नाम और `dc01.example.com` की जगह डोमेन कंट्रोलर का नाम रखें। आउटपुट के दोनों मान आपके डोमेन के अनुसार होंगे। यह क्वेरी स्वयं डोमेन के ज़रिए डायरेक्टरी तक पहुँच जाँचती है।

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```text
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
