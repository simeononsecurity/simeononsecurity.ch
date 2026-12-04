---
title: "ਮਨਜ਼ੂਰਸ਼ੁਦਾ USB ਪਹੁੰਚ ਨਾਲ Orbic RC400L ਉੱਤੇ RayScout ਸਥਾਪਤ ਕਰੋ"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "RayScout ਡੈਮੋ ਚਲਾਓ ਜਾਂ ਮਨਜ਼ੂਰਸ਼ੁਦਾ USB ਪ੍ਰਬੰਧਕੀ ਪਹੁੰਚ ਵਾਲੇ Orbic RC400L ਉੱਤੇ ਹੱਬ ਸਥਾਪਤ ਕਰੋ।"
genre: ["ਵਾਇਰਲੈੱਸ ਸੁਰੱਖਿਆ", "ਪਰਦੇਦਾਰੀ", "ਨੈੱਟਵਰਕ ਜਾਂਚ"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "ਸਥਾਪਨਾ"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "USB ਰਾਹੀਂ ਲੈਪਟਾਪ ਨਾਲ ਜੁੜੇ ਛੋਟੇ ਹੌਟਸਪੌਟ ਦਾ ਸੰਪਾਦਕੀ ਚਿੱਤਰ।"
coverCaption: ""
---

ਪ੍ਰੋਜੈਕਟ ਦਾ ARMv7 ਹੱਬ Orbic RC400L ਉੱਤੇ ਕਾਪੀ ਕਰਕੇ RayScout ਸਥਾਪਤ ਕਰੋ। **ਮੌਜੂਦਾ USB ਡੀਬੱਗ ਸੈਸ਼ਨ ਕੋਲ ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਬੰਧਕੀ ਪਹੁੰਚ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ**। ਹੱਬ ਨੂੰ ਸਾਹਮਣੇ ਵਿੱਚ ਚਲਾਓ ਅਤੇ USB ਰਾਹੀਂ ਅੱਗੇ ਭੇਜਣਾ ਰਾਹੀਂ ਡੈਸ਼ਬੋਰਡ ਖੋਲ੍ਹੋ। ਮੂਲ ਸਾਫਟਵੇਅਰ ਵਾਲਾ Orbic ਜਾਂ ਪਹਿਲਾਂ ਤੋਂ ਪ੍ਰਬੰਧਕੀ ਪਹੁੰਚ ਤੋਂ ਬਿਨਾਂ ਡਿਵਾਈਸ ਉੱਤੇ ਹੇਠਾਂ ਦਿੱਤੇ ਡੈਸਕਟਾਪ ਡੈਮੋ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। ਇਸ ਵਿੱਚ ਨਕਲੀ ਨਿਰੀਖਣਾਂ ਵਾਲਾ ਉਹੀ ਇੰਟਰਫੇਸ ਮਿਲੇਗਾ।

ਇਹ ਗਾਈਡ **v1.0.1** ਰਿਲੀਜ਼ ਲਈ ਹੈ। ਡੈਸਕਟਾਪ ਚਲਾਉਣ ਵਾਲੀ ਫਾਈਲ ਆਪਣੇ-ਆਪਣੇ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮਾਂ ਦੇ ਇੰਸਟਾਲਰ ਹਨ। ਵੱਖਰੀ `rayscout-linux-armv7` ਫਾਈਲ ਇੱਥੇ ਵਰਤੀ ਜਾਣ ਵਾਲੀ ਹੱਬ ਬਾਈਨਰੀ ਹੈ। ਇੰਸਟਾਲਰ ਅਤੇ ਟੈਗ ਵਾਲੀ README ਦੇ ਮੀਨੂ ਵਿਕਲਪ ਵੱਖਰੇ ਹਨ, ਅਤੇ ਨੈੱਟਵਰਕ ਰਾਹੀਂ ਸਥਾਪਨਾ ਦਾ ਪ੍ਰੋਗਰਾਮ ਡਿਵਾਈਸ ਤੱਕ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰ ਵਾਲੇ ਪਹੁੰਚ-ਰਸਤੇ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ। ਹੇਠਾਂ ਦਿੱਤਾ ਸਿੱਧਾ ਕਾਪੀ ਕਰਨ ਦਾ ਤਰੀਕਾ ਮੌਜੂਦਾ USB ਜੋੜ ਸੈਸ਼ਨ ਵਰਤਦਾ ਹੈ। ਇਸ ਨੂੰ ਟੈਗ ਵਾਲੇ ਸਰੋਤ ਨਾਲ ਮਿਲਾ ਕੇ ਜਾਂਚਿਆ ਗਿਆ। ਡਿਵਾਈਸ ਉੱਤੇ ਚਲਾ ਕੇ ਹਾਲੇ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕੀਤੀ। [RayScout v1.0.1 ਰਿਲੀਜ਼](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## ਡਿਵਾਈਸ ਜਾਂਚੋ ਅਤੇ ਫਾਈਲਾਂ ਡਾਊਨਲੋਡ ਕਰੋ

1. ਹਾਰਡਵੇਅਰ ਲੇਬਲ ਪੜ੍ਹੋ। ਚੱਲ ਰਹੇ EFF Rayhunter ਵਾਲਾ **Orbic RC400L** ਵਰਤੋ। ਇਸ ਨਾਲ ਮਿਲਦਾ-ਜੁਲਦਾ RC400LX ਜਾਂ Rayhunter ਵੱਲੋਂ ਸਮਰਥਿਤ ਹੋਰ ਡਿਵਾਈਸ ਲਈ ਵੱਖਰੇ ਅਨੁਕੂਲਤਾ ਸਬੂਤ ਲੋੜੀਂਦੇ ਹਨ। [RayScout ਹਾਰਡਵੇਅਰ ਲੋੜਾਂ](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. ਲੋੜੀਂਦੀਆਂ Rayhunter ਰਿਕਾਰਡਿੰਗਾਂ ਨਿਰਯਾਤ ਕਰਕੇ ਹੌਟਸਪੌਟ ਤੋਂ ਬਾਹਰ ਸੰਭਾਲੋ। ਡਿਵਾਈਸ ਚਾਰਜ ਕਰੋ ਅਤੇ ਡਾਟਾ ਲਿਜਾਣ ਵਾਲੀ USB ਕੇਬਲ ਨਾਲ Android Debug Bridge (ADB) ਵਾਲੇ ਕੰਪਿਊਟਰ ਨਾਲ ਜੋੜੋ। [EFF ਰਿਕਾਰਡਿੰਗ ਕੰਟਰੋਲ](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Android Debug Bridge ਦਸਤਾਵੇਜ਼](https://developer.android.com/tools/adb)
3. ਟੈਗ-ਚਿੰਨ੍ਹਿਤ ਰਿਲੀਜ਼ ਤੋਂ `rayscout-linux-armv7` ਅਤੇ [ਉਸੇ ਟੈਗ ਤੋਂ `rules.json`](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json) ਡਾਊਨਲੋਡ ਕਰੋ। macOS ਉੱਤੇ `shasum -a 256 rayscout-linux-armv7`, Linux ਉੱਤੇ `sha256sum rayscout-linux-armv7`, ਜਾਂ PowerShell ਵਿੱਚ `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` ਚਲਾ ਕੇ ਬਾਈਨਰੀ ਦਾ SHA-256 ਕੱਢੋ। [GitHub v1.0.1 ਰਿਲੀਜ਼ ਮੈਟਾਡਾਟਾ](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1) ਵਿੱਚ ARMv7 ਫਾਈਲ ਦੇ `digest` ਨਾਲ ਪੂਰਾ ਮੁੱਲ ਮਿਲਾਓ। ਮਿਲਦਾ ਮੁੱਲ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਕਿ ਡਾਊਨਲੋਡ ਕੀਤਾ ਫਾਈਲ ਪ੍ਰਕਾਸ਼ਿਤ ਫਾਈਲ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ।

## USB ਰਾਹੀਂ ਹੱਬ ਭੇਜੋ ਅਤੇ ਚਾਲੂ ਕਰੋ

ਕੰਪਿਊਟਰ ਉੱਤੇ USB ਸੈਸ਼ਨ ਜਾਂਚੋ। ਇਸ ਤਰੀਕੇ ਲਈ ਸਿਰਫ਼ Orbic ਜੋੜੋ। ਜਦੋਂ ADB ਉਮੀਦ ਕੀਤਾ ਡਿਵਾਈਸ `device` ਵਜੋਂ ਦਿਖਾਏ ਅਤੇ ਮੌਜੂਦਾ ਸ਼ੈੱਲ `uid=0` ਦੱਸੇ, ਤਦ ਅੱਗੇ ਵਧੋ। ADB `unauthorized` ਦੱਸੇ ਜਾਂ shell ਹੋਰ ਵਰਤੋਂਕਾਰ ਪਛਾਣ ਵਾਪਸ ਕਰੇ ਤਾਂ ਫਾਈਲਾਂ ਕਾਪੀ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਰੁਕੋ। [ADB ਡਿਵਾਈਸ ਅਤੇ shell ਦਸਤਾਵੇਜ਼](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

ਡਾਊਨਲੋਡ ਕੀਤੀਆਂ ਦੋ ਫਾਈਲਾਂ ਵਾਲੇ ਫੋਲਡਰ ਵਿੱਚ ਹੇਠਾਂ ਦਿੱਤਾ ਪਾਠ `config.json` ਨਾਮ ਨਾਲ ਸੰਭਾਲੋ। ਦੋਵੇਂ ਲਿਸਨਰ ਡਿਵਾਈਸ ਦੇ ਲੂਪਬੈਕ ਇੰਟਰਫੇਸ ਨਾਲ ਜੁੜਦੇ ਹਨ। ਉਦਾਹਰਨ ਵੱਖਰੀ ਡਾਟਾ ਸੰਭਾਲਣ ਵਾਲੀ ਡਾਇਰੈਕਟਰੀ ਵਰਤਦੀ ਹੈ ਅਤੇ ਡੈਸ਼ਬੋਰਡ ਜਾਂਚਣ ਵੇਲੇ GPS ਅੱਗੇ ਭੇਜਣਾ ਬੰਦ ਰੱਖਦੀ ਹੈ।

```json
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "/data/rayscout-local/data",
  "rules_path": "/data/rayscout-local/rules.json",
  "cell_baseline_path": "/data/rayscout-local/cell_baseline.csv",
  "rayhunter_forward_gps": false
}
```

ਨਵੀਂ ਅਸਥਾਈ ਡਾਇਰੈਕਟਰੀ ਬਣਾਓ। ਇਹ ਕਦਮ ਬਾਈਨਰੀ ਦੀ ਵੱਖਰੀ ਕਾਪੀ ਸਥਾਪਤ ਕਰਦੇ ਹਨ ਅਤੇ ਸ਼ੁਰੂਆਤ ਤੇ ਫਾਇਰਵਾਲ ਸੈਟਿੰਗਾਂ ਨੂੰ ਬਿਨਾਂ ਬਦਲੇ ਰੱਖਦੇ ਹਨ। [RayScout ਸੰਰਚਨਾ ਦਾ ਕੋਡ](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

ਸਿਰਫ਼ ਉਦੋਂ ਅੱਗੇ ਵਧੋ ਜਦੋਂ ADB **Staging directory created** ਛਾਪੇ। ਹੇਠਾਂ ਦਿੱਤੇ ਹੁਕਮ ਕ੍ਰਮ ਵਿੱਚ ਚਲਾਓ ਅਤੇ ਕੋਈ ਤਬਦੀਲੀ ਜਾਂ ਫਾਈਲ ਭੇਜਣ ਦਾ ਕੰਮ ਅਸਫਲ ਹੋਵੇ ਤਾਂ ਰੁਕੋ।

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

Orbic ਦੀ ਕਮਾਂਡ-ਲਾਈਨ ਵਿੱਚ ਹੱਬ ਨੂੰ ਸਾਹਮਣੇ ਵਿੱਚ ਚਲਾਓ।

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

ਉਹ ਟਰਮੀਨਲ ਖੁੱਲ੍ਹਾ ਰੱਖੋ। ਦੂਜੇ ਟਰਮੀਨਲ ਵਿੱਚ ਕੰਪਿਊਟਰ ਵੱਲ ਪੋਰਟ ਅੱਗੇ ਭੇਜਣ ਦੀ ਸੈਟਿੰਗ ਕਰੋ। `--no-rebind` ADB ਨੂੰ ਕੰਪਿਊਟਰ ਪੋਰਟ ਉੱਤੇ ਮੌਜੂਦਾ forwarding ਬਦਲਣ ਤੋਂ ਰੋਕਦਾ ਹੈ। [ADB ਕਮਾਂਡ ਹਵਾਲਾ](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

ਪੋਰਟ ਅੱਗੇ ਭੇਜਣਾ ਸਫਲ ਹੋਣ ਪਿੱਛੋਂ ਜੁੜੇ ਕੰਪਿਊਟਰ ਉੱਤੇ **`http://127.0.0.1:8090`** ਖੋਲ੍ਹੋ। ADB ਟਕਰਾਅ ਦੱਸੇ ਤਾਂ ਰੁਕੋ ਅਤੇ ਮੌਜੂਦਾ ਪੋਰਟ-ਜੋੜ ਜਾਂਚੋ। ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਡੈਸ਼ਬੋਰਡ ਲੋਡ ਹੁੰਦਾ ਹੈ ਅਤੇ Rayhunter ਦੀ ਹਾਲਤ ਦਿਖਾਉਂਦਾ ਹੈ। ਇਸ ਦੀ ਤੁਲਨਾ ਹੌਟਸਪੌਟ ਦੇ Wi-Fi ਰਾਹੀਂ ਖੁੱਲ੍ਹੇ Rayhunter ਡੈਸ਼ਬੋਰਡ ਨਾਲ ਕਰੋ। ਆਪਣੇ ਪਹੁੰਚ ਬਿੰਦੂ ਦੀ ਨਵੀਂ observation ਇਕੱਠਾ ਕਰਨ ਵਾਲਾ ਰਸਤਾ ਜਾਂਚਦੀ ਹੈ। ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਨ ਵਾਲਿਆਂ ਨੂੰ ਅਪਡੇਟ ਹੋਣ ਦਾ ਸਮਾਂ ਦਿਓ ਅਤੇ ਸਮੱਸਿਆ ਲੱਭਣ ਲਈ ਸਾਹਮਣੇ ਚੱਲਣ ਵਾਲੀ ਲਾਗ ਵੇਖੋ।

ਕੰਮ ਮੁਕਣ ਉੱਤੇ RayScout ਵਾਲੇ ਟਰਮੀਨਲ ਵਿੱਚ **Ctrl+C** ਦਬਾਓ। ਜੇ ਉੱਪਰ ਪੋਰਟ ਅੱਗੇ ਭੇਜਣ ਦੀ ਸੈਟਿੰਗ ਬਣਾਈ ਸੀ ਤਾਂ `adb forward --remove tcp:8090` ਨਾਲ ਹਟਾਓ। ਅਸਥਾਈ ਫਾਈਲਾਂ ਅਤੇ ਸੰਭਾਲਿਆ ਸੈਸ਼ਨ ਜੇ ਹੋਵੇ ਤਾਂ `/data/rayscout-local` ਵਿੱਚ ਰਹੇਗਾ। ਇਸ ਤਰੀਕੇ ਵਿੱਚ ਮੁੜ ਚਾਲੂ ਹੋਣ ਪਿੱਛੋਂ ਹੱਬ ਹੱਥੀਂ ਚਾਲੂ ਕਰਨਾ ਪਵੇਗਾ। Wi-Fi ਪਹੁੰਚ ਵਾਲੀ ਸਥਾਪਨਾ ਮੂਲ ਰੂਪ ਵਿੱਚ **`http://192.168.1.1:8090`** ਵਰਤਦੀ ਹੈ। ਇਹ USB ਸੰਰਚਨਾ ਕੰਪਿਊਟਰ ਦੇ ਅੱਗੇ ਭੇਜਿਆ ਪਤਾ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ। [RayScout ਸ਼ੁਰੂਆਤੀ ਸਰੋਤ](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [RayScout ਡੈਸ਼ਬੋਰਡ ਦਸਤਾਵੇਜ਼](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Orbic ਤੋਂ ਬਿਨਾਂ ਡੈਸ਼ਬੋਰਡ ਅਜ਼ਮਾਓ

macOS ਜਾਂ Linux ਉੱਤੇ ਸਮਰਥਿਤ Go ਸੰਦ-ਲੜੀ ਸਥਾਪਤ ਕਰੋ। ਮੋਡੀਊਲ ਲਈ ਘੱਟੋ-ਘੱਟ Go 1.22 ਲੋੜੀਂਦਾ ਹੈ। v1.0.1 ਸਰੋਤ ਕੋਡ ਨਵੀਂ ਡਾਇਰੈਕਟਰੀ ਵਿੱਚ ਡਾਊਨਲੋਡ ਤੇ ਖੋਲ੍ਹੋ, `orbic-hub` ਵਿੱਚ ਜਾਓ ਅਤੇ ਹੱਬ ਚਲਾਉਣ ਵਾਲੀ ਫਾਈਲ ਬਣਾਓ। ਵੱਖਰੀ ਸੰਰਚਨਾ ਵਰਤੋ ਤਾਂ ਕਿ ਡੈਮੋ HTTP, GPS ਜਾਣਕਾਰੀ ਅਤੇ ਸੈਸ਼ਨ ਫਾਈਲਾਂ ਸਥਾਨਕ ਰੱਖੇ। [Go ਸਥਾਪਤ ਕਰੋ](https://go.dev/doc/install) · [RayScout ਮੋਡੀਊਲ](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

```sh
go build -o ./rayscout-demo ./cmd/rayscout
cat > demo-config.json <<'EOF'
{
  "listen_addr": "127.0.0.1:8090",
  "nmea_listen_addr": "127.0.0.1:10110",
  "data_dir": "./demo-data",
  "rayhunter_forward_gps": false
}
EOF
./rayscout-demo -demo -config ./demo-config.json -rules ../rules.json
```

**`http://127.0.0.1:8090`** ਖੋਲ੍ਹੋ ਅਤੇ ਨਕਲੀ ਨਿਰੀਖਣ ਆਉਣ ਦੀ ਉਡੀਕ ਕਰੋ। Apple Silicon ਵਾਲੇ Mac ਉੱਤੇ ਡੈਸਕਟਾਪ ਜਾਂਚ ਨੇ ਡੈਮੋ ਡੈਸ਼ਬੋਰਡ ਅਤੇ ਉਦਾਹਰਨ ਨਿਰੀਖਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ। ਟੈਗ-ਚਿੰਨ੍ਹਿਤ v1.0.1 ਸਰੋਤ ਕੋਡ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ `1.0.0` ਦੱਸਦਾ ਹੈ, ਇਸ ਲਈ ਡਾਊਨਲੋਡ ਦੀ ਪਛਾਣ ਟੈਗ ਜਾਂ ਪ੍ਰਕਾਸ਼ਿਤ digest ਨਾਲ ਕਰੋ। **Ctrl+C** ਨਾਲ ਡੈਮੋ ਰੋਕੋ। [RayScout ਡੈਮੋ ਸ਼ੁਰੂ ਕਰਨ ਦਾ ਕੋਡ](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## ਢੁੱਕਵੇਂ ਹਾਰਡਵੇਅਰ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ

STS Collective [ਫਰਮਵੇਅਰ ਚੁਣਨ ਦੀ ਸਹੂਲਤ ਵਾਲੇ ਤਿਆਰ Orbic ਯੂਨਿਟ](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition) ਦਿੰਦਾ ਹੈ। ਜਿੱਥੇ ਸੂਚੀ DagShell ਦੱਸਦੀ ਹੋਵੇ ਉੱਥੇ RayScout ਲੱਭੋ। ਜੇ ਹੱਬ ਖੁਦ ਲਗਾਉਣਾ ਹੈ ਤਾਂ ਆਰਡਰ ਤੋਂ ਪਹਿਲਾਂ RC400L ਦਾ ਲੇਬਲ ਅਤੇ ਮੌਜੂਦਾ USB ਪ੍ਰਬੰਧਕੀ ਪਹੁੰਚ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ। ਯੋਗ ਸਮਾਨ ਉੱਤੇ 20% ਤੱਕ ਛੋਟ ਲਈ **SIMEONONSECURITY** ਵਰਤੋ।

ਸੈਂਸਰ ਜਾਂ ਨਿਰਯਾਤ ਜੋੜਨ ਤੋਂ ਪਹਿਲਾਂ [RayScout Rayhunter ਵਿੱਚ ਕੀ ਜੋੜਦਾ ਹੈ](/articles/rayscout-orbic-rc400l-rf-monitoring/) ਪੜ੍ਹੋ। ਤਿੰਨੇ ਸੇਵਾਵਾਂ ਜਾਂਚਣ ਲਈ [Orbic ਪਰਦੇਦਾਰੀ ਪ੍ਰਯੋਗਸ਼ਾਲਾ ਦੀ ਗਾਈਡ](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) ਵਰਤੋ, ਜਾਂ ਰਿਕਾਰਡਿੰਗ ਅਤੇ device diagnosis ਲਈ [Rayhunter ਸਮੱਸਿਆ ਹੱਲ ਕਰਨ ਦੀ ਗਾਈਡ](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) ਵੇਖੋ।
