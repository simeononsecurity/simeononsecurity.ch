---
title: "PowerShell के साथ Active Directory प्रशासन"
date: 2023-07-25
toc: true
draft: false
description: जानिए कि कैसे प्रभावी रूप से Active Directory मॉड्यूल को PowerShell के लिए इंस्टॉल और उपयोग करें ताकि आपके Windows Active Directory प्रशासन कार्य सरल हो सकें।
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

जिस कंप्यूटर पर cmdlet चाहिए वहाँ Windows PowerShell 5.1 (`powershell.exe`) खोलें। खाली सूची का मतलब आम तौर पर RSAT की कमी या शेल के खोज पथ से बाहर का मॉड्यूल है।

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
```

मॉड्यूल ग़ायब हो तो आयात से पहले नीचे दिए गए उपयुक्त स्थापना चरण अपनाएँ।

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

## परिचय

आज के समय में Windows Active Directory (AD) वातावरण में उपयोगकर्ता खाते, सुरक्षा समूह, और अन्य संसाधनों का प्रबंधन और रखरखाव कुशल और सरल प्रक्रियाओं की मांग करता है। PowerShell, Microsoft द्वारा विकसित एक शक्तिशाली स्क्रिप्टिंग भाषा, AD प्रशासन कार्यों को सरल बनाने के लिए **Active Directory मॉड्यूल** प्रदान करता है। यह मॉड्यूल कई cmdlets प्रदान करता है जो प्रशासकों को विभिन्न ऑपरेशनों को स्वचालित करने और AD को प्रभावी ढंग से प्रबंधित करने में सक्षम बनाते हैं। इस लेख में, हम PowerShell के लिए Active Directory मॉड्यूल की स्थापना और उपयोग का अन्वेषण करेंगे।

## PowerShell के लिए Active Directory मॉड्यूल की स्थापना

PowerShell के लिए Active Directory मॉड्यूल का उपयोग शुरू करने के लिए, आपको यह सुनिश्चित करना होगा कि यह आपके सिस्टम पर इंस्टॉल है। स्थापना प्रक्रिया आपके ऑपरेटिंग सिस्टम के आधार पर भिन्न हो सकती है। यहाँ **Windows 10**, **Windows 11**, और **Windows Server** पर मॉड्यूल इंस्टॉल करने के चरण दिए गए हैं:

### Windows 10 और Windows 11 - PowerShell

समर्थित Windows 10 या 11 के Pro या Enterprise संस्करण पर, उन्नत अधिकारों वाले Windows PowerShell सत्र में स्थिति जाँचें। `NotPresent` दिखे तो AD DS और AD LDS टूल के लिए [Microsoft के RSAT स्थापना निर्देश](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) अपनाएँ। स्थापना के बाद `Installed` दिखना चाहिए।

```powershell
Get-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

सुविधा ग़ायब होने पर ही अगली कमांड चलाएँ, फिर स्थिति दोबारा जाँचें।

1. **Windows PowerShell** को प्रशासनिक अधिकारों के साथ खोलें।
2. मॉड्यूल इंस्टॉल करने के लिए निम्नलिखित कमांड चलाएं:

```powershell
Add-WindowsCapability -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0 -Online
```

1. स्थापना पूरी होने तक प्रतीक्षा करें। समाप्त होने के बाद, आप Active Directory मॉड्यूल का उपयोग शुरू कर सकते हैं।

### Windows Server

Windows Server पर, उन्नत अधिकारों वाले Windows PowerShell सत्र में सुविधा जाँचें। ज़रूरत पड़ने पर [Windows Server के RSAT निर्देश](https://learn.microsoft.com/en-us/windows-server/administration/install-remote-server-administration-tools) से AD PowerShell सुविधा स्थापित करें।

```powershell
Get-WindowsFeature -Name RSAT-AD-PowerShell
```

सुविधा ग़ायब होने पर ही अगली कमांड चलाएँ, फिर स्थिति दोबारा जाँचें।

1. **Windows PowerShell** को प्रशासनिक अधिकारों के साथ खोलें।
2. मॉड्यूल इंस्टॉल करने के लिए निम्नलिखित कमांड चलाएं:

```powershell
Install-WindowsFeature -Name "RSAT-AD-PowerShell" -IncludeAllSubFeature
```

3. स्थापना पूरी होने तक प्रतीक्षा करें। समाप्त होने के बाद, आप Active Directory मॉड्यूल का उपयोग शुरू कर सकते हैं।

### ऑफ़लाइन सिस्टम

ऑफ़लाइन कंप्यूटर के लिए Windows रिलीज़ से मिलता हुआ स्वीकृत ऑन-डिमांड सुविधा स्रोत या Windows Server के लिए स्वीकृत सुविधा स्रोत इस्तेमाल करें।

वैकल्पिक समुदाय स्क्रिप्ट की समीक्षा करें और संगठन की मंज़ूरी मिलने पर ही इस्तेमाल करें।
- [Offine-PS-ActiveDirectory-Install](https://github.com/simeononsecurity/Offine-PS-ActiveDirectory-Install)

## PowerShell में Active Directory मॉड्यूल आयात करना

PowerShell में Active Directory मॉड्यूल का उपयोग करने से पहले, आपको इसे अपनी वर्तमान सत्र में आयात करना होगा। मॉड्यूल आयात करने के लिए निम्न चरणों का पालन करें:

1. RSAT स्थापित करने के बाद सामान्य **Windows PowerShell** सत्र खोलें।
2. मॉड्यूल आयात करने के लिए निम्नलिखित कमांड चलाएं:

```powershell
Import-Module ActiveDirectory
```

3. Active Directory मॉड्यूल आयात हो जाएगा, और अब आप इसके cmdlets और फ़ंक्शंस तक पहुँच सकते हैं।

## PowerShell के लिए Active Directory मॉड्यूल का उपयोग

Active Directory मॉड्यूल आयात करने के बाद, आप इसके समृद्ध cmdlets सेट का उपयोग विभिन्न प्रशासनिक कार्यों को करने के लिए कर सकते हैं। यहाँ कुछ सामान्य उपयोग किए जाने वाले cmdlets और उनकी कार्यक्षमताओं पर एक नज़र है:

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

अधिकृत लैब डोमेन और केवल ज़रूरी प्रत्यायोजित अनुमतियों वाला खाता इस्तेमाल करें। मौजूदा परीक्षण पहचान और पैरेंट टेस्ट OU चुनें। लिखने के उदाहरण `-WhatIf` से बदलाव का पूर्वावलोकन करते हैं। लक्ष्य की पुष्टि और मंज़ूरी के बाद ही चुनिंदा कमांड से यह पैरामीटर हटाएँ। नया उपयोगकर्ता निष्क्रिय बनता है। उदाहरण के नाम और पथ अपनी लैब के मानों से बदलें।

### Active Directory ऑब्जेक्ट बनाना और प्रबंधित करना

Active Directory (AD) के साथ काम करते समय, PowerShell में Active Directory मॉड्यूल AD ऑब्जेक्ट्स को बनाने और प्रबंधित करने के लिए शक्तिशाली cmdlets प्रदान करता है। यहाँ AD उपयोगकर्ता, समूह, और संगठनात्मक इकाइयों (OUs) को बनाने के लिए कुछ आवश्यक cmdlets हैं।

- [**New-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-aduser?view=windowsserver2022-ps): यह cmdlet आपको नया AD उपयोगकर्ता बनाने की अनुमति देता है। आप उपयोगकर्ता नाम, पासवर्ड, ईमेल पता, और अन्य गुण निर्दिष्ट कर सकते हैं। उदाहरण के लिए, "john.doe" उपयोगकर्ता नाम और "John Doe" डिस्प्ले नाम के साथ नया उपयोगकर्ता बनाने के लिए, आप निम्न कमांड का उपयोग कर सकते हैं:

  ```powershell
  New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf
  ```

  यह कमांड Active Directory में नया उपयोगकर्ता बनाएगा।

- [**New-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adgroup?view=windowsserver2022-ps): New-ADGroup cmdlet आपको नया AD समूह बनाने की अनुमति देता है। आप समूह नाम, विवरण, समूह स्कोप, और अन्य गुण सेट कर सकते हैं। "Marketing" नामक नया समूह और विवरण बनाने के लिए, आप निम्न कमांड चला सकते हैं:

  ```powershell
  New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf
  ```

  यह कमांड Active Directory में नया समूह बनाएगा।

- [**New-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/new-adorganizationalunit?view=windowsserver2022-ps): New-ADOrganizationalUnit cmdlet के साथ, आप एक नया AD OU बना सकते हैं। आप OU का नाम, पैरेंट OU, और अन्य गुण निर्दिष्ट कर सकते हैं। उदाहरण के लिए, "Departments" OU के अंतर्गत "Sales" नाम का नया OU बनाने के लिए, आप निम्नलिखित कमांड चला सकते हैं:

  ```powershell
  New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf
  ```

  यह कमांड Active Directory संरचना में एक नया OU बनाएगा।

इन cmdlets का उपयोग करके, आप आसानी से नए AD उपयोगकर्ता, समूह, और OUs को वांछित गुणों और विन्यासों के साथ बना सकते हैं, जिससे आपके Active Directory वातावरण का कुशल प्रबंधन संभव होता है।


### Active Directory ऑब्जेक्ट्स में संशोधन

मौजूदा Active Directory (AD) ऑब्जेक्ट्स के गुणों और विशेषताओं को संशोधित करने के लिए, PowerShell में Active Directory मॉड्यूल कई उपयोगी cmdlets प्रदान करता है। यहाँ AD उपयोगकर्ताओं, समूहों, और संगठनात्मक इकाइयों (OUs) को संशोधित करने वाले cmdlets पर एक नज़र है।

- [**Set-ADUser**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-aduser?view=windowsserver2022-ps): Set-ADUser cmdlet आपको AD उपयोगकर्ता के गुणों को संशोधित करने की अनुमति देता है। आप डिस्प्ले नाम, ईमेल पता, टेलीफोन नंबर, और अन्य विशेषताओं को अपडेट कर सकते हैं। उदाहरण के लिए, "john.doe" उपयोगकर्ता के टेलीफोन नंबर को बदलने के लिए, आप निम्नलिखित कमांड का उपयोग कर सकते हैं:

  ```powershell
  Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
  ```

  यह कमांड निर्दिष्ट उपयोगकर्ता के टेलीफोन नंबर को Active Directory में संशोधित करेगा।

- [**Set-ADGroup**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adgroup?view=windowsserver2022-ps): Set-ADGroup cmdlet के साथ, आप AD समूह के गुणों को संशोधित कर सकते हैं। आप समूह विवरण, सदस्यता, समूह स्कोप, और अन्य विशेषताओं को अपडेट कर सकते हैं। "Marketing" नामक समूह का विवरण "Marketing Team" में बदलने के लिए, आप निम्नलिखित कमांड चला सकते हैं:

  ```powershell
  Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
  ```

  यह कमांड निर्दिष्ट समूह के विवरण को Active Directory में अपडेट करेगा।

- [**Set-ADOrganizationalUnit**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adorganizationalunit?view=windowsserver2022-ps): Set-ADOrganizationalUnit cmdlet आपको AD OU के गुणों को संशोधित करने की अनुमति देता है। आप OU का नाम, विवरण, और अन्य विशेषताओं को बदल सकते हैं। उदाहरण के लिए, "Sales" नामक OU के विवरण को "Sales Department" में संशोधित करने के लिए, आप निम्नलिखित कमांड चला सकते हैं:

  ```powershell
  Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf
  ```

  यह कमांड निर्दिष्ट OU के विवरण को Active Directory संरचना में अपडेट करेगा।

इन cmdlets का उपयोग करके, आप AD ऑब्जेक्ट्स के गुणों और विशेषताओं को आसानी से संशोधित कर सकते हैं, आवश्यक अपडेट और समायोजन कर सकते हैं ताकि आपकी संस्था की आवश्यकताओं को पूरा किया जा सके।


### Active Directory सुरक्षा प्रबंधन

Active Directory (AD) ऑब्जेक्ट्स के प्रबंधन और प्रशासन के अलावा, PowerShell में Active Directory मॉड्यूल विशेष रूप से AD के सुरक्षा-संबंधी पहलुओं को संभालने के लिए cmdlets प्रदान करता है। ये cmdlets व्यवस्थापकों को उपयोगकर्ता पहुँच, समूह सदस्यता, और पासवर्ड-संबंधी कार्यों को कुशलतापूर्वक प्रबंधित करने में मदद करते हैं।

यहाँ कुछ सामान्य रूप से उपयोग किए जाने वाले सुरक्षा-संबंधी cmdlets हैं:

- [**Add-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/add-adgroupmember?view=windowsserver2022-ps): यह cmdlet आपको AD समूह में सदस्य जोड़ने की अनुमति देता है। AD समूह और उन उपयोगकर्ता खातों या समूहों को निर्दिष्ट करके जिन्हें आप जोड़ना चाहते हैं, आप आसानी से पहुँच नियंत्रण प्रबंधित कर सकते हैं। उदाहरण के लिए, "JohnDoe" नामक उपयोगकर्ता को "Managers" समूह में जोड़ने के लिए, आप निम्नलिखित कमांड का उपयोग कर सकते हैं:

  ```powershell
  Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
  ```

- [**Remove-ADGroupMember**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/remove-adgroupmember?view=windowsserver2022-ps): इस cmdlet के साथ, आप AD समूह से सदस्य हटा सकते हैं। AD समूह और उन उपयोगकर्ता खातों या समूहों को निर्दिष्ट करके जिन्हें आप हटाना चाहते हैं, आप समूह सदस्यता को प्रभावी ढंग से प्रबंधित कर सकते हैं। उदाहरण के लिए, "JaneSmith" नामक उपयोगकर्ता को "Developers" समूह से हटाने के लिए, आप निम्नलिखित कमांड का उपयोग कर सकते हैं:

  ```powershell
  Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
  ```

- [**Set-ADAccountPassword**](https://learn.microsoft.com/en-us/powershell/module/activedirectory/set-adaccountpassword?view=windowsserver2022-ps): यह cmdlet आपको AD उपयोगकर्ता के लिए पासवर्ड सेट करने की अनुमति देता है। उपयोगकर्ता खाता निर्दिष्ट करके और नया पासवर्ड प्रदान करके, आप पासवर्ड नीतियों को लागू कर सकते हैं और सुरक्षित उपयोगकर्ता प्रमाणीकरण सुनिश्चित कर सकते हैं। यहाँ "AmyJohnson" नामक उपयोगकर्ता के लिए नया पासवर्ड सेट करने का उदाहरण है:

  ```powershell
  Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
  ```

इन सुरक्षा-संबंधी cmdlets का उपयोग करके, व्यवस्थापक Active Directory वातावरण में उपयोगकर्ता पहुँच, समूह सदस्यता, और पासवर्ड नीतियों का प्रभावी ढंग से प्रबंधन कर सकते हैं।

## PowerShell के लिए उदाहरण Active Directory मॉड्यूल स्क्रिप्ट

स्क्रिप्ट हर उदाहरण का अलग पूर्वावलोकन करती है। पूर्वावलोकन ऑब्जेक्ट नहीं बनाता, इसलिए बाद के उदाहरणों में लैब के मौजूदा ऑब्जेक्ट चाहिए। एक बार में एक कमांड जाँचें।

```powershell
# Active Directory मॉड्यूल आयात करें
Import-Module ActiveDirectory

# Active Directory की जानकारी प्राप्त करें
Get-ADUser -Filter 'SamAccountName -like "johndoe*"'
Get-ADGroup -Filter 'GroupCategory -eq "Security"'
Get-ADOrganizationalUnit -Filter *

# नया Active Directory उपयोगकर्ता बनाएँ
New-ADUser -SamAccountName "john.doe" -Name "John Doe" -Enabled $false -WhatIf

# नया Active Directory समूह बनाएँ
New-ADGroup -Name "Marketing" -GroupScope Global -Description "Marketing Team" -WhatIf

# नई Active Directory संगठनात्मक इकाई बनाएँ
New-ADOrganizationalUnit -Name "Sales" -Path "OU=Departments,DC=contoso,DC=com" -WhatIf

# Active Directory ऑब्जेक्ट संशोधित करें
Set-ADUser -Identity "john.doe" -PhoneNumber "123456789" -WhatIf
Set-ADGroup -Identity "Marketing" -Description "Marketing Team" -WhatIf
Set-ADOrganizationalUnit -Identity "OU=Sales,OU=Departments,DC=contoso,DC=com" -Description "Sales Department" -WhatIf

# Active Directory सुरक्षा प्रबंधित करें
Add-ADGroupMember -Identity "Managers" -Members "JohnDoe" -WhatIf
Remove-ADGroupMember -Identity "Developers" -Members "JaneSmith" -WhatIf
Set-ADAccountPassword -Identity "AmyJohnson" -Reset -NewPassword (Read-Host -AsSecureString) -WhatIf
```

## RSAT और PowerShell की मौजूदा जाँच

Microsoft अब Remote Server Administration Tools (RSAT) के माध्यम से Active Directory मॉड्यूल वितरित करता है। समर्थित Windows क्लाइंट संस्करणों में उन्नत PowerShell सत्र से वैकल्पिक सुविधा इंस्टॉल करें:

```powershell
Get-WindowsCapability -Online | Where-Object Name -like 'Rsat.ActiveDirectory.DS-LDS.Tools*'
Add-WindowsCapability -Online -Name Rsat.ActiveDirectory.DS-LDS.Tools~~~~0.0.1.0
```

Windows Server पर Microsoft द्वारा प्रलेखित सर्वर सुविधा प्रक्रिया अपनाएँ:

```powershell
Install-WindowsFeature -Name RSAT-AD-PowerShell
```

प्रशासनिक कमांड चलाने से पहले मॉड्यूल की पुष्टि करें:

```powershell
Get-Module -ListAvailable -Name ActiveDirectory
Import-Module ActiveDirectory
Get-Command -Module ActiveDirectory
```

[ActiveDirectory मॉड्यूल संदर्भ](https://learn.microsoft.com/en-us/powershell/module/activedirectory/) बताता है कि RSAT मॉड्यूल उपलब्ध कराता है और उसके cmdlet सूचीबद्ध करता है। होस्ट ऑपरेटिंग सिस्टम के अनुरूप संस्करण चुनें। PowerShell 7 में संगतता संबंधी बातें हैं, इसलिए स्थापित प्रशासनिक कार्यप्रवाह बदलने से पहले गैर-उत्पादन वर्कस्टेशन पर मॉड्यूल जाँचें।

कार्रवाई संबंधी सुझाव के रूप में, जहाँ cmdlet समर्थन करे वहाँ `-WhatIf` इस्तेमाल करें, किसी खास डोमेन कंट्रोलर के लिए `-Server` से क्वेरी सीमित करें और काम के लिए आवश्यक न्यूनतम अनुमति माँगें। PowerShell [सामान्य पैरामीटर](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_commonparameters) में `-WhatIf` का दस्तावेज़ देता है। पासवर्ड को कमांड इतिहास या स्क्रिप्ट में न रखें। सुरक्षित [Get-Credential प्रॉम्प्ट](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-credential), सुरक्षित सीक्रेट स्टोर या दस्तावेज़ित रोटेशन प्रक्रिया वाला प्रतिनिधिकृत सेवा खाता चुनें।

## निष्कर्ष

सारांश में, **PowerShell के लिए Active Directory मॉड्यूल** एक शक्तिशाली उपकरण है जो Windows Active Directory के कुशल और सुविधाजनक प्रबंधन को सक्षम बनाता है। मॉड्यूल को इंस्टॉल और इम्पोर्ट करके, आप एक व्यापक सेट के **cmdlets** तक पहुँच प्राप्त करते हैं जो विभिन्न AD-संबंधित कार्यों को सरल बनाते हैं।

Active Directory मॉड्यूल के साथ, आप AD ऑब्जेक्ट्स की जानकारी प्राप्त करने, नए ऑब्जेक्ट्स बनाने, गुणों को संशोधित करने, और सुरक्षा प्रबंधन जैसे कई कार्य कर सकते हैं। यह मॉड्यूल व्यवस्थापकों को प्रशासनिक कार्यों को स्वचालित करने, कार्यप्रवाहों को सरल बनाने, और Active Directory वातावरण के सुचारू संचालन को सुनिश्चित करने में मदद करता है।

**PowerShell** और **Active Directory मॉड्यूल** का उपयोग करके, आप अपनी AD प्रशासन क्षमताओं को बढ़ा सकते हैं और AD प्रबंधन प्रक्रियाओं की दक्षता सुधार सकते हैं। चाहे आप सिस्टम व्यवस्थापक हों, आईटी पेशेवर हों, या Active Directory प्रबंधक, Active Directory मॉड्यूल आपको अपने AD इन्फ्रास्ट्रक्चर को प्रभावी ढंग से प्रबंधित करने के लिए आवश्यक उपकरण प्रदान करता है।

**PowerShell** और **Active Directory मॉड्यूल** की शक्ति को अपनाएं ताकि आप अपने AD प्रशासन कार्यों को सरल बना सकें, उत्पादकता बढ़ा सकें, और एक सुरक्षित तथा सुव्यवस्थित Active Directory वातावरण बनाए रख सकें।

## संदर्भ

- [Install-WindowsFeature cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/servermanager/install-windowsfeature)
- [Import-Module cmdlet - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/microsoft.powershell.core/import-module)
- [Active Directory cmdlets in PowerShell - Microsoft Docs](https://docs.microsoft.com/en-us/powershell/module/activedirectory)

## एक केवल-पठन क्वेरी से पहुँच की पुष्टि करें

डोमेन पढ़ने की अनुमति वाले खाते से [Get-ADDomain](https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-addomain) चलाएँ। `example.com` की जगह डोमेन का DNS नाम और `dc01.example.com` की जगह डोमेन कंट्रोलर का नाम रखें। आउटपुट के दोनों मान आपके डोमेन के अनुसार होंगे। यह क्वेरी स्वयं डोमेन के ज़रिए डायरेक्टरी तक पहुँच जाँचती है।

```powershell
Get-ADDomain -Identity 'example.com' -Server 'dc01.example.com' | Select-Object DNSRoot, NetBIOSName
```

```console
DNSRoot      NetBIOSName
-------      -----------
example.com  EXAMPLE
```
