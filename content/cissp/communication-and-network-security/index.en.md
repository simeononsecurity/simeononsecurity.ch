---
title: "ISC2 CISSP: Communication and Network Security"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master Communication and Network Security for the ISC2 CISSP exam. Learn secure network architecture, segmentation, wireless and cellular networks, modern network concepts, and secure channels."
genre: ["ISC2 CISSP Course", "Network Security", "Secure Architecture", "Segmentation", "Wireless Security", "ISC2 Certification", "Information Security", "Zero Trust", "SDN", "Cybersecurity"]
tags: ["ISC2 CISSP", "CISSP", "network security", "OSI model", "TCP/IP", "IPSec", "TLS", "segmentation", "VLAN", "microsegmentation", "wireless", "5G", "SDN", "VPC", "CDN", "secure channels"]
cover: "/img/cover/isc2-cissp-communication-network-security-architecture.webp"
coverAlt: "A digital illustration of a secure network architecture, featuring layered OSI and TCP/IP models, wireless networks like Wi-Fi and 5G, and components like NAC, all against a dark background with vibrant accents."
coverCaption: "Master Communication and Network Security for the CISSP Exam"
---

[Click Here to Return To the ISC2 CISSP Course Page](/cissp-start/)

**Communication and Network Security** is **13%** in the April 2024 CISSP outline and **12.8%** in the April 2027 outline. This module covers how you design networks that resist attack and move data through channels nobody else can read. *Apply security principles to networking rather than memorizing vendor commands, since the CISSP tests concepts, not configuration syntax.*

Networks carry every byte your organization values. A flat, trusting network lets one compromised host reach everything. A segmented, encrypted, monitored network contains the damage. This domain teaches you to design the second kind.

The opening weight follows the April 2024 outline. For exams from **April 15, 2027**, [ISC2 assigns 12.8% to Domain 4](https://edge.sitecorecloud.io/internationf173-xmc4e73-prodbc0f-9660/media/Project/ISC2/Main/Media/documents/exam-outlines/2027/EXAMS-CISSP-Exam-Outline-English-RB-Revised-1016-ENU-2.pdf). The clinic policy exercise below covers software-defined security and remote work.

## The OSI and TCP/IP Models

You must know the **OSI model** layers cold because the exam describes attacks and controls by layer.

| Layer | Name | Examples | Threats |
|-------|------|----------|---------|
| 7 | Application | HTTP, DNS, SMTP | Injection, malware |
| 6 | Presentation | TLS, encoding, encryption | Weak ciphers |
| 5 | Session | RPC, session setup | Session hijacking |
| 4 | Transport | TCP, UDP | SYN floods, port scans |
| 3 | Network | IP, ICMP, routing | Spoofing, routing attacks |
| 2 | Data Link | Ethernet, MAC, ARP | ARP poisoning, MAC flooding |
| 1 | Physical | Cables, radio, hubs | Wiretapping, jamming |

The **TCP/IP model** collapses these into four layers: Application, Transport, Internet, and Link. A common memory aid for OSI top to bottom is "All People Seem To Need Data Processing."

**IPv4** uses 32-bit addresses and is nearly exhausted. **IPv6** uses 128-bit addresses, builds in IPSec support, and removes the need for NAT. Both run on the same network layer.

## Secure Protocols

You replace clear-text protocols with encrypted equivalents at every layer.

| Insecure | Secure replacement | Protects |
|----------|--------------------|----------|
| HTTP | HTTPS (TLS) | Web traffic |
| Telnet | SSH | Remote shell |
| FTP | SFTP or FTPS | File transfer |
| SNMPv1/v2 | SNMPv3 | Network management |

- **IPSec** secures IP traffic with two modes. *Transport mode* encrypts the payload only. *Tunnel mode* encrypts the whole packet and is used for site-to-site VPNs. It uses **AH** for integrity and **ESP** for confidentiality and integrity.
- **SSH** gives an encrypted remote shell and tunnels other protocols.
- **SSL/TLS** secures application traffic. *SSL is deprecated, so use TLS 1.2 or 1.3.*

```bash
# Test which TLS versions and ciphers a server accepts
nmap --script ssl-enum-ciphers -p 443 example.com

# Open an encrypted shell to a server with key-based authentication
ssh -i ~/.ssh/id_ed25519 admin@server.example.com
```

**Check the negotiated protection (4.1).** IPv6 traffic has no automatic confidentiality. With IPsec, mode determines which headers sit inside the protected packet. AH provides authentication and integrity without encryption. ESP with encryption provides confidentiality, with a visible outer IP header in tunnel mode. For private SNMPv3 management traffic, require **authPriv**. The version alone leaves the security level unspecified.

## Network Segmentation

**Segmentation** divides a network so a breach in one zone does not spread. It is one of the strongest controls you can apply.

- **Physical segmentation** uses separate hardware for separate networks. It is the strongest and most expensive option.
- **Logical segmentation** uses **VLANs** to separate traffic on shared hardware and **VPNs** to extend a trusted network over an untrusted one.
- **Micro-segmentation** isolates individual workloads with their own policies. It is the foundation of **zero trust** networking, where no host trusts another by default.
- A **DMZ** (screened subnet) holds public-facing servers between two firewalls so the internet never reaches the internal network directly.

You connect segmentation back to [Security Architecture and Engineering](/cissp/security-architecture-and-engineering/), where defense in depth and zero trust are defined.

### Separate routes from permissions (4.1)

**Virtual routing and forwarding (VRF)** keeps separate routing tables on one router. A **virtual domain** on a firewall separates policy and administration where the platform supports this feature. For a clinic sharing equipment with a pharmacy, check both the routes exchanged between networks and the rules governing each permitted connection.

A **network overlay** carries logical networks across shared physical links through encapsulation. A sensor on the physical link might see only tunnel endpoints. *Check workload logs or a sensor after decapsulation before drawing conclusions about individual sessions.*

## Wireless and Cellular Networks

Wireless removes the physical boundary, so you secure the air itself.

| Technology | Range | Security notes |
|-----------|-------|----------------|
| **Wi-Fi** | Building | Use WPA3, disable WPS, separate guest SSIDs |
| **Bluetooth** | Personal | Disable discovery, beware bluejacking and bluesnarfing |
| **Zigbee** | Home/IoT | Low-power mesh, weak default keys on many devices |
| **Satellite** | Global | High latency, encrypt the link |
| **4G/5G** | Wide area | 5G adds stronger encryption and network slicing |

**WPA3** is the current Wi-Fi standard and fixes the offline-dictionary weakness of WPA2 with **SAE**. Always isolate IoT and guest devices on separate networks so a cheap smart bulb cannot reach your servers.

**SAE applies to WPA3-Personal.** Enterprise deployments use 802.1X and an authentication service. Check the mode each client negotiated, especially on mixed networks. Separate network names still need forwarding rules between guest, device and staff segments.

## Modern Network Concepts

- **Software-Defined Networking (SDN)** separates the control plane from the data plane, so you manage the network through software and apply policy centrally.
- **Virtual Private Cloud (VPC)** is an isolated network inside a cloud provider where you control subnets, routing, and security groups.
- **Content Delivery Network (CDN)** caches content near users to cut latency and absorb DDoS traffic.

You judge network performance with four metrics:

| Metric | Meaning |
|--------|---------|
| **Bandwidth** | Maximum data rate of a link |
| **Latency** | Delay for data to travel end to end |
| **Jitter** | Variation in latency, harmful to voice and video |
| **Throughput** | Actual data delivered, always at or below bandwidth |

## Network Components and Secure Channels

You secure the devices that move traffic.

- **Network Access Control (NAC)** checks a device's identity and health before it joins the network and quarantines noncompliant devices.
- **Endpoint security** protects the hosts at the edge with EDR, host firewalls, and patching.
- **Transmission media** matters: fiber resists tapping and electromagnetic interference better than copper.

You protect communication channels by content type:

- **Voice** over IP needs encryption such as SRTP and protection against toll fraud.
- **Video and collaboration** tools need encryption, access controls, and meeting-link hygiene.
- **Remote access** uses VPNs, MFA, and posture checks so a home device cannot become an entry point.

### Diagnose a failed clinic link (4.1 through 4.3)

A **software-defined wide area network (SD-WAN)** applies policy to choose among available paths. In a hub-and-spoke topology, both clinic links might still depend on one hub. Restrict changes through the controller’s application programming interface (API) and log who approved each routing change.

| Observation | Next check |
|---|---|
| **Weak wireless signal relative to noise** | Compare the signal-to-noise ratio near the access point and in the exam room to locate interference or loss of signal strength. |
| **Both circuits lose service** | Check hub availability and carrier outage reports before ordering another local circuit. |
| **Only meeting rooms fail** | Compare physical switch admission logs with virtual network access controls on the conferencing service. |

*After failover, confirm a test call reaches the intended participants and guest devices still lack access to private sessions.* Record the outage interval and compare recovery with the telecom provider’s service commitment.

## Trace a vendor support call across three planes

A supplier needs remote diagnostics while a clinic runs video visits. *Which traffic deserves priority, and where should the supplier session end?*

- **Data plane (4.1).** Voice, video and storage traffic share a link. Measure jitter and loss during backup windows. Schedule bulk transfers or shape traffic if congestion coincides with call degradation.
- **Control plane (4.2).** Restrict who exchanges routing information. Check whether a redundant circuit shares power or physical cabling with the primary path.
- **Management plane (4.3).** Terminate vendor access at an approved gateway. Grant time-limited access to the named device, log the session and verify denial to the clinical network over both IP versions.

## Include storage, switching, and traffic direction in the network model (4.1)

iSCSI carries SCSI block storage commands over IP networks. Protect its initiators, targets, authentication, and network segments like other sensitive storage paths. Distinguish north-south traffic that crosses a network boundary from east-west traffic between internal systems. Both paths need monitoring and policy.

A cut-through switch begins forwarding after reading enough of a frame to choose an egress port, which reduces latency but might forward some corrupted frames. Store-and-forward receives the full frame and checks its frame check sequence before forwarding, trading latency for error checking. Pick and verify the mode against the network's needs.

## Trace a remote clinic’s traffic (4.1 through 4.3)

A video visit uses **unicast** for a stream to one recipient. **Multicast** targets a subscribed group. IPv4 **broadcast** addresses a local broadcast domain. IPv6 uses multicast for functions such as neighbor discovery. **Anycast** sends traffic to one of several instances sharing an address, selected by routing policy.

- **Network boundaries.** A tunnel adds outer headers. Check where the inner traffic becomes visible and where a distributed firewall enforces workload policy. An isolated routing table still shares infrastructure. An air gap requires physical separation from the other network.
- **Capacity and support.** Compare throughput, jitter and signal-to-noise ratio during busy periods. Check the satellite backhaul and the provider peering link separately. Traffic shaping prioritizes selected flows within available capacity. Record cable protection, redundant power, warranty and replacement arrangements.
- **Service placement.** Network functions virtualization (NFV) runs functions such as firewalls in software on shared compute. Check whether redundant instances share a host. Limit the content delivery network (CDN) to approved public materials and keep private recordings out of shared caches.

### Compare converged services and interconnects (4.1)

**Voice over IP (VoIP)** shares network capacity with data applications. Prioritize time-sensitive audio and restrict access to call control. A large file transfer during a call offers a useful test of delay and jitter.

For the outline’s **InfiniBand over Ethernet** topic, distinguish a native InfiniBand fabric from RDMA over Converged Ethernet (RoCE), which carries remote direct memory access traffic on Ethernet. Limit communication to approved cluster peers. **Compute Express Link (CXL)** connects processors, accelerators and memory. When assigning pooled memory to a new workload, verify isolation and sanitization before reuse.

### Keep a management path available (4.1)

**In-band management** shares the production network. A routing failure might cut off both clinic traffic and administrator access. **Out-of-band management** uses a separate path, such as a dedicated console network. Check whether both paths still depend on the same power supply, identity provider or carrier. Restrict and log emergency access even when the primary network is unavailable.

### Check both directions at the edge (4.1)

A clinic exchanges routes with a provider through **peering**. On ingress, accept only agreed route announcements from the peer. On egress, advertise only the clinic’s approved prefixes. A separate **traffic policy** governs which applications send and receive data across the link.

*If a call reaches the clinic but audio fails in one direction, trace the return path.* Compare routing decisions with firewall logs for each direction before changing access rules.

## Verify a remote clinic policy for April 2027 (4.1 and 4.3)

**Software-defined security** expresses controls as policies for software to enforce. A clinic allows remote clinicians to join assigned video visits from managed laptops. Its policy denies access from guest devices. A network controller selects routes, while the access service checks identity and device status.

*The clinician joins a test visit. A guest device also joins. Does the policy pass?* No. The working route proves reachability. Compare the approved policy revision with the revision active at the enforcement point. Check the recorded decision for each device using fictional appointments.

An **intrusion detection system (IDS)** reports suspicious traffic. An inline **intrusion prevention system (IPS)** also blocks traffic under configured rules. A detection alert alone leaves the access decision unresolved. Check admission records for the remote participant and the meeting room separately.

## Next Steps

With the network secured, continue to [Identity and Access Management](/cissp/identity-and-access-management/) to control who reaches these systems, then [Security Assessment and Testing](/cissp/security-assessment-and-testing/) to verify the controls hold. Compare real-world gear in [Fortinet vs Cisco network security](/articles/fortinet-vs-cisco-network-security-comparison/) and return to the [ISC2 CISSP Course](/cissp-start/).
