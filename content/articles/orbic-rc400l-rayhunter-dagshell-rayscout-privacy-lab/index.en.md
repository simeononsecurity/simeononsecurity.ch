---
title: "Orbic RC400L Privacy and Pentesting Lab With Rayhunter, DagShell, and RayScout"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Set up an Orbic RC400L privacy lab and test the local Rayhunter, DagShell, and RayScout dashboards."
genre: ["Wireless Security", "Privacy", "Network Diagnostics"]
tags: ["Orbic RC400L", "Rayhunter", "DagShell", "RayScout", "privacy lab"]
cover: "/img/cover/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab.webp"
coverAlt: "Editorial illustration of a compact hotspot at the center of three distinct dashboard panels."
coverCaption: ""
---

An Orbic RC400L fits three jobs into one pocket-sized LTE hotspot. **EFF Rayhunter** flags unusual cellular signaling. **DagShell** shows the hotspot's interfaces, routes, and connection status. **RayScout** adds Wi-Fi and serving-cell observations and summarizes Rayhunter alerts. On a private pentesting bench, the three views help you document your own equipment and understand which layer produced a finding.

Start with a prepared unit or existing authorized access, verify one service at a time, and record what works after a reboot. RayScout's maintainer documents side-by-side operation with Rayhunter and optional DagShell. The three-way setup described here was checked against the projects' documentation and source. Performance and stability on a single unit still need a hardware test. [RayScout v1.0.1 documentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

## Three tools and three local dashboards

Join the Orbic's own private Wi-Fi and enter the full address, including the scheme and port. The addresses below assume the hotspot uses its default gateway and each service uses its default listener.

| Tool | Dashboard | Use it to |
| --- | --- | --- |
| EFF Rayhunter | `http://192.168.1.1:8080` | Start or review a cellular recording, inspect heuristics, and download a capture. |
| DagShell | `https://192.168.1.1:8443/` | Check uptime, hotspot interfaces, routes, and active connections. |
| RayScout | `http://192.168.1.1:8090` | See nearby Wi-Fi and serving-cell observations, view Rayhunter status, and export a local session. |

Rayhunter and RayScout serve these dashboards over HTTP. DagShell uses HTTPS with a local certificate. A browser warning means the browser has not established trust in the certificate. Confirm the certificate or signing CA through your provisioning record before trusting the dashboard. Keep administrative interfaces on a private management link. [EFF's web UI documentation](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui) · [DagShell dashboard access](https://github.com/dagnazty/DagShell#accessing) · [RayScout dashboard access](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone)

## Bring up one service at a time

1. **Start with Rayhunter.** Confirm the hardware label reads RC400L. Use a compatible inserted SIM for cellular monitoring. EFF says a paid service plan is unnecessary for Rayhunter. Ordinary internet hotspot use has separate carrier requirements. Open Rayhunter and check for a recording with a plausible timestamp. Save a small baseline capture. [EFF Rayhunter FAQ](https://efforg.github.io/rayhunter/faq.html#do-i-need-an-active-sim-card-to-use-rayhunter) · [Verizon Orbic support](https://www.verizon.com/support/verizon-orbic-speed-mobile-hotspot/)
2. **Verify DagShell on a prepared or already managed unit.** Open its HTTPS dashboard, check uptime, and compare the IP and routing views with the known configuration of your bench. Review the unit's provisioning notes for the installed build and certificate. Keep the exercise to read-only diagnostics. [DagShell project documentation](https://dagnazty.github.io/DagShell/) · [DagShell and Rayhunter guide](/articles/dagshell-orbic-rcl400-custom-firmware-guide-2026/#complementary-capabilities)
3. **Add RayScout through existing authorized USB administration.** Use the [RayScout installation guide](/articles/install-rayscout-orbic-rc400l/) for the ARMv7 hub and a USB-only dashboard. That setup opens at `http://127.0.0.1:8090` on the connected computer. A standard Wi-Fi-bound RayScout service uses the address in the table. Read [the RayScout overview](/articles/rayscout-orbic-rc400l-rf-monitoring/) before adding a Bluetooth sensor or GPS source.
4. **Reboot and repeat the checks.** Confirm the stock admin page, Rayhunter recording, and DagShell status. Restart RayScout manually if you used the USB-only guide. A reachable dashboard proves the web service responds. A newer recording timestamp, updated network status, and fresh observations test the three data paths.

**Keep the install scope clear.** The projects' documented stock-device workflows use privileged Orbic access paths. A preconfigured Rayhunter and DagShell unit gives you a baseline for the first two dashboards. The RayScout USB procedure starts with administrative USB access already in place. Start with the simulated demo if your unit lacks that access.

## Check the services under a small workload

Use your own access point and a known network layout. In RayScout, look for a fresh observation for that access point. In DagShell, check the hotspot's route and status. In Rayhunter, note the active recording time and any named heuristic warnings. Compare the results with your known setup without changing settings mid-test.

**Different ports do not isolate the radios.** RayScout polls modem AT interfaces and reads Rayhunter through its local HTTP interface. Some modem interfaces overlap with DagShell's. If results stall or become inconsistent, stop the extra modem polling and recheck Rayhunter on its own. Compare after each change and record the versions and symptoms. [RayScout cellular collector](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/collectors/cell.go) · [DagShell device configuration](https://github.com/dagnazty/DagShell/blob/main/orbic_fw_c/device_config.h)

If all three dashboards fail, reopen the stock Orbic admin page at `http://192.168.1.1` and check the Wi-Fi connection and gateway. If only one fails, verify its scheme and port, then check whether the service is running. [Verizon's stock admin instructions](https://www.verizon.com/support/knowledge-base-232789/)

Use the [Rayhunter device compatibility FAQ](/articles/how-to-flash-rayhunter-devices-complete-guide/#device-and-compatibility-questions) when identifying a hotspot, the [Rayhunter troubleshooting guide](/articles/advanced-rayhunter-techniques-troubleshooting-2026/) for recording failures, and the [Rayhunter security analysis guide](/articles/rayhunter-security-analysis-best-practices-2026/) for interpreting findings. An alert is a lead to investigate. A quiet run does not rule out surveillance. [EFF's findings from early deployments](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

## Buy a prepared baseline if needed

STS Collective offers three relevant ways to order an Orbic. Look for RayScout where a DagShell option is available, and confirm the firmware choice, hardware label, and included accessories before ordering. Use **SIMEONONSECURITY** for up to 20% off eligible items.

- [Orbic RC400L prepared with Rayhunter and DagShell](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rcl400-rayhunter-dagshell-hotspot)
- [Orbic with selectable condition and firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition)
- [Open-box Orbic RC400L with firmware options](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Frayhunter-cell-site-simulator-imsi-catcher-stingray-detector-orbic-rc400l)

Build a baseline around the first question you want to answer. Use Rayhunter for cellular signaling, DagShell for how the hotspot is configured, and RayScout for nearby wireless observations. Keep recordings and location data local until you have reviewed what they contain.
