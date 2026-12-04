---
title: "How to Install RayScout on an Orbic RC400L With Authorized USB Access"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Run the RayScout demo or install the hub on an Orbic RC400L with authorized USB admin access."
genre: ["Wireless Security", "Privacy", "Network Diagnostics"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Android Debug Bridge", "installation"]
cover: "/img/cover/install-rayscout-orbic-rc400l.webp"
coverAlt: "Editorial illustration of a compact hotspot connected to a laptop by USB."
coverCaption: ""
---

Install RayScout by copying the project's ARMv7 hub to an Orbic RC400L whose **USB debugging session already has administrator access**. Run the hub in the foreground and open the dashboard through USB forwarding. On a stock Orbic or a unit without existing administrative access, start with the desktop demo below. You get the same interface populated with simulated observations.

This guide follows the **v1.0.1** release. Its desktop executables are installers for their respective operating systems. The separate `rayscout-linux-armv7` file is the hub binary used here. The installer and tagged README differ on menu options, and the network installer relies on a privileged device access path. The direct file-copy procedure below uses your existing USB session. It was checked against the tagged source. An on-device run is still unverified. [RayScout v1.0.1 release](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## Check the device and download

1. Read the hardware label. Use an **Orbic RC400L** with working EFF Rayhunter. A matching-looking RC400LX or a different Rayhunter-supported device needs its own compatibility evidence. [RayScout hardware requirements](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#hardware-capabilities)
2. Export any Rayhunter recordings you need and save them outside the hotspot. Charge the device and connect a data-capable USB cable to a computer with Android Debug Bridge (ADB). [EFF recording controls](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [Android Debug Bridge docs](https://developer.android.com/tools/adb)
3. Download `rayscout-linux-armv7` from the tagged release and [`rules.json` from the same tag](https://raw.githubusercontent.com/anubisdarkwatch/RayScout/v1.0.1/rules.json). Compute the binary's SHA-256 with `shasum -a 256 rayscout-linux-armv7` on macOS, `sha256sum rayscout-linux-armv7` on Linux, or `Get-FileHash rayscout-linux-armv7 -Algorithm SHA256` in PowerShell. Compare the full value with the `digest` for the ARMv7 asset in the [v1.0.1 GitHub release metadata](https://api.github.com/repos/anubisdarkwatch/RayScout/releases/tags/v1.0.1). A match verifies the download against the published asset.

## Stage and start the hub over USB

From your computer, check the USB session. Connect only the Orbic for this procedure. Continue when ADB lists the expected device as `device` and the existing shell reports `uid=0`. If ADB reports `unauthorized` or the shell has a different user ID, stop before copying files. [ADB device and shell documentation](https://developer.android.com/tools/adb)

```sh
adb devices -l
adb shell id
```

In the folder containing the two downloaded files, save the following as `config.json`. Both listeners bind to the device's loopback interface. The example uses its own data directory and keeps GPS forwarding off while you check the dashboard.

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

Create a new staging directory. These steps install a separate copy of the binary and leave startup and firewall settings alone. [RayScout configuration source](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/config/config.go)

```sh
adb shell 'mkdir /data/rayscout-local && chmod 700 /data/rayscout-local && echo "Staging directory created"'
```

Continue only if ADB prints **Staging directory created**. Run each command below in order and stop if a transfer or permission change fails.

```sh
adb push rayscout-linux-armv7 /data/rayscout-local/rayscout
adb push rules.json /data/rayscout-local/rules.json
adb push config.json /data/rayscout-local/config.json
adb shell chmod 700 /data/rayscout-local/rayscout
adb shell
```

In the Orbic shell, start the hub in the foreground.

```sh
/data/rayscout-local/rayscout -config /data/rayscout-local/config.json
```

Leave that terminal open. In a second terminal, set up host forwarding. `--no-rebind` prevents ADB from replacing an existing forward on the host port. [ADB command reference](https://android.googlesource.com/platform/packages/modules/adb/+/refs/heads/main/docs/user/adb.1.md)

```sh
adb forward --no-rebind tcp:8090 tcp:8090
```

Open **`http://127.0.0.1:8090`** on the connected computer after forwarding succeeds. If ADB reports a conflict, stop and check the existing mapping. Check that the dashboard loads and reports Rayhunter status. Compare the status with Rayhunter's dashboard on the hotspot's Wi-Fi. A dashboard load confirms the web service. A fresh observation for your own access point checks the collection path. Give the collectors time to update and use the foreground log to diagnose failures.

When finished, press **Ctrl+C** in the terminal running RayScout. If you created the forward above, remove it with `adb forward --remove tcp:8090`. The staged files and any saved session remain under `/data/rayscout-local`. The hub needs a manual start after reboot with this procedure. An installation configured for Wi-Fi access uses **`http://192.168.1.1:8090`** by default. This USB-only configuration uses the forwarded computer address. [RayScout startup source](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go) · [RayScout dashboard documentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Try the dashboard without an Orbic

On macOS or Linux, install a supported Go toolchain. The module declares Go 1.22 as its minimum. Download and unpack the v1.0.1 source in a fresh directory, enter `orbic-hub`, then build the hub executable. Use a disposable config so the demo keeps HTTP, GPS input, and session files local. [Go installation](https://go.dev/doc/install) · [RayScout module](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/go.mod)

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

Open **`http://127.0.0.1:8090`** and wait for the simulated observations. A desktop test on an Apple Silicon Mac verified the demo dashboard and sample observations. The tagged v1.0.1 source reports `1.0.0` internally, so use the tag or published digest to identify your download. Stop the demo with **Ctrl+C**. [RayScout demo startup](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/cmd/rayscout/main.go)

## Start with the right hardware

STS Collective offers [prepared Orbic units with a firmware selector](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Look for RayScout where the listing offers DagShell. If you plan to install the hub yourself, confirm the RC400L label and existing USB administration before ordering. Use **SIMEONONSECURITY** for up to 20% off eligible items.

Read [what RayScout adds to Rayhunter](/articles/rayscout-orbic-rc400l-rf-monitoring/) before adding sensors or exports. Use the [Orbic privacy lab guide](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) to check all three services, or the [Rayhunter troubleshooting guide](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) for recording and device diagnostics.
