---
title: "CompTIA Network+ N10-009: Cabling and Addressing"
date: 2023-07-02
lastmod: 2026-12-31
toc: true
draft: false
description: "Learn cabling and addressing for Network+ N10-009 through copper, fiber, DAC, AOC, a controlled fault, saved evidence, and recovery proof in a lab."
genre: ["CompTIA Network+", "N10-009", "Networking", "Certification Course"]
tags: ["CompTIA Network+", "N10-009", "Cabling and Addressing", "network lab", "network troubleshooting", "exam prep"]
cover: "/img/cover/An_image_depicting_various_cables_and_connectors.webp"
coverAlt: "An image depicting various cables and connectors interconnecting devices in a network environment."
coverCaption: "Unleash the Power of Cables and Connectors!"
---

[Click Here to Return To the Network Plus Course Page](/network-plus-start)

## Introduction

In modern computer networks, **cables, connectors, and IP addressing** play a crucial role in establishing reliable and efficient communication. Understanding the different types of cables, connectors, and IP addressing schemes is essential for network administrators and IT professionals. This article provides an overview of various **cable types** and their appropriate usage, explains **connectors, termination standards**, and **fiber types**, and guides you through configuring subnets and understanding **IP addressing schemes**. By the end of this article, you will have a comprehensive understanding of cables, connectors, and IP addressing, enabling you to make informed decisions for network setups and configurations.

______

## Overview of Different Cable Types and Their Appropriate Usage

{{< youtube id="gOqypN9lTW4" >}}

Cables are the physical medium that carries data signals between network devices. Different cable types are used for specific purposes, and selecting the appropriate cable type is crucial for ensuring optimal network performance. Here are some commonly used cable types:

### Copper Cables

- **Twisted Pair:** Twisted pair cables consist of multiple pairs of insulated copper wires twisted together. They are commonly used for Ethernet networks and come in different categories, including **Cat 5**, **Cat 5e**, **Cat 6**, **Cat 6a**, **Cat 7**, and **Cat 8**. The higher the category, the better the cable's performance in terms of bandwidth and interference reduction.

- **Coaxial/RG-6:** Coaxial cables have a central conductor surrounded by insulation, a metallic shield, and an outer insulating layer. **RG-6** is a popular coaxial cable used for cable television and high-speed internet connections.

- **Twinaxial:** Twinaxial cables are similar to coaxial cables but with two inner conductors. They are commonly used in high-speed data transmission, such as in storage area networks (SANs) and high-performance computing (HPC) environments.

#### Fiber Cables

- **Single-mode:** Single-mode fiber cables are designed to carry a single ray of light over long distances with high bandwidth. They are suitable for long-haul and high-speed applications, such as backbone networks.

- **Multimode:** Multimode fiber cables allow multiple rays of light to propagate simultaneously. They are suitable for shorter distances and are commonly used in local area networks (LANs) and data centers.

Choosing the appropriate cable type depends on factors such as distance, bandwidth requirements, and environmental conditions. Fiber cables offer higher bandwidth and longer distances compared to copper cables but are generally more expensive.


______

## Explaining Connectors, Termination Standards, and Fiber Types

{{< youtube id="ktTtAQIvYkg" >}}

Connectors and termination standards are crucial for establishing physical connections between cables and network devices. Additionally, different fiber types offer varying performance characteristics. Let's explore these aspects in more detail:

### Connector Types

- **Local Connector (LC), Straight Tip (ST), Subscriber Connector (SC), Mechanical Transfer (MT), Registered Jack (RJ):** These are different types of connectors used to terminate fiber or copper cables. Each connector type has its own design and use case. For example, **RJ45** connectors are commonly used for Ethernet connections in twisted pair cables.

- **Angled Physical Contact (APC):** APC connectors feature a slightly angled end face, which reduces back-reflections. They are commonly used in applications that require low back-reflection, such as in fiber optic systems.

- **Ultra-Physical Contact (UPC):** UPC connectors have a flat end face and are widely used in fiber optic systems.

**Check the polish before mating fiber.** Here, flat means non-angled. A UPC end face is slightly rounded. An LC/APC jumper and an LC/UPC port share the LC body style and have incompatible contact surfaces. Match the specified polish at each end to avoid damage. [Fluke fiber connector guide](https://www.flukenetworks.com/blog/cabling-chronicles/101-series-what-apc-connector-and-how-do-i-test-it)

- **F-type Connector:** F-type connectors are used in coaxial cables, primarily for cable television and satellite TV connections.

- **Transceivers/Media Converters:** Transceivers are devices that convert electrical signals to optical signals and vice versa. They are used to connect different types of media, such as fiber to copper or fiber to Ethernet. Common transceiver types include Small Form-Factor Pluggable (SFP), Enhanced Form-Factor Pluggable (SFP+), Quad Small Form-Factor Pluggable (QSFP), and Enhanced Quad Small Form-Factor Pluggable (QSFP+).

#### Termination Standards

- **TIA/EIA-568A and TIA/EIA-568B:** These are termination standards for twisted pair cables. They define the wiring scheme for Ethernet connections. TIA/EIA-568B is the most commonly used standard.

**Read the wiring record.** T568A and T568B name pin assignments. They exchange the orange and green pairs. A straight-through office run specified as T568B at both ends has T568A at one end. Record crossed pairs. A split pair has a different result. Pin continuity passes while conductors lose their intended pairing. [Twisted-pair pin assignments](https://www.flukenetworks.com/knowledge-base/application-or-standards-articles-copper/differences-between-wiring-codes-t568a-vs.html) and [wire map testing](https://www.flukenetworks.com/blog/cabling-chronicles/wire-map-testing-it-s-not-all-about-color)

#### Fiber Types

- **Single-mode and Multimode:** We discussed the characteristics of these fiber types earlier in the article. Single-mode fibers offer longer reach and higher bandwidth, while multimode fibers are suitable for shorter distances.

Understanding connector types, termination standards, and fiber types is essential for properly establishing physical connections within a network infrastructure.


______

## Understanding IP Addressing

{{< youtube id="cHQCxQ_MC4E" >}}

IP addressing is a fundamental aspect of network communication, enabling devices to identify and communicate with each other. Let's explore IP addressing schemes and their significance.

### **Public vs. Private IP Addressing**

- **Public IP addressing** is used for devices connected to the internet, allowing them to communicate with other devices worldwide.
- **Private IP addressing** is used within local networks, providing internal communication while not directly accessible from the internet.
- **RFC1918** defines reserved IP address ranges for private networks.

### **IPv4 vs. IPv6**

- **IPv4** is the most widely used protocol for IP addressing, but its address space is limited. It uses 32-bit addresses.
- **IPv6** is the next-generation protocol that addresses the limitations of IPv4 with a larger address space using 128-bit addresses.

### **IPv4 Subnetting**

- **Classless Inter-Domain Routing (CIDR)** uses an explicit prefix length such as `/26`. **Variable-length subnet masking (VLSM)** allocates subnets with different prefix lengths inside one address block.
- IPv4 subnetting involves dividing the IP address space into smaller subnetworks, improving address utilization and network efficiency.

### **IPv6 Concepts**

- **Tunneling** allows IPv6 packets to be encapsulated within IPv4 packets, enabling communication between IPv6-enabled devices over an IPv4 infrastructure.
- **Dual stack** refers to the coexistence of IPv4 and IPv6 protocols on a network device, ensuring compatibility during the transition phase.
- **Shorthand notation** simplifies the representation of IPv6 addresses.
- **Router advertisement** is a mechanism in IPv6 that allows routers to announce their presence and network configuration parameters to devices on the network.
- **Stateless Address Autoconfiguration (SLAAC)** is an IPv6 feature that enables devices to configure their addresses automatically without the need for manual configuration.

______
## Configuring Subnets and Understanding IP Addressing Schemes

Subnets and IP addressing schemes are fundamental concepts in networking. Configuring subnets allows for efficient use of IP addresses and helps in network management. Here's an overview of subnet configuration and IP addressing schemes:

### IP Addressing Schemes

IP addressing schemes define how IP addresses are assigned and organized within a network. Common IP addressing schemes include:

- **Classful Addressing:** This addressing scheme divides IP addresses into classes, including Class A, Class B, and Class C. Each class has a predefined range of network and host addresses.

- **Classless Inter-Domain Routing (CIDR):** CIDR describes an address block by its prefix length independently of legacy address classes. Subnets within that block may use equal or different prefix lengths.

- **Private IP Addressing:** Private IP addressing allows the use of reserved IP address ranges for internal networks, as defined by [RFC 1918](https://tools.ietf.org/html/rfc1918). These private IP addresses are not routable over the internet and are commonly used in home and office networks.

- **Dynamic Host Configuration Protocol (DHCP):** DHCP is a network protocol that dynamically assigns IP addresses to devices within a network. It simplifies IP address management and eliminates the need for manual configuration.

Understanding subnet configuration and IP addressing schemes is vital for efficient network design and management.

### Subnet Configuration

{{< youtube id="qQEaAb_p8_E" >}}

When configuring subnets, network administrators divide a large IP address space into smaller subnetworks to improve network efficiency and security. Subnets help in organizing and managing IP addresses within a network. 

To configure a subnet, you need to determine the network address, subnet mask, and broadcast address. The network address identifies the specific subnet, the subnet mask determines the range of addresses in the subnet, and the broadcast address is used to send messages to all devices within the subnet.

#### How to Subnet

{{< youtube id="ZxAwQB8TZsM" >}}

______

## Conclusion

Cables, connectors, and IP addressing are fundamental components of modern computer networks. By understanding the different **cable types**, **connectors**, **termination standards**, and **fiber types**, network administrators can make informed decisions when establishing physical connections. Additionally, **configuring subnets** and understanding **IP addressing schemes** are crucial for efficient network management. As technology continues to evolve, staying up-to-date with the latest advancements in cables, connectors, and IP addressing is essential for building reliable and high-performing networks.
______

## References

- [TIA/EIA-568A and TIA/EIA-568B Termination Standards](https://www.csd.uoc.gr/~hy435/material/Cabling%20Standard%20-%20ANSI-TIA-EIA%20568%20B%20-%20Commercial%20Building%20Telecommunications%20Cabling%20Standard.pdf)
- [RFC 1918 - Address Allocation for Private Internets](https://tools.ietf.org/html/rfc1918)


## Exam objective expansion: IPv4 ranges and transceivers

Recognize the special IPv4 ranges used in diagrams and troubleshooting. RFC 1918 defines private ranges for internal addressing. `127.0.0.0/8` is loopback, and `169.254.0.0/16` is link-local IPv4 commonly assigned through APIPA when a host cannot obtain a DHCP lease. Class D is multicast space and Class E is reserved for experimental use. Modern subnetting uses CIDR prefixes rather than treating classes as the allocation method. VLSM lets a design use different prefix lengths for different subnet sizes. Show the network address, usable host range, broadcast address, and mask or prefix when solving a subnet scenario.

For physical links, identify both the medium and the transceiver. Copper Ethernet, coaxial cable, single-mode fiber, multimode fiber, and direct-attach copper have different reach and installation properties. SFP and QSFP describe common pluggable transceiver form factors, while the supported Ethernet or Fibre Channel protocol and speed depend on the exact module and device. Check connector, wavelength, fiber type, cable rating, and both endpoint capabilities before treating two links as compatible. A link light alone does not establish that the negotiated speed or error rate is acceptable.

## Select a link for a rack or building (objective 1.5)

A server and switch share a rack and support the same 10 Gb/s **IEEE 802.3 Ethernet** interface. A supported **direct attach copper (DAC)** assembly uses twinaxial cable with attached ends. Check the approved length and both devices’ compatibility lists. An active optical cable (AOC) uses integrated optics instead.

For a 200 m building link, compare **10GBASE-SR** on OM3 multimode fiber, rated up to 300 m, with **10GBASE-LR** on single-mode fiber, rated up to 10 km. Check the installed fiber and optical loss budget. An LC connector fits both examples. SC uses a larger push-pull body and ST uses a twist-lock coupling. Changing a connector alone leaves a fiber mismatch unresolved.

## Allocate two subnets from one block (objective 1.7)

Use the documentation block `192.0.2.0/24` on paper. Allocate space for 50 interfaces and 12 interfaces, including gateways. Start with the larger group. Six host bits give 64 addresses, with 62 usable after reserving the network and broadcast addresses. Four host bits give 16 addresses with 14 usable.

| Demand | Network and mask | Usable range | Broadcast |
|---|---|---|---|
| 50 | `192.0.2.0/26`, `255.255.255.192` | `.1` through `.62` | `.63` |
| 12 | `192.0.2.64/28`, `255.255.255.240` | `.65` through `.78` | `.79` |

**Check your boundary.** Would `192.0.2.80` work as the second gateway? No. The next /28 starts there. Pick an unused address inside the second usable range.

**Distinguish notation from allocation (1.7).** Splitting a `/24` into four equal `/26` networks uses CIDR notation and equal masks. The `/26` and `/28` pair above uses different masks inside one block, so the allocation demonstrates VLSM.

**RFC 1918** covers `10.0.0.0/8`, `172.16.0.0/12` and `192.168.0.0/16`. An address outside those ranges still needs a special-use check before you classify the address as public. The exercise block belongs to documentation space.

Legacy Class A, B and C networks used default prefixes of /8, /16 and /24 respectively. Their first octets were 1 through 126 for ordinary Class A networks, 128 through 191 for B and 192 through 223 for C. Use the supplied CIDR prefix for forwarding decisions.

**IPv6 checkpoint.** Start with the documentation address `2001:0db8:0010:0000:0000:0000:0000:0001/64`. Drop leading zeros in each group and replace the longest consecutive run of all-zero groups once. The result is `2001:db8:10::1/64`. Expand the result back to eight groups to check your work. The first four groups form this /64 prefix.

### Tell a local test from a routed test (objective 1.7)

A request to **localhost** usually selects a loopback address such as `127.0.0.1` for IPv4. A successful response proves the local service accepted the request. Repeat the check from an authorized peer using the service address to test the network path.

For legacy diagrams, first octets 224 through 239 identify **Class D** multicast destinations. First octets 240 through 255 fall in historical **Class E** space, with special cases such as the limited broadcast address. Neither range supplies ordinary unicast addresses for a workstation.

### Choose between satellite and local radio (objective 1.5)

A remote cabin needs internet service and a wireless connection inside the building. A **satellite** link supplies backhaul where terrestrial service is unavailable. Check sky visibility, weather exposure and delay requirements. A geostationary path adds more propagation delay than a comparable low Earth orbit path. **Cellular** backhaul needs adequate carrier coverage. Local **Wi-Fi** connects devices to the cabin router regardless of the backhaul choice.

## Next Steps

Continue with [Ports, Protocols, and Network Services](/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) and return to the [Network+ course](/network-plus-start/).

## Progressive Lab Checkpoint 03: Cabling and Addressing

This checkpoint extends the [shared course topology](/network-plus-start/#progressive-n10-009-lab). Work inside an isolated simulator copy. Save `03-before` before changing state.

**Build and verify:** Create one topic-specific diagram, configuration, capture, log, ticket, or test record covering copper, fiber, DAC, AOC, connectors, transceivers, cable tests, IPv4 subnetting, IPv6 compression, prefixes, gateways, and broadcasts. Tie every choice to R1, R2, SW1, SW2, AP1, SRV1, or an endpoint in the shared topology. Record expected and observed results.

### Fault injection and recovery

Inject an open pair or wrong transceiver. Diagnose it from link and cable-test evidence, then restore the link.

### Deliverable and pass gate

Submit **`03-cables-connectors-ip-addressing-guide.md`** with purpose, affected nodes, risk, rollback, before evidence, fault evidence, recovery evidence, and cleanup statement.

**Pass:** The artifact covers each named topic, supports the diagnosis with evidence, restores required service, and proves cleanup.

[Previous checkpoint](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) | [Next checkpoint](/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/)

### Reproducible route and filled sample

Use Packet Tracer only for link-state and addressing work. Use this hardware-free sample for the physical artifact: `Pair 1-2 PASS, Pair 3-6 OPEN at 18 m, Pair 4-5 PASS, Pair 7-8 PASS`. Diagnose an open conductor. Optical sample: transmit `-3 dBm`, receive `-8 dBm`, measured loss `5 dB`. PoE sample: switch budget `120 W`, existing load `84 W`, new device request `30 W`, remaining headroom after connection `6 W`.

### Primary reference

- [CompTIA Network+ N10-009 exam objectives](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [current N10-009 objectives, version 6.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

## Identify less-common cable and connector forms (objective 1.5)

Recognize MPO/MTP multifiber connectors on high-density fiber links, RJ11 connectors on telephone wiring, and BNC connectors on coaxial cable. Match the connector to the medium and equipment. A familiar connector shape does not establish that the cable, transceiver, pinout, wavelength, or distance meets the link requirements.
