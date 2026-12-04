---
title: "RayScout on the Orbic RC400L: Wi-Fi and Cellular Monitoring"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "See how RayScout combines Orbic RC400L Wi-Fi and cellular observations with EFF Rayhunter alerts."
genre: ["Wireless Security", "Privacy", "Network Diagnostics"]
tags: ["RayScout", "Orbic RC400L", "Rayhunter", "Wi-Fi monitoring", "cellular security"]
cover: "/img/cover/rayscout-orbic-rc400l-rf-monitoring.webp"
coverAlt: "Editorial illustration of a compact hotspot beside separate Wi-Fi and cellular signal patterns."
coverCaption: ""
---

RayScout turns the Orbic RC400L into a local dashboard for Wi-Fi and cellular observations. The independent Go project from AnubisDarkwatch runs beside EFF Rayhunter and pulls in selected Rayhunter alerts. Its main benefit is context. You see the nearby wireless environment and Rayhunter's findings in one place, then open Rayhunter to review the underlying cellular recording. [RayScout project](https://github.com/anubisdarkwatch/RayScout)

For cellular surveillance research alone, start with Rayhunter. Add RayScout when Wi-Fi observations, location-aware exports, or optional Bluetooth sensors would help answer a specific question. This overview uses the RayScout v1.0.1 release, published December 2, 2026. Features below come from the tagged source and project documentation. [RayScout v1.0.1](https://github.com/anubisdarkwatch/RayScout/releases/tag/v1.0.1)

## What RayScout sees

| Input | Stock RC400L | What to expect |
| --- | --- | --- |
| Wi-Fi | Yes | Observations from 2.4 and 5 GHz access points, with vendor hints from MAC address prefixes. |
| Cellular | Yes | Serving-cell information from the modem and a separate summary of Rayhunter alerts. |
| Bluetooth Low Energy | Add a sensor | The documented XIAO ESP32-S3 companion feeds Bluetooth observations to the hub. |
| GPS | Add a location source | A phone or compatible companion supplies position for geographic logging. |
| LoRa | Add compatible hardware | The optional Wio-SX1262 relay sends alerts over radio. |

RayScout uses the hotspot's Wi-Fi scanning utilities and polls the modem for cell information. Wi-Fi scanning may send normal probe traffic, and a LoRa relay transmits when used for alerts. The RC400L is an LTE hotspot. RayScout's support for parsing newer cellular fields does not add a 5G radio to the Orbic. [RayScout tagged documentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1) · [Orbic Speed 4G manual](https://orbic.us/cdn/shop/files/OrbicSpeed4G_UserGuide_2022_v2.pdf?v=3049508432229426286)

## Why keep Rayhunter installed

**Rayhunter analyzes the hotspot's own cellular signaling** for patterns associated with cell-site simulators. **RayScout summarizes selected Rayhunter findings** and puts them alongside its own observations. Open the original Rayhunter recording when you need the heuristic name, timing, or capture. A tower change in RayScout and a Rayhunter warning are different pieces of evidence. Neither identifies who operates a nearby transmitter. [EFF's Rayhunter introduction](https://www.eff.org/deeplinks/2025/03/meet-rayhunter-new-open-source-tool-eff-detect-cellular-spying) · [EFF's findings from early deployments](https://www.eff.org/deeplinks/2025/09/rayhunter-what-we-have-found-so-far)

Suppose your own access point appears under a second radio address after you add a mesh node. RayScout gives you a place to compare observations. Check your router's radio inventory before deciding whether the new entry is unexpected. If Rayhunter flags a cellular event at the same time, inspect and record that event separately. A shared timestamp alone gives no basis for linking the two.

## Read the dashboard and handle exports

On the Orbic's private Wi-Fi, open **`http://192.168.1.1:8090`** for RayScout and **`http://192.168.1.1:8080`** for Rayhunter. Both use HTTP. Treat the hotspot Wi-Fi as the access boundary, and keep both interfaces off shared or public networks. The RayScout server exposes settings and export actions as well as observations. [RayScout dashboard documentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1#accessing-the-dashboard-pc-vs-phone) · [Rayhunter web UI guide](https://efforg.github.io/rayhunter/using-rayhunter.html#the-web-ui)

RayScout offers **WiGLE CSV, GeoJSON, and KML** exports, with optional third-party uploads. Start with a local export. Review coordinates and radio identifiers before sharing. A trace gathered around your own equipment may still include nearby networks or tie your observations to a home or travel route. [RayScout tagged documentation](https://github.com/anubisdarkwatch/RayScout/tree/v1.0.1)

For **local-only work**, leave upload credentials unset and block internet access before opening **Live Map & Radar**. The tab opens on Street Map by default and requests external map tiles when a location is available. The RSSI radar view works offline. [RayScout map and radar source](https://github.com/anubisdarkwatch/RayScout/blob/v1.0.1/orbic-hub/internal/server/web/index.html)

## Choose your next step

Start with the [RayScout setup guide](/articles/install-rayscout-orbic-rc400l/) to run a simulated dashboard or add the hub to an already administered RC400L. See the [three-dashboard Orbic privacy lab](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/) for the role of DagShell and the order to verify each service. The [Rayhunter device comparison](/articles/rayhunter-device-comparison-2026-complete-review/) covers hardware choices, and the [Rayhunter security analysis guide](/articles/rayhunter-security-analysis-best-practices-2026/) covers capture review.

**Store disclosure.** For a prepared Orbic, check the [STS Collective listing with selectable firmware](https://stscollective.com/discount/SIMEONONSECURITY?redirect=%2Fproducts%2Forbic-rc400l-rayhunter-firmware-condition). Look for RayScout on listings with a DagShell option and confirm your firmware choice before ordering. Use **SIMEONONSECURITY** for up to 20% off eligible items.
