---
title: "دورة CompTIA Network+ N10-009 ومختبرات استكشاف الأعطال وإصلاحها"
date: 2023-07-28
toc: true
draft: false
description: "تدرّب على استكشاف أعطال N10-009 بمختبرات متدرجة واختبار عملي بثلاثة أعطال وسجلات جاهزة وتمرين على مسار عودة IPv6."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "الشبكات", "دورة شهادة"]
tags: ["CompTIA Network+", "N10-009", "مختبر الشبكات", "مفاهيم الشبكات", "تنفيذ الشبكات", "عمليات الشبكات", "أمن الشبكات", "استكشاف أعطال الشبكات وإصلاحها", "التحضير للاختبار"]
course_landing: true
course_keywords: ["استكشاف أعطال الشبكات وإصلاحها"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "رسم توضيحي كرتوني لشخص يحمل شارة شهادة Network+، تحيط به أجهزة شبكات وكابلات، يمثل دورة إتقان Network+."
coverCaption: "مكّن مسيرتك في مجال الشبكات"
---

**يتضمن اختبار N10-009 خمسة نطاقات.** راجع الأهداف الرسمية للتحقق من كل موضوع قبل حجز موعد الاختبار. هذه الدورة دليل دراسة، وليست بديلاً عن تدريب التهيئة تحت إشراف.

| النطاق | الوزن | محور الدراسة |
|---|---:|---|
| **مفاهيم الشبكات** | 23% | البروتوكولات والعنونة والمنافذ والبنية المعمارية |
| **تنفيذ الشبكات** | 20% | التوجيه والتبديل والشبكات اللاسلكية والتركيب الفيزيائي |
| **عمليات الشبكات** | 19% | المراقبة والتوثيق والخدمات والاستعادة |
| **أمن الشبكات** | 14% | الوصول والتقسيم والتحصين والتهديدات |
| **استكشاف أعطال الشبكات وإصلاحها** | 24% | المنهجية وعزل الأعطال والأدوات والأدلة |

## الموارد

لأسماء الموضوعات الحالية، استخدم [أهداف N10-009، الإصدار 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652). يشير رابط AzureEdge أدناه إلى الإصدار 4.0.

- [نصائح لاجتياز اختبارات CompTIA](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [اختبار تدريبي لـ Network+](/network-plus-practice-test/)
- [أهداف اختبار Network+ N10-009 الرسمية](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [فيديوهات Network Plus من Professor Messer](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [موارد تعلم إضافية (بالإنجليزية)](https://simeononsecurity.com/recommendations/learning_resources/)

## النطاق 1: مفاهيم الشبكات (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="رسم معلوماتي يعرض عقد شبكة مترابطة، يوضح طبقات نموذج OSI ووظائفها. كل طبقة مرمزة بلون وموسومة، ليشكل دليلاً بصرياً لفهم الطبقات وتفاعلها." caption="التنقل بين طبقات الشبكة: دليل بصري لأساسيات نموذج OSI." >}}

### [تتبّع حزم OSI والشبكات الافتراضية](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#مقدمة-في-أساسيات-الشبكات}

- مقدمة في أهمية أساسيات الشبكات
- نظرة عامة على نموذج OSI ومفاهيم التغليف
- استكشاف طوبولوجيات الشبكات وخصائصها
- شرح مفصل لطبقات نموذج OSI السبع
- الوظائف والبروتوكولات والأمثلة المرتبطة بكل طبقة
- إبراز دور التغليف في نقل البيانات
- استكشاف طوبولوجيات الشبكات المختلفة: الناقل والنجمة والحلقة والشبكية والهجينة
- المزايا والعيوب وحالات الاستخدام لكل طوبولوجيا
- مناقشة أثر الطوبولوجيا على أداء الشبكة وتحمل الأعطال
- مقارنة LAN وWAN وMAN وPAN وWLAN والتمييز بينها
- فهم النطاق وحالات الاستخدام النموذجية لكل نوع شبكة
- التمييز بين شبكات الخادم والعميل وشبكات الند للند
- تتبّع ICMP وHTTP عبر موجّه، والتحقق من استعادة الوصلة، ومقارنة تصاميم الشبكات الحديثة

[حدّد تعيين VLAN غير المطابق على محوّل افتراضي](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[تحقّق مما يحميه نفق GRE (الهدفان 1.4 و1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [الكابلات والموصلات وعنونة IP (بالإنجليزية)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) {#الكابلات-والموصلات-وعنونة-ip}

- نظرة عامة على أنواع الكابلات المختلفة واستخداماتها المناسبة
- شرح الموصلات ومعايير الإنهاء وأنواع الألياف
- تهيئة الشبكات الفرعية وفهم مخططات عنونة IP

### [المنافذ والبروتوكولات وخدمات الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) {#المنافذ-والبروتوكولات-وخدمات-الشبكة}

- شرح المنافذ والبروتوكولات الشائعة وتطبيقاتها
- تقديم بدائل مشفرة للاتصال الآمن
- فهم أنواع بروتوكول IP والفرق بين الموجه للاتصال وغير الموجه للاتصال

### [خدمات الشبكة وDHCP وDNS والتوقيت الآمن](/network-plus/network-services-connectivity-options-architecture/) {#خدمات-الشبكة-وخيارات-الاتصال-والبنية-المعمارية}

- استكشاف خدمات DHCP وDNS وNTP ووظائفها
- [مقارنة أدلة العميل والمرحّل والخادم عند تعذّر الحصول على تأجير DHCP](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [افحص حداثة عيّنة التوقيت وانحرافها ومصادقتها](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [تحقّق من DNSSEC عبر اتصال مشفّر](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [تشخيص نتيجة DNS سلبية مخزّنة مؤقتًا](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- فهم البنية المعمارية الأساسية لشبكات الشركات ومراكز البيانات
- تلخيص مفاهيم السحابة وخيارات الاتصال
- شرح أنواع الاتصال المختلفة في شبكات مناطق التخزين
- مناقشة تقنيات Fibre Channel وFCoE وiSCSI

### [مفاهيم الحوسبة السحابية والبنية التحتية (بالإنجليزية)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) {#مفاهيم-الحوسبة-السحابية-والبنية-التحتية}

- فهم نماذج النشر: العامة والخاصة والهجينة والمجتمعية
- شرح نماذج الخدمة: SaaS وIaaS وPaaS وDaaS
- مقدمة في البنية التحتية كشيفرة وأهميتها في الأتمتة
- استكشاف الآثار الأمنية في الحوسبة السحابية وتعدد المستأجرين
- فهم مفاهيم المرونة وقابلية التوسع في الشبكات
- إبراز أهمية تدابير أمن الشبكات


## النطاق 2: تنفيذ الشبكات (20%)

{{< figure src="network-devices-management.webp" alt="صورة تعرض فنياً لشبكات يدير لوحة تحكم بأجهزة شبكات متنوعة، مثل الموجهات والمبدلات ونقاط الوصول. يوصّل الفني الكابلات ويضبط الإعدادات ويحسّن أداء الشبكة. الأجهزة موسومة ومرمزة بالألوان للوضوح." caption="إتقان الشبكة: إدارة فعّالة لأجهزة الشبكات." >}}

### [مقدمة في أجهزة الشبكات (بالإنجليزية)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/) {#مقدمة-في-أجهزة-الشبكات}

- نظرة عامة على أجهزة الشبكات وأدوارها
- شرح مبدلات الطبقة الثانية والموجهات والموزعات ونقاط الوصول وغيرها
- مقارنة أجهزة الشبكات المختلفة وميزاتها

### [تقنيات التوجيه ومفاهيمه](/network-plus/routing-technologies-concepts/) {#تقنيات-التوجيه-ومفاهيمه}

- [تحقّق من تأخير طابور الإرسال](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- فهم بروتوكولات التوجيه الديناميكي: RIP وOSPF وEIGRP وBGP
- شرح بروتوكولات التوجيه بحالة الوصلة ومتجه المسافة والهجينة
- تهيئة التوجيه الثابت والمسارات الافتراضية واستخدامها

### [طوابير جودة الخدمة وتشكيل حركة البيانات وتقييدها (بالإنجليزية)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#إدارة-النطاق-الترددي-وجودة-الخدمة}

- [احسب تراكم البيانات في الطابور واختر طريقة ضبط المعدل (بالإنجليزية)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- مقدمة في إدارة النطاق الترددي وتشكيل حركة المرور
- شرح مبادئ جودة الخدمة (QoS) وتقنياتها
- تطبيق QoS لإعطاء أولوية لحركة مرور الشبكة

### [ميزات تبديل Ethernet وتهيئاته (بالإنجليزية)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) {#ميزات-تبديل-ethernet-وتهيئاته}

- تهيئة VLANs وVoice VLANs ونشرها
- شرح تهيئات المنافذ والوسم والتجميع
- تطبيق أمن المنافذ والنسخ المتطابق وإطارات jumbo

### [ارتباطات ARP وفحص تعارض عناوين IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#بروتوكول-تحليل-العناوين-arp-وبروتوكول-اكتشاف-الجيران}

- فهم ARP ودوره في تحويل عناوين IP إلى عناوين MAC
- شرح بروتوكول اكتشاف الجيران (NDP) في شبكات IPv6
- استكشاف المشكلات الشائعة المتعلقة بـ ARP وNDP وإصلاحها

[قارن أدلة ARP للعناوين الثابتة وعناوين DHCP](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[تحقّق من التعافي بعد تعارض عنوان IPv6](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [معايير الشبكات اللاسلكية وتقنياتها](/network-plus/network-plus-course-wireless-standards-technologies/) {#معايير-الشبكات-اللاسلكية-وتقنياتها}

- استكشاف معايير 802.11 المختلفة: a وb وg وn وac وax
- الترددات والمدى وضم القنوات في الشبكات اللاسلكية
- نظرة عامة على أنواع الهوائيات ومعايير التشفير وتهيئات SSID

### [التقنيات الخلوية والاتصال اللاسلكي (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-cellular-technologies-wireless-communication/) {#التقنيات-الخلوية-والاتصال-اللاسلكي}

- فهم التقنيات الخلوية: CDMA وGSM وLTE و3G و4G و5G
- استكشاف مفاهيم MIMO وMU-MIMO في الاتصال اللاسلكي
- تحليل تطور الشبكات الخلوية وآثارها


## النطاق 3: عمليات الشبكات (19%)

{{< figure src="network-performance-monitoring.webp" alt="صورة تعرض مركز عمليات شبكة (NOC) بشاشات متعددة تعرض مقاييس أداء آنية وسجلات وبيانات مستشعرات بيئية. يراقب الفنّيون أداء الشبكة ويديرونه ويعالجون أي مشكلات. المركز منظم جيداً ومجهز بأدوات مراقبة متقدمة." caption="تحسين أداء الشبكة: داخل مركز عمليات الشبكة (NOC)." >}}

### [مراقبة الأداء وإدارته (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) {#مراقبة-الأداء-وإدارته}
- مقدمة في مقاييس الأداء والمستشعرات
- فهم مقاييس أداء الجهاز والهيكل
- مراقبة درجة الحرارة واستخدام المعالج والذاكرة
- مقاييس الشبكة: النطاق الترددي وزمن التأخير والاهتزاز
- نظرة عامة على بروتوكول إدارة الشبكة البسيط (SNMP)
- استخدام الرسائل الفخية ومعرفات الكائنات وقواعد معلومات الإدارة في المراقبة

### [سجلات الشبكة وتسجيلها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/) {#سجلات-الشبكة-وتسجيلها}
- أهمية سجلات أجهزة الشبكة
- مراجعات السجلات وأهميتها
- أنواع السجلات: سجلات حركة المرور وسجلات التدقيق وسجلات النظام
- مستويات التسجيل ومستويات الخطورة
- إحصاءات الواجهات وحالاتها وتفسيرها
- مراقبة أخطاء الواجهات أو تنبيهاتها

### [العوامل البيئية والمستشعرات (بالإنجليزية)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) {#العوامل-البيئية-والمستشعرات}
- مراقبة العوامل البيئية: الحرارة والرطوبة والكهرباء
- أهمية مراقبة الفيضان وأثره على الشبكة
- خطوط الأساس وأهميتها في مراقبة الشبكة
- نظرة عامة على بيانات NetFlow لتحليل الشبكة
- تتبع زمن تشغيل الشبكة والتوقف

### [الخطط والإجراءات والسياسات (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/) {#الخطط-والإجراءات-والسياسات}
- مقدمة في الخطط والإجراءات في عمليات الشبكة
- إدارة التغيير ودورها في الحفاظ على استقرار الشبكة
- خطة الاستجابة للحوادث وخطة التعافي من الكوارث وخطة استمرارية العمل
- دورة حياة النظام وأثرها على عمليات الشبكة
- إجراءات التشغيل القياسية (SOPs) لإدارة الشبكة

### [الوثائق والسياسات (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) {#الوثائق-والسياسات}
- أهمية الوثائق والسياسات التنظيمية
- نظرة عامة على الوثائق الشائعة: مخططات الشبكة ومخططات التوصيل
- تقارير مسح المواقع وتقارير التدقيق والتقييم
- التهيئات الأساسية ودورها في إدارة الشبكة
- فهم الاتفاقيات الشائعة: NDA وSLA وMOU

### [توافر الشبكة ومرونتها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) {#توافر-الشبكة-ومرونتها}
- شرح مفاهيم التوافر العالي (HA) والتعافي من الكوارث (DR)
- موازنة الحمل ودورها في ضمان توافر الشبكة
- المسارات المتعددة وتجميع بطاقات الشبكة لتحقيق التكرار
- العتاد المكرر والتجميع العنقودي لتحسين مرونة الشبكة
- دعم المرافق والبنية التحتية لاستمرار تشغيل الشبكة

### [النسخ الاحتياطي والاستعادة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) {#النسخ-الاحتياطي-والاستعادة}
- أهمية النسخ الاحتياطي والاستعادة لأجهزة الشبكة
- نسخ حالة الجهاز وتهيئته احتياطياً واستعادتها
- فهم مواقع الاستعادة المختلفة: البارد والدافئ والساخن والسحابي
- تطبيق آليات التكرار والتوافر العالي (HA)
- MTTR وMTBF وRTO وRPO في عمليات الشبكات

## النطاق 4: أمن الشبكات (14%)

{{< figure src="network-security-administration.webp" alt="صورة توضح مسؤول شبكة يضبط جدار حماية الشبكة ويطبق قوائم التحكم بالوصول (ACLs) ويدير تحديثات التصحيحات والبرامج الثابتة على أجهزة الشبكة. يعمل المسؤول بجد لتعزيز أمن الشبكة والحماية من الثغرات." caption="تعزيز أمن الشبكة: يقظة المسؤول في العمل." >}}

### [تقنيات تحصين الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) {#تقنيات-تحصين-الشبكة}
- مقدمة في تحصين الشبكة
- أفضل الممارسات لتحصين الشبكة
- تأمين بروتوكول إدارة الشبكة البسيط (SNMP)
- تطبيق RA Guard لحصر إعلانات الموجّه في المنافذ المعتمدة
- تهيئة أمن المنافذ وفحص ARP الديناميكي
- ضبط سياسات مستوى التحكم وVLANs الخاصة

### [الأمن المادي وأهميته (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) {#الأمن-المادي-وأهميته}
- فهم أهمية الأمن المادي
- تطبيق أفضل الممارسات للأمن المادي
- تأمين منافذ المبدل وتعطيل الخدمات غير اللازمة
- تغيير كلمات المرور الافتراضية وفرض تعقيد كلمة المرور
- تطبيق التنصت على DHCP وتغيير VLAN الافتراضية

### [إدارة التصحيحات والبرامج الثابتة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) {#إدارة-التصحيحات-والبرامج-الثابتة}
- أهمية إدارة التصحيحات والبرامج الثابتة في أمن الشبكة
- أفضل الممارسات لإدارة التصحيحات وتحديثات البرامج الثابتة
- تهيئة قوائم التحكم بالوصول والوصول المبني على الأدوار
- فهم قواعد جدار الحماية والرفض الضمني والصريح
- اعتبارات أمن الشبكات اللاسلكية وأفضل ممارساتها

### [أمن الشبكات اللاسلكية والوصول إلى IoT](/network-plus/network-plus-course-wireless-security-iot-access/) {#أمن-الشبكات-اللاسلكية-والوصول-إلى-iot}
- تطبيق تصفية MAC والوضع المناسب للهوائيات
- ضبط مستويات الطاقة المناسبة للشبكات اللاسلكية
- تهيئة عزل العملاء اللاسلكيين وعزل شبكة الضيوف
- فهم المفاتيح المشتركة مسبقاً (PSKs)، وبروتوكول المصادقة القابل للتوسع (EAP)
- استكشاف السياج الجغرافي وبوابة الالتقاط لتعزيز أمن الشبكات اللاسلكية
- اعتبارات الوصول إلى IoT وتأمين أجهزته

### [طرق الكشف والوقاية (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) {#طرق-الكشف-والوقاية}
- استكشاف طرق الكشف المختلفة لأمن الشبكة
- تطبيق الكشف بالكاميرات وكشف الحركة
- استخدام وسوم الأصول وآليات كشف العبث
- تدريب الموظفين ودوره في الوقاية
- تطبيق عتاد التحكم بالوصول مثل قارئات الشارات والقياسات الحيوية
- أهمية إقفال الرفوف والخزائن ودهاليز التحكم بالوصول

### [التخلص من الأصول وتعقيمها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) {#التخلص-من-الأصول-وتعقيمها}
- أفضل الممارسات للتخلص من الأصول في أمن الشبكة
- تنفيذ إعادة الضبط من المصنع ومحو التهيئات
- تعقيم الأجهزة قبل التخلص منها لضمان أمن البيانات
- الطرق السليمة للتخلص من أصول الشبكة بأمان


## النطاق 5: استكشاف أعطال الشبكات وإصلاحها (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="صورة تعرض فنياً لشبكات يستخدم أدوات تشخيص، مثل اختبار الكابلات وحاسوب محمول بأدوات برمجية للشبكة، لاستكشاف مشكلات اتصال الشبكة وإصلاحها. يحيط بالفني رف شبكة وكابلات." caption="استكشاف أعطال الشبكة في العمل: الفني يحل مشكلات الاتصال." >}}

### [منهجية استكشاف أعطال الشبكات وإصلاحها](/network-plus/network-troubleshooting-methodology/) {#منهجية-استكشاف-أعطال-الشبكات-وإصلاحها}

- مقدمة في استكشاف أعطال الشبكات وإصلاحها
- تحديد المشكلة: جمع المعلومات واستجواب المستخدمين وتحديد الأعراض
- وضع نظرية للسبب المحتمل: النظر في عدة مقاربات واستخدام نموذج OSI
- اختبار النظرية لتحديد السبب: تأكيد النظريات أو إعادة تأسيسها
- وضع خطة عمل: حل المشكلة وتحديد الآثار المحتملة
- تنفيذ الحل أو التصعيد: إصلاح المشكلة أو التصعيد حسب الحاجة
- التحقق من عمل النظام بالكامل: ضمان حل المشكلة وتطبيق تدابير وقائية
- توثيق النتائج والإجراءات والمخرجات والدروس المستفادة. تحقق من إتمام المستخدم مهمته الأصلية قبل إغلاق البلاغ.
- [خطّط لإصلاح مع إجراء تراجع واضح](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [استكشاف مشكلات اتصال الكابلات وإصلاحها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) {#استكشاف-مشكلات-اتصال-الكابلات-وإصلاحها}
- اعتبارات الكابلات الشائعة: الإنتاجية والسرعة والمسافة
- فهم الكابلات المحمية وغير المحمية وكابلات الممرات والكابلات المصنفة للصواعد
- استكشاف تطبيقات الكابلات: كابلات التدوير والطرفية وكابلات التقاطع والتغذية الكهربائية عبر الإيثرنت (PoE)
- استكشاف مشكلات الكابلات الشائعة وإصلاحها: التوهين والتداخل وترتيب الأطراف الخاطئ والمنافذ التالفة والقطع والقصر وغيرها
- الأدوات الأساسية لاستكشاف أعطال الكابلات: أداة عصر الكابلات وأداة الضغط وناسخ النغمات واختبار الكابلات وغيرها

### [أدوات الشبكة واستعادة البوابة والجيران على الوصلة](/network-plus/network-plus-course-network-software-tools-commands/) {#أدوات-الشبكة-البرمجية-وأوامرها}
- استكشاف أدوات الشبكة البرمجية الأساسية: محلل WiFi ومحلل البروتوكولات واختبار سرعة النطاق وغيرها
- فهم أدوات سطر الأوامر: ping وipconfig/ifconfig/ip وnslookup/dig وtraceroute/tracert وغيرها
- أوامر منصة الشبكة الأساسية لاستكشاف الأعطال: `show interface` و`show config` و`show route` وغيرها. تحقق من الصيغة التي يعتمدها نظام تشغيل الجهاز قبل التنفيذ.
- اعتبارات عند استخدام أدوات الشبكة البرمجية والأوامر: مراجعة تهيئة الجهاز وجداول التوجيه وغيرها
[تحقّق من المبدّل المتصل بوصلة الربط الصاعدة](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [استكشاف مشكلات الشبكات العامة وإصلاحها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) {#استكشاف-مشكلات-الشبكات-العامة-وإصلاحها}
- مشكلات الشبكات الشائعة: التصادمات وعواصف البث وعناوين MAC وIP المكررة والتوجيه غير المتماثل وغيرها
- تقنيات استكشاف أعطال محددة: حلقات التبديل وحلقات التوجيه ومشكلات خادم DHCP وغيرها
- اعتبارات أداء الشبكة وخطوط الأساس
- معالجة المشكلات المتعلقة بالأمن: إعدادات جدار الحماية والخدمات والمنافذ والعناوين المحجوبة وغيرها
- استكشاف تحديات DNS وNTP وBYOD والميزات المرخصة

## مختبر N10-009 التدريجي

استخدم **Cisco Packet Tracer**، أحدث إصدار مستقر غير تجريبي متاح عبر Cisco Networking Academy. تعتمد البنية الأساسية على أجهزة Packet Tracer المدمجة فقط. لا حاجة إلى تنزيل صورة IOS. ابقِ المشروع معزولاً عن شبكات الإنتاج.

**المتطلبات المسبقة:** حاسوب يدعمه إصدار Packet Tracer الحالي، وحساب مجاني في Cisco Networking Academy، وإذن بتثبيت البرامج وحفظ ملفات المشروع.

**الوقت:** خصّص من 20 إلى 30 ساعة لنقاط التحقق الـ 29، و3 ساعات للاختبار النهائي العملي.

### الطوبولوجيا

```text
سحابة الإنترنت
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                   AP2 )) IOT1
```

- **R1** يوجّه شبكات VLAN في الحرم ويتصل بـ R2 عبر `10.255.0.0/30`.
- **R2** يمثل حدود WAN. تمثل واجهته المرتدة `198.51.100.1/32` هدف اختبار خارجياً.
- يستخدم المبدلان **SW1** و **SW2** وصلتين لأعمال VLAN وشجرة الامتداد والتجميع لاحقاً.
- تخدم **AP1** شبكة SSID الخاصة بالموظفين على VLAN 10. وتخدم **AP2** شبكة SSID الخاصة بـ IoT على VLAN 40.
- توفر نقاط النهاية **PC-A** و **PC-B** و **LAP1** و **IOT1** بيئة اختبار طرفية.
- يتصل **SRV1** بـ SW2 في VLAN 30 على `10.10.30.10/24`. ويوفر خدمات Packet Tracer المدعومة مع إضافتها في الدروس.

### خطة العنونة

| المقطع | بادئة IPv4 | بادئة IPv6 التوثيقية | البوابة |
|---|---|---|---|
| **VLAN 10 المستخدمون** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` و`::1` |
| **VLAN 20 الصوت** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` و`::1` |
| **VLAN 30 الخوادم** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` و`::1` |
| **VLAN 40 إنترنت الأشياء** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` و`::1` |
| **VLAN 99 الإدارة** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` و`::1` |
| **R1 إلى R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`، R2 `.2` |

الكتلة `2001:db8::/32` محجوزة للتوثيق. يستخدمها المختبر لتجنب التعارض مع تعيينات IPv6 الحقيقية.

يتحقق الإعداد الأساسي من اتصال IPv4 بجهاز R2. اضبط عنوان ربط IPv6 المحجوز له في [تمرين مسار عودة IPv6 (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53) الاختياري، باستخدام نسخة منفصلة من المشروع.

### احصل على Packet Tracer بشكل قانوني

1. أنشئ حساباً في Cisco Networking Academy أو استخدم حساباً موجوداً.
2. سجّل في دورة Cisco المجانية [دورة تمهيدية في Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000).
3. نزّل أحدث مثبّت مستقر غير تجريبي من الدورة. لا تستخدم نسخة من مصدر مرآة أو مثبّتاً مشتركاً أو صورة IOS من جهة خارجية.
4. ثبّت الحزمة لنظام التشغيل لديك، واقبل ترخيص Cisco، وسجّل الدخول.
5. افتح **Help > About**. سجّل الإصدار في `00-environment.md`.

### جرد الأجهزة

أضف هذه الأجهزة المدمجة:

| اسم المختبر | جهاز Packet Tracer | الكمية |
|---|---|---:|
| **R1, R2** | موجه 2911 | 2 |
| **SW1, SW2** | مبدل 2960 | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | أي جهاز إنترنت أشياء لاسلكي طرفي | 1 |

### خريطة المنافذ الدقيقة

| منفذ الجهاز | المنفذ المتصل | الدور |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | عبور موجّه |
| **R1 G0/1** | SW1 G0/1 | وصلة جذعية للحرم بتقنية 802.1Q |
| **SW1 G0/2** | SW2 G0/1 | وصلة جذعية بين المبدلين بتقنية 802.1Q |
| **SW1 F0/1** | PC-A F0 | وصول VLAN 10 |
| **SW2 F0/1** | SRV1 F0 | وصول VLAN 30 |
| **SW2 F0/2** | PC-B F0 | وصول VLAN 10 |
| **SW2 F0/3** | AP1 Port 0 | وصول VLAN 10 للموظفين |
| **SW2 F0/4** | AP2 Port 0 | وصول VLAN 40 لإنترنت الأشياء |
| **LAP1 Wireless0** | AP1 radio | لاسلكي الموظفين |
| **IOT1 (اتصال لاسلكي)** | AP2 radio | لاسلكي إنترنت الأشياء |

استخدم وصلات نحاسية مستقيمة لجميع الاتصالات السلكية. يتولى Packet Tracer معالجة التقاطع المعتمد على الوسيط في Ethernet في طرازات الأجهزة هذه.

### تهيئة الموجه الأساسية

أدخل هذه التهيئة على R1:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

أدخل هذه التهيئة على R2:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### تهيئة المبدل الأساسية

أدخل هذه الكتلة المشتركة على كلا المبدلين:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

على SW1، أدخل:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

على SW2، أدخل:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### إعداد نقاط النهاية

استخدم **Desktop > IP Configuration** في كل نقطة نهاية:

| نقطة النهاية | عنوان IPv4 | القناع | البوابة | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

افتح علامة التبويب **Config** في كل نقطة وصول. أعطِ AP1 اسم SSID `LAB-STAFF` وAP2 اسم SSID `LAB-IOT`. اختر WPA2-PSK عند توفره. أنشئ مفتاحاً خاصاً بالمختبر وابقِه خارج لقطات الشاشة المسلمة. انضم بـ LAP1 إلى AP1 وبـ IOT1 إلى AP2. وخصّص لـ LAP1 العنوان `10.10.10.30/24` ولـ IOT1 العنوان `10.10.40.30/24` مع بوابتي VLAN الخاصتين بهما.

### التحقق الأساسي

نفّذ:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

الحقائق المتوقعة:

- تظهر R1 G0/0 وG0/1 بحالة `up/up`.
- تسرد R1 المسارات المتصلة لشبكات VLAN الخمس و`10.255.0.0/30`.
- تسرد SW1 وSW2 شبكات VLAN 10 و20 و30 و40 و99.
- تسمح الوصلات الجذعية بشبكات VLAN الخمس.
- تصل PC-A إلى بوابتها وSRV1 وواجهة R2 المرتدة.
- يعبر التتبع إلى `198.51.100.1` كلاً من `10.10.10.1` و`10.255.0.2`.

احفظ الملف باسم `network-plus-n10-009-baseline.pkt`. ثم احفظ نسخة ثانية لكل نقطة تحقق. لا تعدّل ملف البنية الأساسية.

### حدود Packet Tracer ومسار الأدلة المقدمة

لا يعيد Packet Tracer إنتاج كل تقنية في N10-009. استخدم العمل الحي في Packet Tracer فقط حيث يدعم الجهاز المختار الأمر أو الخدمة. واستخدم الأدلة النموذجية المكتملة في الدرس المطابق لما تبقى.

| الموضوع | مسار الدورة |
|---|---|
| **خرائط الكابلات والمستويات الضوئية وOTDR وميزانيات PoE** | حلّل أدلة الطبقة الفيزيائية المقدمة. لا تدّعِ قياساً محاكياً. |
| **الحرارة والرطوبة والماء والطاقة وNetFlow** | حلّل العينات والأعتاب المقدمة بصيغة CSV. |
| **LTE و5G ومسوحات الترددات اللاسلكية الحقيقية** | حلّل بيانات الراديو والمسح المقدمة. |
| **IAM السحابي والفوترة والاتصال المباشر** | استخدم التصميم الورقي المحلي ونموذج سياسة التوجيه المقدم. لا حاجة إلى حساب سحابي أو رسم. |
| **SNMPv3 وNTS وPTP وsyslog عبر TLS وRADIUS المتقدم** | استخدم نصوص الأوامر وعينات الأحداث المقدمة عندما يحذف Packet Tracer الميزة. |
| **VRRP وموازنات الحمل والعناقيد والطاقة ومواقع الاستعادة** | استخدم سجل نطاق الفشل المقدم. شغّل فقط تجاوز فشل الوصلات والمسارات في Packet Tracer. |
| **الوصول المادي والكاميرات والشارات والتخلص من الأجهزة وفشل البرامج الثابتة** | استخدم سجلات خيالية. لا تعامل حذف المشروع كتحكم مادي أو تعقيم للوسائط. |

### الإعداد الأساسي

1. ابنِ جرد الأجهزة وخريطة المنافذ بدقة.
2. طبّق تهيئات الموجه والمبدل.
3. طبّق إعدادات نقاط النهاية والشبكة اللاسلكية.
4. نفّذ كل أوامر التحقق الأساسية.
5. أصلح أي اختلاف قبل بدء نقطة التحقق 1.
6. احفظ البنية الأساسية للقراءة فقط وصدّر تهيئات الأجهزة.

**الأدلة المتوقعة للبنية الأساسية:** تصل كل نقطة نهاية إلى بوابتها. تصل PC-A إلى SRV1. تصل R1 إلى R2 على `10.255.0.2`. يسرد جدول MAC في المبدل كل نقطة نهاية متصلة على منفذ الوصول المتوقع.

**مخرج البنية الأساسية:** احفظ `00-topology.png` و`00-address-plan.md` و`00-connectivity.txt` والتهيئات المصدّرة. سجّل اسم المحاكي وإصداره.

### قواعد نقاط التحقق

ينتج كل درس مخرجاً مرقماً. ويجب أن يتضمن كل مخرج:

- **سجل التغيير** مع الغرض والأجهزة المتأثرة والمخاطر وخطوة التراجع
- **أدلة قبل التغيير** من أمر أو لقطة أو مخطط أو عدّاد أو سجل
- **أدلة العطل** من الفشل المضبوط المعين
- **أدلة الاستعادة** بعد إزالة العطل
- **بيان التنظيف** الذي يذكر اللقطة المستعادة أو التغيير المعتمد المحتفظ به

تنجح نقطة التحقق عندما تتطابق الأدلة المتوقعة، ويُشخّص العطل من الأدلة، وتعود الخدمة بعد التنظيف، ويوجد المخرج المسمى.

## الاختبار النهائي العملي

ابدأ من نسخة من `network-plus-n10-009-baseline.pkt`. استخدم هذه الأعطال الثلاثة الثابتة كي لا يحتاج المتعلم إلى شريك:

1. على SW2 أدخل `interface g0/1` و`switchport trunk allowed vlan 10,20,40,99`.
2. على PC-A افتح **Desktop > IP Configuration** واستبدل البوابة الافتراضية بـ `10.10.10.254`.
3. على R2 أزل `ip route 10.10.0.0 255.255.0.0 10.255.0.1` وأضف `ip route 10.10.0.0 255.255.0.0 Null0`.

طبّق عطلاً واحداً في كل مرة دون قراءة خطوات الإصلاح أدناه. احفظ نسخة معطلة لكل عطل. شخّص العطل وأصلحه وفق منهجية الدورة.

1. افتح تذكرة وسجّل النطاق والمستخدمين المتأثرين وحدود السلامة ووقت البدء.
2. ارسم مسار الحزمة المتوقع.
3. اجمع أدلة الواجهات وVLAN والمسارات والعناوين وتحليل الأسماء والخدمات.
4. رتّب نظريتين على الأقل. اختبر النظرية الأقل تعطيلاً أولاً.
5. أصلح كل سبب مؤكد عبر سجل تغيير مكتوب.
6. تحقق من حركة مرور المستخدمين وحركة الإدارة والسجلات والوقت والمراقبة بعد الإصلاح.
7. استعد اللقطة النظيفة وأعد اختبارات الاتصال الأساسية.

**التسليم:** `final-ticket.md` و`final-topology.png` و`final-before.txt` و`final-captures.pcapng` و`final-changes.md` و`final-after.txt` و`final-configs/`.

**التشخيصات المتوقعة:** يعزل العطل 1 جهاز SRV1 بينما تعبر حركة VLAN 10 الوصلة الجذعية. يوقف العطل 2 جهاز PC-A خارج شبكته الفرعية المحلية. يسمح العطل 3 لحركة المرور بمغادرة R1 لكنه يقطع مسار العودة من R2.

**فحص الإصلاح:** أعد قائمة SW2 المسموح بها إلى `10,20,30,40,99`، وبوابة PC-A إلى `10.10.10.1`، وأزل مسار Null0 من R2، واستعد `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. أعد أوامر البنية الأساسية وقارن المخرجات بـ `00-connectivity.txt`.

**بوابة النجاح:** حدد الأعطال الثلاثة، وتجنب التغييرات غير ذات الصلة، واحفظ الأدلة قبل الإصلاح وبعده، واستعد كل خدمة مطلوبة، واشرح كل مسار حزمة، وعد إلى حالة البنية الأساسية الدقيقة.

### الاختبار النهائي العملي باستخدام الأدلة المقدّمة

اختر **مسار تحليل السجلات** في اختبار الأعطال الثلاثة إذا تعذّر استخدام المحاكي أو التقاط الحزم. يعرض كل صف تجربة مستقلة تبدأ من الحالة المرجعية السليمة. يعمل الجهازان PC-A وPC-B ضمن VLAN 10، ويعمل SRV1 ضمن VLAN 30. وتوجد واجهة الاسترجاع على R2. طبّق الأهداف 2.1 و2.2 و5.1 و5.3 و5.5. قبل قراءة التشخيصات المتوقعة أعلاه، سجّل لكل صف عطلًا مرجحًا وفرضية بديلة وفحصًا واحدًا.

| التجربة | الملاحظات أثناء العطل |
|---|---|
| **A** | يصل PC-A إلى PC-B وإلى بوابته، لكنه لا يصل إلى SRV1. تسمح الوصلة الجذعية على SW1 بمرور VLAN 30. وتضم قائمة الشبكات المسموح بها على الوصلة الجذعية في SW2 شبكات VLAN بالأرقام 10 و20 و40 و99. منفذ وصول SRV1 نشط ضمن VLAN 30. |
| **B** | يصل PC-A بالعنوان إلى PC-B وإلى البوابة المرجعية. تختلف البوابة المضبوطة عليه عن البوابة المرجعية. يظهر في مقطع الشبكة المحلي أن طلبات ARP الخاصة بالبوابة المضبوطة تبقى بلا رد. يفشل PC-A في الوصول إلى SRV1 بالعنوان، وينجح PC-B. |
| **C** | يصل PC-A إلى SRV1 ويصل R1 إلى واجهة الاسترجاع على R2. يسجّل R2 وصول طلب صدى من PC-A. يطابق عنوان PC-A على R2 مسارًا تجميعيًا عبر `Null0`. لا يتلقى PC-A ردًا. |

**قارن الأدلة.** ترجّح التجربة A وجود قيد على الوصلة الجذعية رغم مرور حركة VLAN 10 عبرها. وترجّح B خطأ في إعداد بوابة الجهاز رغم وصول PC-A إلى الموجّه الصحيح ضمن الشبكة المحلية. وتثبت C وصول الطلب إلى R2. يؤدي اختيار مسار العودة إلى إسقاط الرد، ما يستبعد غياب مسار الذهاب في هذه التجربة.

**تحقق من كل إصلاح.** في A، توقّع ظهور VLAN 30 في القائمتين ونجاح اختبار الوصول إلى SRV1 من PC-A وPC-B.

في B، توقّع تطابق البوابة المضبوطة مع البوابة المرجعية ووصول PC-A إلى SRV1 بالعنوان.

في C، توقّع أن يختار R2 واجهة العبور على R1 قفزةً تالية نحو PC-A وأن يتلقى PC-A ردًا من واجهة الاسترجاع. يثبت نجاح اختبار العنوان إمكانية الوصول. إذا بقيت الخدمة غير متاحة بالاسم، فاختبر DNS والخدمة كلًا على حدة.

**سلّم أدلة السجلات.** إذا لم تصدّر ملف التقاط الحزم، فاستخدم **`final-packet-evidence.txt`** بدلًا من **`final-captures.pcapng`**. ضع على كل مقتطف علامة `supplied` للمعلومات المقدّمة أو `observed` لما رصدته بنفسك. سجّل نقطة الجمع والاتجاه والنتيجة وحدود الاستنتاج. إذا اعتمدت على الأدلة المقدّمة وحدها، فارسم مخطط الشبكة واكتب سجلات النتائج والإعدادات المتوقعة بعد الإصلاح. لاجتياز التمرين، اشرح الأعطال الثلاثة ودوّن فحوص الإصلاح المتوقعة. صنّف استعادة الخدمة وتنظيف اللقطات ضمن ما لم تختبره حتى تعاين العمليتين في المحاكي.

## نطاق الاختبار الحالي

تسرد أهداف N10-009 الرسمية خمسة نطاقات: مفاهيم الشبكات بنسبة 23%، وتنفيذ الشبكات بنسبة 20%، وعمليات الشبكات بنسبة 19%، وأمن الشبكات بنسبة 14%، واستكشاف أعطال الشبكات وإصلاحها بنسبة 24%. راجع وثيقة الجهة المصدرة قبل حجز موعد الاختبار.

- [أهداف اختبار CompTIA Network+ N10-009](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [أهداف اختبار CompTIA Network+ N10-009 الحالية، الإصدار 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [بادئة توثيق IPv6، RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## تغطية أهداف N10-009 المرقمة

استخدم هذا الجدول مع ملف PDF للإصدار 6.0 في قسم «نطاق الاختبار الحالي». يقود كل رابط إلى درس عن الموضوع المرقم. راجع الموضوعات الفرعية في الملف وسجّل الأمثلة التي تتجاوز إمكانات المحاكي.

| الهدف | الدروس والموضوعات |
|---|---|
| 1.1 النموذج المرجعي OSI | [مقدمة في أساسيات الشبكات](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 الأجهزة المتخصصة والتطبيقات والوظائف | [مقدمة في أجهزة الشبكات (بالإنجليزية)](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/)، [خدمات الشبكة وخيارات الاتصال والبنية المعمارية](/network-plus/network-services-connectivity-options-architecture/)، [إدارة النطاق الترددي وجودة الخدمة (بالإنجليزية)](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 مفاهيم الحوسبة السحابية والاتصال بها | [مفاهيم الحوسبة السحابية والبنية التحتية (بالإنجليزية)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/)، [خدمات الشبكة وخيارات الاتصال والبنية المعمارية](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 المنافذ والبروتوكولات والخدمات وأنواع حركة البيانات | [المنافذ والبروتوكولات وخدمات الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 وسائط النقل وأجهزة الإرسال والاستقبال | [الكابلات والموصلات وعنونة IP (بالإنجليزية)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/)، [استكشاف مشكلات اتصال الكابلات وإصلاحها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 طوبولوجيات الشبكات وبنيتها وأنواعها | [مقدمة في أساسيات الشبكات](/network-plus/networking-fundamentals-osi-model-topologies-network-types/)، [خدمات الشبكة وخيارات الاتصال والبنية المعمارية](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 عنونة شبكات IPv4 | [الكابلات والموصلات وعنونة IP (بالإنجليزية)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 بيئات الشبكات الحديثة | [مفاهيم الحوسبة السحابية والبنية التحتية (بالإنجليزية)](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/)، [خدمات الشبكة وخيارات الاتصال والبنية المعمارية](/network-plus/network-services-connectivity-options-architecture/)، [تقنيات تحصين الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 تقنيات التوجيه | [تقنيات التوجيه ومفاهيمه](/network-plus/routing-technologies-concepts/) |
| 2.2 تقنيات التحويل وميزاته | [ميزات تبديل Ethernet وتهيئاته (بالإنجليزية)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 الأجهزة والتقنيات اللاسلكية | [معايير الشبكات اللاسلكية وتقنياتها](/network-plus/network-plus-course-wireless-standards-technologies/)، [أمن الشبكات اللاسلكية والوصول إلى IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 التركيبات المادية | [العوامل البيئية والمستشعرات (بالإنجليزية)](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/)، [الأمن المادي وأهميته (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 العمليات والإجراءات التنظيمية | [الخطط والإجراءات والسياسات (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/)، [الوثائق والسياسات (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/)، [إدارة التصحيحات والبرامج الثابتة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 تقنيات مراقبة الشبكة | [مراقبة الأداء وإدارته (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/)، [سجلات الشبكة وتسجيلها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/)، [أدوات الشبكة البرمجية وأوامرها](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 مفاهيم التعافي من الكوارث | [توافر الشبكة ومرونتها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/)، [النسخ الاحتياطي والاستعادة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 خدمات شبكات IPv4 وIPv6 | [خدمات الشبكة وخيارات الاتصال والبنية المعمارية](/network-plus/network-services-connectivity-options-architecture/)، [بروتوكول تحليل العناوين (ARP) وبروتوكول اكتشاف الجيران](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/)، [الكابلات والموصلات وعنونة IP (بالإنجليزية)](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 طرق الوصول إلى الشبكة وإدارتها | [تقنيات تحصين الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)، [أمن الشبكات اللاسلكية والوصول إلى IoT](/network-plus/network-plus-course-wireless-security-iot-access/)، [أدوات الشبكة البرمجية وأوامرها](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 مفاهيم أمن الشبكات الأساسية | [تقنيات تحصين الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)، [الأمن المادي وأهميته (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 هجمات الشبكات وأثرها | [أمن الشبكات اللاسلكية والوصول إلى IoT](/network-plus/network-plus-course-wireless-security-iot-access/)، [تقنيات تحصين الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)، [استكشاف مشكلات الشبكات العامة وإصلاحها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 ميزات أمن الشبكات ووسائل الدفاع | [تقنيات تحصين الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/)، [إدارة التصحيحات والبرامج الثابتة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/)، [أمن الشبكات اللاسلكية والوصول إلى IoT](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 منهجية استكشاف الأعطال وإصلاحها | [منهجية استكشاف أعطال الشبكات وإصلاحها](/network-plus/network-troubleshooting-methodology/) |
| 5.2 مشكلات الكابلات والواجهات المادية | [استكشاف مشكلات اتصال الكابلات وإصلاحها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)، [أدوات الشبكة البرمجية وأوامرها](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 مشكلات خدمات الشبكة | [خدمات الشبكة وخيارات الاتصال والبنية المعمارية](/network-plus/network-services-connectivity-options-architecture/)، [استكشاف مشكلات الشبكات العامة وإصلاحها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 مشكلات الأداء | [مراقبة الأداء وإدارته (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/)، [استكشاف مشكلات الشبكات العامة وإصلاحها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 الأدوات أو البروتوكولات المناسبة | [أدوات الشبكة البرمجية وأوامرها](/network-plus/network-plus-course-network-software-tools-commands/)، [منهجية استكشاف أعطال الشبكات وإصلاحها](/network-plus/network-troubleshooting-methodology/) |

### ربط موضوعات فرعية إضافية من الإصدار 6.0 بالدروس

راجع هذه الدروس الإضافية عند التحقق من البنود المذكورة في الوثيقة الرسمية للإصدار 6.0.

| بند الهدف | الدروس ذات الصلة |
|---|---|
| 3.2 نسخ حركة المنافذ وإصدارات SNMP | [ميزات تبديل Ethernet وتهيئاته (بالإنجليزية)](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/)، [تقنيات تحصين الشبكة (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 شبكات VPN دون عميل وبنفق منقسم وبنفق كامل، والمضيفات الوسيطة، والإدارة داخل النطاق أو خارجه | [خدمات الشبكة وخيارات الاتصال والبنية المعمارية](/network-plus/network-services-connectivity-options-architecture/)، [أدوات الشبكة البرمجية وأوامرها](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 الأنظمة الخادعة وموقع البيانات | [طرق الكشف والوقاية (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/)، [الوثائق والسياسات (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 القفز بين شبكات VLAN والبحث في النفايات والتلصص من فوق الكتف | [طرق الكشف والوقاية (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/)، [الأمن المادي وأهميته (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 التجوال اللاسلكي | [معايير الشبكات اللاسلكية وتقنياتها](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 مولّد النغمات وجهاز تحديد الأعطال بالضوء المرئي | [استكشاف مشكلات اتصال الكابلات وإصلاحها (بالإنجليزية)](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## نطاق الاختبار التجريبي

يضم بنك أسئلة Network+ المرتبط حاليًا 68 سؤالًا. تغطي الدروس وجداول الأهداف في هذه الصفحة موضوعات أوسع. لا يثبت البنك وحده تغطية كل هدف من أهداف N10-009. استخدم الأهداف الرسمية قائمةً للتحقق وسجّل مثالًا محلولًا أو قرارًا لتشخيص عطل لكل موضوع تضع عليه علامة إتمام الدراسة.
