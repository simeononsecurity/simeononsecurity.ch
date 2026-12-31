---
title: "CEH v13: Sniffing"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master sniffing for the EC-Council Certified Ethical Hacker (CEH v13) exam. Learn passive and active sniffing, ARP poisoning, MAC flooding, Wireshark, tcpdump, and sniffing countermeasures."
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "sniffing", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/ceh-v13-sniffing-network-traffic-analysis.webp"
coverAlt: "A digital artwork of a modern workspace with a laptop displaying vibrant network traffic analysis, surrounded by glowing lines representing data flow and network connections."
coverCaption: "Master Sniffing for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**Sniffing** captures and analyzes network traffic in the **EC-Council CEH v13** course. This module covers passive and active sniffing, switch-based attacks, and the tools that read packets off the wire. *Capture traffic only on networks you are authorized to test.*

A sniffer reads packets as they cross the network. On unencrypted protocols this exposes credentials, session tokens, and sensitive data in plaintext.

## Passive vs. Active Sniffing

The network design decides which approach works.

| Type | Where it works | Method |
|------|----------------|--------|
| **Passive** | Hubs, mirrored ports | Listens without altering traffic |
| **Active** | Switched networks | Forces traffic to your host |

Switches send traffic only to the right port, so an attacker uses active techniques to redirect it.

## Active Sniffing Attacks

You manipulate Layer 2 to intercept traffic.

- **ARP poisoning** sends forged ARP replies so victims send traffic through you. This is a man-in-the-middle position.
- **MAC flooding** tries to exhaust a switch's MAC table. Some switches then flood unknown unicast traffic, while others rate-limit or protect the port. The result depends on the device and configuration.
- **DHCP starvation** exhausts the DHCP pool, then a rogue server hands out malicious settings.

```bash
# Capture traffic on an interface and filter for HTTP
sudo tcpdump -i eth0 -A 'tcp port 80'
```

## Analysis Tools

| Tool | Use |
|------|-----|
| **Wireshark** | Deep graphical packet analysis |
| **tcpdump** | Command-line capture and filtering |
| **Ettercap** | Man-in-the-middle and ARP poisoning |
| **dsniff** | Extracts credentials from traffic |

You apply display filters in Wireshark like `http.request` or `tcp.port == 443` to focus on relevant packets.

## Countermeasures

You defend against sniffing with encryption and switch hardening.

- **Encrypt** traffic with TLS, SSH, and VPNs so captured data stays unreadable.
- **Dynamic ARP Inspection (DAI)** validates ARP packets against trusted bindings where configured. It helps block spoofed ARP traffic, but needs correct DHCP snooping bindings or approved static entries.
- **Port security** limits MAC addresses per port to stop flooding.

Encryption limits what a passive sniffer reads. Captured ciphertext still exposes metadata such as endpoints, timing, and volume, and poor key management or compromised endpoints create other paths to the data.

## Trace a changed DNS resolver

A workstation starts using an unfamiliar resolver after a lease renewal. Compare the **DHCP lease** with the approved server and resolver list. A wrong resolver in the lease points to an address configuration problem. An approved resolver returning a disputed answer calls for a separate review of DNS records and cache history.

**DHCP snooping** limits which switch ports accept server replies. Dynamic ARP Inspection checks a different relationship between local addresses and hardware identifiers. *Neither control authenticates the contents of a DNS answer.*

## Detect capture risk and review observation points

Audit switch mirror or SPAN sessions, packet-broker rules, capture hosts, and access to saved traces. Remove unauthorized mirror destinations and protect captures as sensitive data. A passive observer might send no traffic, so an absence of unusual packets does not prove that no capture is occurring. Use endpoint, switch-configuration, and physical-access evidence within the authorized scope.

## Distinguish DNS cache poisoning from a resolver change

A lease names the correct resolver, yet several clients receive the same stale address. **DNS cache poisoning** means a resolver accepted forged data into its cache. A legitimate record change also leaves older answers in cache until their time to live expires. Compare the resolver’s answer, remaining lifetime, configured DNS view, and authoritative change history before assigning a cause.

**DNSSEC validation** checks the authenticity and integrity of signed records through a chain of trust. *An unsigned zone offers no such assurance. A validation failure also warrants a check for expired signatures or a configuration error.*

## Check whether an observed identity was spoofed

Spoofing presents a false identity or network address. An unexpected address association might also follow an authorized gateway failover. Compare the observation time with switch, routing and change records. Document the sensor’s position before deciding which traffic the capture represents. Report any unexplained identity change alongside the evidence from the affected endpoint.

## Check the limits of a capture report {#check-the-limits-of-a-capture-report}

A network report cites a saved packet capture and a gateway flow export from different parts of a test network. The capture summary lists the capture point and time, and says it retained headers only. A handoff claims a private message was read because the flow export shows a connection during the same minute.

**Worked decision.** The flow export supports the connection observation. The header-only capture leaves message content unobserved. Preserve the report and acquisition metadata under the approved evidence policy. Request the application owner's audit result for the affected transaction before reporting disclosure. Keep any content-bearing record out of routine tickets.

## Next Steps

Move from technical capture to human attacks in [Social Engineering](/ceh/social-engineering/). Revisit malicious code in [Malware Threats](/ceh/malware-threats/). Return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
