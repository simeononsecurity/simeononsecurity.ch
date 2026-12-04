---
title: "ما الذي يراه صاحب العمل في Microsoft 365: Teams والملفات وCopilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "تعرّف على من يستطيع رؤية حضور Teams وملفات العمل والمحادثات المحذوفة ومطالبات Copilot في Microsoft 365، وما يتغير على الجهاز المُدار."
genre: ["الخصوصية", "الأمن السيبراني"]
tags: ["Microsoft 365", "مراقبة الموظفين", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "رسم توضيحي تحريري لحاسوب محمول يعرض لوحات منفصلة للنشاط والاجتماعات والمستندات"
coverCaption: ""
---

لدى صاحب العمل عدة طرق للاطلاع على **النشاط والمحتوى في حساب Microsoft 365 الخاص بالعمل**. قد يرى منظّم اجتماع Teams وقت انضمامك إليه. وقد يرى شخص مُعيّن له دور إعداد التقارير عدد رسائلك، كما يمكن لمحقق امتثال يملك الأذونات المناسبة استرجاع الرسائل المحفوظة بموجب سياسة احتفاظ. لكل عرض غرض مختلف، ويتوقف ما يظهر على **من لديه حق الوصول، والإعدادات المطبقة، والبيانات التي لا تزال موجودة**. [تقارير استخدام Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [سياسة حضور اجتماعات Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## من يرى ماذا في Microsoft 365؟

ابدأ بـ **دور الشخص والسؤال الذي يحاول الإجابة عنه**. يملك المدير الذي نظّم اجتماعاً حق الوصول بصفته منظّماً. ويحتاج المدير نفسه إلى أذونات منفصلة لعرض تقارير الاستخدام التي تتضمن أسماء أو للبحث في المحتوى المحفوظ.

| ميزة Microsoft 365 | من لديه حق الوصول عادةً | ما الذي تعرضه الميزة |
|---|---|---|
| **Adoption Score** (درجة التبني) | أدوار المسؤول والقارئ المؤهلة | مستوى استخدام المؤسسة ومجاميع اختيارية للمجموعات |
| **تقارير الاستخدام** | أدوار إعداد التقارير المعيّنة وأدوار المسؤول المؤهلة | أعداد الأنشطة وتواريخ آخر نشاط، مع إخفاء الأسماء افتراضياً |
| **حضور Teams** | منظّم الاجتماع والمنظّمون المشاركون المؤهلون | الحضور والتوقيت عندما تسمح السياسة بذلك |
| **Viva Insights** | المديرون والقادة الذين فُعّلت لهم الميزة | أنماط تعاون مجمّعة وفق حدود الخصوصية |
| **Purview Audit** | مستخدمو التدقيق المخوّلون | سجلات الأحداث المدعومة |
| **Purview eDiscovery** | المحققون المخوّلون | محتوى قابل للبحث ضمن نطاق التحقيق |

*في حادثة محددة، اسأل عن الميزة التي أنشأت السجل قبل استنتاج شيء من عدد أو توقيت أو نتيجة بحث.*

## كيفية قراءة نشاط Teams والحضور

### Adoption Score وتقارير الاستخدام التي تتضمن أسماء

يلخّص **Adoption Score** كيفية استخدام المؤسسة لـ Microsoft 365. وتدعم Microsoft أيضاً تقارير اختيارية على مستوى المجموعات، مثل الإدارة أو المنطقة. أما **تقرير Teams User Activity** فهو تقرير استخدام منفصل يعرض أعداد الرسائل في المحادثات الخاصة والمنشورات والردود في القنوات والمكالمات والاجتماعات لكل مستخدم. [نظرة عامة على Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [عناصر التحكم في خصوصية Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [تقرير Teams User Activity](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

تخفي Microsoft افتراضياً **معرّفات المستخدمين والمجموعات والمواقع** في تقارير الاستخدام. ويستطيع المسؤول العام تغيير هذا الإعداد. كما يتلقى دور **Usage Summary Reports Reader** ملخصات من دون تفاصيل المستخدمين. وتقول Microsoft إن التقارير تصبح متاحة عادةً خلال 24 إلى 72 ساعة. [أدوار تقارير الاستخدام وإعدادات الخصوصية](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

انتبه إلى **مدة الصوت** في تقرير Teams. تعرّف Microsoft هذا الحقل بأنه مدة المشاركة في المكالمات أو الاجتماعات التي أرسل فيها المستخدم الصوت أو استقبله. لا يخبرك تسجيل مدته 45 دقيقة كثيراً عن مدة تحدث الشخص. [تعريفات مقاييس Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### حضور الاجتماعات وجودة المكالمات

ترتبط **تقارير الحضور** باجتماعات فردية. يحدد مسؤول Teams ما إذا كانت التقارير متوقفة أو مفعّلة دائماً أو متروكة للمنظّم. عند توفر التقرير، يستطيع المنظّم والمنظّمون المشاركون المؤهلون الوصول إليه. [سياسة حضور الاجتماعات](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [صلاحيات المنظّم والمنظّم المشارك](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

يتحكم إعدادان منفصلان للسياسة في **إدراج الحضور** و**تفاصيل الحضور**. يتيح خيار **Identify me in attendance reports** للمشاركين اختيار الظهور في التقرير عندما تسمح لهم سياستهم بالاختيار. ويحدد إعداد التفاصيل ما إذا كان التقرير يتضمن أوقات الانضمام والمغادرة والمدة، أم يذكر الحاضرين فقط. [خيارات سياسة الحضور](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

عند تقطّع المكالمة، تستخدم فرق الدعم **Call Quality Dashboard** لدراسة اتجاهات الجودة العامة و**Call Analytics** لتشخيص مكالمات أو اجتماعات فردية. يعتمد الوصول على دور Teams. تساعد هذه الأدوات في فحص ضعف الاتصال، بينما يوضح تقرير الحضور من انضم إلى الاجتماع. [إعداد Call Quality Dashboard وأدواره](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**مثال:** في اجتماع مشروع افتراضي، يظهر التقرير أن أحد الحضور انضم في 10:04 وغادر في 10:26. ويسجل الصف **22 دقيقة من وقت الاتصال** للجلسة المعروضة. لمعرفة من وافق على متابعة العمل، راجع ملاحظات الاجتماع أو سجل المهام. يجيب تقرير الحضور عن سؤال مختلف.

### ما الذي تعرضه Viva Insights للمدير؟

تعرض **Viva Insights** للمديرين والقادة الذين فُعّلت لهم الميزة أنماط تعاون مجمّعة، مثل الوقت المستغرق في الاجتماعات. تميّز Microsoft بين **الحد الأدنى لحجم الفريق** الذي يساعد في تحديد أهلية المدير، و**الحد الأدنى لحجم المجموعة** الذي يحجب النتائج للمجموعات الأصغر من الحد في العروض المعنية. وتوثّق Microsoft أن الحد الأدنى لهذه الإعدادات هو خمسة، مع السماح بحدود أعلى. كما يعتمد وصول المدير على الإعدادات. [إعدادات المدير في Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [حماية الخصوصية في Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**مثال:** إذا حددت المؤسسة الحد الأدنى لحجم المجموعة بثمانية وكان ستة أشخاص فقط في مجموعة ما نشطين في Outlook وTeams خلال أسبوع، فستحجب Viva الرؤية المؤسسية في العروض التي تستخدم هذا الحد. وقد يساعد تجميع نشاط مجموعة أكبر في مناقشة الاجتماعات المتكررة. قيّم مساهمة الفرد من خلال **نتائج العمل والنقاش مع الموظفين**.

## ماذا يحدث للملفات والرسائل المحذوفة؟

### سجلات التدقيق والمحتوى القابل للبحث

يسجل **Microsoft Purview Audit** الإجراءات المدعومة. مثلاً، قد يبحث محقق يملك أذونات التدقيق عن تنزيل من SharePoint ويفحص العملية المسجلة والمستخدم والتوقيت والعنصر. ويبحث **eDiscovery** في المحتوى، مثل الرسائل أو المستندات، في المواقع المدعومة. يعتمد الوصول على الأذونات المعيّنة ونطاق الحالة. [أنشطة التدقيق](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [خصائص سجل التدقيق](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [أذونات eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions)

مدة الاحتفاظ الافتراضية في **Audit (Standard)** هي 180 يوماً. وفي **Audit (Premium)**، تكون سجلات تدقيق Exchange Online وSharePoint وOneDrive وMicrosoft Entra للمستخدمين المؤهلين محفوظة افتراضياً لمدة سنة. أما الأنشطة الأخرى فمدتها الافتراضية عادةً 180 يوماً. وتُطبّق سياسات الاحتفاظ المخصصة للتدقيق قبل الإعدادات الافتراضية حيثما ينطبق ذلك. [سياسات الاحتفاظ بسجلات تدقيق Purview](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

تنطبق هذه المدد على **سجلات الأحداث**. أما المستند أو المحادثة الأصلية فتخضع لقواعد احتفاظ خاصة بها.

{{< figure src="purview-audit-retention-comparison.webp" alt="مخطط أعمدة يقارن مدة 180 يوماً الافتراضية في Audit Standard بمدة سنة في Premium لأعباء العمل المؤهلة" caption="يحدد عبء العمل وترخيص المستخدم والسياسات المخصصة مدة الاحتفاظ بسجلات التدقيق" >}}

### إصدارات SharePoint وOneDrive لموظف سابق

يحفظ **سجل الإصدارات** نسخاً سابقة من الملف ضمن حدود الإصدارات في SharePoint وOneDrive. وهو يجيب عن سؤال: «ماذا كان في الملف قبل هذا التغيير؟». ويساعد **سجل التدقيق** على الإجابة عن: «أي حساب نفّذ إجراءً مدعوماً على هذا الملف؟». أما الوصول إلى الملف نفسه فيخضع لأذونات المشاركة والإجراءات الإدارية. [حدود سجل الإصدارات في SharePoint وOneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

عند مغادرة موظف، قد يمنح **تفويض OneDrive** المدير حق الوصول بعد حذف الحساب. وتوثّق Microsoft التفويض التلقائي إلى المدير المدرج كإعداد افتراضي عند تهيئته، مع خيار تعيين مالك ثانٍ. مدة الاحتفاظ الافتراضية في OneDrive بعد حذف الحساب 30 يوماً ويمكن تغييرها. [الاحتفاظ ببيانات OneDrive وحذفها](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### محادثات Teams المحذوفة

يؤدي حذف رسالة إلى إزالة النسخة الظاهرة من Teams. وقد تحتفظ **سياسة احتفاظ أو تعليق eDiscovery** بنسخة امتثال يستطيع المحققون المخوّلون العثور عليها. تعتمد مدة الاحتفاظ بها على السياسة أو التعليق المطبّق. وللملف المشترك في Teams دورة حياة منفصلة في SharePoint أو OneDrive. [الاحتفاظ ببيانات Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [العثور على محتوى Teams في eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="رسم يوضح اختفاء رسالة Teams المحذوفة من عرض المحادثة مع بقاء نسخة امتثال قابلة للبحث بموجب تعليق" >}}

## من يرى مطالبات Microsoft 365 Copilot؟

يحترم **Microsoft 365 Copilot** صلاحيات المستخدم المسجّل للدخول على محتوى المؤسسة. مثلاً، إذا كانت مسودة سياسة على SharePoint مشتركة بالفعل مع جميع أفراد المؤسسة، فقد يعرضها Copilot لشخص لديه حق الوصول. عند فحص نتيجة غير متوقعة، تحقّق من **الأشخاص المخوّلين بفتح الملف**. [خصوصية بيانات Microsoft Copilot وأذونات الوصول](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

تخضع **سجلات تفاعل Copilot** لقواعد منفصلة. تصف سجلات التدقيق النشاط والموارد التي جرى الوصول إليها. وتوضح Microsoft أن نص المطالبات والردود يُخزّن في مجلد مخفي داخل صندوق بريد Exchange للمستخدم. ويبحث المحققون المخوّلون عن المحتوى المؤهل باستخدام eDiscovery. وتحدد **سياسات الاحتفاظ** حفظ التفاعلات المشمولة وحذفها. [بنية تدقيق Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [بيانات Copilot في eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [سياسات الاحتفاظ بـ Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## هل يغيّر الحاسوب الشخصي ما يراه صاحب العمل؟

ينشئ الجهاز الشخصي أيضاً **نشاطاً في حساب العمل** عند تسجيل الدخول واستخدام Teams أو OneDrive أو خدمات العمل الأخرى. تغطي سجلات تسجيل الدخول في Microsoft Entra المصادقة، بما فيها المستخدم والتطبيق وحالة تسجيل الدخول. [سجلات تسجيل الدخول في Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

يكشف **التسجيل في Intune** لموظفين مخوّلين معرّفات الجهاز مثل الطراز والرقم التسلسلي. وتذكر Microsoft أن سجل التصفح الشخصي ليس من المعلومات التي يكشفها التسجيل. يصف ذلك ما يظهر من التسجيل فقط. لمزيد من المعلومات عن سياسات العمل على الأجهزة الشخصية، راجع [دليل سياسة استخدام الأجهزة الشخصية](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [المعلومات الظاهرة عند التسجيل في Intune](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

على جهاز مشمول بـ **Microsoft Defender for Endpoint**، قد يرى محللو الأمن الذين لديهم الأذونات اللازمة أحداث اتصالات الشبكة. يتضمن جدول `DeviceNetworkEvents` الموثق حقلاً لعنوان URL أو نطاق بعيد. وقد يصدر الاتصال المسجل عن تطبيق أو عملية تعمل في الخلفية. افحص العملية التي بدأت الاتصال قبل تفسيره على أنه تصفح شخصي. [حقول أحداث الشبكة في Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [الوصول إلى Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="Microsoft Teams يراقبك | إليك ما يراه" enable="true" >}}

## ماذا تسأل قسم تقنية المعلومات أو الموارد البشرية؟

1. **ابحث عن إشعار الخصوصية في مكان عملك.** اسأل عن خدمات Microsoft 365 وأدوات الأجهزة التي تجمع البيانات، وغرض استخدامها، والأشخاص الذين يرون السجلات الاسمية.
2. **اسأل عن الإجراء المحدد.** لاجتماع Teams، تحقق من سياسة الحضور وصلاحيات المنظّم. ولمحادثة محذوفة أو تفاعل Copilot، اسأل عن الاحتفاظ والتعليق.
3. **تحقق من تسجيل الجهاز بشكل منفصل.** إذا كان الجهاز مسجلاً في Intune، افتح **Company Portal → Device Details** لمعرفة كيفية تصنيفه لدى المؤسسة. واسأل قسم تقنية المعلومات أيضاً عن أدوات الأمان أو ملفات العمل المطبقة.
4. **إذا كنت مديراً، فابدأ بالقرار المطلوب.** استخدم أقل عرض تفصيلاً يكفي للمشكلة. مثلاً، تحقق مما إذا كانت الاجتماعات المتكررة تستهلك وقتاً أكبر من المتوقع قبل طلب سجلات الحضور بالأسماء.

في أماكن العمل في المملكة المتحدة، يناقش **Information Commissioner’s Office** الأساس القانوني والشفافية والضرورة والتناسب في إرشاداته حول مراقبة العاملين. كما توفر Microsoft **إرشادات لتقييم أثر حماية البيانات** للمؤسسات التي تقيّم نشر Office 365 واستخدامه. ابدأ بالقواعد والإشعارات الخاصة بمكان عملك. [إرشادات ICO حول مراقبة العاملين](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [إرشادات Microsoft لمسؤولي بيانات Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**اسأل عن اسم التقرير أو السياسة** عندما يقول أحدهم إن Microsoft 365 يتتبع نشاطاً ما. توضح الإجابة الأدوار التي لها حق الوصول وما يقيسه السجل وما إذا كانت المؤسسة تحتفظ بالمحتوى الأصلي.

## المراجع

- [تقارير Microsoft 365 وإعدادات خصوصية المعرّفات](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [سياسة الحضور والتفاعل في Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [حماية الخصوصية في Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) و[Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [بيانات Microsoft Copilot وخصوصيتها وأمنها](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [حماية البيانات ومراقبة العاملين، Information Commissioner’s Office في المملكة المتحدة](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [Microsoft Teams يراقبك | إليك ما يراه، The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
