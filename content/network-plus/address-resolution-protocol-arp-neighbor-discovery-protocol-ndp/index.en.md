---
title: "CompTIA Network+ N10-009: ARP, NDP and IPv6 Address Conflicts"
date: 2023-07-10
lastmod: 2027-01-01
toc: true
draft: false
description: "Compare DHCP and static ARP bindings. Use a packet capture and interface state to verify IPv6 duplicate-address recovery."
genre: ["CompTIA Network+", "N10-009", "Networking", "Certification Course"]
tags: ["CompTIA Network+", "N10-009", "ARP and NDP", "network lab", "network troubleshooting", "exam prep"]
cover: "/img/cover/A_symbolic_illustration_depicting_the_seamless.webp"
coverAlt: "A symbolic illustration depicting the seamless connection between ARP and NDP protocols."
coverCaption: "Unlock the Power of ARP and NDP: Building Reliable Network Communication."
---

[Click Here to Return To the Network Plus Course Page](/network-plus-start)

## Introduction

In computer networks, the Address Resolution Protocol (ARP) and the Neighbor Discovery Protocol (NDP) play crucial roles in resolving IP addresses to MAC addresses and managing network communication. Understanding these protocols is essential for network administrators and individuals pursuing the CompTIA Network+ certification exam. This article provides a comprehensive overview of ARP and NDP, their functionalities, and common troubleshooting techniques.

### How ARP Works: Understanding Address Resolution Protocol

The **Address Resolution Protocol (ARP)** plays a vital role in local network communication, enabling devices to determine the MAC address associated with a specific IP address. Let's explore how ARP works and its significance in network connectivity.

#### Address Resolution Process

When a device needs to send data to another device on the local network, it first checks its **ARP cache** to find the MAC address corresponding to the destination IP address. If the MAC address is not present in the cache, the device initiates an **ARP request**.

The ARP request packet contains the IP address of the intended destination. This packet is broadcasted to all devices on the network, asking for the MAC address associated with the specified IP address.

When the device with the requested IP address receives the ARP request, it replies with an **ARP reply** packet. This reply packet contains the MAC address of the responding device. The original device then updates its ARP cache with the newly obtained MAC address.

#### ARP Cache

The ARP cache, also known as the ARP table, is a local database stored on a device. It maintains a record of IP-to-MAC address mappings discovered through ARP requests and replies. The ARP cache helps optimize network performance by reducing the need for frequent ARP requests.

However, entries in the ARP cache have a limited lifetime and can be invalidated if the corresponding device changes its MAC address or becomes unreachable. Regular ARP request and update processes ensure the cache remains up-to-date.

#### ARP Spoofing

**ARP spoofing** is a malicious technique used by attackers to manipulate ARP tables and intercept network traffic. In ARP spoofing, attackers send fake ARP replies with their own MAC address, tricking devices into associating their MAC address with a specific IP address.

By redirecting network traffic to their own devices, attackers can eavesdrop on or modify the communication. This can lead to various security threats, including data theft and unauthorized access.

Use **Dynamic ARP Inspection (DAI)** to check IPv4-to-MAC bindings on inspected switch ports. A **MAC allowlist** controls which addresses are allowed, while a binding check also checks the claimed IPv4 address.

For more detail, read [RFC 826](https://www.rfc-editor.org/rfc/rfc826).

Understanding how ARP works is essential for network administrators and engineers, enabling them to troubleshoot network connectivity issues and implement appropriate security measures.

## Explaining NDP in IPv6 Networks

In IPv6 networks, the Neighbor Discovery Protocol (NDP) is used to perform functions similar to ARP in IPv4 networks. NDP provides address resolution, router discovery, neighbor unreachability detection, and duplicate address detection in IPv6 networks.

### How NDP Works

Neighbor Discovery Protocol (NDP) supports address resolution, router discovery, prefix discovery, and neighbor reachability for IPv6. Its ICMPv6 messages perform several roles beyond IPv4 ARP.

#### Address Resolution

The first function of NDP is Address Resolution, which involves resolving IPv6 addresses to their corresponding link-layer addresses (e.g., MAC addresses) on the local network. This process is essential for devices to communicate with each other within the network. Just like ARP in IPv4, NDP enables devices to find the MAC address associated with a specific IPv6 address.

#### Router Discovery

NDP facilitates the discovery of routers on the network, allowing devices to obtain the IPv6 addresses and routing capabilities of the routers. By discovering the routers, devices can effectively route IPv6 traffic and ensure proper connectivity. Routers play a crucial role in forwarding packets between networks, and NDP assists in identifying and communicating with them.

#### Neighbor Unreachability Detection (NUD)

Neighbor Unreachability Detection (NUD) checks whether an IPv6 next hop remains reachable while traffic uses that neighbor. The host can learn reachability from upper-layer progress or a solicited Neighbor Advertisement. If confirmation is absent, the sender probes the neighbor with unicast Neighbor Solicitations. After retries fail, the sender should remove the neighbor-cache entry. A subsequent packet may trigger next-hop selection again, including a different eligible default router. [RFC 4861, section 7.3.3](https://www.rfc-editor.org/rfc/rfc4861#section-7.3.3)

**Check the neighbor before the route.** PC-A has a valid IPv6 default route and the gateway's neighbor entry is `STALE`. That state means the old confirmation has aged. Send a test packet and look for upper-layer progress or for solicitations and replies. If the gateway never answers the probes, inspect the link and the approved default-router entries before changing routes.

#### Duplicate Address Detection (DAD)

To prevent address conflicts, NDP employs Duplicate Address Detection (DAD). Before assigning an IPv6 address to a device, DAD verifies if the address is already in use on the network. The device sends a Neighbor Solicitation message to check for duplicate addresses. If a conflict is detected, the device will need to select a different IPv6 address to ensure uniqueness and avoid network disruptions.

These functions collectively contribute to the smooth operation of IPv6 networks, ensuring efficient communication and proper routing. Understanding how NDP works and its significance in network protocols is crucial for network administrators and engineers.

For more detail, read [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861).

### NDP Messages and SLAAC

In order to understand how Address Resolution Protocol (ARP) works in IPv4 networks, it is important to explore the functions of the Neighbor Discovery Protocol (NDP) in IPv6 networks. NDP uses different message types to perform its functions, providing efficient network communication. Let's delve into the details of NDP messages and their significance.

#### NDP Messages

NDP utilizes various message types to accomplish its functions:

- **Neighbor Solicitation (NS):** When a device needs to find the link-layer address of a neighbor, it sends an NS message as a request. This message prompts the neighbor to provide its link-layer address.

- **Neighbor Advertisement (NA):** In response to an NS message, a device sends an NA message, which contains its link-layer address. The NA message helps fulfill the address resolution process, allowing devices to communicate with each other.

- **Router Solicitation (RS):** To discover routers on the network, a device sends an RS message. This message helps identify the presence of routers and enables further communication with them.

- **Router Advertisement (RA):** Routers periodically send RA messages to announce their presence and provide network configuration information. These messages are crucial for devices to obtain necessary details about the network, such as network prefixes and other configuration parameters.

#### NDP and Stateless Address Autoconfiguration (SLAAC)

NDP plays a vital role in the Stateless Address Autoconfiguration (SLAAC) process in IPv6 networks. SLAAC allows devices to generate their own IPv6 addresses based on network prefix information obtained from Router Advertisement messages. By leveraging NDP's Router Advertisement messages, devices can automatically configure their network interfaces with appropriate IPv6 addresses.

For protocol details, read [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861).

Understanding the mechanisms of NDP and its relationship with ARP in IPv4 networks is essential for network administrators and engineers, enabling them to ensure efficient and secure network communication.

## Troubleshooting ARP and NDP Issues

When working with **ARP** and **NDP**, network administrators may encounter various issues that can impact network connectivity. Here are some common troubleshooting techniques for resolving these issues:

1. **Clearing the ARP Cache:** If there are incorrect or outdated entries in the ARP cache, clearing it can resolve connectivity problems. This can be done using the `arp` command on [Windows](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/arp) or the `arp -d` command on [Linux](https://man7.org/linux/man-pages/man8/arp.8.html).

2. **Verifying ARP Table Entries:** Administrators should verify that the MAC address entries in the ARP table correspond to the correct IP addresses. Mismatched entries can be corrected manually using the `arp` command.

3. **Detecting ARP Spoofing:** To detect ARP spoofing, network administrators can use tools like **Arpwatch** or **Wireshark** to monitor ARP traffic and identify any inconsistencies or unexpected changes in MAC address mappings.

4. **Resolving NDP Configuration Issues:** In IPv6 networks, if devices are not obtaining the correct network configuration information from Router Advertisement messages, administrators should check the router's NDP settings and ensure proper router advertisement interval and configuration parameters.

5. **Analyzing Network Traffic:** When troubleshooting ARP and NDP issues, analyzing network traffic using packet capture tools like **Wireshark** can provide valuable insights into the communication between devices. This can help identify any anomalies or errors in ARP or NDP messages.

6. **Network Device Firmware Updates:** Keeping network devices up to date with the latest firmware can help address known issues or vulnerabilities related to ARP and NDP. Check the manufacturer's website for firmware updates and follow the recommended upgrade process.

Remember that troubleshooting network issues requires a systematic approach, including gathering information, isolating the problem, and applying appropriate solutions based on the analysis of the issue.

For more information on troubleshooting ARP and NDP issues, refer to the documentation and resources provided by the respective operating system or network equipment manufacturers.

## Practical Cache Checks and Security Controls

Use the host cache as a starting point, not as proof of a healthy path. A stale entry, duplicate address, VLAN error, or local firewall rule often produces the same symptom as a failed ARP request.

Windows commands:

```powershell
arp -a
Get-NetNeighbor -AddressFamily IPv4
Get-NetNeighbor -AddressFamily IPv6
```

Linux commands:

```shell
ip neigh show
ip -6 neigh show
ip -s neigh show
```

Use this troubleshooting order:

1. Confirm the interface, VLAN, IP address, prefix, and default gateway.
2. Check the cache state. `REACHABLE`, `STALE`, `DELAY`, `PROBE`, `FAILED`, and `INCOMPLETE` describe different stages of neighbor resolution.
3. Capture traffic on the affected link. Look for an ARP request with no reply, an unexpected reply, or IPv6 Router Advertisements from an unapproved router.
4. Compare the observed MAC address with the switch's forwarding table and the expected device inventory.
5. Record the stale entry before clearing it, then repeat the test. A cache flush hides evidence when performed first.

ARP inspection and port-security features on managed switches help limit forged IPv4 replies. Cisco's [Dynamic ARP Inspection guidance](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf) describes one vendor implementation. IPv6 needs separate controls, such as [RA Guard](https://www.rfc-editor.org/rfc/rfc6105.html) where supported, because NDP uses ICMPv6 messages. These controls reduce risk but do not prove a device is trusted. The [ARP specification, RFC 826](https://www.rfc-editor.org/rfc/rfc826) defines IPv4 address resolution. The [IPv6 Neighbor Discovery specification](https://www.rfc-editor.org/rfc/rfc4861) defines IPv6 Neighbor Discovery and its security considerations.

## Conclusion: Understanding ARP and NDP in Network Communication

In conclusion, the **Address Resolution Protocol (ARP)** and **Neighbor Discovery Protocol (NDP)** play crucial roles in network communication and address resolution. By understanding how ARP works, you can troubleshoot and optimize network connectivity.

ARP is responsible for resolving IP addresses to MAC addresses on local networks. It works by sending **ARP request and reply packets** to **obtain the MAC address associated** with a specific IP address. The **ARP cache**, or **ARP table**, stores these mappings to **optimize network performance**.

Similarly, **NDP performs similar functions in IPv6 networks**. It resolves IPv6 addresses to link-layer addresses and facilitates router discovery, neighbor unreachability detection, and duplicate address detection.

By implementing security measures such as ARP inspection and MAC address filtering, you can mitigate the risks associated with ARP spoofing, a malicious technique used to intercept network traffic.

Understanding these protocols is essential for network administrators and individuals preparing for network certification exams. By applying the knowledge gained from this article, you can effectively troubleshoot common network issues and ensure optimal performance and security.

Use [RFC 826](https://www.rfc-editor.org/rfc/rfc826) for ARP and [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861) for IPv6 Neighbor Discovery.

## References

- [Address Resolution Protocol, RFC 826](https://www.rfc-editor.org/rfc/rfc826)
- [Neighbor Discovery for IPv6, RFC 4861](https://www.rfc-editor.org/rfc/rfc4861)
- [IPv6 Stateless Address Autoconfiguration, RFC 4862](https://www.rfc-editor.org/rfc/rfc4862)
- [Arpwatch](https://github.com/Arpwatch/arpwatch)
- [Wireshark](https://www.wireshark.org/)
- [CompTIA Network+ Certification Exam](https://www.comptia.org/certifications/network)
- [Current CompTIA Network+ N10-009 exam objectives, version 6.0 (PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)


## Next Steps

Continue with [Wireless Standards and Technologies](/network-plus/network-plus-course-wireless-standards-technologies/) and return to the [Network+ course](/network-plus-start/).

## Progressive Lab Checkpoint 08: ARP and NDP

This checkpoint extends the [shared course topology](/network-plus-start/#progressive-n10-009-lab). Work inside an isolated simulator copy. Save `08-before` before changing state.

**Goal and tasks:** Clear caches. Capture ARP request and reply, Router Solicitation, Router Advertisement, Neighbor Solicitation, Neighbor Advertisement, and Duplicate Address Detection. Record cache states. Document DHCP snooping prerequisites for DAI and port-role plus implementation limits for RA Guard.

### Expected evidence

Save command output, packet data, counters, diagrams, or records which prove each task result. Compare observed evidence with the topology and address plan. Explain every mismatch before changing state.

Save the neighbor-cache output and packet capture before the fault and after recovery. Match the interface, IP address, and MAC address in the cache entry to the captured reply. When the simulator omits an event, record the expected behavior separately from your observations.

### Verify DHCP and static ARP evidence {#compare-dai-binding-evidence}

On a Catalyst VLAN with `DAI`, two hosts send ARP from inspected access ports. The laptop’s IPv4 and MAC addresses match its DHCP snooping binding. The static printer has no DHCP binding or applicable ARP `ACL`. The supplied record shows the laptop passing the binding check and the switch dropping the printer’s ARP.

Match the printer to its approved inventory record and the static mapping in the applied ARP `ACL`. After an approved change, check the laptop and printer again and verify that an address mismatch still fails. Record the binding source and decision for each check. [Cisco’s Dynamic ARP Inspection guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9400/software/release/17-18/configuration_guide/sec/b_1718_sec_9400_cg/configuring_dynamic_arp_inspection.pdf)

### Fault injection and recovery

Assign a duplicate IPv6 address. Save DAD evidence, remove the duplicate, and clear stale entries.

### Verify an IPv6 address conflict from two records {#verify-ipv6-address-conflict}

Use these supplied records. At first, the host’s address is tentative. The capture then shows a Neighbor Advertisement from a second host for the same target address. The first host records a duplicate and leaves the address unusable.

The recovery record shows the host using its approved address after Duplicate Address Detection (DAD) completes and a ping from that address to a peer on the same VLAN succeeds. A capture without a reply, on its own, leaves the recovery unverified. In your checkpoint report, cite the matching target, the local address result and the same-VLAN retest. [DAD procedure in RFC 4862, section 5.4](https://www.rfc-editor.org/rfc/rfc4862#section-5.4)

### Deliverable and pass gate

Submit **`08-arp-ndp-capture.md`** with purpose, affected nodes, risk, rollback, before evidence, fault evidence, recovery evidence, and cleanup statement.

**Pass:** The artifact separates address resolution, neighbor reachability, router discovery, and route selection.

[Previous checkpoint](/network-plus/ethernet-switching-vlans-port-configurations-security/) | [Next checkpoint](/network-plus/network-plus-course-wireless-standards-technologies/)

### Reproducible route and filled sample

Capture on the PC-A to SW1 link in **Simulation Mode** with ARP and ICMPv6 filters. On PC-A run `arp -d`, then `ping 10.10.10.1`. Record broadcast ARP request and unicast reply. On R1 run `show ipv6 neighbors`. Use `2001:db8:10::10/64` for PC-A and `2001:db8:10::1/64` for R1. If the installed Packet Tracer release omits a DAD event, use this expected sequence: source `::`, destination solicited-node multicast, ICMPv6 Neighbor Solicitation, no Neighbor Advertisement for an unused address.

### Primary references

- [CompTIA Network+ N10-009 exam objectives](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [current N10-009 objectives, version 6.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Topic source](https://www.rfc-editor.org/rfc/rfc4861)
