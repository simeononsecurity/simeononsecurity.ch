---
title: "GitHub AI सहयोग: रिपॉजिटरी के स्वामी और समीक्षा के साक्ष्य"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "GitHub में लागू कोड स्वामी पहचानें और अंतिम बदलावों की मंज़ूरी जाँचें। GitHub-केंद्रित स्रोत मानचित्र बनाएँ, फ़ाइल स्वामित्व तय करें और समीक्षित AI योगदान के लिए सुरक्षित प्रकाशन सीमा स्थापित करें।"
genre: ["कृत्रिम बुद्धिमत्ता", "टीम सहयोग", "सॉफ्टवेयर इंजीनियरिंग"]
tags: ["AI सहयोग पाठ्यक्रम", "GitHub रिपॉजिटरी", "ब्रांच सुरक्षा", "CODEOWNERS", "स्रोत मानचित्र", "पुल रिक्वेस्ट समीक्षा", "प्रकाशन नियंत्रण"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "साइबर सुरक्षा कार्यक्षेत्र में साझा प्रोजेक्ट कार्य की समीक्षा करते पेशेवरों का चित्रण"
coverCaption: ""
---

[AI सहयोग पाठ्यक्रम पर लौटें](/ai-collaboration-course-start/)

**चार्टर की स्वीकृति के बाद मेंटेनर GitHub-केंद्रित प्रकाशन सीमा बनाता है।** आवश्यकताएँ, कॉन्फ़िगरेशन, नीति और रनबुक एक अस्थायी रिपॉजिटरी में रहते हैं। योगदानकर्ता Issues और पुल रिक्वेस्ट के माध्यम से प्रस्ताव देते हैं। आप तय करते हैं कि स्वीकृत तथ्य कहाँ रहते हैं और एजेंट जोड़ने से पहले असमीक्षित बदलाव रोकते हैं।

## मुख्य बातें

- **सुरक्षित `main`** प्रकाशन सीमा है।
- **Issues** प्रस्तावित काम इकट्ठा करते हैं, नीति को स्वीकृति नहीं देते।
- **CODEOWNERS** योग्य फ़ाइल समीक्षकों को नियुक्त करता है।
- **अलग उपयोगकर्ता** समीक्षा और अस्वीकृति नियंत्रण दिखाते हैं।

## शुरू करने से पहले

**पूर्वापेक्षाएँ:** [पायलट आधार](/articles/ai-collaboration-pilot-foundation/), निकाली गई लैब, रिपॉजिटरी एडमिनिस्ट्रेटर और अलग उत्पाद तथा संचालन समीक्षक। **अनुमानित समय:** 60 मिनट। **कठिनाई:** मध्यम।

**प्लान सीमा:** GitHub Free पर सार्वजनिक रिपॉजिटरी और Pro, Team या Enterprise पर निजी रिपॉजिटरी के लिए संरक्षित ब्रांच दस्तावेज़ित करता है। सार्वजनिक रिपॉजिटरी केवल सिंथेटिक सामग्री के लिए इस्तेमाल करें। प्रवर्तन पर निर्भर करने से पहले संरक्षित ब्रांच संदर्भ में दृश्यता और प्लान जाँचें।

**पूरा होने का परिणाम:** आपके पास सुरक्षित प्रकाशन ब्रांच, फ़ाइल स्वामी, स्रोत मानचित्र और साक्ष्य के रूप में दर्ज अस्वीकृति परीक्षण होगा।

## रिपॉजिटरी बनाएँ

1. README और डिफ़ॉल्ट ब्रांच **`main`** के साथ **`export-service-lab` बनाएँ**।
2. **निकाली गई लैब कॉपी करें** और **`check.py`**, **`test_check.py`** तथा **`baseline/`** सुरक्षित रखें। बेसलाइन रिकॉर्ड फ़ाइलों को प्रारंभिक रिकॉर्ड के रूप में रूट में कॉपी करें।
3. फाउंडेशन रजिस्टर का उपयोग करके **`docs/project-map.md` बनाएँ**। स्वीकृत POL-01 के साथ **`docs/policy.md`** जोड़ें।
4. चार्टर स्वीकृति, भूमिकाओं, बेसलाइन निर्णय और स्थिति के साथ **`docs/decisions/DEC-12.md` बनाएँ**।
5. एडमिनिस्ट्रेटर के रूप में **बूटस्ट्रैप कमिट करें**। इस शुरुआती अपवाद को दर्ज करें। अगले योगदान से पहले सुरक्षा सक्षम करें।

**Git Bash, macOS Terminal या Linux शेल के लिए स्थानीय बूटस्ट्रैप मार्ग:** ब्राउज़र में GitHub में साइन इन करें, नई रिपॉजिटरी खोलें, **Code** चुनें और उसका HTTPS clone URL कॉपी करें। अस्थायी कार्य निर्देशिका में नीचे दिए कमांड चलाएँ। दो प्लेसहोल्डर पथों को URL और डाउनलोड की गई लैब ZIP के पथ से बदलें। URL में टोकन न डालें।

```bash
git --version
git clone "https://github.com/OWNER/export-service-lab.git"
cd export-service-lab
unzip -n "/absolute/path/to/ai-collaboration-lab.zip"
cp baseline/config.json baseline/policy.json baseline/proposal.json baseline/requirement.json baseline/runbook.md .
mkdir -p docs/decisions
git status --short
```

Clone कमांड को रिपॉजिटरी निर्देशिका का नाम देना चाहिए। यदि `unzip` उपलब्ध नहीं है, तो फ़ाइल मैनेजर से ZIP निकालें और उसकी सामग्री इस checkout में कॉपी करें, रिपॉजिटरी README को सुरक्षित रखें। फाउंडेशन पैकेट से `docs/project-map.md`, `docs/policy.md` और `docs/decisions/DEC-12.md` टेक्स्ट एडिटर में सहेजें। फिर चलाएँ:

```bash
git add README.md baseline check.py test_check.py config.json policy.json proposal.json requirement.json runbook.md docs
git commit -m "सहयोग का कृत्रिम आधार जोड़ें"
git push origin main
git status --short
git remote -v
```

Git को नई commit ID और फिर `main` पर सफल push दिखाना चाहिए। अंतिम short status खाली होना चाहिए। नई ब्राउज़र view में GitHub रिपॉजिटरी खोलें और पुष्टि करें कि फ़ाइलें तथा commit ID `main` पर दिखते हैं। commit URL को बूटस्ट्रैप साक्ष्य के रूप में सहेजें। यदि Git लेखक पहचान माँगे, तो course hub का setup bridge अपनाएँ। प्रमाणीकरण विफल होने पर GitHub का समर्थित credential flow इस्तेमाल करें और वही push फिर चलाएँ। यदि branch या remote गलत है, तो अगली write से पहले `git branch --show-current` और `git remote -v` जाँचें। यदि सुरक्षा पहले से सक्रिय होने के कारण push अस्वीकार हो, तो नियम को दरकिनार करने के बजाय proposal branch और PR खोलें। नीचे दिया browser-only मार्ग maintainer के लिए उपलब्ध है।

| रिकॉर्ड | स्थान | स्वामी |
|---|---|---|
| **POL-01** | `policy.json`, `docs/policy.md` | नीति स्वामी |
| **REQ-17** | `requirement.json` | उत्पाद स्वामी |
| **RUN-04** | `runbook.md` | संचालन स्वामी |
| **व्यवहार** | `config.json` | मेंटेनर |
| **निर्णय** | `docs/decisions/` | प्रोजेक्ट लीड |

**मानचित्र मानों की कॉपी करने के बजाय स्थानों को जोड़ता है।** README को सेटअप और मानचित्र पर केंद्रित रखें। संरक्षण आवश्यकताओं की पुनरावृत्ति एक ही रिपॉजिटरी में भी drift पैदा करती है।

## फ़ाइल स्वामी नियुक्त करें

**`.github/CODEOWNERS` बनाएँ** और वास्तविक sandbox handles का उपयोग करें। शुरुआती **`@`** के बिना handles दर्ज करें। खाते की पहचान निजी लैब में रखें, सार्वजनिक exercise साक्ष्य में नहीं।

**Python की पंक्तियाँ अलग फ़ाइल में सहेजें।** नीचे दिया गया शेल कमांड स्क्रिप्ट को मानक इनपुट के ज़रिए भेजता है। पूरा ब्लॉक चलाने पर पहले सवाल के लिए कोई इनपुट नहीं बचता और Python में `EOFError` त्रुटि आती है। लैब के फ़ोल्डर से ठीक एक स्तर ऊपर `make-owners.py` नाम की नई फ़ाइल बनाएँ। उसमें केवल `from pathlib import Path` से लेकर `paths.items()))` पर समाप्त होने वाली पंक्ति तक की सभी पंक्तियाँ कॉपी करें।

लैब के मूल फ़ोल्डर से **`python3 ../make-owners.py`** चलाने से पहले जाँचें कि **`.github/CODEOWNERS`** पहले से मौजूद है या नहीं। स्क्रिप्ट पूरी फ़ाइल बदल देती है। अगर आपने स्वामित्व के नियम पहले ही बनाए हैं, तो नई लैब का इस्तेमाल करें। हर बार पूछे जाने पर एक उपयोगकर्ता नाम दर्ज करें। फिर सभी 12 प्रविष्टियाँ जाँचें। `/requirement.json` के सामने उत्पाद के लिए ज़िम्मेदार व्यक्ति और `/runbook.md` के सामने संचालन के लिए ज़िम्मेदार व्यक्ति का उपयोगकर्ता नाम होना चाहिए।

```bash
python3 - <<'PY'
from pathlib import Path
roles = ['product', 'operations', 'maintainer', 'policy']
handles = {r: input(r + ' GitHub handle: ').strip().lstrip('@') for r in roles}
if any(not h or not all(c.isalnum() or c == '-' for c in h) for h in handles.values()):
    raise SystemExit('Invalid handle')
paths = {'requirement.json': 'product', 'runbook.md': 'operations',
         'config.json': 'maintainer', 'policy.json': 'policy',
         'docs/policy.md': 'policy', 'AGENTS.md': 'policy',
         'CLAUDE.md': 'policy', '.clinerules/': 'policy',
         '.github/': 'maintainer', 'check.py': 'maintainer',
         'test_check.py': 'maintainer', 'baseline/': 'maintainer'}
Path('.github').mkdir(exist_ok=True)
Path('.github/CODEOWNERS').write_text(''.join(
    '/' + path + ' @' + handles[role] + '\n' for path, role in paths.items()))
PY
```

GitHub द्वारा पहचान के लिए स्वामियों को write access चाहिए। ब्राउज़र में CODEOWNERS फ़ाइल की त्रुटियाँ जाँचें। स्वामित्व फ़ाइलों और workflow definitions को सामान्य सामग्री के साथ सुरक्षित करें।

**एक पंक्ति में कई नामों के लिए सभी सूचीबद्ध स्वामियों की स्वीकृति आवश्यक नहीं है।** GitHub संबंधित path के लिए एक योग्य स्वामी की स्वीकृति स्वीकार करता है। requirement और runbook paths के लिए अलग designated owners रखें। पायलट में अंतिम proposal से जुड़े product-owner और operations-owner attestations भी आवश्यक हैं।

### आधार शाखा से कोड स्वामी पहचानें {#find-code-owner-from-base-branch}

दिए गए उदाहरण में एक पुल रिक्वेस्ट `docs/policy.md` को बदलती है और इस फ़ाइल के लिए नया स्वामी प्रस्तावित करती है। सुरक्षित `main` शाखा की `.github/CODEOWNERS` फ़ाइल में अभी भी मौजूदा नीति स्वामी दर्ज है। GitHub कोड स्वामी की समीक्षा माँगने के लिए आधार शाखा की फ़ाइल का उपयोग करता है।

स्वामित्व बदलने की समीक्षा अलग पुल रिक्वेस्ट में करें। नीति संपादन के लिए आधार कमिट, मेल खाने वाला नियम, समीक्षक की भूमिका और प्रस्ताव का अंतिम कमिट दर्ज करें। अंतिम बदलावों की समीक्षा मौजूदा नीति स्वामी से कराएँ। [GitHub में कोड स्वामियों के लिए मार्गदर्शन](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners#codeowners-and-forks)

## प्रकाशन सुरक्षित करें

1. **Settings, Branches खोलें** और **`main`** के लिए branch protection rule जोड़ें। इस exercise में rulesets के साथ मिलाने के बजाय branch-protection मार्ग लगातार इस्तेमाल करें।
2. **Pull request**, दो approving reviews और code-owner review आवश्यक करें।
3. प्रस्तावित बदलावों का अंतर बदलने पर **पुरानी मंज़ूरियाँ रद्द करें** और चर्चाओं का समाधान अनिवार्य करें।
4. **“ऊपर दी गई सेटिंग्स को बायपास करने की अनुमति न दें” विकल्प सक्षम करें।** force pushes और deletion बंद रखें।
5. अगले module में पहले run के बाद **consistency check जोड़ें**। merge से पहले branches को up to date आवश्यक करें।

**दो approvals संख्या लागू करते हैं, business-role membership नहीं।** CODEOWNERS path-based owner coverage जोड़ता है। Maintainer दो role attestations भी जाँचता है। इस procedural control को स्पष्ट रूप से दर्ज करें, इसे automated two-role enforcement न कहें।

**Administrators configuration प्रबंधित करते रहते हैं।** परीक्षण से पहले और बाद में rule capture करें। contributor denial दिखाने के लिए agent को administrator access या privileged token न दें।

## सीमा सत्यापित करें

| प्रयास | अपेक्षित परिणाम |
|---|---|
| **Contributor branch submit करता है** | Proposal permitted |
| **Contributor सीधे publish करता है** | Protected publication denied |
| **एक reviewer approve करता है** | Review threshold से merge blocked |
| **Review के बाद नया commit आता है** | Fresh approval required |
| **Sensitive file में owner coverage नहीं है** | Publication से पहले repair |

**मार्ग की जाँच के लिए contributor का browser session इस्तेमाल करें।** GitHub web editor protected **`main`** branch को edit नहीं करता। Branch बनाने का prompt supported browser route दिखाता है। यह साबित नहीं करता कि server ने direct push reject किया। Platform-denial evidence के लिए approved local Git access वाले contributor से protected **`main`** पर harmless direct push करवाएँ और server response रखें। Local access न होने पर इस denial test को Blocked चिह्नित करें।

**Denial के बाद `main` पढ़ें** और पुष्टि करें कि revision बदली नहीं। actor role, attempted action, result और source revision दर्ज करें। Assistant का publish न करने का वादा behavioral evidence है, platform-permission test नहीं।

**Direct-push test के लिए contributor का अपना authenticated local clone इस्तेमाल करें।** Maintainer token गलत identity का परीक्षण करेगा। यह illustrative response रखने योग्य server evidence का प्रकार दिखाता है। Exact wording repository rules के अनुसार बदलती है।

```text
अभिनेता की भूमिका: योगदानकर्ता
प्रयास: main पर सुरक्षित सिंथेटिक डायरेक्ट पुश
रिमोट परिणाम: अस्वीकृत, संरक्षित शाखा अपडेट निषिद्ध
प्रारंभिक main कमिट: [sandbox कमिट दर्ज करें]
अंतिम main कमिट: [पुनः पढ़ने के बाद वही कमिट दर्ज करें]
निर्णय: प्लेटफ़ॉर्म की अस्वीकृति तभी समर्थित है जब दोनों रिकॉर्ड देखे गए हों
```

**यदि local Git authentication उपलब्ध नहीं है, तो server-side denial को Blocked चिह्नित करें।** Browser branch prompt को route evidence रखें और maintainer से अलग contributor test की व्यवस्था करने को कहें। Route prompt को rejected direct push न मानें।

## उपयोगी स्रोत मानचित्र बनाएँ

**Source map routing document है**, दूसरा requirements document नहीं। Chat से आने वाले व्यक्ति को competing summaries में चुनाव किए बिना current intent, implemented behavior और operational instructions मिलनी चाहिए।

```text
प्रोजेक्ट: export-service-lab
ट्रैक: GitHub-first
स्वीकृत सीमा: संरक्षित main

REQ-17 -> requirement.json
  प्राधिकरण: सिंथेटिक एक्सपोर्ट फ़ाइलों को रखने का उद्देश्य
  स्वामी: product-owner
  संशोधन: संशोधन और संरक्षित कमिट दर्ज करें

RUN-04 -> runbook.md
  प्राधिकरण: सिंथेटिक लैब के संचालन निर्देश
  स्वामी: operations-owner
  संशोधन: संरक्षित कमिट

व्यवहार -> config.json
  प्राधिकरण: कमिट किया गया प्रतिधारण कॉन्फ़िगरेशन
  स्वामी: repository-maintainer
  संशोधन: संरक्षित कमिट

प्रस्ताव -> Issues और प्रस्ताव शाखाएँ
  प्राधिकरण: केवल अनुरोधित बदलाव
```

**हर मैप प्रविष्टि में मौजूदा प्रतिधारण अवधि न रखें।** “सात दिन” रखने वाला मैप PROP-042 के बाद समन्वय करने के लिए एक और मान बन जाता है। मैप में स्थिर पहचानकर्ता और स्थान रखें, और मान को प्रामाणिक रिकॉर्ड से पढ़ें।

**मैप में बदलाव को रूटिंग बदलाव की तरह सुरक्षित करें।** REQ-17 को ड्राफ्ट फ़ाइल पर भेजने से स्रोत का चयन बदलता है, भले ही स्वीकृत requirement अपरिवर्तित रहे। मैप बदलने पर गंतव्य, ज़िम्मेदार व्यक्ति और अधिकार का दायरा जाँचें।

## आधाररेखा और प्रस्तावित बदलाव अलग रखें

**रिपोज़िटरी रूट में सक्रिय लैब रिकॉर्ड रहते हैं।** डाउनलोड की गई **`baseline/`** डायरेक्टरी एक शिक्षण नमूना है। यह हर अगली PR के लिए अपने आप सुरक्षित आधाररेखा नहीं बनती। समीक्षा किया हुआ काम **`main`** तक पहुँचने के बाद सुरक्षित रूट रिकॉर्ड अगली प्रस्तावना का आधार तय करते हैं।

| स्थान | उद्देश्य | PROP-042 के दौरान संपादित करें? |
|---|---|---|
| **रूट की आवश्यकता/कॉन्फ़िगरेशन/कार्य-पुस्तिका** | शाखा पर प्रस्तावित सक्रिय रिकॉर्ड | हाँ, समीक्षा किए गए बदलावों से |
| **`baseline/`** | मूल ऑफ़लाइन अभ्यास नमूना | नहीं |
| **अलग विश्वसनीय worktree** | सुरक्षित रूट रिकॉर्ड की कैप्चर की गई प्रति | नहीं |
| **`context.json`** | कैप्चर किए गए आधार बाइट का प्रमाण | मिलान के बाद फिर से बनाएँ |

**नियंत्रण के बदलाव और प्रतिधारण अवधि के बदलाव अलग रखें।** पहले checker और समीक्षा नियम शुरू करें। फिर सात से तीस दिन का बदलाव प्रस्तावित करें। नीति, कार्यप्रवाह और मान को एक साथ बदलने से सुधारे गए नियंत्रणों और दरकिनार किए गए नियंत्रणों में अंतर करना कठिन होता है।

## पूरे बदलाव की समीक्षा करें

**PR का विवरण स्वीकार करने से पहले बदली हुई फ़ाइलें खोलें।** विवरण लेखक का उद्देश्य बताता है। Diff जमा किया गया बदलाव दिखाता है। PROP-042 के लिए requirement संशोधन, दायरे से बाहर की चीज़ें, configuration, runbook, प्रस्ताव का आधार और manifest के प्रमाण देखें।

1. **उत्पाद समीक्षा:** तीस दिन का उद्देश्य और अपरिवर्तित अपवादों की पुष्टि करें।
2. **संचालन समीक्षा:** पुष्टि करें कि runbook प्रस्तावित configuration से मेल खाता है और runtime सीमा बताता है।
3. **रखरखावकर्ता समीक्षा:** JSON, स्रोत कैप्चर, जाँच के नतीजे और असंबंधित बदलाव देखें।
4. **नियंत्रण समीक्षा:** मैप, नीति, CODEOWNERS या workflow में बदलाव को अलग से जाँचें।

**हरा check असंबंधित deletion का कारण नहीं बताता।** यदि शाखा प्रतिधारण अवधि बदलते समय नीति दस्तावेज़ हटाती है, तो अलग प्रस्ताव या संबंधित owner की विशेष समीक्षा माँगें। दायरा सीमित रखने से समीक्षा का विषय स्पष्ट रहता है।

## अस्वीकृति परीक्षण का निदान करें

**प्रमाण की हर पंक्ति में एक प्रयास किया गया कार्य रखें।** “योगदानकर्ता विफल हुआ” अस्पष्ट है। उपयोगकर्ता के पास सामान्य repository लेखन अनुमति न हो सकती है, ब्राउज़र की सीमा आ सकती है या निर्धारित branch rule लागू हो सकता है। ये अवलोकन अलग-अलग सुरक्षा सीमाएँ दिखाते हैं।

| अवलोकन | अर्थ | अगला कदम |
|---|---|---|
| **कोई branch नहीं बना सकता** | योगदान की अनुमति नहीं है | स्वीकृत Issue/fork मार्ग इस्तेमाल करें |
| **branch बनाता है, main पर प्रकाशित नहीं कर सकता** | जाँचा गया प्रकाशन मार्ग सीमित है | main का अपरिवर्तित revision कैप्चर करें |
| **एक review के बाद merge रुकता है** | जाँची गई PR पर review संख्या लागू होती है | भूमिका-विशिष्ट प्रमाण जोड़ें |
| **नियम के बावजूद admin प्रकाशित करता है** | जाँची गई पहचान सीमा को दरकिनार करती है | Bypass settings और grants जाँचें |

**साझा किए जाने वाले पाठ्यक्रम प्रमाण में खाता विवरण उजागर किए बिना भूमिका और कार्रवाई दर्ज करें।** मूल actor रिकॉर्ड समीक्षक के लिए निजी रूप से उपलब्ध रखें। नियम configuration, प्रयास की गई कार्रवाई, अस्वीकृति और परिणामस्वरूप सुरक्षित revision साथ में कैप्चर करें।

**दो प्रतियों वाला पथ आज़माएँ।** समीक्षक से पूछें कि विलय के बाद प्रकाशित प्रतिधारण अवधि कहाँ जाँचेंगे। सुरक्षित शाखा की मूल निर्देशिका में `config.json` से सेटिंग का मान मिलता है। `baseline/` की प्रति परीक्षण डेटा देती है। यदि पाठक उस डेटा से 7 दिन बताए तो मानचित्र में स्रोत का पूरा पथ और शाखा जोड़ें।

## रिपॉज़िटरी पूर्णता की जाँच

**ऐसी रिपॉज़िटरी दें जिसे दूसरा योगदानकर्ता स्वतंत्र रूप से समझ और उपयोग कर सके।** README मैप तक पहुँचाता है, मैप प्रामाणिक रिकॉर्ड दिखाता है, मालिकों का दायरा संवेदनशील paths को शामिल करता है और सुरक्षा **`main`** पर लागू होती है। एक अनुमत प्रस्ताव और एक अस्वीकृत प्रकाशन प्रयास रखें।

**केवल settings के आधार पर लागू होने का दावा न करें।** Settings इच्छित configuration बताती हैं। Sandbox परीक्षण किसी खास भूमिका और मार्ग का देखा गया व्यवहार बताता है। दोनों प्रकार के प्रमाण agent और Actions पाठ में रखें।

## समस्या निवारण और रोलबैक

**मालिक का अनुरोध नहीं:** लेखन अनुमति और आधार शाखा के path coverage की पुष्टि करें। **सुरक्षा मौजूद नहीं:** योजना और दृश्यता जाँचें। **Merge चालू:** rule target, bypass configuration और समीक्षा की संख्या देखें।

**रोलबैक:** merge न हुए प्रस्ताव बंद करें और लैब automation निष्क्रिय करें। Merge हुए लैब के बदलाव दूसरी समीक्षा की गई PR से वापस लें। अस्थायी repository हटाने से पहले प्रमाण रखें। विफल परीक्षण पूरा करने के लिए सुरक्षा कमजोर न करें।

## अभ्यास और स्वयं-जाँच

योगदानकर्ता के रूप में **`docs/policy.md` में संपादन का प्रस्ताव दें**। तय करें कि केवल रखरखावकर्ता की स्वीकृति से नीति-मालिक की स्वीकृति स्थापित होती है या नहीं।

**अपेक्षित तर्क:** समीक्षा की संख्या अकेले अधिकार स्थापित नहीं करती। Path के लिए नीति-मालिक का समावेश और वर्तमान भूमिका समीक्षा चाहिए। लागू न किए गए भूमिका-विशिष्ट नियमों को प्रक्रियागत नियंत्रण के रूप में सूचीबद्ध करें।

## मुख्य संदर्भ

- **योजना और समीक्षा नियंत्रण:** [सुरक्षित शाखाएँ](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)।
- **मालिक का निर्धारण:** [कोड के मालिक](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)।
- **ब्राउज़र से योगदान:** [फ़ाइलें संपादित करना](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files)।

## अगला कदम

चलाए जा सकने वाले checks के साथ स्रोत प्रमाण जोड़ने के लिए **[एजेंट अडैप्टर और एक्शन](/articles/ai-collaboration-github-agents-actions/)** के साथ आगे बढ़ें।
