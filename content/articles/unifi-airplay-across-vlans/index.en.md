---
title: "Make AirPlay Work Across UniFi VLANs"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Relay AirPlay discovery across two UniFi VLANs, scope the firewall rule, and test playback and IoT isolation."
genre: ["Networking", "Home Lab"]
tags: ["UniFi", "AirPlay", "mDNS", "VLAN segmentation", "zone-based firewall", "Apple TV"]
cover: "/img/cover/unifi-airplay-across-vlans.webp"
coverAlt: "A wireless signal between a phone and a TV with a small receiver."
coverCaption: "Verify device discovery and playback as separate checks."
---

Your iPhone is on your trusted VLAN and your Apple TV is on an IoT VLAN. Why does the Apple TV disappear from the AirPlay picker, or appear but fail to play? Use UniFi's **mDNS Proxy** for discovery and a **zone-based firewall policy** for the session traffic. Check both, then verify the IoT network still has no new path to a separate trusted device.

<!--more-->

## Prepare One Sender and Receiver

This example uses one iPhone, one Apple TV, and two existing VLANs routed by the same UniFi gateway. The [zone-based firewall requirements](https://help.ui.com/hc/en-us/articles/115003173168-Zone-Based-Firewalls-in-UniFi) list UniFi Network 9.0 or newer and gateway software 4.1 or newer. Menu labels depend on the Network release. See the [homelab VLAN plan](/articles/homelab-vlan-segmentation-plan/) for network and zone design.

Record the two VLAN and firewall zone names, the sender and receiver addresses, and the existing rules. Use stable addresses or supported device selectors for the firewall match. Start with a clip you control and verify playback works with both devices on the same authorized network. If playback fails there, check AirPlay access settings, display output, and pairing before changing the firewall.

Apple documents [several AirPlay discovery methods](https://support.apple.com/guide/deployment/use-airplay-dep9151c4ace/web), including Bluetooth and peer-to-peer. A nearby Apple TV appearing in the picker does not by itself prove the gateway relayed discovery. For the routed test, verify a Bonjour service from the trusted VLAN as well as playback. Keep Apple TV access controls in place and record whether a nearby peer-to-peer path might affect the result.

## Relay Only the AirPlay Services

**Multicast DNS**, or mDNS, advertises services on a local network. In the [UniFi mDNS Proxy](https://help.ui.com/hc/en-us/articles/12648701398807-UniFi-Gateway-Multicast-DNS-mDNS-Proxy) settings, select **Custom**. Limit the VLAN scope to your trusted and IoT VLANs, and select the AirPlay services. Apple specifies both Bonjour service types for this kind of gateway:

```text
_airplay._tcp.local
_raop._tcp.local
```

Use UniFi's built-in entries when they cover both types. The proxy relays service announcements between the selected networks. Service scoping applies to the selected service types and VLANs. Other eligible AirPlay receivers on those VLANs might still advertise, so limit actual access with the endpoints in your firewall policy.

If the picker stays empty, confirm both devices are on the intended networks, then check the service types and VLAN scope. Where Wi-Fi multicast filtering is enabled, verify its settings allow the expected announcements. A macOS client on the trusted VLAN offers an optional Bonjour check:

```bash
dns-sd -B _airplay._tcp local.
```

Look for the intended receiver name, then stop the browse with Ctrl+C. Repeat with `_raop._tcp` for the audio service. Device discovery does not establish a working playback session.

## Allow the Specific Playback Path

In the zone matrix, first inspect existing **trusted to IoT** rules. If a rule already permits the required path, use the test below before adding another. For an isolated sender and receiver, the worked policy uses:

| Field | Example match |
|---|---|
| Source zone and client | Trusted zone, one iPhone |
| Destination zone and device | IoT zone, one Apple TV |
| Action and scope | Allow only the required playback flows for this device pair |
| Return path | Established or related return traffic for the permitted flow |

UniFi documents policy order and **Auto Allow Return Traffic** in its [zone-based firewall guide](https://help.ui.com/hc/en-us/articles/115003173168-Zone-Based-Firewalls-in-UniFi). Check whether a generated or existing return policy matches before any broader block. Keep new IoT-initiated connections to the trusted zone denied. Use the same device scope for IPv6 on dual-stack networks.

Apple's [port reference](https://support.apple.com/en-us/103229) lists ports by service. The playback mode and device versions affect which flows you need. Start with the documented scope and inspect the denied flow if playback fails. In a test network you administer, gateway logs for the two devices help identify the protocol, port, and direction. Add only the required flow after confirming which session produced the match.

## Verify Playback and Isolation

Run the following checks and record each result. The outcomes below are expected for the worked configuration, with device and policy checks to perform on your own gateway.

| Check | Expected result |
|---|---|
| **Discovery.** Browse for Bonjour services from the trusted VLAN. | The intended Apple TV appears with the selected service type. |
| **Playback.** Start the clip from the trusted iPhone. | The intended Apple TV plays audio and video after any pairing prompt. |
| **Playback policy.** Inspect policy matches for the session. | The matched flows use the intended sender, receiver, and direction. |
| **Isolation.** Try a known listener on a separate trusted device from an IoT test client. | The connection fails. First confirm the listener works from an allowed trusted client. |

### Set Up a Disposable Isolation Check

If you need a listener, use [Python's local HTTP server](https://docs.python.org/3/library/http.server.html#command-line-interface) on a disposable test device on the trusted VLAN. Replace `192.0.2.20` in both examples with the test device's trusted VLAN address. The server binds to one address and serves an empty directory.

```bash
empty_dir=$(mktemp -d)
python3 -m http.server 8765 --bind 192.0.2.20 --directory "$empty_dir"
```

Run the request from an allowed trusted client first, then from an IoT test client. Expect HTTP `200` from the trusted client and no HTTP response from the IoT client. Stop the temporary server with Ctrl+C after both checks.

```bash
curl --noproxy '*' -sS -o /dev/null -w '%{http_code}\n' --max-time 5 http://192.0.2.20:8765/
```

If discovery works and playback fails, check Apple TV access settings and the expected flow and return rules. For a failed isolation check, disable the new firewall exception, restore the previous mDNS scope if needed, and confirm the original deny behavior before trying a narrower change. Save the verified result with your [VLAN traffic matrix](/articles/homelab-vlan-segmentation-plan/#build-a-traffic-matrix).
