---
title: "Cisco CCNA (200-301): Network Fundamentals"
date: 2025-01-01
lastmod: 2026-10-10
toc: true
draft: false
description: "Practice CCNA v1.1 subnetting, packet paths, MAC learning, and IPv4 and IPv6 addressing with a worked Packet Tracer checkpoint and answer key."
genre: ["Cisco CCNA Course", "Networking", "Network Fundamentals", "Switching", "IP Addressing", "Wireless", "Cisco Certification", "Routing and Switching", "Network Architecture", "IT Networking"]
tags: ["Cisco CCNA", "200-301", "network fundamentals", "OSI model", "TCP", "UDP", "IPv4", "IPv6", "subnetting", "switching", "MAC address table", "wireless", "virtualization", "network components", "topologies"]
cover: "/img/cover/cisco-ccna-network-fundamentals-topology-components.webp"
coverAlt: "A digital illustration of various network components including routers and switches, interconnected with vibrant lines on a dark background, representing a modern network topology."
coverCaption: "Master Network Fundamentals for the CCNA 200-301 Exam"
---

[Click Here to Return To the Cisco CCNA Course Page](/ccna-start/)

**Network Fundamentals** is **20%** of the **Cisco CCNA (200-301)** exam. This module covers the components, addressing, and switching concepts that underpin every network. *Subnetting shows up everywhere, so practice it until it is automatic.*

A solid grasp of these basics makes every later domain easier. You learn what each device does, how data moves, and how addressing ties it together.

The opening domain label and weight apply to **CCNA v1.1**. The separately labeled transition examples use the **v2.0** objective numbers.

## Network Components

Each device plays a specific role in moving and protecting traffic.

| Component | Role |
|-----------|------|
| **Router** | Forwards packets between networks using Layer 3 addresses |
| **Layer 2 switch** | Forwards frames within a LAN using MAC addresses |
| **Layer 3 switch** | Switches frames and routes between VLANs |
| **Next-generation firewall** | Filters traffic with deep inspection and application awareness |
| **IPS** | Detects and blocks malicious traffic inline |
| **Access point** | Bridges wireless clients to the wired network |
| **WLC** | Centrally manages many access points |
| **PoE** | Delivers power and data over a single Ethernet cable |

## Topologies and Cabling

Network designs scale from a small office to a data center.

- **Two-tier** (collapsed core) merges core and distribution for smaller sites.
- **Three-tier** separates core, distribution, and access for large campuses.
- **Spine-leaf** gives predictable latency in modern data centers.
- **SOHO** covers a small office or home office network.

**Trace a small office connection (v1.1 1.2.e).** A provider handoff connects to the office router. A switch links wired stations and an access point links Wi-Fi devices. One appliance might perform all three local roles. If a wired computer still reaches the internet while every wireless client loses service, check the access point and wireless settings first. Mark the device that owns each function on your diagram.

Draw two leaf switches and two spines for **objective 1.2.c**. In [Cisco's two-tier spine-leaf design](https://www.cisco.com/c/en/us/td/docs/dcn/whitepapers/cisco-application-centric-infrastructure-design-guide.html), each leaf connects to both spines. Attach one server to each leaf and trace the two paths between servers. Both paths cross one spine, so losing one spine leaves a path through the other. Equal hop counts alone give no guarantee of equal delay under load.

Cabling choice depends on distance and speed. **Single-mode fiber** carries signals the farthest, **multimode fiber** suits shorter runs, and **copper** works for short links inside a building. Watch for **duplex mismatch**, **speed mismatch**, collisions, and errors when a link misbehaves.

## TCP Versus UDP

Both protocols ride on top of IP, but they trade reliability for speed.

| Feature | TCP | UDP |
|---------|-----|-----|
| **Connection** | Connection-oriented | Connectionless |
| **Reliability** | Acknowledged, retransmits | Best effort |
| **Use case** | Web, email, file transfer | Voice, video, DNS |

## IPv4 and IPv6 Addressing

You must configure and verify **IPv4 addressing and subnetting**. Private ranges (RFC 1918) conserve public addresses and stay inside the network.

| Class | Private range |
|-------|---------------|
| A | 10.0.0.0/8 |
| B | 172.16.0.0/12 |
| C | 192.168.0.0/16 |

**IPv6** uses 128-bit addresses and supports a much larger address space. Know these types:

- **Global unicast** is routable on the internet.
- **Unique local** is private, similar to RFC 1918.
- **Link local** (FE80::/10) is automatic and stays on the local link.
- **Multicast** and **anycast** deliver to groups and to the nearest member.

For **objectives 1.9.b and 1.9.c**, ask how many interfaces should receive one packet. If two DNS servers share an **anycast** address, routing selects one server. “Nearest” means the best path according to the routing protocol, regardless of geographic distance. A **multicast** packet targets every interface in the group within the packet's scope. See [RFC 4291 on IPv6 addressing](https://www.rfc-editor.org/rfc/rfc4291).

```text
! Assign an IPv4 address and an IPv6 address to an interface
Router(config)# interface g0/0
Router(config-if)# ip address 192.168.10.1 255.255.255.0
Router(config-if)# ipv6 address 2001:db8:acad:10::1/64
Router(config-if)# no shutdown
```

## Switching Concepts

A switch builds a **MAC address table** by learning the source MAC of every frame it receives.

- **MAC learning** records which port reaches each MAC address.
- **Aging** removes stale entries after a timeout.
- **Frame flooding** sends unknown unicast and broadcast traffic out other ports in the same VLAN. Multicast forwarding depends on switch features and group membership.

```text
! View the MAC address table
Switch# show mac address-table
```

## Wireless and Virtualization

Wireless networks use **nonoverlapping channels** (1, 6, and 11 on 2.4 GHz) to avoid interference. An **SSID** names the network, and encryption protects the air. **Virtualization** runs many servers on one host, while **containers** package apps lightly, and **VRFs** create separate routing tables on one router.

## Lab 1: Address and Predict a Packet Path

Use the [course topology](/ccna-start/) before configuring the routers. In Packet Tracer, place and cable PC-A, S1, S2, PC-B, R1, R2, and SRV1. Save a clean copy. The later lessons enable VLANs and routing. For now, set PC-A to `10.10.10.10/24` with gateway `10.10.10.1` and PC-B to `10.10.20.10/24` with gateway `10.10.20.1` in Desktop > IP Configuration. Enter SRV1 as `198.51.100.10/24`, gateway `198.51.100.1`. A failed ping before the gateways are configured is expected, not a completed network test.

Work a subnet before using the simulator: a `/26` leaves six host bits, so each block has 64 addresses. `10.10.10.0/26` ranges from `.0` to `.63`, with usable `.1` through `.62`. `10.10.10.64/26` ranges from `.64` to `.127`, with usable `.65` through `.126`. For a `/28` at `10.10.10.64`, the block is `.64` through `.79`, with usable `.65` through `.78`. Show the bit count or block-size calculation in your worksheet. Answer a new drill: what is the network, broadcast, and usable range for `10.10.10.96/27`? Check: network `.96`, broadcast `.127`, usable `.97` through `.126`.

Predict the first PC-A packet to its gateway after later setup. PC-A ARPs for `10.10.10.1`. S1 learns PC-A's source MAC on its access port, then floods the ARP request only within VLAN 10. After R1 answers, S1 learns R1's source MAC on its uplink and forwards later frames toward R1. S2's VLAN 20 PC does not receive the VLAN 10 broadcast. Use Simulation mode or `show mac address-table` after traffic to compare your prediction with learned ports. Entries age out, so send traffic again if the table is empty.

Your checkpoint is an address table, the `/27` answer with reasoning, a three-step ARP and MAC-learning prediction, and one observed MAC table or simulation event. Pass when every address has a unique subnet and gateway, and you explain why PC-B needs routing to reach PC-A. If Packet Tracer names interfaces differently, record the names from your own project.

## Place hosts and services across network boundaries (objectives 1.1f, 1.1g, 1.2d, 1.2f, and 1.3b)

An endpoint is a client or device that sends or receives network traffic. A server supplies a service such as DNS, DHCP, file access, or authentication. Place each endpoint and service on a documented subnet and identify its gateway, local path, and external dependencies.

A WAN connects networks across broader geographic or provider boundaries. An on-premises service runs in infrastructure the organization operates at its location. A cloud service runs on a provider platform under a shared responsibility model. Shared media lets multiple devices contend for one transmission channel, while a point-to-point link connects two endpoints directly. Choose the topology and medium that match the path, capacity, and failure domain.

## Derive and verify an IPv6 interface identifier (1.9d and 1.10)

For a 48-bit MAC `00:1A:2B:3C:4D:5E`, modified EUI-64 inserts `FF:FE` between the first and last 24 bits, then flips the universal/local bit in the first octet. `00` becomes `02`, producing interface identifier `021A:2BFF:FE3C:4D5E`. Join it to an authorized `/64` prefix as `2001:db8:10:20:021a:2bff:fe3c:4d5e`. Treat this as a derivation exercise, not a recommendation to expose a hardware-derived identifier on a live network. Modern privacy addressing often uses temporary identifiers.

Verify a host's active adapter and IPv6 path on the operating system in use. On Windows, inspect `ipconfig /all` and `route print -6`. On macOS, inspect `ifconfig` and `netstat -rn -f inet6`. On Linux, inspect `ip -6 addr`, `ip -6 route`, and the configured resolver. Record the active interface, prefix length, default route, and DNS source. A valid address without a route or working name resolution does not establish end-to-end connectivity.

References: [Cisco CCNA v1.1 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf) and [RFC 5737 documentation addresses](https://www.rfc-editor.org/rfc/rfc5737).

## Diagnose a slow link (1.3, 1.4 and 1.11)

Compare both ends of a point-to-point Ethernet link with `show interfaces`. Record speed, duplex and the change in error counters during a second sample. Use these fictional readings to choose your next check.

| Evidence | Interpretation and next check |
|---|---|
| One end reports half duplex and late collisions. Its peer reports full duplex and rising CRC errors. | Suspect a duplex mismatch. Compare negotiation settings on both ends. Ordinary contention on shared half-duplex Ethernet differs from late collisions on this link. |
| One end forces 100 Mb/s and the other forces 10 Mb/s. The link stays down. | The speeds disagree. Check supported rates and restore compatible negotiation settings on both ends in a lab copy. |
| Both ends agree on full duplex. Frame check errors keep rising. | Inspect the cable, connectors and transceivers. Substitute one known-good component and compare fresh counters. |

For a wireless client, **radio frequency (RF)** conditions affect delivery even with a working Ethernet uplink. Two nearby access points on overlapping 2.4 GHz channels interfere with each other. Compare signal strength, retries and channel use before moving one radio to a permitted nonoverlapping 20 MHz channel. Changing the SSID or encryption leaves the channel unchanged.

## Check both address families (1.6, 1.8 and 1.10)

In a separate two-node exercise, connect a PC directly to the example router interface above. Give the PC `192.168.10.2/24` and `2001:db8:acad:10::2/64`. On the router, check `show ip interface brief` for line state and `show ipv6 interface g0/0` for the global address and prefix. Expect an active link and the same /64 on both nodes.

Ping each of the router's two interface addresses from the PC. An IPv4 reply alone leaves IPv6 unverified. If IPv6 fails, compare the first four hextets and prefix lengths before looking for a remote route. Neither local test needs a default route. For a separate client worksheet, compare the active adapter's IPv4 mask and default gateway with its IPv6 prefix and default route. A link-local IPv6 gateway is valid on the correct interface.

## Choose the right isolation boundary (1.12)

Two departments use overlapping private prefixes on one router. Which boundary keeps their routes separate? A **virtual routing and forwarding instance (VRF)** provides an independent forwarding table. Check which VRF owns each interface before interpreting a route lookup. A virtual machine runs its own guest operating system. Containers ordinarily share the host kernel. Neither compute choice alone separates the router's forwarding tables.

## Diagnose a client path for CCNA v2.0 (1.1–1.6)

Record the link, the assigned prefix and the expected first hop before changing anything. Use these supplied observations to decide which check comes next.

| Observation | Check before changing configuration |
|---|---|
| A fiber interface reports weak receive power after an optics replacement. | Compare the receive reading at each end with the installed module’s limits. Confirm the fiber type, wavelength, distance and connections at both ends. One light level gives no assurance of a working bidirectional link. |
| A copper link fails the cable tester’s pair map. | Verify continuity and the pinout across the installed link. Match the cable and termination to the intended interface speed before testing negotiation again. |
| A client has `192.0.2.70/26` and gateway `192.0.2.1`. Its lease should come from `192.0.2.64/26`. | The gateway is outside the assigned subnet. Compare the lease, expected gateway and client route before changing the mask. |
| An IPv6 client expects prefix `2001:db8:20:1::/64` but the router advertises `2001:db8:20::/64`. | Compare the advertised prefix and client route separately from the interface identifier. A valid modified EUI-64 identifier gives no assurance of the correct prefix. |
| The WLAN is visible, but a client fails to join. Another client joins at the same location. | Compare the failed client’s configured security mode with the WLAN policy before changing channels. Separate authentication failure from interference, a missing address and failed reachability. |
| Two containers share a virtual machine and one process needs a different guest kernel. | Compare the isolation boundary. The hypervisor presents virtual hardware to a VM with its own guest kernel. Containers in that VM share the guest kernel. Use another VM if the workload requires a separate kernel. |

On Windows, macOS and Linux, capture the same minimum evidence from the client adapter and route views. Include the address and prefix, default route, connected SSID and negotiated security mode where available. Verify the default gateway by address before comparing a DNS lookup. For an RF issue, record band, channel width, signal and interference for the same location and interval.

**Choose a band from the evidence (v1.1 1.11, v2.0 1.5).** In a US office, two nearby 20 MHz radios use overlapping 2.4 GHz channels 1 and 3. Compare utilization on 1, 6 and 11 before choosing separate channels. A dual-band client performs better on 5 GHz near the access point, but retries rise behind a concrete wall. Compare signal, noise and retries on both bands at the desk. A quiet channel still needs adequate coverage. [Cisco wireless RF guide](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/technical-reference/wireless-rf-reference-guide.html)

**Check the power budget (v1.1 1.1.h).** A lab switch has a 120 W Power over Ethernet (PoE) budget and has already allocated 108 W. A new access point needs a 20 W allocation on a port rated for 30 W. The switch reports a power denial. Would a different port on the same budget help?

Only 12 W remain, so the switch falls 8 W short even though the port supports 20 W. Choose a compatible lab switch with at least 20 W available. Verify the allocation and access point startup before testing the management VLAN.

For v2.0 2.2.b, the power check supports both AP designs. After startup, confirm that a standalone AP is reachable for local management. For a controller-based AP, also verify that the intended controller registers it.

### Compare wireless client records

For each case, write down the first failed check and the evidence you would collect next. Use the supplied records for CCNA v2.0 objectives 1.5.a through 1.5.d and 1.6.

**1. Which profile fits the WLAN?** The staff network requires WPA3-Enterprise with certificate-based EAP-TLS. A macOS laptop authenticates and receives a lease. A Windows laptop at the same desk sees the network but has a saved WPA3-Personal profile. Should you request a new lease first?

No. WPA3-Personal uses SAE for password authentication. The staff network expects 802.1X with a client certificate. Check the approved enterprise profile, client certificate and trusted authentication server settings. Verify successful authentication before checking the lease.

**2. Where did the address request stop?** A Linux laptop on the same WLAN passes authentication. Policy assigns VLAN 30. The client sends DHCPDISCOVER, but no DHCPOFFER reaches the client. A macOS laptop on VLAN 20 receives a lease. Does the working laptop rule out a DHCP problem?

No. The lease proves service on VLAN 20 alone. Compare the Linux client's assigned VLAN with the expected policy. For a remote DHCP server, check whether the VLAN 30 relay forwarded the request and whether the server logged an offer. An offer at the server narrows the next check to the return path.

**3. Which band meets the desk target?** The same receiver sampled two 20 MHz channels at the desk under similar loads. For this exercise, require a signal-to-noise ratio (SNR) of at least 25 dB and fewer than 10% retries. Subtract the noise floor from the received signal.

| Band and channel | Signal | Noise floor | Retries |
|---|---:|---:|---:|
| 2.4 GHz, channel 1 | −55 dBm | −72 dBm | 18% |
| 5 GHz, channel 36 | −63 dBm | −92 dBm | 4% |

Choose 5 GHz. Channel 36 gives `−63 − (−92) = 29 dB` with 4% retries. Channel 1 has a stronger signal but only `−55 − (−72) = 17 dB` with 18% retries. A nearby radio on overlapping channel 3 is one possible source of interference. Compare its airtime with retry spikes before blaming the radio. SNR alone identifies no source.

## Next Steps

Build switched networks in [Network Access](/ccna/network-access-vlans-spanning-tree-wireless/), then route between them in [IP Connectivity](/ccna/ip-connectivity-routing-ospf-static-routes/). Review [tips for passing certification exams](/articles/tips-and-tricks-for-passing-comptia-exams/) and return to the [Cisco CCNA Course](/ccna-start/).
