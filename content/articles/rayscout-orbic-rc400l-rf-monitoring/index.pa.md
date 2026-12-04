---
title: "Orbic RC400L ਉੱਤੇ RayScout: Wi-Fi ਅਤੇ ਸੈਲੂਲਰ ਨਿਗਰਾਨੀ"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "ਜਾਣੋ ਕਿ RayScout, Orbic RC400L ਦੀਆਂ Wi-Fi ਅਤੇ ਸੈਲੂਲਰ ਨਿਰੀਖਣਾਂ ਨੂੰ EFF Rayhunter ਚੇਤਾਵਨੀਆਂ ਨਾਲ ਕਿਵੇਂ ਜੋੜਦਾ ਹੈ।"
genre: ["ਵਾਇਰਲੈੱਸ ਸੁਰੱਖਿਆ", "ਪਰਦੇਦਾਰੀ", "ਨੈੱਟਵਰਕ ਜਾਂਚ"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Wi-Fi ਨਿਗਰਾਨੀ", "ਸੈਲੂਲਰ ਸੁਰੱਖਿਆ"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "ਇੱਕ ਛੋਟੇ ਹੌਟਸਪੌਟ ਦੇ ਨਾਲ ਵੱਖਰੇ Wi-Fi ਅਤੇ ਸੈਲੂਲਰ ਸਿਗਨਲ ਨਮੂਨਿਆਂ ਦੀ ਸੰਪਾਦਕੀ ਤਸਵੀਰ।"
coverCaption: ""
---
RayScout, Orbic RC400L ਨੂੰ Wi-Fi ਅਤੇ ਸੈਲੂਲਰ ਨਿਰੀਖਣਾਂ ਲਈ ਸਥਾਨਕ ਡੈਸ਼ਬੋਰਡ ਬਣਾਉਂਦਾ ਹੈ। AnubisDarkwatch ਦਾ ਸੁਤੰਤਰ Go ਪ੍ਰੋਜੈਕਟ EFF Rayhunter ਦੇ ਨਾਲ ਚੱਲਦਾ ਹੈ ਅਤੇ Rayhunter ਦੀਆਂ ਚੁਣੀਆਂ ਚੇਤਾਵਨੀਆਂ ਲਿਆਉਂਦਾ ਹੈ। ਇਸ ਦਾ ਮੁੱਖ ਫਾਇਦਾ ਸੰਦਰਭ ਹੈ। ਤੁਸੀਂ ਨੇੜਲੇ ਵਾਇਰਲੈੱਸ ਮਾਹੌਲ ਅਤੇ Rayhunter ਦੇ ਨਤੀਜੇ ਇੱਕ ਥਾਂ ਵੇਖਦੇ ਹੋ, ਫਿਰ ਅਸਲ ਸੈਲੂਲਰ ਰਿਕਾਰਡਿੰਗ ਜਾਂਚਣ ਲਈ Rayhunter ਖੋਲ੍ਹਦੇ ਹੋ। [RayScout ਪ੍ਰੋਜੈਕਟ](https://github.com/anubisdarkwatch/RayScout)

ਜੇ ਤੁਸੀਂ ਸਿਰਫ਼ ਸੈਲੂਲਰ ਨਿਗਰਾਨੀ ਦੀ ਖੋਜ ਕਰਦੇ ਹੋ, ਤਾਂ Rayhunter ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। ਜਦੋਂ Wi-Fi ਨਿਰੀਖਣ, ਟਿਕਾਣੇ ਨਾਲ ਜੁੜੇ ਨਿਰਯਾਤ ਜਾਂ ਵਿਕਲਪੀ Bluetooth ਸੈਂਸਰ ਕਿਸੇ ਖਾਸ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਮਦਦ ਕਰਨ, ਤਾਂ RayScout ਸ਼ਾਮਲ ਕਰੋ। ਇਹ ਜਾਣ-ਪਛਾਣ 2 ਦਸੰਬਰ 2026 ਨੂੰ ਜਾਰੀ RayScout ਸੰਸਕਰਣ 1.0.1 ਬਾਰੇ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਟੈਗ ਕੀਤੇ ਸਰੋਤ ਕੋਡ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦਸਤਾਵੇਜ਼ਾਂ ਤੋਂ ਹਨ। [RayScout 1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## RayScout ਕੀ ਵੇਖਦਾ ਹੈ

| ਇਨਪੁੱਟ | ਆਮ RC400L | ਕੀ ਉਮੀਦ ਕਰਨੀ ਹੈ |
| --- | --- | --- |
| Wi-Fi | ਹਾਂ | 2.4 ਅਤੇ 5 GHz ਐਕਸੈੱਸ ਪੁਆਇੰਟਾਂ ਦੇ ਨਿਰੀਖਣ, MAC ਪਤੇ ਦੇ ਪ੍ਰੀਫਿਕਸਾਂ ਤੋਂ ਵਿਕਰੇਤਾ ਦੇ ਸੰਕੇਤਾਂ ਸਮੇਤ। |
| ਸੈਲੂਲਰ | ਹਾਂ | ਮੋਡਮ ਤੋਂ ਸੈੱਲ ਜਾਣਕਾਰੀ ਅਤੇ Rayhunter ਚੇਤਾਵਨੀਆਂ ਦਾ ਵੱਖਰਾ ਸਾਰ। |
| Bluetooth Low Energy | ਸੈਂਸਰ ਸ਼ਾਮਲ ਕਰੋ | ਦਸਤਾਵੇਜ਼ੀ XIAO ESP32-S3 ਸਾਥੀ ਡਿਵਾਈਸ Bluetooth ਨਿਰੀਖਣ ਹੱਬ ਨੂੰ ਭੇਜਦੀ ਹੈ। |
| GPS | ਟਿਕਾਣੇ ਦਾ ਸਰੋਤ ਸ਼ਾਮਲ ਕਰੋ | ਫ਼ੋਨ ਜਾਂ ਅਨੁਕੂਲ ਸਾਥੀ ਭੂਗੋਲਿਕ ਲੌਗਿੰਗ ਲਈ ਸਥਿਤੀ ਦਿੰਦਾ ਹੈ। |
| LoRa | ਅਨੁਕੂਲ ਹਾਰਡਵੇਅਰ ਸ਼ਾਮਲ ਕਰੋ | ਵਿਕਲਪੀ Wio-SX1262 ਰੀਲੇ ਰੇਡੀਓ ਰਾਹੀਂ ਚੇਤਾਵਨੀਆਂ ਭੇਜਦਾ ਹੈ। |

RayScout ਹੌਟਸਪੌਟ ਦੇ Wi-Fi ਸਕੈਨਿੰਗ ਸਾਧਨ ਵਰਤਦਾ ਹੈ ਅਤੇ ਸੈੱਲ ਜਾਣਕਾਰੀ ਲਈ ਮੋਡਮ ਤੋਂ ਨਿਯਮਤ ਪੁੱਛਗਿੱਛ ਕਰਦਾ ਹੈ। Wi-Fi ਸਕੈਨ ਆਮ probe ਟ੍ਰੈਫਿਕ ਭੇਜ ਸਕਦਾ ਹੈ। ਚੇਤਾਵਨੀਆਂ ਲਈ ਵਰਤਣ ਵੇਲੇ LoRa ਰੀਲੇ ਪ੍ਰਸਾਰਿਤ ਕਰਦਾ ਹੈ। RC400L ਇੱਕ LTE ਹੌਟਸਪੌਟ ਹੈ। ਨਵੇਂ ਸੈਲੂਲਰ ਖੇਤਰ ਪੜ੍ਹਨ ਲਈ RayScout ਦਾ ਸਮਰਥਨ Orbic ਵਿੱਚ 5G ਰੇਡੀਓ ਨਹੀਂ ਜੋੜਦਾ। [ਟੈਗ ਕੀਤੇ RayScout ਦਸਤਾਵੇਜ਼](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Orbic Speed 4G ਮੈਨੂਅਲ](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Rayhunter ਇੰਸਟਾਲ ਕਿਉਂ ਰੱਖਣਾ ਹੈ

**Rayhunter ਹੌਟਸਪੌਟ ਦੇ ਆਪਣੇ ਸੈਲੂਲਰ ਸਿਗਨਲਿੰਗ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰਦਾ ਹੈ** ਅਤੇ ਸੈੱਲ-ਸਾਈਟ ਸਿਮੂਲੇਟਰਾਂ ਨਾਲ ਜੁੜੇ ਨਮੂਨੇ ਲੱਭਦਾ ਹੈ। **RayScout Rayhunter ਦੇ ਚੁਣੇ ਨਤੀਜਿਆਂ ਦਾ ਸਾਰ ਦਿੰਦਾ ਹੈ** ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਆਪਣੇ ਨਿਰੀਖਣਾਂ ਦੇ ਨਾਲ ਰੱਖਦਾ ਹੈ। ਜਦੋਂ ਹਿਊਰਿਸਟਿਕ ਦਾ ਨਾਮ, ਸਮਾਂ ਜਾਂ ਕੈਪਚਰ ਚਾਹੀਦਾ ਹੋਵੇ, Rayhunter ਵਿੱਚ ਅਸਲ ਰਿਕਾਰਡਿੰਗ ਖੋਲ੍ਹੋ। RayScout ਵਿੱਚ ਸੈੱਲ ਬਦਲਣਾ ਅਤੇ Rayhunter ਚੇਤਾਵਨੀ ਵੱਖਰੇ ਸਬੂਤ ਹਨ। ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਨੇੜਲੇ ਟ੍ਰਾਂਸਮੀਟਰ ਦਾ ਓਪਰੇਟਰ ਨਹੀਂ ਦੱਸਦਾ। [EFF ਵੱਲੋਂ Rayhunter ਦੀ ਜਾਣ-ਪਛਾਣ](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [ਸ਼ੁਰੂਆਤੀ ਤੈਨਾਤੀਆਂ ਵਿੱਚ EFF ਦੇ ਨਤੀਜੇ](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

ਮੰਨੋ mesh ਨੋਡ ਜੋੜਨ ਮਗਰੋਂ ਤੁਹਾਡਾ ਆਪਣਾ ਐਕਸੈੱਸ ਪੁਆਇੰਟ ਦੂਜੇ ਰੇਡੀਓ ਪਤੇ ਹੇਠ ਦਿਸਦਾ ਹੈ। RayScout ਨਿਰੀਖਣਾਂ ਦੀ ਤੁਲਨਾ ਕਰਨ ਲਈ ਥਾਂ ਦਿੰਦਾ ਹੈ। ਨਵੀਂ ਐਂਟਰੀ ਨੂੰ ਅਣਉਮੀਦ ਮੰਨਣ ਤੋਂ ਪਹਿਲਾਂ ਰਾਊਟਰ ਦੀ ਰੇਡੀਓ ਸੂਚੀ ਵੇਖੋ। ਜੇ Rayhunter ਉਸੇ ਸਮੇਂ ਸੈਲੂਲਰ ਘਟਨਾ ਦੱਸੇ, ਤਾਂ ਉਸ ਦੀ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਜਾਂਚ ਅਤੇ ਦਰਜ ਕਰੋ। ਸਿਰਫ਼ ਸਮਾਂ ਮਿਲਣਾ ਦੋਹਾਂ ਨੂੰ ਜੋੜਨ ਦਾ ਆਧਾਰ ਨਹੀਂ।

## ਡੈਸ਼ਬੋਰਡ ਪੜ੍ਹੋ ਅਤੇ ਨਿਰਯਾਤ ਸੰਭਾਲੋ

Orbic ਦੇ ਨਿੱਜੀ Wi-Fi 'ਤੇ RayScout ਲਈ **`http://192.168.1.1:8090`** ਅਤੇ Rayhunter ਲਈ **`http://192.168.1.1:8080`** ਖੋਲ੍ਹੋ। ਦੋਵੇਂ HTTP ਵਰਤਦੇ ਹਨ। ਹੌਟਸਪੌਟ Wi-Fi ਨੂੰ ਪਹੁੰਚ ਦੀ ਹੱਦ ਮੰਨੋ ਅਤੇ ਇੰਟਰਫੇਸਾਂ ਨੂੰ ਸਾਂਝੇ ਜਾਂ ਜਨਤਕ ਨੈੱਟਵਰਕਾਂ ਉੱਤੇ ਨਾ ਖੋਲ੍ਹੋ। RayScout ਸਰਵਰ ਨਿਰੀਖਣਾਂ ਦੇ ਨਾਲ ਸੈਟਿੰਗਾਂ ਅਤੇ ਨਿਰਯਾਤ ਕਾਰਵਾਈਆਂ ਵੀ ਦਿੰਦਾ ਹੈ। [RayScout ਡੈਸ਼ਬੋਰਡ ਦਸਤਾਵੇਜ਼](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Rayhunter ਵੈੱਬ UI ਗਾਈਡ](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout **WiGLE CSV, GeoJSON ਅਤੇ KML** ਨਿਰਯਾਤ ਦਿੰਦਾ ਹੈ ਅਤੇ ਚਾਹੋ ਤਾਂ ਤੀਜੀਆਂ ਸੇਵਾਵਾਂ ਉੱਤੇ ਡਾਟਾ ਭੇਜਦਾ ਹੈ। ਸਥਾਨਕ ਨਿਰਯਾਤ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। ਸਾਂਝਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਕੋਆਰਡੀਨੇਟ ਅਤੇ ਰੇਡੀਓ ਪਛਾਣਾਂ ਵੇਖੋ। ਆਪਣੇ ਸਾਮਾਨ ਨੇੜੇ ਇਕੱਠਾ ਕੀਤਾ ਰਿਕਾਰਡ ਵੀ ਨੇੜਲੇ ਨੈੱਟਵਰਕ ਸ਼ਾਮਲ ਕਰ ਸਕਦਾ ਹੈ ਜਾਂ ਨਿਰੀਖਣਾਂ ਨੂੰ ਤੁਹਾਡੇ ਘਰ ਜਾਂ ਯਾਤਰਾ ਰੂਟ ਨਾਲ ਜੋੜ ਸਕਦਾ ਹੈ। [ਟੈਗ ਕੀਤੇ RayScout ਦਸਤਾਵੇਜ਼](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

**ਸਿਰਫ਼ ਸਥਾਨਕ ਕੰਮ** ਲਈ ਅੱਪਲੋਡ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਖਾਲੀ ਛੱਡੋ ਅਤੇ **Live Map & Radar (ਲਾਈਵ ਨਕਸ਼ਾ ਅਤੇ ਰਡਾਰ)** ਖੋਲ੍ਹਣ ਤੋਂ ਪਹਿਲਾਂ ਇੰਟਰਨੈੱਟ ਪਹੁੰਚ ਰੋਕੋ। ਟੈਬ ਮੂਲ ਰੂਪ ਵਿੱਚ Street Map (ਗਲੀਆਂ ਦਾ ਨਕਸ਼ਾ) ਖੋਲ੍ਹਦਾ ਹੈ ਅਤੇ ਟਿਕਾਣਾ ਮਿਲਣ 'ਤੇ ਬਾਹਰੀ ਨਕਸ਼ਾ ਟਾਈਲਾਂ ਮੰਗਦਾ ਹੈ। RSSI ਰਡਾਰ ਦ੍ਰਿਸ਼ ਆਫ਼ਲਾਈਨ ਕੰਮ ਕਰਦਾ ਹੈ। [RayScout ਨਕਸ਼ੇ ਅਤੇ ਰਡਾਰ ਦਾ ਸਰੋਤ](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## ਅਗਲਾ ਕਦਮ ਚੁਣੋ

ਨਕਲੀ ਡੈਸ਼ਬੋਰਡ ਚਲਾਉਣ ਜਾਂ ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਬੰਧਿਤ RC400L ਵਿੱਚ ਹੱਬ ਜੋੜਨ ਲਈ [RayScout ਸੈਟਅੱਪ ਗਾਈਡ](/articles/install-rayscout-orbic-rc400l/) ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। DagShell ਦੀ ਭੂਮਿਕਾ ਅਤੇ ਹਰ ਸੇਵਾ ਜਾਂਚਣ ਦਾ ਕ੍ਰਮ ਜਾਣਨ ਲਈ [ਤਿੰਨ ਡੈਸ਼ਬੋਰਡਾਂ ਵਾਲੀ Orbic ਪਰਦੇਦਾਰੀ ਲੈਬ](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) ਵੇਖੋ। [Rayhunter ਡਿਵਾਈਸ ਤੁਲਨਾ](/articles/rayhunter-device-comparison-2026-complete-review/) ਹਾਰਡਵੇਅਰ ਚੋਣਾਂ ਦੱਸਦੀ ਹੈ। [Rayhunter ਸੁਰੱਖਿਆ ਵਿਸ਼ਲੇਸ਼ਣ ਗਾਈਡ](/articles/rayhunter-security-analysis-best-practices-2026/) ਰਿਕਾਰਡਿੰਗਾਂ ਦੀ ਜਾਂਚ ਸਮਝਾਉਂਦੀ ਹੈ।

**ਸਟੋਰ ਜਾਣਕਾਰੀ।** ਤਿਆਰ Orbic ਲਈ [ਚੁਣੇ ਜਾ ਸਕਣ ਵਾਲੇ ਫਰਮਵੇਅਰ ਵਾਲੀ STS Collective ਸੂਚੀ](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition) ਵੇਖੋ। DagShell ਵਿਕਲਪ ਵਾਲੀਆਂ ਸੂਚੀਆਂ ਵਿੱਚ RayScout ਲੱਭੋ ਅਤੇ ਆਰਡਰ ਤੋਂ ਪਹਿਲਾਂ ਫਰਮਵੇਅਰ ਚੋਣ ਪੱਕੀ ਕਰੋ। ਯੋਗ ਚੀਜ਼ਾਂ ਉੱਤੇ 20% ਤੱਕ ਛੋਟ ਲਈ **SIMEONONSECURITY** ਵਰਤੋ।
