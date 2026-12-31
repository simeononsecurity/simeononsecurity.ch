---
title: "CompTIA A+ (220-1201): Networking Fundamentals"
date: 2025-01-01
lastmod: 2026-10-21
weight: 2
toc: true
draft: false
description: "Master networking for the CompTIA A+ 220-1201 Core 1 exam. Learn TCP and UDP ports, wireless technologies, networked host services, network hardware, SOHO configuration, and tools."
genre: ["CompTIA A+ Course", "Networking", "TCP/IP", "Wireless Networking", "IT Support", "CompTIA Certification", "Help Desk", "Network Hardware", "SOHO Networks", "IT Fundamentals"]
tags: ["CompTIA A+", "220-1201", "networking", "TCP", "UDP", "ports", "wireless", "802.11", "DNS", "DHCP", "routers", "switches", "PoE", "SOHO", "IP addressing", "networking tools"]
cover: "/img/cover/comptia-a-plus-networking-fundamentals-devices-setup.webp"
coverAlt: "A digital illustration of a modern networking setup featuring routers, switches, and access points with colorful cables and wave signals on a dark background."
coverCaption: "Master Networking Fundamentals for the A+ 220-1201 Exam"
---

[Click Here to Return To the CompTIA A+ Course Page](/a-plus-start/)

**Networking** is **23%** of the **CompTIA A+ 220-1201 Core 1** exam, the second-largest domain. This module covers ports and protocols, wireless standards, host services, network hardware, SOHO setup, and tools. *Memorize the common ports because the exam tests them directly.*

**Weight clarification:** Networking is the third-largest Core 1 domain by exam percentage. Hardware is 25%, and Hardware and Network Troubleshooting is 28%. The 23% figure above is the correct weight.

Every support call eventually touches the network. You diagnose connectivity by knowing which protocol runs on which port, how wireless bands differ, and what each device on the wire does. This module gives you that foundation.

## Common Ports and Protocols

You must know these ports by number. **TCP** is connection-oriented and reliable, while **UDP** is connectionless and fast.

| Port | Protocol | Purpose |
|------|----------|---------|
| 20/21 | **FTP** | File transfer |
| 22 | **SSH/SFTP** | Secure remote shell |
| 23 | **Telnet** | Insecure remote shell |
| 25 | **SMTP** | Sending email |
| 53 | **DNS** | Name resolution |
| 67/68 | **DHCP** | IP address assignment |
| 80 | **HTTP** | Web traffic |
| 110 | **POP3** | Receiving email |
| 143 | **IMAP** | Receiving email |
| 443 | **HTTPS** | Encrypted web traffic |
| 445 | **SMB** | File and printer sharing |
| 3389 | **RDP** | Remote desktop |

*Telnet and FTP send data in clear text, so prefer SSH and HTTPS.*

### Read the transport column (2.1)

**Transmission Control Protocol (TCP)** delivers an ordered stream and retransmits missing data. **User Datagram Protocol (UDP)** sends individual datagrams without built-in delivery guarantees. Application behavior and network conditions determine the delay you experience.

| Service | Transport and purpose |
|---|---|
| **FTP** | TCP 21 carries commands. In active mode the server traditionally sends data from TCP 20 |
| **DNS** | Queries often start on UDP 53. A truncated reply prompts a client to retry over TCP 53 |
| **DHCP for IPv4** | UDP 67 serves the server and UDP 68 serves the client |
| **NetBIOS over TCP/IP** | UDP 137 handles names, UDP 138 datagrams and TCP 139 sessions |
| **LDAP** | TCP 389 handles directory queries. Some locator services use UDP 389 |

**Remote access** uses TCP 22 for SSH and TCP 23 for Telnet. SFTP transfers files through SSH. Remote Desktop Protocol (RDP) typically starts on TCP 3389 and also supports UDP 3389. For Windows file sharing, modern SMB uses TCP 445. **CIFS** names an older SMB dialect.

**Mail delivery** between servers typically uses SMTP on TCP 25. POP3 on TCP 110 retrieves messages. IMAP on TCP 143 synchronizes server folders and message state. For a reader who needs the same folders on two devices, choose IMAP with transport encryption over a download-only workflow.

**Web traffic** commonly uses TCP 80 for HTTP and TCP 443 for HTTPS. HTTP/3 carries HTTPS over QUIC, typically on UDP 443. A port number alone proves neither the application nor the security of a connection.

*For a DNS lookup returning a truncated reply, include both transports in your ticket.*

## Wireless Networking

You match the band and standard to the environment.

| Band | Trait |
|------|-------|
| **2.4 GHz** | Longer range, slower, more interference |
| **5 GHz** | Faster, shorter range, less crowded |
| **6 GHz** | Newest, widest channels, Wi-Fi 6E and 7 |

The **802.11** standards advance over time: **802.11n (Wi-Fi 4)**, **802.11ac (Wi-Fi 5)**, **802.11ax (Wi-Fi 6/6E)**, and **802.11be (Wi-Fi 7)**. Short-range radios include **NFC** for tap actions and **RFID** for tags and badges.

*On 2.4 GHz, use non-overlapping channels 1, 6, and 11 to avoid interference.*

### Choose channel width (2.2)

Treat channels 1, 6 and 11 as a **20 MHz** plan for 2.4 GHz where local regulations permit those channels. Wider channels occupy more spectrum and leave fewer independent choices for neighboring access points. **Bluetooth** accessories share the 2.4 GHz band.

**Practice check.** Two nearby access points use 20 MHz channels 1 and 6. Your analyzer shows little activity on 11. If local rules allow all three, try channel 11 at 20 MHz and compare retries and throughput at the same desk before and after the change.

**Band compatibility** matters before speed. A 5 GHz-only client never sees a 6 GHz-only network. For a device labeled Wi-Fi 6, check for explicit 6 GHz support such as Wi-Fi 6E. Compare measured signal and throughput at the intended desk since walls and neighboring traffic change the result.

## Services Provided by Networked Hosts

You identify what each server role does on the network.

- **DNS** resolves names to IP addresses.
- **DHCP** hands out IP addresses, gateways, and DNS servers automatically.
- **File servers** store shared documents centrally.
- **Print servers** queue jobs to shared printers.
- **Proxy servers** filter and cache web requests.
- **Web servers** host sites and applications.

A **database server** stores structured records and answers queries. If a catalog page loads but product searches return an application error, check the application's database connection and service logs. A working web page proves only part of the request path.

You configure **DNS records** so services resolve correctly:

| Record | Maps |
|--------|------|
| **A** | Name to IPv4 address |
| **AAAA** | Name to IPv6 address |
| **CNAME** | Name to another name (alias) |
| **MX** | Domain to mail server |
| **TXT** | Text for SPF, DKIM, verification |

### Trace a failed delivery (2.3–2.4)

An **MX record** directs incoming mail toward a recipient's mail system. A **spam gateway** filters messages before delivery. A **mail server** handles message transfer or mailbox storage. If a gateway log records a quarantined attachment, investigate the policy decision before changing the MX record.

| Network service | Role |
|---|---|
| **Load balancer** | Distributes requests among available servers |
| **Unified threat management (UTM)** | Combines functions such as traffic filtering and malware inspection |
| **AAA service** | Checks identity, grants access and records usage |
| **Syslog collector** | Receives events from multiple systems |

*Compare timestamps against the same time zone.* Clock synchronization through **NTP** helps correlate a gateway decision with a mail server event.

A **supervisory control and data acquisition (SCADA)** system monitors or controls industrial processes. An **Internet of Things (IoT)** sensor reports measurements over a network. Consult the responsible operator before interrupting either service.

## Networking Hardware

You connect and route traffic with the right device.

- A **switch** forwards frames between devices on the same LAN by MAC address.
- A **router** moves packets between networks and to the internet.
- An **access point (AP)** bridges wireless clients onto the wired network.
- A **firewall** filters traffic by rules at the boundary.
- **Power over Ethernet (PoE)** delivers power and data over one cable to APs, cameras, and phones.

A **network interface card (NIC)** connects a host to a network. Each Ethernet or Wi-Fi interface uses a **media access control (MAC) address** for local frame delivery. A dock's wired adapter often has a different address from the laptop's wireless adapter. Match the active interface to the switch or lease record.

### Connect a powered camera (2.5)

A **patch panel** terminates building cables without switching traffic. Trace the camera jack to its panel port, then identify the switch port. An **unmanaged switch** usually needs no setup. A **managed switch** gives you controls such as VLAN assignment and port monitoring.

| PoE standard | Maximum power at the source |
|---|---|
| **802.3af, Type 1** | 15.4 W |
| **802.3at, Type 2** | 30 W |
| **802.3bt, Types 3 and 4** | 60 W and 90 W respectively |

**Worked example.** Four cameras each request a 30 W allocation. A switch with four Type 2 ports and a 90 W total budget falls 30 W short. Allow for cable losses when comparing source power with device requirements. *Choose a larger budget or a compatible standards-based injector for the fourth run.*

## SOHO Network Configuration

You set up small office and home networks with correct addressing.

| Address type | Use |
|--------------|-----|
| **Static** | Manually set, for servers and printers |
| **Dynamic (DHCP)** | Auto-assigned, for clients |
| **APIPA** | 169.254.x.x self-assigned when DHCP fails |
| **IPv6** | 128-bit addresses for modern networks |

A **private IP range** such as 192.168.0.0/16 stays inside the LAN, while **NAT** translates it to one public address for internet access.

**Automatic Private IP Addressing (APIPA)** gives a client an IPv4 link-local address when DHCP fails on systems supporting this fallback. A client with only a link-local IPv4 address lacks a normal routed IPv4 path. Check the DHCP lease before changing DNS. If IPv6 service still works, some sites still load over IPv6.

### Check a printer lease (2.6)

Your **DHCP scope** serves host numbers 50 through 150 on a small IPv4 subnet. A manually configured printer uses 80 and sometimes loses connectivity. Check for an existing lease or another device using 80. Resolve any conflict before assigning an address.

A **DHCP lease** grants temporary use of an address. Clients normally renew before expiry. If the printer must stay manually configured, keep its address out of dynamic allocation with a DHCP **exclusion**. Check existing leases first. An exclusion prevents future allocation but does not revoke a current lease.

For a **reservation**, select an available address according to the server's rules, associate the printer's client identifier and set the printer to use DHCP. Verify the lease, subnet mask, gateway and DNS settings on the printer. Print a test page by name from an authorized workstation.

### Check the path off the local network (2.6)

A **subnet mask** tells an IPv4 host which address bits identify the network. With a /24 mask, hosts sharing the first 24 bits normally communicate directly on the same LAN. For a destination outside the subnet, a host with no more specific route sends traffic to the **default gateway**.

**Practice check.** A laptop prints locally but cannot reach a service on another subnet. A second laptop on the same staff Wi-Fi reaches both. Compare the first laptop's mask and gateway with its lease. If the gateway is missing, verify the DHCP options and renew the lease after an approved correction. Retest both destinations.

## Compare network connections (2.7)

| Access type | Handoff or constraint |
|---|---|
| **Fiber** | An optical network terminal (ONT) terminates the fiber service |
| **Cable** | A cable modem connects to the coaxial feed |
| **DSL** | A digital subscriber line modem uses telephone copper. Loop length affects speed |
| **Cellular** | Mobile service depends on coverage and plan limits |
| **WISP** | A wireless internet service provider often needs a clear path to a fixed antenna |
| **Satellite** | The terminal needs a clear sky view. Orbit affects latency |

**Practice check.** A rural office has a clear view of a provider tower and a low cellular data allowance. Compare a fixed wireless quote against expected monthly traffic and test call quality at peak hours. *Check the service limits before selecting a backup connection.*

| Network | Example |
|---|---|
| **PAN**, personal area network | A phone and a Bluetooth headset |
| **LAN**, local area network | Wired PCs in one office |
| **WLAN**, wireless LAN | Staff laptops using an access point |
| **MAN**, metropolitan area network | A city network linking libraries across town |
| **WAN**, wide area network | Links between regional offices |
| **SAN**, storage area network | Servers accessing shared block storage |

*Classify a network by purpose as well as distance. A SAN serves storage traffic even inside one room.*

## Networking Tools

You build and test cabling with the right tools.

| Tool | Job |
|------|-----|
| **Crimper** | Attaches RJ45 connectors to cable |
| **Cable tester** | Verifies wiring continuity and order |
| **Toner probe** | Traces a cable in a bundle |
| **Punchdown tool** | Seats wires into patch panels and jacks |
| **Wi-Fi analyzer** | Maps signal strength and channel use |
| **Loopback plug** | Tests a network port |

**Trace a dead wall jack (2.8).** A toner and probe identify the far end of an isolated, unpowered practice cable. A wire-map tester reports an open on pin 6. Which result tells you whether the conductor reaches the other end?

**Expected result.** The tone identifies the run. The open means the tester found no continuous path on pin 6. Inspect both terminations before blaming the cable inside the wall.

**Retest the repair.** On a straight-through run, expect pins 1 through 8 to match end to end. *A passing wire map alone does not verify the required speed.*

## Additional Networking Objective Details

Networked hosts also provide **syslog** for centralized event collection, **NTP** for clock synchronization, **AAA** for authentication, authorization, and accounting, and database services for applications. Internet appliances include spam gateways, unified threat management devices, load balancers, and proxy servers. Legacy SCADA systems and IoT devices need inventory and access controls because their maintenance and update options vary.

For SOHO configuration, an IPv4 address, subnet mask, default gateway, and DNS server must agree with the network. DHCP scopes define available addresses, reservations bind a lease to a device, and exclusions keep selected addresses out of the dynamic pool. Recognize public and private IPv4 addresses and the common private ranges: 10.0.0.0/8, 172.16.0.0/12, and 192.168.0.0/16. IPv6 uses 128-bit addresses.

Hardware comparisons also include cable modems, DSL modems, optical network terminals, NICs and their MAC addresses, patch panels, and PoE injectors versus PoE switches. Match each device to its role before troubleshooting a link.

For objective 2.7, distinguish internet access types from network types. Satellite, fiber, cable, DSL, cellular, and WISP describe provider connectivity. LAN, WAN, PAN, MAN, SAN, and WLAN describe network scope or purpose. Objective 2.8 also includes a **network tap**, which provides a copy of traffic for monitoring, and a **loopback plug**, which tests a port's transmit and receive paths. Use a cable tester for continuity and wire-map faults, and a Wi-Fi analyzer for channel use and signal conditions. The 220-1201 port list also includes **NetBIOS/NetBT on ports 137 to 139** and **LDAP on port 389**. A cable stripper prepares cable jacket without nicking conductors.

## Distinguish RFID, NFC, and aligned email authentication (objectives 2.2 and 2.4)

RFID covers radio-based identification systems across several frequencies and ranges. NFC is a short-range family of technologies commonly used for tap-based exchange and payment. NFC is not a synonym for all RFID. Match the technology to the read range, power, tag type, and application.

SPF authorizes sending hosts for a domain. DKIM verifies a signed message component. DMARC checks whether a passing SPF or DKIM identity aligns with the visible `From` domain and tells receivers how to handle failures. One aligned SPF or DKIM pass is enough for DMARC to pass. A pass for a non-aligned domain alone is not enough.

## Distinguish VLAN and VPN boundaries (objective 2.4)

A VLAN segments Layer 2 broadcast domains on managed switching infrastructure. A VPN creates an encrypted or otherwise protected logical tunnel across a network, usually at Layer 3 or above. VLAN membership does not encrypt traffic across an untrusted path, and a VPN does not by itself create separate switch broadcast domains.

## Next Steps

Continue Core 1 with [Hardware Components](/a-plus/hardware-components-cpu-ram-storage-motherboards/) and [Virtualization and Cloud Computing](/a-plus/virtualization-cloud-computing-concepts/). Diagnose connectivity in [Hardware and Network Troubleshooting](/a-plus/hardware-network-troubleshooting-core1/). For home wireless design, see [the best Wi-Fi mesh system for consumers](/articles/best-wifi-mesh-system-for-consumers/) and [Ubiquiti UniFi vs TP-Link Omada](/articles/ubiquiti-unifi-vs-tp-link-omada/). Return to the [CompTIA A+ Course](/a-plus-start/).
