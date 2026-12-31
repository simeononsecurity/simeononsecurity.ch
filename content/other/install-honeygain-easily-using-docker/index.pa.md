---
title: "Docker ਨਾਲ Honeygain ਕਿਵੇਂ ਚਲਾਈਏ"
draft: false
toc: true
date: 2023-06-01
lastmod: 2026-12-31
description: "Docker ਨਾਲ Honeygain ਚਲਾਓ। ਡਿਵਾਈਸਾਂ ਦੀਆਂ ਸੀਮਾਵਾਂ ਵੇਖੋ, ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ ਸਾਂਝ ਬੰਦ ਕਰੋ।"
tags: ["Honeygain", "Docker", "ਇੰਟਰਨੈੱਟ ਕਨੈਕਸ਼ਨ ਦੀ ਸਾਂਝ", "ਘਰੇਲੂ ਕਨੈਕਸ਼ਨ ਦਾ IP ਪਤਾ", "ਬੈਂਡਵਿਡਥ"]
cover: "/img/cover/An_animated_illustration_depicting_a_person_connecting_their_internet.webp"
coverAlt: "ਚਿੱਤਰ ਵਿੱਚ ਇੱਕ ਵਿਅਕਤੀ ਇੰਟਰਨੈੱਟ ਰਾਊਟਰ ਨੂੰ ਨੋਟਾਂ ਦੀ ਗੱਠੀ ਨਾਲ ਜੋੜ ਰਿਹਾ ਹੈ।"
coverCaption: ""
---

Honeygain ਤੁਹਾਡਾ ਇੰਟਰਨੈੱਟ ਕਨੈਕਸ਼ਨ ਆਪਣੇ ਗਾਹਕਾਂ ਨਾਲ ਸਾਂਝਾ ਕਰਦਾ ਹੈ ਅਤੇ ਯੋਗ ਡਾਟਾ ਟ੍ਰੈਫਿਕ ਲਈ ਕਮਾਈ ਤੁਹਾਡੇ ਖਾਤੇ ਵਿੱਚ ਜਮ੍ਹਾਂ ਕਰਦਾ ਹੈ। ਕਮਾਈ ਤੁਹਾਡੇ ਖੇਤਰ ਦੀ ਮੰਗ ਨਾਲ ਬਦਲਦੀ ਹੈ। ਅਧਿਕਾਰਤ Docker ਇਮੇਜ ਨਾਲ ਇੱਕ ਕੰਟੇਨਰ ਚਲਾਓ, ਜਾਂਚੋ ਕਿ Honeygain ਨੇ ਡਿਵਾਈਸ ਰਜਿਸਟਰ ਕੀਤੀ ਹੈ ਅਤੇ ਜਦੋਂ ਚਾਹੋ ਸਾਂਝ ਬੰਦ ਕਰੋ। [Honeygain ਦੀ ਕਮਾਈ ਕਿਉਂ ਬਦਲਦੀ ਹੈ](https://support.honeygain.com/hc/en-us/articles/30688325839644-Why-do-my-earnings-change)

{{< section-alias "ਹਨ-ਗਨ-ਇਸਟਲ-ਕਰ-ਆਪਣ-ਇਟਰਨਟ-ਸਝ-ਕਰਕ-ਪਸਵ-ਆਮਦਨ-ਕਮਓ" "ਰਸਪਬਰ-ਪਈ-ਲਈ-ਵਕਲਪ-ਨਰਦਸ" >}}

## ਸਮਰਥਿਤ ਪਲੇਟਫਾਰਮ ਅਤੇ ਡਿਵਾਈਸਾਂ ਦੀਆਂ ਸੀਮਾਵਾਂ

Honeygain ਦੀ ਅਧਿਕਾਰਤ ਇਮੇਜ Linux ਕੰਟੇਨਰਾਂ ਵਿੱਚ ਚੱਲਦੀ ਹੈ। `latest` ਟੈਗ ਵਿੱਚ `linux/amd64`, `linux/386`, `linux/arm64` ਅਤੇ `linux/arm/v7` ਦਰਜ ਹਨ। ਇਮੇਜ ਡਾਊਨਲੋਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੇ Docker ਹੋਸਟ ਦੀ ਆਰਕੀਟੈਕਚਰ ਜਾਂਚੋ। Windows ਜਾਂ macOS ਉੱਤੇ Docker Desktop ਨੂੰ Linux ਕੰਟੇਨਰ ਮੋਡ ਵਿੱਚ ਵਰਤੋ। Raspberry Pi ਉੱਤੇ ਬੋਰਡ ਅਤੇ ਇੰਸਟਾਲ ਕੀਤੇ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਦੋਵਾਂ ਦੀ ਆਰਕੀਟੈਕਚਰ ਜਾਂਚੋ। [ਅਧਿਕਾਰਤ ਇਮੇਜ](https://hub.docker.com/r/honeygain/honeygain) · [ਇਮੇਜ ਦੇ ਪ੍ਰਕਾਸ਼ਿਤ ਟੈਗ](https://hub.docker.com/r/honeygain/honeygain/tags)

Honeygain **ਹਰ ਜਨਤਕ IP ਪਤੇ ਉੱਤੇ ਇੱਕ ਡਿਵਾਈਸ ਤੋਂ ਸਰਗਰਮ ਸਾਂਝ** ਅਤੇ **ਹਰ ਖਾਤੇ ਵਿੱਚ ਇੱਕੋ ਸਮੇਂ ਵੱਧ ਤੋਂ ਵੱਧ ੧੦ ਡਿਵਾਈਸਾਂ ਤੋਂ ਸਾਂਝ** ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ। ਇੱਕੋ ਕਨੈਕਸ਼ਨ ਵਰਤ ਰਹੇ ਕੰਟੇਨਰਾਂ ਅਤੇ ਐਪਾਂ ਉੱਤੇ ਇਹ ਸੀਮਾ ਸਾਂਝੇ ਤੌਰ ਉੱਤੇ ਲਾਗੂ ਹੁੰਦੀ ਹੈ। Honeygain ਸਿਰਫ਼ ਉਸ ਕਨੈਕਸ਼ਨ ਉੱਤੇ ਚਲਾਓ ਜਿਸ ਨੂੰ ਸਾਂਝਾ ਕਰਨ ਦੀ ਤੁਹਾਨੂੰ ਇਜਾਜ਼ਤ ਹੈ। [Honeygain ਦੀਆਂ ਡਿਵਾਈਸ ਸੀਮਾਵਾਂ](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

{{< section-alias "ਹਨ-ਗਨ-ਖਤ-ਬਣਓ" >}}

## Honeygain ਖਾਤਾ ਬਣਾਓ

ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਖਾਤਾ ਨਹੀਂ ਹੈ ਤਾਂ ਇੱਕ ਬਣਾਓ। ਕੰਟੇਨਰ ਲਈ ਤੁਹਾਡੇ ਖਾਤੇ ਦਾ ਈਮੇਲ ਪਤਾ ਅਤੇ Honeygain ਪਾਸਵਰਡ ਚਾਹੀਦਾ ਹੈ। ਜੇ ਤੁਸੀਂ Google ਜਾਂ Facebook ਨਾਲ ਰਜਿਸਟਰ ਕੀਤਾ ਸੀ, ਤਾਂ ਪਹਿਲਾਂ Honeygain ਦੀ ਪਾਸਵਰਡ ਰੀਸੈੱਟ ਪ੍ਰਕਿਰਿਆ ਰਾਹੀਂ ਪਾਸਵਰਡ ਸੈੱਟ ਕਰੋ। [ਸਾਡੇ ਰੈਫ਼ਰਲ ਲਿੰਕ ਰਾਹੀਂ ਰਜਿਸਟਰ ਕਰੋ](https://r.honeygain.me/HONEY9149D) · [Honeygain ਪਾਸਵਰਡ ਰੀਸੈੱਟ ਕਰਨ ਦੀਆਂ ਹਦਾਇਤਾਂ](https://support.honeygain.com/hc/en-us/articles/30688479726876-Can-t-log-in-Reset-your-password-or-use-social-login)

## Docker ਇੰਸਟਾਲ ਕਰੋ

Linux ਉੱਤੇ Docker Engine ਜਾਂ ਸਮਰਥਿਤ Windows ਜਾਂ macOS ਹੋਸਟ ਉੱਤੇ Docker Desktop ਇੰਸਟਾਲ ਕਰੋ। ਇਮੇਜ ਡਾਊਨਲੋਡ ਕਰੋ ਅਤੇ ਸ਼ਰਤਾਂ ਸਵੀਕਾਰ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਨ੍ਹਾਂ ਨੂੰ ਪੜ੍ਹੋ। [Docker ਇੰਸਟਾਲ ਕਰਨ ਦੀਆਂ ਹਦਾਇਤਾਂ](https://docs.docker.com/get-started/get-docker/) · [Docker ਉੱਤੇ Honeygain ਸੈੱਟਅੱਪ](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker)

```bash
docker pull honeygain/honeygain
docker run --rm honeygain/honeygain -tou-get
```

{{< section-alias "ਡਕਰ-ਕਟਨਰ-ਇਸਟਲ-ਕਰ" "ਡਕਰ-ਇਸਟਲ-ਕਰ" "ਵਡਓ-ਟਊਟਰਅਲ" >}}

## ਕੰਟੇਨਰ ਚਲਾਓ

ਜੇ ਤੁਸੀਂ ਸ਼ਰਤਾਂ ਸਵੀਕਾਰ ਕਰਦੇ ਹੋ ਤਾਂ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ Bash ਵਿੱਚ ਚਲਾਓ। `ACCOUNT_EMAIL` ਦੀ ਥਾਂ ਆਪਣਾ ਈਮੇਲ ਪਤਾ ਅਤੇ `DEVICE_NAME` ਦੀ ਥਾਂ ਅਜਿਹਾ ਨਾਂ ਲਿਖੋ ਜੋ ਤੁਹਾਡੇ ਖਾਤੇ ਵਿੱਚ ਕਿਸੇ ਹੋਰ ਡਿਵਾਈਸ ਲਈ ਵਰਤਿਆ ਨਹੀਂ ਗਿਆ। ਜਿੱਥੇ ਟਾਈਪ ਕੀਤੇ ਅੱਖਰ ਦਿਖਾਈ ਨਹੀਂ ਦਿੰਦੇ, ਉੱਥੇ ਆਪਣਾ Honeygain ਪਾਸਵਰਡ ਦਿਓ। ਇਸ ਉਦਾਹਰਨ ਵਿੱਚ ਕੰਟੇਨਰ ਪਿਛੋਕੜ ਵਿੱਚ ਚੱਲਦਾ ਹੈ ਅਤੇ ਆਪਣੇ ਆਪ ਮੁੜ ਚਾਲੂ ਨਹੀਂ ਹੁੰਦਾ।

```bash
(
  IFS= read -r -s -p 'Honeygain: ' HG_PASSWORD || exit 1
  printf '\n'
  docker run --detach --name honeygain honeygain/honeygain \
    -tou-accept -email 'ACCOUNT_EMAIL' -pass "$HG_PASSWORD" -device 'DEVICE_NAME'
)
```

ਇਸ ਤਰੀਕੇ ਨਾਲ ਪਾਸਵਰਡ ਤੁਹਾਡੇ ਟਾਈਪ ਕੀਤੇ ਕਮਾਂਡ ਵਿੱਚ ਸਿੱਧਾ ਨਹੀਂ ਲਿਖਿਆ ਜਾਂਦਾ। Docker ਫਿਰ ਵੀ ਐਪ ਦੇ ਆਰਗੂਮੈਂਟ ਕੰਟੇਨਰ ਦੀਆਂ ਸੈਟਿੰਗਾਂ ਵਿੱਚ ਸੰਭਾਲਦਾ ਹੈ। ਜਿਸ ਕੋਲ Docker ਰਾਹੀਂ ਇਸ ਕੰਟੇਨਰ ਦੀ ਜਾਂਚ ਕਰਨ ਦੀ ਇਜਾਜ਼ਤ ਹੈ, ਉਸ ਕੋਲ ਇਨ੍ਹਾਂ ਆਰਗੂਮੈਂਟਾਂ ਤੱਕ ਵੀ ਪਹੁੰਚ ਹੈ। Honeygain ਲਈ ਵੱਖਰਾ ਪਾਸਵਰਡ ਅਤੇ ਭਰੋਸੇਯੋਗ Docker ਹੋਸਟ ਵਰਤੋ। ਲਾਗਇਨ ਵੇਰਵੇ ਅਤੇ ਜਾਂਚ ਦਾ ਅਜਿਹਾ ਆਉਟਪੁੱਟ ਜਿਸ ਵਿੱਚ ਸੰਵੇਦਨਸ਼ੀਲ ਜਾਣਕਾਰੀ ਲੁਕਾਈ ਨਹੀਂ ਗਈ, ਸਕ੍ਰਿਪਟਾਂ, ਸਕ੍ਰੀਨਸ਼ਾਟਾਂ ਜਾਂ ਸਹਾਇਤਾ ਬੇਨਤੀਆਂ ਵਿੱਚ ਸ਼ਾਮਲ ਨਾ ਕਰੋ। [Docker ਵਿੱਚ ਜਾਂਚ ਬਾਰੇ ਦਸਤਾਵੇਜ਼](https://docs.docker.com/engine/cli/formatting/)

## ਡਿਵਾਈਸ ਦੀ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

```bash
docker ps --filter 'name=^/honeygain$'
```

ਦੇਖੋ ਕਿ ਸਥਿਤੀ `Up` (ਚੱਲ ਰਿਹਾ ਹੈ) ਦਿਖਾਉਂਦੀ ਹੈ। Honeygain ਡੈਸ਼ਬੋਰਡ ਵਿੱਚ ਸਾਈਨ ਇਨ ਕਰੋ ਅਤੇ ਡਿਵਾਈਸਾਂ ਦੀ ਸੂਚੀ ਵਿੱਚ ਉਹੀ ਨਾਂ ਲੱਭੋ ਜੋ ਤੁਸੀਂ `DEVICE_NAME` ਲਈ ਦਿੱਤਾ ਸੀ। ਸਿਰਫ਼ Docker ਕੰਟੇਨਰ ਚੱਲਣ ਨਾਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਹੁੰਦੀ। ਜੇ ਡਿਵਾਈਸ ਸੂਚੀ ਵਿੱਚ ਨਹੀਂ ਹੈ ਤਾਂ ਸਾਈਨ ਇਨ ਜਾਂ ਨੈੱਟਵਰਕ ਦੀਆਂ ਗਲਤੀਆਂ ਲਈ ਆਪਣੇ ਹੋਸਟ ਉੱਤੇ ਕੰਟੇਨਰ ਦੇ ਲੌਗ ਜਾਂਚੋ। ਜੇ Honeygain `Network overused` (ਨੈੱਟਵਰਕ ਦੀ ਵਰਤੋਂ ਦੀ ਸੀਮਾ ਪਾਰ) ਦਿਖਾਉਂਦਾ ਹੈ ਤਾਂ ਦੁਬਾਰਾ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਸੇ ਜਨਤਕ IP ਪਤੇ ਤੋਂ ਸਾਂਝਾ ਕਰ ਰਹੀ ਦੂਜੀ Honeygain ਡਿਵਾਈਸ ਬੰਦ ਕਰੋ। [Honeygain ਡੈਸ਼ਬੋਰਡ](https://dashboard.honeygain.com/) · [ਨੈੱਟਵਰਕ ਦੀ ਵਰਤੋਂ ਦੀ ਸੀਮਾ ਬਾਰੇ ਮਦਦ](https://support.honeygain.com/hc/en-us/articles/30688404694428-Error-Network-overused)

```bash
docker logs --tail 50 honeygain
```

{{< section-alias "ਨਤਜ" >}}

## ਸਾਂਝ ਬੰਦ ਕਰੋ

ਕੰਟੇਨਰ ਬੰਦ ਕਰੋ ਅਤੇ ਉੱਪਰ ਦਿੱਤੀ ਸਥਿਤੀ ਜਾਂਚ ਮੁੜ ਚਲਾਓ। ਚੱਲ ਰਹੇ ਕੰਟੇਨਰਾਂ ਦੀ ਸੂਚੀ ਵਿੱਚ Honeygain ਦੀ ਕਤਾਰ ਹੁਣ ਨਹੀਂ ਦਿਖਣੀ ਚਾਹੀਦੀ।

```bash
docker stop honeygain
docker ps --filter 'name=^/honeygain$'
```

ਜੇ ਇਸ ਸੈੱਟਅੱਪ ਦੀ ਅੱਗੇ ਲੋੜ ਨਹੀਂ ਹੈ ਤਾਂ ਸੰਭਾਲੀਆਂ ਸੈਟਿੰਗਾਂ ਮਿਟਾਉਣ ਲਈ ਬੰਦ ਕੰਟੇਨਰ ਹਟਾਓ। Honeygain ਗੈਰਸਰਗਰਮ ਡਿਵਾਈਸਾਂ ਨੂੰ ੧੪ ਦਿਨਾਂ ਬਾਅਦ ਡੈਸ਼ਬੋਰਡ ਤੋਂ ਹਟਾ ਦਿੰਦਾ ਹੈ। [Docker ਉੱਤੇ Honeygain ਦਾ ਪ੍ਰਬੰਧਨ](https://support.honeygain.com/hc/en-us/articles/30688479267868-How-to-run-Honeygain-on-Docker) · [ਡਿਵਾਈਸਾਂ ਹਟਾਉਣ ਦੀ ਨੀਤੀ](https://support.honeygain.com/hc/en-us/articles/30688346556956-How-many-devices-can-I-use-and-how-do-I-manage-them)

```bash
docker rm honeygain
```

[ਇੰਟਰਨੈੱਟ ਕਨੈਕਸ਼ਨ ਸਾਂਝਾ ਕਰਨ ਵਾਲੀਆਂ ਐਪਾਂ ਨੂੰ ਸੁਰੱਖਿਅਤ ਕਿਵੇਂ ਕਰੀਏ](https://simeononsecurity.com/other/how-to-secure-internet-sharing-applications/)
