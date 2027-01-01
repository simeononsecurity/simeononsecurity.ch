---
title: "CompTIA Network+ N10-009: Network Tools, Gateway Recovery and Link Neighbors"
date: 2023-07-29
lastmod: 2027-01-01
toc: true
draft: false
description: "Test gateways and compare LLDP records from both ends of a switch link before deciding whether a patch is incorrect."
genre: ["CompTIA Network+", "N10-009", "Networking", "Certification Course"]
tags: ["CompTIA Network+", "N10-009", "Network Tools", "network lab", "network troubleshooting", "exam prep"]
cover: "/img/cover/An_engaging_cartoon-style_illustration_showing_a_network_professional.webp"
coverAlt: "An engaging cartoon-style illustration showing a network professional confidently using various tools and commands to troubleshoot a network."
coverCaption: "Empower Your Network Troubleshooting Skills!"
---

[Click Here to Return To the Network Plus Course Page](/network-plus-start)

In the field of networking, having the right **network software tools** and **command line tools** can make a significant difference in troubleshooting and managing networks effectively. Whether you are preparing for the CompTIA Network+ Certification Exam or simply looking to enhance your networking skills, understanding these tools and commands is essential. In this article, we will explore the key network software tools and command line tools that every network professional should be familiar with.

## Introduction

Networking professionals rely on a variety of software tools and command line utilities to diagnose network issues, analyze network traffic, and configure network devices. These tools help in monitoring network performance, identifying bottlenecks, and ensuring smooth network operations. Let's dive into some of the most essential network software tools and command line tools that are widely used in the industry.

______

## Network Software Tools

| Tool/Command | Description |
|--------------|-------------|
| **WiFi Analyzer** | A WiFi analyzer is a tool used to examine and optimize wireless networks. It provides detailed information about nearby access points, signal strength, channel interference, and other relevant metrics. By using a WiFi analyzer, network administrators can identify the best channels for their wireless networks, detect interference sources, and optimize WiFi performance. |
| **Protocol Analyzer / Packet Capture** | A protocol analyzer (also known as a packet capture tool) is used to capture and analyze network traffic at the packet level. It allows network professionals to inspect individual network packets, analyze protocols, troubleshoot network issues, and perform network security assessments. Popular protocol analyzers include Wireshark and tcpdump, which provide extensive features for capturing and analyzing network packets. |
| **Bandwidth Speed Tester** | A bandwidth speed tester measures the speed and quality of an internet connection. It helps in assessing network performance and identifying potential bandwidth limitations. Tools like Ookla Speedtest and Fast.com are commonly used for measuring upload and download speeds, latency, and other network performance metrics. |
| **Port Scanner** | A port scanner is a network tool used to discover open ports on a target system. It enables network administrators to assess the security of their network by identifying open ports that may be vulnerable to attacks. Nmap is a popular and powerful port scanning tool that can scan for open ports, detect services running on those ports, and provide information about potential vulnerabilities. |
| **Trivial File Transfer Protocol (TFTP) Server** | A Trivial File Transfer Protocol (TFTP) server allows for easy file transfer between network devices. It is commonly used to transfer configuration files, firmware updates, and other network-related files. Tftpd32 and SolarWinds TFTP Server are widely used TFTP server software. |
| **NetFlow Analyzers** | NetFlow analyzers collect and analyze flow data from network devices to provide insights into network traffic patterns, bandwidth usage, and application performance. They help in network monitoring, capacity planning, and troubleshooting. Tools like SolarWinds NetFlow Traffic Analyzer and PRTG Network Monitor offer comprehensive NetFlow analysis capabilities. |
| **Terminal Emulator** | A terminal emulator allows network professionals to access and manage remote devices using command line interfaces (CLI). It provides a text-based interface to configure and troubleshoot network devices. Popular terminal emulators include PuTTY (for Windows) and Terminal (built-in for macOS and Linux). |
| **IP Scanner** | An IP scanner is used to discover active hosts and devices on a network. It scans a range of IP addresses to identify devices that are currently online. Advanced IP Scanner and Angry IP Scanner are popular IP scanning tools that provide information about the discovered devices, such as IP address, MAC address, and open ports. |

### Choose a transfer method for device provisioning (objective 1.4)

A legacy access point reads a public boot image over TFTP. In the approved capture, the initial request goes to UDP port 69 and the server replies from a port selected for this transfer. TFTP provides neither user authentication nor encryption. Limit this exception to read-only access from the provisioning network. Transfer any configuration containing credentials over an authenticated, encrypted service. Before approving the change, verify the expected image and confirm a client outside the provisioning network is denied. [TFTP specification, RFC 1350](https://www.rfc-editor.org/rfc/rfc1350)


______

## Command Line Tools

| Tool/Command | Description |
|--------------|-------------|
| **Ping** | The ping command is a fundamental network troubleshooting tool used to test connectivity between devices. It sends an ICMP Echo Request message to a target IP address and waits for an ICMP Echo Reply. By analyzing the ping response time and success rate, network administrators can determine if a device is reachable and assess network latency. |
| **ipconfig / ifconfig / ip** | The ipconfig command on Windows, ifconfig command on Linux and macOS, and the ip command on modern Linux distributions are used to view and configure network interfaces on a device. They provide information about IP addresses, subnet masks, default gateways, and other network interface parameters. |
| **nslookup / dig** | The nslookup command on Windows and the dig command on Linux and macOS are used to query DNS (Domain Name System) servers and retrieve information about domain names, IP addresses, and other DNS records. These commands help in troubleshooting DNS issues and verifying DNS configurations. |
| **traceroute / tracert** | The traceroute command on Linux and macOS, and the tracert command on Windows, is used to trace the route that packets take from a source device to a destination device. It shows the intermediate routers and their response times, helping network administrators identify network latency and routing issues. |
| **arp** | The arp command displays and modifies the Address Resolution Protocol (ARP) cache, which maps IP addresses to MAC addresses on a local network. It helps in troubleshooting network connectivity issues and resolving MAC address conflicts. |
| **netstat** | The netstat command provides information about network connections, listening ports, and network statistics on a device. It helps in monitoring network activity, identifying open ports, and troubleshooting network issues. |
| **hostname** | The hostname command displays the hostname of a device. It is useful for identifying devices in a network and can be used in various network administration tasks. |
| **route** | The route command is used to view and modify the routing table on a device. It displays the IP routing table, which contains information about network destinations and their associated next-hop routers. This command is crucial for troubleshooting network routing issues and configuring static routes. |
| **telnet** | The telnet command allows network professionals to establish a command-line session with a remote device. It is commonly used for remote management, configuration, and troubleshooting of network devices. |
| **tcpdump** | The tcpdump command is a powerful packet capture tool available on Linux and macOS. It captures network packets and allows for detailed analysis of network traffic. Tcpdump provides extensive filtering options to focus on specific protocols or network conditions. |
| **nmap** | Nmap is a versatile network scanning tool used for host discovery, service enumeration, and vulnerability detection. It can scan large networks and provides detailed information about discovered hosts, open ports, and running services. |


______

## Basic Network Platform Commands

In addition to the command line tools mentioned earlier, network administrators often use platform-specific commands to manage and troubleshoot network devices. Here are some commonly used basic network platform commands:

| Tool/Command | Description |
|--------------|-------------|
| **`show interface`** | The `show interface` command displays detailed information about network interfaces on a device. It provides statistics, configuration parameters, and operational status of each interface. This command is helpful for diagnosing interface-related issues and monitoring interface performance. |
| **`show config`** | The `show config` command is used to view the configuration of a network device. It displays the running configuration, including interface settings, routing protocols, access control lists (ACLs), and other device-specific configurations. Network administrators often use this command to verify device configurations and troubleshoot configuration-related issues. |
| **`show route`** | The `show route` command shows the routing table of a network device. It displays the routes learned by the device and the associated next-hop routers. Network administrators rely on this command to verify routing information, troubleshoot routing issues, and ensure proper packet forwarding. |

**Configuration check (5.5).** Treat `show config` in the table as a platform-dependent label. On Cisco IOS, use `show running-config` for the active configuration and `show startup-config` for the saved startup configuration. A difference explains why an active change might disappear after a restart.

**Switch check (5.5).** The exam lists `show mac-address-table`. Many Cisco switches use `show mac address-table`. Compare the learned MAC address, VLAN and port with the access port membership in `show vlan`. If a workstation belongs in VLAN 30 but both views place the access port in VLAN 20, check the port assignment before changing the workstation’s IP settings.

______

## Considerations when using Network Software Tools and Commands

While network software tools and command line utilities are valuable resources for network professionals, it's important to keep a few considerations in mind:

### Device Configuration Review

Before using network software tools and commands, ensure that you have the necessary permissions and access rights to the devices you are managing. It's crucial to review device configurations and understand the potential impact of any changes or commands you execute.

### Routing Tables

When analyzing network traffic or troubleshooting routing issues, understanding the routing table of your network devices is essential. The routing table determines how packets are forwarded in a network, and having accurate and up-to-date routing information is crucial for effective network management.

### Documentation and Training

Network software tools and command line utilities often have extensive documentation and training resources available. Take advantage of these resources to familiarize yourself with the features and capabilities of the tools you use. CompTIA Network+ exam candidates can refer to the official CompTIA Network+ exam objectives and study materials for in-depth coverage of network tools and commands.

## A Repeatable Troubleshooting Sequence

Use the same order during a live incident. The sequence separates local link, addressing, name resolution, routing, and application problems.

1. Check link state and the assigned address with `ipconfig /all` on Windows or `ip addr` on Linux.
2. Test the local gateway with `ping <gateway-address>`.
3. Test a known public address with `ping 1.1.1.1`.
4. Test name resolution with `nslookup example.com` or `dig example.com`.
5. Trace the path with `tracert example.com` or `traceroute example.com`.
6. Inspect local listeners with `netstat -ano` on Windows or `ss -tulpn` on Linux.
7. Capture traffic with `tcpdump` or Wireshark after you define the question and capture scope.

Interpret each result narrowly. A successful ping proves a reply to ICMP from one endpoint. It does not prove DNS, HTTPS, firewall policy, or application health. A failed ping also does not prove an outage because a host or firewall could filter ICMP.

## Tool Selection by Question

| Question | First tool | Follow-up |
|---|---|---|
| **Does the host have valid local settings?** | `ipconfig`, `ip`, or `ifconfig` | Compare address, prefix, gateway, and DNS with the intended network. |
| **Does a route match the destination?** | Windows [`route print`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/route_ws2008) and Linux `ip route` | Check the matching prefix and next hop. Trace the path to see which hops respond. |
| **Does DNS answer?** | `nslookup` or `dig` | Query a known resolver and compare an authoritative answer. |
| **Which service listens locally?** | `netstat` or `ss` | Map the port to a process and confirm the service owner. |
| **What crossed the interface?** | Wireshark or `tcpdump` | Save a short pcapng capture with a documented filter. |
| **Which hosts expose a service?** | Nmap | Scan only systems you own or have permission to assess. |

**Read a saved trace.** Hop three gives no reply. Hop four and the destination respond. Record a missing reply at hop three and check the application endpoint before diagnosing an outage. Routers sometimes limit ICMP Time Exceeded messages. A later hop's reply shows forwarding continued beyond the gap in this trace. [IPv4 router ICMP rate limits](https://www.rfc-editor.org/rfc/rfc1812.html#section-4.3.2.8)

The [Microsoft `nslookup` reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) and [Microsoft `netstat` reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat) document current Windows syntax. The [Nmap reference](https://nmap.org/book/man.html) documents scan behavior and options. Tool output describes an observation at one time. Record the timestamp, interface, source address, target, command, and result.

______

## Conclusion

Network software tools and command line utilities play a vital role in network troubleshooting, analysis, and configuration. By exploring and understanding these tools, network professionals can efficiently manage and maintain networks, ensuring optimal performance and reliability. Whether you are preparing for the CompTIA Network+ Certification Exam or aiming to enhance your networking skills, mastering these tools will empower you in your networking journey.

## References

- [Wireshark](https://www.wireshark.org/)
- [tcpdump](https://www.tcpdump.org/)
- [Measure connection throughput with Ookla Speedtest](https://www.speedtest.net/)
- [Measure connection throughput with Fast.com](https://fast.com/)
- [Nmap](https://nmap.org/)
- [Review flow monitoring with SolarWinds NetFlow Traffic Analyzer](https://www.solarwinds.com/netflow-traffic-analyzer)
- [Review network monitoring with PRTG Network Monitor](https://www.paessler.com/prtg)
- [PuTTY](https://www.putty.org/)
- [Inventory approved local devices with Advanced IP Scanner](https://www.advanced-ip-scanner.com/)
- [Inventory approved local devices with Angry IP Scanner](https://angryip.org/)
- [Tftpd32](https://tftpd32.jounin.net/)
- [Identify the SolarWinds TFTP Server utility](https://www.solarwinds.com/free-tools/free-tftp-server)
- [CompTIA Network+ Exam Objectives](https://www.comptia.org/certifications/network)
- [Microsoft nslookup Command Reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup)
- [Microsoft netstat Command Reference](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
- [Nmap Reference Guide](https://nmap.org/book/man.html)
- [Current Network+ N10-009 objectives (version 6.0 PDF)](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)


## Compare neighbor-discovery protocols (objective 5.5)

LLDP is the IEEE vendor-neutral Link Layer Discovery Protocol. CDP is Cisco's proprietary Cisco Discovery Protocol. Both advertise adjacent-device information such as device identity, port, and capabilities when enabled. Use the protocol supported by both ends, verify the local and neighbor port mapping, and apply policy before enabling discovery on untrusted segments.

### Verify an uplink from both ends {#verify-uplink-neighbor}

The approved cabling record connects switch A to switch B. A fresh LLDP record on the uplink names switch C. Switch C independently reports switch A on the corresponding port. Compare both local interfaces and the advertised remote port IDs with the cabling record. An old neighbor entry or a single port label gives weaker evidence.

Record a topology mismatch and ask the network owner to trace the approved cable before changing anything. After a corrective change, confirm both switches report the intended neighbor and port. [Cisco reference for LLDP monitoring](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/int_hw/b_1718_int_and_hw_9300_cg/configuring_lldp__lldp_med__and_wired_location_service.html)

## Read power and address-resolution evidence (objective 5.5)

**Power check.** On a supported PoE switch, the `show power` command family reports power information. For example, `show power inline` on a Cisco Catalyst switch reports the switch budget, usage and port status. Suppose the switch has a 120 W budget and 110 W allocated. A new access point requesting 15 W exceeds the remaining 10 W by 5 W. Check the per-port limit and denial reason before blaming the cable.

**Neighbor check.** On a router supporting `show arp`, compare each IPv4 address with its hardware address and local interface. After PC-A reaches SRV1 through R1, expect PC-A to resolve its local gateway's MAC address. R1 resolves the server on the directly connected server VLAN. A missing entry before traffic starts proves little. Repeat the check after an approved connection attempt.

Use the supplied power figures as a reading exercise if your simulator lacks PoE support. Label the calculation separately from any device output you observed.

### Select evidence for a one-way failure (objective 5.5)

A monitoring graph shows requests but no replies. The service owner reports successful transactions. Check the observation point before declaring packet loss.

| Question | Appropriate evidence |
|---|---|
| Did the monitor collect both directions? | Compare the switch mirror’s source ports and directions with the documented path. An overloaded mirror destination loses copied packets even when production forwarding succeeds. |
| Does a dedicated copy of the link exist? | A network test access point (TAP) provides a copy of traffic for analysis. Some taps deliver opposite directions on separate outputs. Verify both inputs in the approved monitoring record. |
| Did the cable reach the expected outlet? | A toner and probe identify the run. A cable tester checks the wire map. Neither reports radio interference. |
| Is the wireless channel busy? | A Wi-Fi analyzer shows nearby networks, channels and signal levels. Compare those findings with AP airtime counters. A speed tester measures throughput across the selected path. |

**Decision.** The fictional monitor collected only the request direction. Record a monitoring gap, then compare an approved two-direction sample with the same transaction in the application log. Limit any retained sample to the authorized scope.

## Next Steps

Continue with [Troubleshooting General Networking Issues](/network-plus/network-plus-course-troubleshooting-general-networking-issues/) and return to the [Network+ course](/network-plus-start/).

## Progressive Lab Checkpoint 26: Network Tools

This checkpoint extends the [shared course topology](/network-plus-start/#progressive-n10-009-lab). Work inside an isolated simulator copy. Save `26-before` before changing state.

**Goal and tasks:** Create a UTC evidence folder. Record interface addresses, neighbor cache, routes, DNS, sockets, and path tests. Scan SRV1 only. Capture one approved flow. Record command, platform, expected result, observed result, and interpretation. Treat version detection as observed service evidence, not proof of vulnerability. Use Telnet only for a permitted connectivity test.

### Expected evidence

Save command output, packet data, counters, diagrams, or records which prove each task result. Compare observed evidence with the topology and address plan. Explain every mismatch before changing state.

### Fault injection and recovery

Change PC-A's default gateway. Separate local link, route, DNS, and service evidence. Restore the gateway and stop captures.

### Deliverable and pass gate

Submit **`26-tool-transcript.txt`** with purpose, affected nodes, risk, rollback, before evidence, fault evidence, recovery evidence, and cleanup statement.

**Pass:** The transcript reaches a supported diagnosis with scoped commands, named evidence, and restored service.

[Previous checkpoint](/network-plus/network-plus-course-asset-disposal-sanitization-network-security/) | [Next checkpoint](/network-plus/network-troubleshooting-methodology/)

### Reproducible route and filled sample

Use Packet Tracer PC Command Prompt: `ipconfig /all`, `arp -a`, `ping 10.10.30.10`, `tracert 198.51.100.1`, and `nslookup app.lab.example`. Use router and switch `show` commands from the hub. Packet Tracer provides no Nmap or Wireshark endpoint. Use Simulation Mode for capture evidence and this supplied scan row: `10.10.30.10 tcp/80 open http`. Do not label the scan vulnerability proof.

### Primary references

- [CompTIA Network+ N10-009 exam objectives](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [current N10-009 objectives, version 6.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [Topic source](https://nmap.org/book/man.html)
