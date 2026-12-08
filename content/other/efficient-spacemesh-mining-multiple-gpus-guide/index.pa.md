---
title: "ਕਈ GPU ਨਾਲ ਕੁਸ਼ਲ Spacemesh ਮਾਈਨਿੰਗ"
date: 2023-08-18
lastmod: 2026-12-08
toc: true
draft: false
description: "ਵਾਤਾਵਰਣ-ਅਨੁਕੂਲ PoST ਐਲਗੋਰਿਦਮ ਨਾਲ ਕਈ GPU ਵਰਤ ਕੇ ਆਪਣੀ Spacemesh ਮਾਈਨਿੰਗ ਨੂੰ ਬਿਹਤਰ ਬਣਾਉਣਾ ਅਤੇ ਇਨਾਮ ਵਧਾਉਣਾ ਸਿੱਖੋ।"
genre: ["ਕ੍ਰਿਪਟੋਕਰੰਸੀ", "ਬਲਾਕਚੇਨ", "ਮਾਈਨਿੰਗ", "ਤਕਨਾਲੋਜੀ", "ਵਿਕੇਂਦਰੀਕ੍ਰਿਤ", "GPU ਮਾਈਨਿੰਗ", "ਸਪੇਸ-ਟਾਈਮ ਦਾ ਸਬੂਤ", "ਵਾਤਾਵਰਣ-ਅਨੁਕੂਲ", "ਕ੍ਰਿਪਟੋ ਸੁਝਾਅ", "ਡਿਜੀਟਲ ਸੰਪੱਤੀ"]
tags: ["Spacemesh", "ਮਾਈਨਿੰਗ", "GPU", "ਸਪੇਸ-ਟਾਈਮ ਦਾ ਸਬੂਤ", "ਕ੍ਰਿਪਟੋਕਰੰਸੀ", "ਬਲਾਕਚੇਨ", "ਵਾਤਾਵਰਣ-ਅਨੁਕੂਲ", "ਵਿਕੇਂਦਰੀਕ੍ਰਿਤ", "PoST ਐਲਗੋਰਿਦਮ", "ਮਾਈਨਿੰਗ ਗਾਈਡ", "ਕ੍ਰਿਪਟੋ ਸੁਝਾਅ", "ਇਨਾਮ", "ਅਨੁਕੂਲਨ", "ਊਰਜਾ-ਕੁਸ਼ਲ", "GPU ਮਾਈਨਿੰਗ", "ਡਿਜੀਟਲ ਸੰਪੱਤੀ", "ਤਕਨਾਲੋਜੀ", "ਵਿਕੇਂਦਰੀਕਰਨ", "ਸਪੇਸ ਦਾ ਸਬੂਤ", "ਸਪੇਸ-ਟਾਈਮ ਮਾਈਨਿੰਗ", "ਮਾਈਨਿੰਗ ਕੁਸ਼ਲਤਾ ਵਧਾਉਣਾ", "ਵਾਤਾਵਰਣ-ਅਨੁਕੂਲ ਕ੍ਰਿਪਟੋਕਰੰਸੀ", "Spacemesh ਨੈੱਟਵਰਕ", "GPU ਮਾਈਨਿੰਗ ਸੈੱਟਅੱਪ", "ਕਈ GPU ਨਾਲ ਮਾਈਨਿੰਗ", "ਵਿਕੇਂਦਰੀਕ੍ਰਿਤ ਬਲਾਕਚੇਨ ਮਾਈਨਿੰਗ", "ਕ੍ਰਿਪਟੋ ਮਾਈਨਿੰਗ ਸੁਝਾਅ", "ਕੁਸ਼ਲ GPU ਮਾਈਨਿੰਗ", "ਸਪੇਸ-ਟਾਈਮ ਦਾ ਸਬੂਤ ਐਲਗੋਰਿਦਮ", "ਕ੍ਰਿਪਟੋਕਰੰਸੀ ਇਨਾਮ"]
cover: "/img/cover/spacemesh-mining-gpus.webp"
coverAlt: "ਕਾਰਟੂਨ ਸ਼ੈਲੀ ਦਾ ਇੱਕ ਚਿੱਤਰ ਜਿਸ ਵਿੱਚ ਕਈ GPU ਮਿਲ ਕੇ Spacemesh ਮਾਈਨ ਕਰਦੇ ਦਿਖਾਏ ਗਏ ਹਨ।"
coverCaption: "ਸਮਝਦਾਰੀ ਨਾਲ ਮਾਈਨ ਕਰੋ, ਵਧੇਰੇ ਹਰਿਆ-ਭਰਿਆ ਮਾਈਨ ਕਰੋ!"
ref: ["/other/spacemesh-mining-eco-friendly-decentralized-rewards"]
---

## ਜਾਣ-ਪਛਾਣ

Spacemesh ਇੱਕ ਕ੍ਰਾਂਤੀਕਾਰੀ ਕ੍ਰਿਪਟੋਕਰੰਸੀ ਪਲੇਟਫਾਰਮ ਹੈ ਜੋ ਮਾਈਨਿੰਗ ਲਈ "ਸਪੇਸ-ਟਾਈਮ ਦਾ ਸਬੂਤ" (PoST) ਨਾਮਕ ਊਰਜਾ-ਕੁਸ਼ਲ ਸਹਿਮਤੀ ਐਲਗੋਰਿਦਮ ਵਰਤਦਾ ਹੈ ਅਤੇ Bitcoin ਵਰਗੀਆਂ ਰਵਾਇਤੀ ਵਰਕ ਦੇ ਸਬੂਤ (PoW) ਕ੍ਰਿਪਟੋਕਰੰਸੀਆਂ ਦਾ ਵਾਤਾਵਰਣ-ਅਨੁਕੂਲ ਬਦਲ ਪੇਸ਼ ਕਰਦਾ ਹੈ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਕਈ GPU ਹਨ ਅਤੇ ਤੁਹਾਨੂੰ Spacemesh ਮਾਈਨਿੰਗ ਵਿੱਚ ਦਿਲਚਸਪੀ ਹੈ, ਤਾਂ ਇਹ ਵਿਸਥਾਰਤ ਗਾਈਡ ਤਾਕਤਵਰ postcli ਐਪਲੀਕੇਸ਼ਨ ਵਰਤ ਕੇ ਆਪਣੀ ਮਾਈਨਿੰਗ ਸਮਰੱਥਾ ਵਧਾਉਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਤੁਹਾਡੀ ਅਗਵਾਈ ਕਰੇਗੀ।

{{< youtube id="_-OLJi3-038" >}}

## SpaceMesh ਮਾਈਨਿੰਗ ਦੇ ਪੜਾਅ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀਆਂ ਲੋੜਾਂ

### SpaceMesh ਦਾ ਪਹਿਲਾ ਮਾਈਨਿੰਗ ਪੜਾਅ: ਸਟੋਰੇਜ ਦੀ ਪਲਾਟਿੰਗ

*Spacemesh ਮਾਈਨਿੰਗ ਦਾ ਸਫ਼ਰ ਸਟੋਰੇਜ ਦੀ ਪਲਾਟਿੰਗ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਜੋ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਪਹਿਲਾ ਕਦਮ ਹੈ।*

- *ਲੋੜਾਂ:* ਵਧੀਆ ਪਲਾਟਿੰਗ ਲਈ ਇੱਕ **ਉੱਚ-ਪ੍ਰਦਰਸ਼ਨ GPU** ਜ਼ਰੂਰੀ ਹੈ, ਅਤੇ GTX 4090 ਸਭ ਤੋਂ ਤੇਜ਼ ਵਿਕਲਪ ਹੈ। **ਧਿਆਨ ਦਿਓ** ਕਿ **1TB ਪਲਾਟ ਕਰਨ ਵਿੱਚ ਆਮ ਤੌਰ 'ਤੇ ਲਗਭਗ 2 ਦਿਨ** ਲੱਗਦੇ ਹਨ। ਕਈ GPU ਨਾਲ ਪਲਾਟਿੰਗ ਮੂਲ ਰੂਪ ਵਿੱਚ ਸਮਰਥਿਤ ਨਹੀਂ ਹੈ, ਪਰ ਕਮਿਊਨਿਟੀ ਦੀਆਂ ਨਵੀਨ ਸਕ੍ਰਿਪਟਾਂ ਨੇ ਇਹ ਸਮਰੱਥਾ ਚਾਲੂ ਕਰ ਦਿੱਤੀ ਹੈ।

### SpaceMesh ਦਾ ਦੂਜਾ ਮਾਈਨਿੰਗ ਪੜਾਅ: ਮੌਜੂਦਾ ਸਟੋਰੇਜ ਵਿੱਚ ਸਬੂਤ ਲੱਭਣਾ

*ਹਰ 14 ਦਿਨਾਂ ਵਿੱਚ ਸਮੈਸ਼ਰਾਂ ਨੂੰ ਮੌਜੂਦਾ ਸਟੋਰੇਜ ਦੇ ਅੰਦਰ ਸਬੂਤ ਲੱਭਣ ਦਾ ਮੌਕਾ ਮਿਲਦਾ ਹੈ, ਇੱਕ ਅਜਿਹੀ ਪ੍ਰਕਿਰਿਆ ਜਿਸ ਲਈ ਹਾਰਡਵੇਅਰ ਦੇ ਖਾਸ ਪੱਖਾਂ ਵੱਲ ਬਾਰੀਕ ਧਿਆਨ ਲੋੜੀਂਦਾ ਹੈ।*

- *ਪ੍ਰਕਿਰਿਆ ਦਾ ਸੰਖੇਪ:* ਡਿਸਕ ਪੜ੍ਹੀ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਆਉਣ ਵਾਲੀ ਮਿਆਦ ਵਿੱਚ ਭਾਗੀਦਾਰੀ ਅਤੇ ਬਾਅਦ ਦੇ ਇਨਾਮਾਂ ਲਈ ਯੋਗ ਹੋਣ ਲਈ CPU ਨੂੰ ਸਟੋਰੇਜ ਦੇ ਅੰਦਰ ਸਬੂਤ ਲੱਭਣਾ ਪੈਂਦਾ ਹੈ। ਮਹੱਤਵਪੂਰਨ ਕਾਰਕਾਂ ਵਿੱਚ **CPU ਨਿਰਧਾਰਨ** ਅਤੇ **ਡਿਸਕ ਪੜ੍ਹਨ ਦੀ ਗਤੀ** ਸ਼ਾਮਲ ਹਨ।

- *ਸਭ ਤੋਂ ਵਧੀਆ ਹਾਰਡਵੇਅਰ:* ਹਾਲੀਆ **Ryzen ਕੋਰ** ਵਰਤਣ ਨਾਲ ਇਸ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਕੁਸ਼ਲਤਾ ਨਾਲ ਸੰਭਾਲਿਆ ਜਾ ਸਕਦਾ ਹੈ ਅਤੇ ਇੱਕ ਘੰਟੇ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ **256GB** ਸਬੂਤ ਪ੍ਰਾਪਤ ਹੁੰਦਾ ਹੈ। ਪੂਰੀ ਵਿੰਡੋ ਪ੍ਰਤੀ CPU ਕੋਰ 12 x 256GB ਦੀ ਆਗਿਆ ਦਿੰਦੀ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਉਣਾ ਜ਼ਰੂਰੀ ਹੈ ਕਿ ਤੁਹਾਡੇ ਸਿਸਟਮ ਵਿੱਚ ਲੋੜੀਂਦੀ **ਲਿਖਣ ਦੀ ਗਤੀ** ਹੋਵੇ।

- *ਪ੍ਰਦਰਸ਼ਨ ਦੀਆਂ ਉਮੀਦਾਂ:* 8-ਕੋਰ Ryzen ਸਿਸਟਮ ਵਿੱਚ ਸੁਚਾਰੂ ਮਾਈਨਿੰਗ ਅਨੁਭਵ ਲਈ **12 ਘੰਟਿਆਂ ਵਿੱਚ 12TB** ਜਮ੍ਹਾਂ ਕਰਨ ਦੀ ਸਮਰੱਥਾ ਦੀ ਉਮੀਦ ਰੱਖੋ।


## ਪਹਿਲਾਂ ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ

ਮਾਈਨਿੰਗ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਉਤਰਨ ਤੋਂ ਪਹਿਲਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੇ ਕੋਲ ਹੇਠ ਲਿਖੀਆਂ ਪਹਿਲਾਂ ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ ਮੌਜੂਦ ਹਨ:

1. **ਕਈ GPU:** ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਹਾਡੇ ਕੋਲ Spacemesh ਮਾਈਨਿੰਗ ਨੂੰ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਢੰਗ ਨਾਲ ਸੰਭਾਲਣ ਵਾਲੇ ਘੱਟੋ-ਘੱਟ ਦੋ GPU ਹਨ। ਸਭ ਤੋਂ ਵਧੀਆ ਇਹ ਹੈ ਕਿ ਤੁਹਾਡੇ ਵੱਲੋਂ ਵਰਤੇ ਜਾਣ ਵਾਲੇ ਸਾਰੇ GPU ਇੱਕੋ ਜਿਹੇ ਹੋਣ। GPU ਦੀ ਟਾਂਕ ਸੰਖਿਆ ਸਿਰਫ਼ ਤਦ ਸਮਰਥਿਤ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਸਕ੍ਰਿਪਟਾਂ ਹੱਥੀਂ ਚਲਾਉਂਦੇ ਹੋ।

| ਨਾਮ                                                    | ਵੇਰਵਾ                                                             |
|---------------------------------------------------------|-------------------------------------------------------------------------|
| {{< centerbutton href="https://amzn.to/3NgmefN" >}}NVIDIA GeForce RTX 3060 Ti{{< /centerbutton >}} | ਆਪਣੀ ਕੀਮਤ ਲਈ ਸ਼ਾਨਦਾਰ ਪ੍ਰਦਰਸ਼ਨ ਵਾਲਾ ਤਾਕਤਵਰ ਮੱਧ-ਸ਼੍ਰੇਣੀ ਦਾ GPU।  ਪ੍ਰਤੀ TB 6 ਦਿਨ     |
| {{< centerbutton href="https://amzn.to/3R6FM7k" >}}NVIDIA GeForce RTX 3080 Ti{{< /centerbutton >}} | ਸਿਖਰਲੇ ਦਰਜੇ ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਵਾਲਾ ਉੱਚ-ਸ਼੍ਰੇਣੀ ਦਾ GPU, ਗੇਮਿੰਗ ਸ਼ੌਕੀਨਾਂ ਲਈ ਆਦਰਸ਼। ਪ੍ਰਤੀ TB 3,5 ਦਿਨ |
| {{< centerbutton href="https://amzn.to/3GvHYR1" >}}NVIDIA GeForce RTX 3090{{< /centerbutton >}}    | ਗੇਮਿੰਗ ਅਤੇ ਕੰਮਾਂ ਲਈ ਬੇਮਿਸਾਲ ਪ੍ਰਦਰਸ਼ਨ ਦੇਣ ਵਾਲਾ ਫਲੈਗਸ਼ਿਪ GPU।   ਪ੍ਰਤੀ TB 3 ਦਿਨ |
| {{< centerbutton href="https://amzn.to/3ReYzxe" >}}NVIDIA GeForce RTX 4060 Ti{{< /centerbutton >}} | RTX 3060 Ti ਨਾਲੋਂ ਲਗਭਗ 20% ਬਿਹਤਰ ਪ੍ਰਦਰਸ਼ਨ ਦੇਣ ਵਾਲਾ ਨਵੀਨਤਮ GPU, ਸ਼ਾਨਦਾਰ ਮੁੱਲ। ਪ੍ਰਤੀ TB 5 ਦਿਨ |

2. **ਸਟੋਰੇਜ:** 

- [USB 3.0 SATA ਡਰਾਈਵ](https://amzn.to/41aZlzY) (100Mb/Sec)
- [ਅੰਦਰੂਨੀ SATA ਡਰਾਈਵ](https://amzn.to/3uNSAbj) (200Mb/Sec)
- [SSD ਡਰਾਈਵ](https://amzn.to/47NSVcu) (500Mb/Sec)
- [NVME SSD ਡਰਾਈਵ](https://amzn.to/3Nh5WTY) (3000-7000Mb/sec)

4. **postcli ਐਪਲੀਕੇਸ਼ਨ:** postcli ਐਪਲੀਕੇਸ਼ਨ [ਇੱਥੋਂ](https://github.com/spacemeshos/post/) ਡਾਊਨਲੋਡ ਕਰੋ ਅਤੇ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਹ ਸਹੀ ਢੰਗ ਨਾਲ ਇੰਸਟਾਲ ਹੈ ਅਤੇ ਤੁਹਾਡੇ ਸਿਸਟਮ ਦੇ ਐਨਵਾਇਰਨਮੈਂਟ ਪਾਥ ਵਿੱਚ ਉਪਲਬਧ ਹੈ।

## ਕਈ GPU ਨਾਲ Spacemesh ਮਾਈਨਿੰਗ

ਕਈ GPU ਨਾਲ Spacemesh ਮਾਈਨਿੰਗ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਇਹ ਸਧਾਰਨ ਕਦਮ ਅਪਣਾਓ:

______

### ਕਦਮ 1: ਵੇਰੀਏਬਲ ਕਨਫਿਗਰ ਕਰੋ

{{< youtube id="dHFNG7SyuqM" >}}

ਇੱਕ ਟੈਕਸਟ ਐਡੀਟਰ ਜਾਂ PowerShell ਸਕ੍ਰਿਪਟ ਐਡੀਟਰ ਖੋਲ੍ਹੋ ਅਤੇ ਆਪਣੀਆਂ ਲੋੜਾਂ ਅਨੁਸਾਰ ਕਨਫਿਗਰ ਕਰਨ ਯੋਗ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰੋ। 

ਦਿੱਤੀ ਗਈ ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਕੁਝ ਵੇਰੀਏਬਲ ਹਨ ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਬਦਲ ਸਕਦੇ ਹੋ, ਬਾਕੀ ਉਨ੍ਹਾਂ json ਜਾਂ key.bin ਫ਼ਾਈਲਾਂ ਤੋਂ ਲਏ ਜਾ ਸਕਦੇ ਹਨ ਜੋ ਤੁਹਾਨੂੰ spacemech GUI ਐਪਲੀਕੇਸ਼ਨ 'ਤੇ ਸਮੈਸ਼ਿੰਗ ਸ਼ੁਰੂ ਕਰਨ ਵੇਲੇ ਮਿਲਦੀਆਂ ਹਨ:

- **ਖਾਸ ਮੁੱਲ**:
  ਇਹ ਮੁੱਲ ਉਸ ਫੋਲਡਰ ਦੀ `postdata_metadata.json` ਫ਼ਾਈਲ ਤੋਂ ਲਏ ਜਾ ਸਕਦੇ ਹਨ ਜਦੋਂ ਤੁਸੀਂ go-spacemesh ਜਾਂ GUI ਐਪਲੀਕੇਸ਼ਨ ਵਰਤਿਆ ਸੀ।

  ਇਹ ਮੁੱਲ ਉਸ ਫੋਲਡਰ ਦੀ metadata.json ਫ਼ਾਈਲ ਤੋਂ ਲਏ ਜਾ ਸਕਦੇ ਹਨ ਜਦੋਂ ਤੁਸੀਂ go-spacemesh ਜਾਂ GUI ਐਪਲੀਕੇਸ਼ਨ ਵਰਤਿਆ ਸੀ। ਪਰ ਸਾਨੂੰ ਉਨ੍ਹਾਂ ਦੀ ਐਨਕੋਡਿੰਗ ਬਦਲਣੀ ਪਵੇਗੀ। 
  1. json ਫ਼ਾਈਲ ਤੋਂ base64 ਐਨਕੋਡ ਕੀਤੇ ਮੁੱਲ ਕੱਢੋ ਅਤੇ ਇਸ [base64 ਡੀਕੋਡਰ](https://cryptii.com/pipes/text-to-base64) 'ਤੇ ਜਾਓ।
  2. ਐਨਕੋਡਰ ਵਿੱਚ ਤੁਸੀਂ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਕਰਕੇ metadata.json ਤੋਂ ਨੋਡ ਅਤੇ ਕਮਿਟਮੈਂਟ ਆਈਡੀ ਨੂੰ text > base64 decode > bytes, hexadecimal, none ਵਰਤ ਕੇ ਬਦਲੋਗੇ। ਇਸ ਬਦਲਾਅ ਦਾ ਨਤੀਜਾ ਹੀ ਉਹ ਮੁੱਲ ਹੈ ਜਿਸਦੀ ਤੁਹਾਨੂੰ ਲੋੜ ਹੈ।

  > **ਨੋਟ**: *ਹੁਣ ਅਸੀਂ ਸਕ੍ਰਿਪਟ ਦੇ Windows ਸੰਸਕਰਣ ਵਿੱਚ ਇਨ੍ਹਾਂ ਨੂੰ ਤੁਹਾਡੇ ਲਈ ਬਦਲ ਦਿੰਦੇ ਹਾਂ। ਜੇ ਤੁਹਾਡੇ ਕੋਲ ਪੁਰਾਣਾ ਸੰਸਕਰਣ, Linux ਸੰਸਕਰਣ ਹੈ, ਜਾਂ ਤੁਸੀਂ ਹੋਰ ਜਾਣਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਉੱਪਰ ਦਿੱਤਾ ਵੀਡੀਓ ਵੇਖੋ।*

  - `$commitmentAtxId`: ਇਸਨੂੰ ਆਪਣੀ ਕਮਿਟਮੈਂਟ ATX ਆਈਡੀ ਨਾਲ ਬਦਲੋ, ਜੋ Spacemesh ਨੈੱਟਵਰਕ ਵਿੱਚ ਭਾਗ ਲੈਣ ਦੀ ਤੁਹਾਡੀ ਵਚਨਬੱਧਤਾ ਦੀ ਵਿਲੱਖਣ ਪਛਾਣ ਹੈ। 
  *ਜੇ ਤੁਸੀਂ Linux ਵਰਤਦੇ ਹੋ ਤਾਂ ਇਸਨੂੰ ਉੱਪਰ ਦਿੱਤੀ ਹਦਾਇਤ ਨਾਲ ਆਪਣੀ `postdata_metadata.json` ਫ਼ਾਈਲ ਤੋਂ ਬਦਲਣਾ ਪਵੇਗਾ, ਨਹੀਂ ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਸਿੱਧਾ json ਫ਼ਾਈਲ ਤੋਂ ਕਾਪੀ ਕਰੋ।*

  - `$nodeId`: ਇਸਨੂੰ ਆਪਣੀ ਨੋਡ ਆਈਡੀ ਨਾਲ ਬਦਲੋ।
  *ਜੇ ਤੁਸੀਂ Linux ਵਰਤਦੇ ਹੋ ਤਾਂ ਇਸਨੂੰ ਉੱਪਰ ਦਿੱਤੀ ਹਦਾਇਤ ਨਾਲ ਆਪਣੀ `postdata_metadata.json` ਫ਼ਾਈਲ ਤੋਂ, ਜਾਂ ਆਪਣੀ `key.bin` ਫ਼ਾਈਲ ਦੇ ਆਖਰੀ 64 ਅੱਖਰਾਂ ਨਾਲ ਬਦਲਣਾ ਪਵੇਗਾ, ਨਹੀਂ ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਸਿੱਧਾ json ਫ਼ਾਈਲ ਤੋਂ ਕਾਪੀ ਕਰੋ।*

- **ਮਿਆਰੀ ਮੁੱਲ**
  ਇਹ ਮੁੱਲ ਹੱਥੀਂ ਬਦਲ ਕੇ ਆਪਣੀ ਮਰਜ਼ੀ ਦੇ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਆਮ ਸਮਝ ਵਰਤੋ। GPU ਦੀ ਸੰਖਿਆ ਚੁਣੋ ਅਤੇ ਜੇ ਮੁੱਲ `postdata_metadata.json` ਫ਼ਾਈਲ ਤੋਂ ਵੱਖਰੇ ਹੋਣ ਤਾਂ ਉਨ੍ਹਾਂ ਨੂੰ ਕਾਪੀ ਅਤੇ ਪੇਸਟ ਕਰੋ।

  - `$numGpus`: ਮਾਈਨਿੰਗ ਲਈ ਵਰਤੇ ਜਾਣ ਵਾਲੇ GPU ਦੀ ਸੰਖਿਆ ਸੈੱਟ ਕਰੋ। ਉਦਾਹਰਨ ਲਈ, ਦੋ GPU ਲਈ `2`।

  - `$LabelsPerUnit`: ਪ੍ਰਤੀ ਸਟੋਰੇਜ ਯੂਨਿਟ ਲੇਬਲਾਂ ਦੀ ਸੰਖਿਆ ਸੈੱਟ ਕਰੋ। ਡਿਫ਼ਾਲਟ ਮੁੱਲ `4294967296` ਹੈ।

  - `$MaxFileSize`: ਵੱਧ ਤੋਂ ਵੱਧ ਫ਼ਾਈਲ ਆਕਾਰ ਸੈੱਟ ਕਰੋ। ਡਿਫ਼ਾਲਟ ਮੁੱਲ `2147483648` ਹੈ।

  - `$numUnits`: ਮਾਈਨ ਕੀਤੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਸਟੋਰੇਜ ਯੂਨਿਟਾਂ ਦੀ ਸੰਖਿਆ ਸੈੱਟ ਕਰੋ। ਡਿਫ਼ਾਲਟ ਮੁੱਲ `16` ਹੈ। ਹਰ `num` ਪਲਾਟ ਸਪੇਸ ਵਿੱਚ **64 ਗੀਗਾਬਾਈਟ** ਦੇ ਬਰਾਬਰ ਹੈ।

  - `$datadir`: ਉਸ ਡੇਟਾ ਡਾਇਰੈਕਟਰੀ ਦਾ ਪਾਥ ਸੈੱਟ ਕਰੋ ਜਿੱਥੇ ਤੁਹਾਡਾ ਮਾਈਨਿੰਗ ਡੇਟਾ ਸਟੋਰ ਹੋਵੇਗਾ।

  - `$postcliPath`: ਆਪਣੀ `postcli.exe` ਐਗਜ਼ੀਕਿਊਟੇਬਲ ਦਾ ਸਹੀ ਪਾਥ ਸੈੱਟ ਕਰੋ।

______

### ਕਦਮ 2: ਸਕ੍ਰਿਪਟ ਚਲਾਓ

ਨਿਰਧਾਰਿਤ ਵੇਰੀਏਬਲਾਂ ਨਾਲ ਸਕ੍ਰਿਪਟ ਸੇਵ ਕਰੋ ਅਤੇ ਇਸਨੂੰ PowerShell ਵਿੱਚ ਚਲਾਓ। ਸਕ੍ਰਿਪਟ ਮਾਈਨਿੰਗ ਦਾ ਭਾਰ ਆਪਣੇ ਆਪ ਨਿਰਧਾਰਿਤ GPU ਵਿਚਕਾਰ ਵੰਡ ਦੇਵੇਗੀ ਅਤੇ ਮਾਈਨਿੰਗ ਕੁਸ਼ਲਤਾ ਨੂੰ ਬਿਹਤਰ ਬਣਾਏਗੀ।

#### Windows

{{< youtube id="OdqIK7N0loE" >}}

```powershell
## ਕਨਫਿਗਰ ਕਰਨ ਯੋਗ ਵੇਰੀਏਬਲ
$numGpus = 2
$commitmentAtxId = ""
$nodeId = ""
$LabelsPerUnit = 4294967296
$MaxFileSize = 2147483648
$numUnits = 16
$datadir = "C:\root\post\data"
$postcliPath = "S:\postcli.exe" #ਇਹ postcli.exe ਐਗਜ਼ੀਕਿਊਟੇਬਲ ਦਾ ਪੂਰਾ ਪਾਥ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।

####################################
# postdata_metadata.json ਤੋਂ ਕਾਪੀ ਕੀਤਾ ਡੇਟਾ ਬਦਲੋ। ਇਸ ਵਿੱਚ ਬਦਲਾਅ ਨਾ ਕਰੋ
try{
    # Base64 ਨੂੰ ਬਾਈਟਾਂ ਵਿੱਚ ਡੀਕੋਡ ਕਰੋ
    $commitmentAtxIdBytes = [System.Convert]::FromBase64String($commitmentAtxId)
    # ਬਾਈਟਾਂ ਨੂੰ ਹੈਕਸ ਵਿੱਚ ਬਦਲੋ
    $commitmentAtxIdHex = -join ($commitmentAtxIdBytes | ForEach-Object { $_.ToString("X2") })
    # ਪਹਿਲੇ 64 ਅੱਖਰ ਲਓ (32 ਬਾਈਟ)
    $commitmentAtxId = $commitmentAtxIdHex.Substring(0, 64)
    # ਬਦਲਾਅ ਦੇ ਨਤੀਜੇ ਦਿਖਾਓ
    Write-Output "ਬਦਲਾਅ ਤੋਂ ਬਾਅਦ CommitmentAtxId: $commitmentAtxId"
}
Catch{
    Write-Output "CommitmentAtxId ਬਦਲਿਆ ਨਹੀਂ ਜਾ ਸਕਿਆ, ਜਿਵੇਂ ਹੈ ਤਿਵੇਂ ਪਾਸ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾ ਰਹੀ ਹੈ..."
    $commitmentAtxId = $commitmentAtxId
}

try{
    # NodeId ਨੂੰ ਹੈਕਸਾਡੈਸੀਮਲ ਤੋਂ ਬਾਈਟਾਂ ਵਿੱਚ ਬਦਲੋ
    $nodeIdBytes = [System.Convert]::FromBase64String($nodeId)
    # ਬਾਈਟਾਂ ਨੂੰ ਹੈਕਸ ਵਿੱਚ ਬਦਲੋ
    $nodeIdHex = -join ($nodeIdBytes | ForEach-Object { $_.ToString("X2") })
    # ਪਹਿਲੇ 64 ਅੱਖਰ ਲਓ (32 ਬਾਈਟ)
    $nodeId = $nodeIdHex.Substring(0, 64)
    # ਬਦਲਾਅ ਦੇ ਨਤੀਜੇ ਦਿਖਾਓ
    Write-Output "ਬਦਲਾਅ ਤੋਂ ਬਾਅਦ NodeId: $nodeId"
    ####################################
}
Catch{
    Write-Output "nodeId ਬਦਲਿਆ ਨਹੀਂ ਜਾ ਸਕਿਆ, ਜਿਵੇਂ ਹੈ ਤਿਵੇਂ ਪਾਸ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾ ਰਹੀ ਹੈ..."
    $nodeId = $nodeId
}

$countBy = ($numUnits * 32) / $numGpus
$rangeCount = $numGpus
Write-Output "ਜੇ ਹੱਥੀਂ ਕੀਤਾ ਜਾਵੇ, ਤਾਂ ਤੁਸੀਂ ਹੇਠ ਲਿਖੀਆਂ ਰੇਂਜਾਂ ਵਰਤ ਸਕਦੇ ਹੋ"

for ($i = 1; $i -le $rangeCount; $i++) `
{
    $rangeStart = ($i - 1) * $countBy
    $rangeEnd = $rangeStart + $countBy - 1

    Write-Output "ਰੇਂਜ $i fromFile = $rangeStart, toFile = $rangeEnd"
}

foreach ($gpuIndex in 0..($numGpus - 1)) {
    # ਪੂਰੇ ਆਫ਼ਸੈੱਟ ਨਾਲ ਹਰ GPU ਲਈ ਫ਼ਾਈਲਾਂ ਦੀ ਰੇਂਜ ਦੀ ਗਣਨਾ ਕਰੋ
    $fromFile = [int][math]::floor(($gpuIndex * ($numUnits * 32 / $numGpus)) + $completedOffset)
    $toFile = [int][math]::floor((($gpuIndex + 1) * ($numUnits * 32 / $numGpus)) - 1 + $completedOffset)

    Start-Process -FilePath "$postcliPath" -ArgumentList "-provider $gpuIndex", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", $fromFile, "-toFile", $toFile
}
```

##### Windows 'ਤੇ Spacemesh ਸਕ੍ਰਿਪਟ ਵਿੱਚ ਹੱਥੀਂ ਬਦਲਾਅ

ਜੇ ਤੁਸੀਂ ਸਮੱਸਿਆ ਹੱਲ ਕਰਨ ਅਤੇ ਵਧੇਰੇ ਸਪੱਸ਼ਟਤਾ ਲਈ ਰੇਂਜਾਂ ਦੀ ਗਣਨਾ ਹੱਥੀਂ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਤਾਂ ਤੁਸੀਂ ਉੱਪਰ ਦਿੱਤੀ ਸਕ੍ਰਿਪਟ ਦੇ foreach ਲੂਪ ਨੂੰ ਕਮੈਂਟ ਆਊਟ ਜਾਂ ਹਟਾ ਸਕਦੇ ਹੋ ਅਤੇ ਇਹ ਸਿਰਫ਼ ਰੇਂਜਾਂ ਪ੍ਰਿੰਟ ਕਰੇਗੀ ਤਾਂ ਜੋ ਤੁਸੀਂ ਉੱਪਰ ਦਿੱਤੀ ਸਕ੍ਰਿਪਟ ਹੱਥੀਂ ਚਲਾ ਸਕੋ।

ਜੋ ਤੁਹਾਨੂੰ ਕੁਝ ਇਸ ਤਰ੍ਹਾਂ ਦੇਵੇਗਾ:

```txt
ਜੇ ਹੱਥੀਂ ਕੀਤਾ ਜਾਵੇ, ਤਾਂ ਤੁਸੀਂ ਹੇਠ ਲਿਖੀਆਂ ਰੇਂਜਾਂ ਵਰਤ ਸਕਦੇ ਹੋ                                                         
ਰੇਂਜ 1 fromFile = 0, toFile = 511                                                                        
ਰੇਂਜ 2 fromFile = 512, toFile = 1023                                                                     
```   

ਫਿਰ ਤੁਸੀਂ foreach ਲੂਪ ਵਿੱਚ start-process ਕਮਾਂਡ ਲੈ ਸਕਦੇ ਹੋ ਅਤੇ ਇਸਨੂੰ foreach ਬਲਾਕ ਵਿੱਚੋਂ ਕੱਟ ਸਕਦੇ ਹੋ, 
ਲੋੜੀਂਦੀ `provider` ਸੰਖਿਆ ਅਤੇ `fromFile` ਤੇ `toFile` ਮੁੱਲ ਹੱਥੀਂ ਸੈੱਟ ਕਰਕੇ ਵੱਖ-ਵੱਖ ਟਰਮੀਨਲਾਂ ਵਿੱਚ ਹੱਥੀਂ ਪੇਸਟ ਕਰ ਸਕਦੇ ਹੋ।
ਇਹ ਤੁਹਾਨੂੰ ਨੈੱਟਵਰਕ ਸਟੋਰੇਜ ਦਾ ਲਾਭ ਲੈਂਦਿਆਂ ਕਈ ਸਿਸਟਮਾਂ 'ਤੇ ਇੱਕ ਪਲਾਟ ਪਲਾਟ ਕਰਨ ਦੀ ਵੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ।

```bash
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 0", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 0, "-toFile", 511
Start-Process -FilePath "$postcliPath" -ArgumentList "-provider 1", "-commitmentAtxId", $commitmentAtxId, "-id", $nodeId, "-labelsPerUnit", $LabelsPerUnit, "-maxFileSize", $MaxFileSize , "-numUnits", $numUnits, "-datadir", $datadir, "-fromFile", 512, "-toFile", 1023
```


#### Linux
```bash
#!/bin/bash

# ਕਨਫਿਗਰ ਕਰਨ ਯੋਗ ਵੇਰੀਏਬਲ
numGpus=2
commitmentAtxId=""
nodeId=""
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=16
datadir="\root\post\data"

# ਸਕ੍ਰਿਪਟ
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```

### ਕਦਮ 2.5: ਲੋੜੀਂਦਾ ਉੱਨਤ - ਸਕ੍ਰਿਪਟ ਚਲਾਓ

#### ਉੱਨਤ Linux

##### ਉੱਨਤ Linux ਸਕ੍ਰਿਪਟ

```bash
#!/bin/bash

# ਕਨਫਿਗਰ ਕਰਨ ਯੋਗ ਵੇਰੀਏਬਲ
desiredSizeGiB=1024 # 1 TiB
datadir="/root/post/data"
commitmentAtxId=""
nodeId=""

## ਆਪਣੇ-ਆਪ ਮੁੱਲ
desiredSizeBytes=$(($desiredSizeGiB * 1024 * 1024 * 1024))
numGpus=$(nvidia-smi --query-gpu=name --format=csv,noheader | wc -l)
numGpus=$(($numGpus + 0)) # ਪੂਰਨ ਅੰਕ ਵਿੱਚ ਬਦਲੋ
LabelsPerUnit=4294967296
MaxFileSize=2147483648
numUnits=$(($desiredSizeGiB / 64))           # ਪ੍ਰਤੀ ਯੂਨਿਟ 64 GiB
numUnits=$(($numUnits + 0))                  # ਪੂਰਨ ਅੰਕ ਵਿੱਚ ਬਦਲੋ

# ਹਰ GPU ਲਈ postcli ਚਲਾਉਣ ਦੀ ਸਕ੍ਰਿਪਟ
for ((gpuIndex=0; gpuIndex<numGpus; gpuIndex++)); do
    fromFile=$((gpuIndex * (numUnits * 32 / numGpus)))
    toFile=$(( (gpuIndex + 1) * (numUnits * 32 / numGpus) - 1 ))
    
    postcli -provider $gpuIndex -commitmentAtxId "$commitmentAtxId" -id "$nodeId" -labelsPerUnit $LabelsPerUnit -maxFileSize $MaxFileSize -numUnits $numUnits -datadir "$datadir" -fromFile $fromFile -toFile $toFile &
done
```
______

### ਕਦਮ 3: ਮਾਈਨਿੰਗ ਦੀ ਤਰੱਕੀ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ

ਸਕ੍ਰਿਪਟ ਚੱਲਣ ਤੋਂ ਬਾਅਦ ਤੁਸੀਂ ਮਾਈਨਿੰਗ ਦੀ ਤਰੱਕੀ ਦੀ ਨਿਗਰਾਨੀ ਕਰ ਸਕਦੇ ਹੋ। postcli ਐਪਲੀਕੇਸ਼ਨ PoST ਐਲਗੋਰਿਦਮ ਵਰਤ ਕੇ Spacemesh ਮਾਈਨ ਕਰਨ ਲਈ ਨਿਰਧਾਰਿਤ GPU ਵਰਤਣਾ ਸ਼ੁਰੂ ਕਰੇਗਾ। ਕੰਮ ਦੀ ਨਿਰਪੱਖ ਵੰਡ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਹਰ GPU ਨੂੰ ਸਟੋਰੇਜ ਯੂਨਿਟਾਂ ਦੀ ਖਾਸ ਰੇਂਜ ਦਿੱਤੀ ਜਾਵੇਗੀ।

______

## Spacemesh ਕੈਲਕੁਲੇਟਰ: ਆਪਣੀ ਮਾਈਨਿੰਗ ਸਮਰੱਥਾ ਨੂੰ ਬਿਹਤਰ ਬਣਾਓ

{{< figure src="sos-spacemesh-calculator.webp" alt="spacemeshcalculator.com ਵੈੱਬਸਾਈਟ ਦੀ ਇੱਕ ਤਸਵੀਰ" link="https://www.spacemeshcalculator.com/" >}}


[**Spacemesh ਕੈਲਕੁਲੇਟਰ**](https://www.spacemeshcalculator.com/) Spacemesh (SMH) ਮਾਈਨਿੰਗ ਵਿੱਚ ਉਤਰਨ ਵਾਲਿਆਂ ਲਈ ਇੱਕ ਜ਼ਰੂਰੀ ਸਾਧਨ ਹੈ। ਮਾਈਨਿੰਗ ਅਨੁਭਵ ਨੂੰ ਸੌਖਾ ਬਣਾਉਣ ਲਈ ਬਣਾਇਆ ਗਿਆ ਇਹ ਕੈਲਕੁਲੇਟਰ ਵਰਤੋਂਕਾਰਾਂ ਨੂੰ ਆਪਣੀ ਚੁਣੀ ਡਿਸਕ ਸਪੇਸ ਦਰਜ ਕਰਨ ਅਤੇ SMH ਵਿੱਚ ਸੰਭਾਵੀ ਮਹੀਨਾਵਾਰ ਤੇ ਰੋਜ਼ਾਨਾ ਕਮਾਈ ਦੇ ਵਿਸਥਾਰਤ ਅਨੁਮਾਨ ਲੈਣ ਦਿੰਦਾ ਹੈ। ਮੌਜੂਦਾ Netspace, Smesher ਰੈਂਕਿੰਗ ਅਤੇ Coinbases ਵਰਗੇ ਅਹਿਮ ਅੰਕੜਿਆਂ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦਿਆਂ ਕੈਲਕੁਲੇਟਰ Spacemesh ਮਾਈਨਿੰਗ ਦੇ ਮੁਕਾਬਲੇਬਾਜ਼ੀ ਭਰੇ ਮਾਹੌਲ ਦੀ ਜਾਣਕਾਰੀ ਦਿੰਦਾ ਹੈ। ਖਾਸ ਗੱਲ ਇਹ ਹੈ ਕਿ ਇਹ ਹਾਰਡਵੇਅਰ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨੂੰ ਵੀ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦਾ ਹੈ ਅਤੇ GPU ਚੋਣ ਤੇ ਪਲਾਟਿੰਗ ਸਮੇਂ ਬਾਰੇ ਸਿਫ਼ਾਰਸ਼ਾਂ ਦਿੰਦਾ ਹੈ। ਇਹ ਗਤੀਸ਼ੀਲ ਸਾਧਨ ਵਿਕੇਂਦਰੀਕ੍ਰਿਤ ਕ੍ਰਿਪਟੋਕਰੰਸੀਆਂ ਦੇ ਬਦਲਦੇ ਮਾਹੌਲ ਲਈ ਸੰਭਾਵੀ ਮਾਈਨਰਾਂ ਨੂੰ ਤਿਆਰ ਕਰਨ ਵਿੱਚ ਕੇਂਦਰੀ ਭੂਮਿਕਾ ਨਿਭਾਉਂਦਾ ਹੈ ਅਤੇ Spacemesh ਨੈੱਟਵਰਕ ਦੇ ਅੰਦਰ ਸੰਭਾਵੀ ਕਮਾਈ ਬਾਰੇ ਕੀਮਤੀ ਜਾਣਕਾਰੀ ਦਿੰਦਾ ਹੈ।

______

## ਸਿੱਟਾ

ਕਈ GPU ਨਾਲ Spacemesh ਮਾਈਨਿੰਗ ਕਰਨਾ ਨੈੱਟਵਰਕ ਵਿੱਚ ਯੋਗਦਾਨ ਪਾਉਣ ਅਤੇ ਨਾਲ ਹੀ ਆਪਣੇ ਹਾਰਡਵੇਅਰ ਦੀ ਸਮਰੱਥਾ ਵਧਾਉਣ ਦਾ ਇੱਕ ਕੁਸ਼ਲ ਤਰੀਕਾ ਹੈ। ਦਿੱਤੀ ਗਈ PowerShell ਸਕ੍ਰਿਪਟ ਨੂੰ postcli ਐਪਲੀਕੇਸ਼ਨ ਨਾਲ ਵਰਤ ਕੇ ਤੁਸੀਂ PoW-ਅਧਾਰਿਤ ਕ੍ਰਿਪਟੋਕਰੰਸੀਆਂ ਲਈ ਲੋੜੀਂਦੀਆਂ ਊਰਜਾ-ਭਾਰੀ ਗਣਨਾਵਾਂ ਤੋਂ ਬਿਨਾਂ PoST ਐਲਗੋਰਿਦਮ ਨਾਲ Spacemesh ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਮਾਈਨ ਕਰ ਸਕਦੇ ਹੋ।

ਆਪਣੀ postcli ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਹਮੇਸ਼ਾ ਅੱਪ-ਟੂ-ਡੇਟ ਰੱਖਣਾ ਅਤੇ Spacemesh ਨੈੱਟਵਰਕ ਵਿੱਚ ਕਿਸੇ ਵੀ ਬਦਲਾਅ ਜਾਂ ਅੱਪਡੇਟ ਦੀ ਜਾਣਕਾਰੀ ਰੱਖਣਾ ਯਾਦ ਰੱਖੋ। ਸ਼ੁਭ ਮਾਈਨਿੰਗ!

## ਹਵਾਲੇ

1. [Spacemesh ਦੀ ਅਧਿਕਾਰਤ ਵੈੱਬਸਾਈਟ](https://spacemesh.io/)
2. [Spacemesh GitHub ਰਿਪੋਜ਼ਟਰੀ](https://github.com/spacemeshos/)
3. [Spacemesh POST CLI ਐਪਲੀਕੇਸ਼ਨ](https://github.com/spacemeshos/post)
4. [Spacemesh ਸ਼ੁਰੂ ਕਰੋ](https://spacemesh.io/start/)
5. [Spacemesh ਆਮ ਸਵਾਲ](https://spacemesh.io/resources/)
6. [SpaceMeshOS GPU ਪੋਸਟ](https://github.com/spacemeshos/gpu-post)
