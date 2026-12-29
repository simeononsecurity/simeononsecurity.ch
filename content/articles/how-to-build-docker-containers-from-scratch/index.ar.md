---
title: "إنشاء حاويات Docker فعّالة وآمنة"
date: 2023-02-24
lastmod: 2026-12-29
toc: true
draft: false
description: "ابنِ حاوية nginx واختبرها مع Docker. انشر منفذًا محليًا وتحقق من استجابة HTTP ثم احذف موارد الاختبار."
tags: ["Docker", "الحاويات", "تقنية الحاويات", "DevOps", "النشر", "قابلية النقل", "الكفاءة", "الأمان", "أفضل الممارسات", "Dockerfile", "الصور الأساسية", "متغيرات البيئة", "تركيب وحدات التخزين", "المستخدم الجذر", "الصور المحدثة", "تطوير البرمجيات", "صور الحاويات", "Docker Hub", "تنسيق الحاويات", "Kubernetes"]
cover: "/img/cover/A_3D_animated_image_of_a_secure_well-organized_container.webp"
coverAlt: "صورة متحركة ثلاثية الأبعاد لحاوية آمنة ومنظمة جيدًا تحمل شعار Docker، وتحيط بها أدوات ومعدات مختلفة لهندسة البرمجيات وعمليات التطوير والتشغيل."
coverCaption: ""
---

**كيفية إنشاء حاويات Docker**

Docker أداة قوية لإنشاء تطبيقات قابلة للنقل ويسهل نشرها. في هذا الدليل، سنتناول الخطوات الأساسية لإنشاء حاويات Docker وبنائها. وسنستعرض أيضًا أفضل الممارسات والنصائح لضمان كفاءة حاويات Docker وأمانها وسهولة استخدامها.

## فهم Docker

قبل أن نبدأ في بناء حاويات Docker، من المهم فهم ماهية Docker وكيفية عملها.

تحزم صور Docker شيفرة التطبيق واعتماداته لنظام تشغيل ومعمارية متوافقين. تعمل الحاوية انطلاقًا من صورة. تتشارك حاويات Linux نواة Linux. راجع نقاط التركيب والصلاحيات قبل التشغيل.

الحاويات خفيفة الوزن وسهلة النشر، لذلك تُعد خيارًا شائعًا لبناء التطبيقات ونشرها. باستخدام Docker، يمكنك إنشاء الحاويات وإدارتها وتشغيلها عبر واجهة سطر أوامر بسيطة.

## بناء صورة Docker

فيما يلي الخطوات الأساسية لإنشاء صورة Docker:

1. **إنشاء Dockerfile**
2. **بناء الصورة**
3. **تشغيل الحاوية**

استخدم Docker Engine محليًا بالإصدار 28 أو أحدث، أو إصدارًا حديثًا من Docker Desktop في وضع حاويات Linux. على Windows استخدم طرفية WSL مع تكامل Docker. تحتاج إلى الإنترنت وBash أو Zsh وأداة curl.

### الخطوة 1: إنشاء Dockerfile

تحقق من أن Docker يعرض عميلًا وخادمًا. أنشئ مجلدًا فارغًا أو اختر اسمًا آخر إذا كان موجودًا. احفظ الصفحة باسم `index.html` وتعليمات البناء باسم `Dockerfile` في المجلد.

```bash
docker version
mkdir sos-nginx-lab && cd sos-nginx-lab
```

```html
<!doctype html>
<html lang="ar">
<meta charset="utf-8">
<title>sos-nginx-lab</title>
<p>اختبار nginx يعمل.</p>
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

لنشرح هذا Dockerfile:

- `FROM ubuntu:24.04`.
- يحدّث `RUN` قائمة الحزم ويثبّت خادم الويب nginx.
- ينسخ `COPY index.html /var/www/html/` ملف index.html إلى جذر الويب في الحاوية.
- `EXPOSE 80`. يوثّق هذا التوجيه منفذ الحاوية 80 دون نشره على المضيف. راجع [مرجع Dockerfile](https://docs.docker.com/reference/dockerfile/#expose).
- يبدأ `CMD ["nginx", "-g", "daemon off;"]` خادم nginx ويشغّله في المقدمة.

### الخطوة 2: بناء الصورة

ابنِ الصورة من المجلد الذي يحتوي على الملفين. تختار النقطة المجلد الحالي، ويسمي الخيار `-t` الصورة، ويتحقق الخيار `--pull` من أحدث صورة أساسية للوسم.

```bash
docker build --pull -t sos-nginx-lab:local .
```

### الخطوة 3: التشغيل والتحقق والتنظيف

شغّل الحاوية وأرسل طلب HTTP. يتطلب الخيار `--pull=never` وجود الصورة المحلية. توقع استجابة HTTP 200 والصفحة المحفوظة. مع إعدادات الشبكة الافتراضية يُنشر المنفذ على عنوان الاسترجاع المحلي IPv4. راجع [مرجع Docker لنشر المنافذ](https://docs.docker.com/engine/network/port-publishing/) للإصدارات الأقدم.

```bash
docker run --pull=never -d --name sos-nginx-lab -p 127.0.0.1:8080:80 sos-nginx-lab:local
curl -fsS -i --retry 5 --retry-connrefused --retry-delay 1 http://127.0.0.1:8080/
```

إن كان المنفذ 8080 مشغولًا، اختر منفذًا متاحًا على المضيف وعدّل عنوان URL. إذا لم تُحمّل الصفحة، راجع `docker logs sos-nginx-lab`. بعد الاختبار أوقف الحاوية واحذفها ثم احذف صورة الاختبار.

```bash
docker stop sos-nginx-lab
docker rm sos-nginx-lab
docker image rm sos-nginx-lab:local
```

## أفضل الممارسات

بعد أن تعرفت على كيفية بناء حاويات Docker، لنستعرض بعض أفضل الممارسات لضمان كفاءتها وأمانها وسهولة استخدامها.

### استخدم صورًا أساسية صغيرة

للحفاظ على صغر حجم حاويات Docker وسرعة نشرها، يُفضّل استخدام صور أساسية صغيرة لا تتضمن سوى الاعتماديات التي يحتاج إليها تطبيقك. فبدلًا من استخدام نظام تشغيل كامل مثل Ubuntu أو CentOS، يمكنك استخدام صورة أصغر مثل Alpine Linux أو BusyBox.

### قلّل عدد الطبقات

حدّث فهرس الحزم وثبّت الحزمة في تعليمة RUN واحدة لتجنب استخدام فهرس مخزّن قديم.

```dockerfile
RUN apt-get update
RUN apt-get install -y apache2
```
مقابل
```dockerfile
RUN apt-get update && apt-get install -y apache2 && rm -rf /var/lib/apt/lists/*
```

### استخدم متغيرات البيئة

استخدم متغيرات البيئة للإعدادات غير السرية مثل منفذ التطبيق. تفترض أمثلة Node.js الثلاثة ملف قفل Yarn Classic ونص تشغيل.

```bash
docker run -e PORT=3000 my-app
```
```Dockerfile
FROM node:22-bookworm

# تعيين دليل العمل
WORKDIR /app

# نسخ package.json وyarn.lock إلى الحاوية
COPY package.json yarn.lock ./

# تثبيت الاعتماديات
RUN yarn install --frozen-lockfile

# نسخ شيفرة التطبيق إلى الحاوية
COPY . .

# إتاحة منفذ التطبيق
ENV PORT=3000
EXPOSE 3000

# بدء التطبيق
CMD ["yarn", "start"]
```

### استخدم تركيب وحدات التخزين

تتيح عمليات تركيب وحدات التخزين مشاركة البيانات بين النظام المضيف وحاوية Docker. وهذا يسهّل إدارة البيانات ويقلّل حجم حاوية Docker. مثلًا، يمكنك تركيب وحدة تخزين لمشاركة ملف قاعدة بيانات بين النظام المضيف والحاوية.

مثال:
```bash
docker run -v /home/user/app/data:/app/data my-app
```

```Dockerfile
FROM node:22-bookworm

# تعيين دليل العمل
WORKDIR /app

# نسخ ملفي package.json وyarn.lock إلى الحاوية
COPY package.json yarn.lock ./

# تثبيت الاعتماديات
RUN yarn install --frozen-lockfile

# نسخ بقية شيفرة التطبيق إلى الحاوية
COPY . .

# إتاحة منفذ التطبيق
ENV PORT=3000
EXPOSE 3000

# بدء التطبيق
CMD ["yarn", "start"]

# تركيب وحدة تخزين لبيانات التطبيق
VOLUME ["/app/data"]
```

### تجنب التشغيل كمستخدم جذر

أنشئ مستخدمًا بلا صلاحيات الجذر إذا لم تتضمن الصورة حسابًا مناسبًا، ثم حدده بالتعليمة USER. يستخدم اختبار nginx إعدادات الحزمة. شغّل التطبيقات خارج الاختبار دون صلاحيات الجذر.

```Dockerfile
FROM node:22-bookworm

# إنشاء مستخدم جديد لتشغيل الحاوية
RUN useradd --user-group --create-home --shell /bin/false app

# تغيير دليل العمل إلى الدليل الرئيسي لمستخدم التطبيق
WORKDIR /home/app

# تثبيت الاعتماديات بصلاحيات مستخدم التطبيق
COPY package.json yarn.lock ./
RUN chown -R app:app /home/app
USER app
RUN yarn install --frozen-lockfile --production

# نسخ شيفرة التطبيق بصلاحيات مستخدم التطبيق
COPY --chown=app:app . .

# إتاحة المنفذ
ENV PORT=3000
EXPOSE 3000

# بدء التطبيق بصلاحيات مستخدم التطبيق
CMD ["yarn", "start"]
```

### أبقِ الصور محدثة

أعد بناء الصورة من أساس مدعوم وفهارس حزم حديثة. اختبر الصورة الجديدة واستبدل الحاوية القديمة. تحديث الأساس لا يُحدّث حاوية قيد التشغيل. راجع اعتماديات التطبيق بصورة منفصلة.

```dockerfile
FROM ubuntu:24.04
RUN apt-get update && apt-get install -y --no-install-recommends nginx \
    && rm -rf /var/lib/apt/lists/*
COPY index.html /var/www/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## مواصلة التعلّم
### وثائق Docker
[Docker](https://www.docker.com/) منصة مفتوحة المصدر لبناء التطبيقات وشحنها وتشغيلها داخل الحاويات. يقدم موقع وثائق Docker معلومات تفصيلية عن تثبيت Docker وإعداده واستخدامه لمجموعة متنوعة من أنظمة التشغيل وحالات الاستخدام. ويتضمن الموقع أيضًا معلومات عن واجهات Docker البرمجية وأوامر Docker CLI ونصائح استكشاف الأخطاء وإصلاحها.

فيما يلي بعض الأقسام المفيدة في وثائق Docker:

- [البدء باستخدام Docker](https://docs.docker.com/get-started/)
- [مرجع Docker CLI](https://docs.docker.com/engine/reference/commandline/cli/)
- [مرجع Docker API](https://docs.docker.com/engine/api/v1.41/)
- [مرجع Docker Compose](https://docs.docker.com/compose/compose-file/)
- [مرجع Dockerfile](https://docs.docker.com/engine/reference/builder/)

تُعد وثائق Docker موردًا مهمًا لتعلّم استخدام Docker واستكشاف أي مشكلات قد تواجهك وإصلاحها.

### Docker Hub

[Docker Hub](https://hub.docker.com/) مستودع سحابي يتيح لك تخزين صور Docker ومشاركتها وإدارتها. يتضمن Docker Hub مستودعات عامة وخاصة، بالإضافة إلى عمليات بناء وسير عمل آلية. يمكنك استخدام Docker Hub لتخزين صور Docker الخاصة بك، وكذلك للعثور على صور جاهزة لتطبيقات وأدوات برمجية شائعة.

تشمل بعض ميزات Docker Hub المفيدة ما يلي:

- [البحث عن صور Docker](https://hub.docker.com/search?type=image)
- [تخزين الصور وإدارتها في المستودعات](https://hub.docker.com/repositories)
- أوقف Docker تطوير ميزة البناء الآلي في Docker Hub، وستنتهي الخدمة في 1 أبريل 2027. راجع [دليل الترحيل](https://docs.docker.com/docker-hub/repos/manage/builds/migrate/) لاختيار سير عمل بناء مدعوم.

Docker Hub أداة أساسية للعمل مع Docker، ويمكنها توفير كثير من الوقت والجهد عند إدارة الصور ومشاركتها.

## الخلاصة

Docker أداة قوية تساعد على جعل التطبيقات أكثر قابلية للنقل وكفاءة وسهولة في النشر. باتباع أفضل الممارسات والنصائح هذه، يمكنك إنشاء حاويات Docker آمنة وسهلة الاستخدام وسريعة النشر. سواء كنت تبني تطبيقًا جديدًا أو تنقل تطبيقًا قائمًا إلى Docker، ستساعدك هذه الخطوات على البدء في إنشاء حاويات Docker.
