---
title: "CompTIA Network+ N10-009 Course and Troubleshooting Labs"
date: 2023-07-28
toc: true
draft: false
description: "Practice N10-009 troubleshooting with progressive labs, a three-fault final, supplied transcripts, and an IPv6 return-path exercise."
lastmod: 2027-01-02
genre: ["CompTIA Network+", "N10-009", "Networking", "Certification Course"]
tags: ["CompTIA Network+", "N10-009", "network lab", "networking concepts", "network implementation", "network operations", "network security", "network troubleshooting", "exam prep"]
course_landing: true
course_keywords: ["network troubleshooting"]
cover: "/img/cover/A_cartoon_illustration_of_a_person_holding_a_Network.webp"
coverAlt: "A cartoon illustration of a person holding a Network+ certification badge, surrounded by networking devices and cables, representing the Network+ Mastery Course."
coverCaption: "Empower Your Networking Career"
---

**The N10-009 exam has five domains.** Use the official objectives to check each topic before scheduling your exam. This course is a study guide, not a substitute for supervised configuration practice.

| Domain | Weight | Study focus |
|---|---:|---|
| **Networking Concepts** | 23% | Protocols, addressing, ports, and architecture |
| **Network Implementation** | 20% | Routing, switching, wireless, and physical installation |
| **Network Operations** | 19% | Monitoring, documentation, services, and recovery |
| **Network Security** | 14% | Access, segmentation, hardening, and threats |
| **Network Troubleshooting** | 24% | Method, fault isolation, tools, and evidence |

## Resources

For current topic labels, use the [N10-009 version 6.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652). The older AzureEdge link is version 4.0.

- [Tips for Passing CompTIA Exams](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [Network+ Practice Test](/network-plus-practice-test/)
- [Official Network+ N10-009 Exam Objectives](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [Professor Messer's Network Plus Videos](https://www.youtube.com/watch?v=As6g6IXcVa4&list=PLG49S3nxzAnlCJiCrOYuRYb6cne864a7G/)
- [Additional Learning Resources](/recommendations/learning_resources/)

## Domain 1: Networking Concepts (23%)

{{< figure src="networking-fundamentals-osi-model.webp" alt="An informative graphic displaying interconnected network nodes, illustrating the OSI model layers and their functions. Each layer is color-coded and labeled, creating a visual guide for understanding the layers and their interactions." caption="Navigating the Network Layers: A Visual Guide to OSI Model Fundamentals." >}}

### [OSI Packet Tracing and Virtual Networks](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) {#introduction-to-networking-fundamentals}

- Introduction to the importance of Networking Fundamentals
- Overview of the OSI model and encapsulation concepts
- Exploring network topologies and their characteristics
- Detailed explanation of the seven layers of the OSI model
- Functions, protocols, and examples associated with each layer
- Emphasizing the role of encapsulation in data transmission
- Exploring various network topologies: bus, star, ring, mesh, and hybrid
- Advantages, disadvantages, and use cases for each topology
- Discussing the impact of topology on network performance and fault tolerance
- Comparing and contrasting LAN, WAN, MAN, PAN, and WLAN
- Understanding the scope and typical use cases for each network type
- Differentiating between client-server and peer-to-peer networks
- Tracing ICMP and HTTP through a router, checking uplink recovery, and comparing modern network designs

[Find a virtual switch VLAN mismatch](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#find-virtual-switch-vlan-mismatch)

[Verify what a GRE tunnel protects (objectives 1.4 and 1.8)](/network-plus/networking-fundamentals-osi-model-topologies-network-types/#verify-gre-forwarding-and-ipsec-protection)

### [Cables, Connectors, and IP Addressing](/network-plus/cables-connectors-ip-addressing-guide/)

- Overview of different cable types and their appropriate usage
- Explaining connectors, termination standards, and fiber types
- Configuring subnets and understanding IP addressing schemes

### [Ports, Protocols, and Network Services](/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/)

- Explaining common ports and protocols and their applications
- Introducing encrypted alternatives for secure communication
- Understanding IP protocol types and connection-oriented vs. connectionless

### [Network Services, DHCP, DNS and Secure Time](/network-plus/network-services-connectivity-options-architecture/) {#network-services-connectivity-options-and-architecture}

- Exploring DHCP, DNS, and NTP services and their functionalities
- [Compare client, relay, and server evidence for a failed DHCP lease](/network-plus/network-services-connectivity-options-architecture/#locate-failed-dhcp-lease)
- [Check the freshness, offset, and authentication of a time sample](/network-plus/network-services-connectivity-options-architecture/#verify-authenticated-time-source)
- [Check DNSSEC over an encrypted connection](/network-plus/network-services-connectivity-options-architecture/#check-dnssec-over-encrypted-dns)
- [Diagnose a cached DNS miss](/network-plus/network-services-connectivity-options-architecture/#diagnose-cached-negative-dns-answer)
- Understanding basic corporate and datacenter network architecture
- Summarizing cloud concepts and connectivity options
- Explaining different connection types in storage area networks
- Discussing Fibre Channel, FCoE, and iSCSI technologies

### [Cloud Computing and Infrastructure Concepts](/network-plus/cloud-computing-infrastructure-concepts/)

- Understanding deployment models: public, private, hybrid, and community
- Explaining service models: SaaS, IaaS, PaaS, and DaaS
- Introduction to infrastructure as code and its importance in automation
- Exploring security implications in cloud computing and multitenancy
- Understanding the concepts of elasticity and scalability in networks
- Highlighting the importance of network security measures


## Domain 2: Network Implementation (20%)

{{< figure src="network-devices-management.webp" alt="An image depicting a network technician managing a control panel with various networking devices, such as routers, switches, and access points. The technician is connecting cables, configuring settings, and optimizing network performance. The devices are labeled and color-coded for clarity." caption="Mastering the Network: Efficient Management of Networking Devices." >}}

### [Introduction to Networking Devices](/network-plus/introduction-to-networking-devices-roles-features-comparison/)

- Overview of networking devices and their roles
- Explanation of Layer 2 switches, routers, hubs, access points, etc.
- Comparison of various networking devices and their features

### [Routing Technologies and Concepts](/network-plus/routing-technologies-concepts/)

- [Verify delay in the outbound queue](/network-plus/routing-technologies-concepts/#verify-egress-queue-delay)

- Understanding dynamic routing protocols: RIP, OSPF, EIGRP, BGP
- Explaining link state, distance vector, and hybrid routing protocols
- Configuration and usage of static routing and default routes

### [QoS Queues, Shaping, and Policing](/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) {#bandwidth-management-and-qos}

- [Calculate a burst backlog and choose shaping or policing](/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst)

- Introduction to bandwidth management and traffic shaping
- Explaining quality of service (QoS) principles and techniques
- Implementation of QoS for prioritizing network traffic

### [Ethernet Switching Features and Configurations](/network-plus/ethernet-switching-vlans-port-configurations-security/)

- Configuration and deployment of VLANs and Voice VLANs
- Explaining port configurations, tagging, and aggregation
- Implementation of port security, mirroring, and jumbo frames

### [ARP Bindings and IPv6 Address Conflict Checks](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/) {#address-resolution-protocol-arp-and-neighbor-discovery-protocol}

- Understanding ARP and its role in resolving IP addresses to MAC addresses
- Explaining Neighbor Discovery Protocol (NDP) in IPv6 networks
- Troubleshooting common issues related to ARP and NDP

[Compare DHCP and static ARP evidence](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#compare-dai-binding-evidence)

[Verify recovery from an IPv6 address conflict](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/#verify-ipv6-address-conflict)

### [Wireless Standards and Technologies](/network-plus/network-plus-course-wireless-standards-technologies/)

- Exploring different 802.11 standards: a, b, g, n, ac, ax
- Frequencies, range, and channel bonding in wireless networks
- Overview of antenna types, encryption standards, and SSID configurations

### [Cellular Technologies and Wireless Communication](/network-plus/network-plus-course-cellular-technologies-wireless-communication/)

- Understanding cellular technologies: CDMA, GSM, LTE, 3G, 4G, 5G
- Exploring the concepts of MIMO and MU-MIMO in wireless communication
- Analyzing the advancements and implications of cellular networks


## Domain 3: Network Operations (19%)

{{< figure src="network-performance-monitoring.webp" alt="An image showcasing a network operations center (NOC) with multiple screens displaying real-time performance metrics, logs, and environmental sensor data. Technicians are monitoring and managing the network's performance and addressing any issues. The NOC is well-organized and equipped with advanced monitoring tools." caption="Optimizing Network Performance: Inside the Network Operations Center (NOC)." >}}

### [Performance Monitoring and Management](/network-plus/network-plus-course-performance-monitoring-management/)
- Introduction to performance metrics and sensors
- Understanding device/chassis performance metrics
- Monitoring temperature, CPU usage, and memory
- Network metrics: bandwidth, latency, and jitter
- Overview of SNMP (Simple Network Management Protocol)
- Using traps, OIDs, and MIBs for monitoring

### [Network Logs and Logging](/network-plus/network-plus-course-understanding-importance-network-logs-logging/)
- Importance of network device logs
- Log reviews and their significance
- Types of logs: traffic logs, audit logs, syslog
- Logging levels/severity levels
- Interface statistics/status and their interpretation
- Monitoring interface errors or alerts

### [Environmental Factors and Sensors](/network-plus/environmental-factors-sensors-network-monitoring/)
- Monitoring environmental factors: temperature, humidity, electrical
- Importance of monitoring flooding and its impact on the network
- Baselines and their significance in network monitoring
- Overview of NetFlow data for network analysis
- Tracking network uptime and downtime

### [Plans, Procedures, and Policies](/network-plus/network-plus-course-plans-procedures-policies/)
- Introduction to plans and procedures in network operations
- Change management and its role in maintaining network stability
- Incident response plan, disaster recovery plan, and business continuity plan
- System life cycle and its impact on network operations
- Standard operating procedures (SOPs) for network management

### [Documentation and Policies](/network-plus/network-plus-course-documentation-policies-network-management/)
- Importance of organizational documents and policies
- Overview of common documentation: network diagrams, wiring diagrams
- Site survey reports and audit/assessment reports
- Baseline configurations and their role in network management
- Understanding common agreements: NDA, SLA, MOU

### [Network Availability and Resilience](/network-plus/network-availability-resilience-enhancement/)
- Explaining high availability (HA) and disaster recovery (DR) concepts
- Load balancing and its role in ensuring network availability
- Multipathing and NIC teaming for redundancy
- Redundant hardware and clustering for improved network resilience
- Facilities and infrastructure support for network uptime

### [Backup and Restore](/network-plus/network-plus-course-backup-restore-network-stability-resilience/)
- Importance of network device backup and restore
- Backing up and restoring device state and configuration
- Understanding the different recovery sites: cold, warm, hot, and cloud
- Implementing redundancy and high availability (HA) mechanisms
- MTTR, MTBF, RTO, and RPO in network operations

## Domain 4: Network Security (14%)

{{< figure src="network-security-administration.webp" alt="An image illustrating a network administrator configuring a network firewall, implementing access control lists (ACLs), and managing patch and firmware updates on network devices. The administrator is working diligently to enhance network security and protect against vulnerabilities." caption="Strengthening Network Security: Administrator's Vigilance in Action." >}}

### [Network Hardening Techniques](/network-plus/network-plus-course-network-hardening-techniques/)
- Introduction to network hardening
- Best practices for network hardening
- Securing SNMP (Simple Network Management Protocol)
- Implementing Router Advertisement (RA) Guard
- Configuring port security and dynamic ARP inspection
- Control plane policing and private VLANs

### [Physical Security and Its Importance](/network-plus/network-plus-course-importance-of-physical-security/)
- Understanding the significance of physical security
- Implementing best practices for physical security
- Securing switchports and disabling unneeded services
- Changing default passwords and enforcing password complexity
- Implementing DHCP snooping and changing default VLAN

### [Patch and Firmware Management](/network-plus/network-plus-course-firmware-and-patch-management/)
- Importance of patch and firmware management in network security
- Best practices for managing patches and firmware updates
- Configuring access control lists and role-based access
- Understanding firewall rules and implicit/explicit deny
- Wireless security considerations and best practices

### [Wireless Security and IoT Access](/network-plus/network-plus-course-wireless-security-iot-access/)
- Implementing MAC filtering and proper antenna placement
- Setting appropriate power levels for wireless networks
- Configuring wireless client isolation and guest network isolation
- Understanding preshared keys (PSKs) and EAP (Extensible Authentication Protocol)
- Exploring geofencing and captive portal for enhanced wireless security
- Considerations for IoT access and securing IoT devices

### [Detection and Prevention Methods](/network-plus/network-plus-course-detection-prevention-methods/)
- Exploring various detection methods for network security
- Implementing camera-based detection and motion detection
- Using asset tags and tamper detection mechanisms
- Employee training and its role in prevention
- Implementing access control hardware such as badge readers and biometrics
- Importance of locking racks, cabinets, and access control vestibules

### [Asset Disposal and Sanitization](/network-plus/network-plus-course-asset-disposal-sanitization-network-security/)
- Best practices for asset disposal in network security
- Performing factory reset and wiping configurations
- Sanitizing devices before disposal to ensure data security
- Proper methods for disposing of network assets securely


## Domain 5: Network Troubleshooting (24%)

{{< figure src="network-troubleshooting-technician.webp" alt="An image showcasing a network technician using diagnostic tools, such as a cable tester and a laptop with network software tools, to troubleshoot and resolve network connectivity issues. The technician is surrounded by a network rack and cables." caption="Network Troubleshooting in Action: Technician Resolving Connectivity Issues." >}}

### [Network Troubleshooting Methodology](/network-plus/network-troubleshooting-methodology/)

- Introduction to network troubleshooting
- Identify the problem: Gathering information, questioning users, and determining symptoms
- Establish a theory of probable cause: Considering multiple approaches and using the OSI model
- Test the theory to determine the cause: Confirming or reestablishing theories
- Establish a plan of action: Resolving the problem and identifying potential effects
- Implement the solution or escalate: Fixing the problem or escalating as necessary
- Verify full system functionality: Ensuring the problem is resolved and implementing preventive measures
- Document findings, actions, outcomes, and lessons learned. Verify the original user task before closing the incident.
- [Plan a repair with a clear rollback](/network-plus/network-troubleshooting-methodology/#plan-a-scoped-repair)

### [Troubleshooting Cable Connectivity Issues](/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/)
- Common cable considerations: Throughput, speed, and distance
- Understanding shielded and unshielded cables, plenum, and riser-rated cables
- Exploring cable applications: Rollover/console cables, crossover cables, and Power over Ethernet
- Troubleshooting common cable issues: Attenuation, interference, incorrect pinout, bad ports, open/short, and more
- Essential tools for cable troubleshooting: Cable crimper, punchdown tool, tone generator, cable tester, and more

### [Network Tools, Gateway Recovery and Link Neighbors](/network-plus/network-plus-course-network-software-tools-commands/) {#network-software-tools-and-commands}
- Exploring essential network software tools: WiFi analyzer, protocol analyzer, bandwidth speed tester, and more
- Understanding command line tools: ping, ipconfig/ifconfig/ip, nslookup/dig, traceroute/tracert, and more
- Basic network platform commands for troubleshooting: `show interface`, `show config`, `show route`, and more. Check the syntax for the device operating system before running a command.
- Considerations when using network software tools and commands: Device configuration review, routing tables, and more
[Verify which switch is connected to an uplink](/network-plus/network-plus-course-network-software-tools-commands/#verify-uplink-neighbor)

### [Troubleshooting General Networking Issues](/network-plus/network-plus-course-troubleshooting-general-networking-issues/)
- Common networking issues: Collisions, broadcast storms, duplicate MAC/IP addresses, asymmetrical routing, and more
- Troubleshooting techniques for specific issues: Switching loops, routing loops, DHCP server issues, and more
- Network performance considerations and baselines
- Addressing security-related issues: Firewall settings, blocked services/ports/addresses, and more
- Exploring DNS, NTP, BYOD, and licensed feature challenges

## Progressive N10-009 Lab

Use **Cisco Packet Tracer**, the latest stable non-beta release offered through Cisco Networking Academy. The baseline uses only built-in Packet Tracer devices. No IOS image download is needed. Keep the project isolated from production networks.

**Prerequisites:** A computer supported by the current Packet Tracer release, a free Cisco Networking Academy account, and permission to install software and save project files.

**Time:** Plan 20 to 30 hours for the 29 checkpoints and 3 hours for the practical final.

### Topology

```text
Internet cloud
     |
    R2
     |
    R1
     |
    SW1 ===== SW2 ---- SRV1
     |         | \
   PC-A      PC-B AP1 )) LAP1
                  AP2 )) IOT1
```

- **R1** routes campus VLANs and connects to R2 through `10.255.0.0/30`.
- **R2** represents the WAN edge. Its loopback `198.51.100.1/32` represents an external test target.
- **SW1** and **SW2** use two links for later VLAN, spanning-tree, and aggregation work.
- **AP1** serves the staff SSID on VLAN 10. **AP2** serves the IoT SSID on VLAN 40.
- **PC-A**, **PC-B**, **LAP1**, and **IOT1** provide test endpoints.
- **SRV1** attaches to SW2 in VLAN 30 at `10.10.30.10/24`. It provides supported Packet Tracer services as lessons add them.

### Address plan

| Segment | IPv4 prefix | IPv6 documentation prefix | Gateway |
|---|---|---|---|
| **VLAN 10 Users** | `10.10.10.0/24` | `2001:db8:10::/64` | `.1` and `::1` |
| **VLAN 20 Voice** | `10.10.20.0/24` | `2001:db8:20::/64` | `.1` and `::1` |
| **VLAN 30 Servers** | `10.10.30.0/24` | `2001:db8:30::/64` | `.1` and `::1` |
| **VLAN 40 IoT** | `10.10.40.0/24` | `2001:db8:40::/64` | `.1` and `::1` |
| **VLAN 99 Management** | `10.10.99.0/24` | `2001:db8:99::/64` | `.1` and `::1` |
| **R1 to R2** | `10.255.0.0/30` | `2001:db8:255::/64` | R1 `.1`, R2 `.2` |

The `2001:db8::/32` block is reserved for documentation. The lab uses it to avoid collisions with real IPv6 assignments.

The baseline verifies IPv4 connectivity to R2. Its reserved IPv6 transit address is configured in the optional [IPv6 return-path exercise](/network-plus/network-plus-course-troubleshooting-general-networking-issues/#verify-an-ipv6-return-path-objectives-21-and-53), using a separate project copy.

### Obtain Packet Tracer legally

1. Create or use a Cisco Networking Academy account.
2. Enroll in Cisco's free [Cisco’s introductory Packet Tracer course](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000) course.
3. Download the latest stable non-beta installer from the course. Use no mirror, shared installer, or third-party IOS image.
4. Install the package for your operating system, accept Cisco's license, and sign in.
5. Open **Help > About**. Record the version in `00-environment.md`.

### Device inventory

Add these built-in devices:

| Lab name | Packet Tracer device | Quantity |
|---|---|---:|
| **R1, R2** | 2911 router | 2 |
| **SW1, SW2** | 2960 switch | 2 |
| **SRV1** | Server-PT | 1 |
| **PC-A, PC-B** | PC-PT | 2 |
| **LAP1** | Laptop-PT | 1 |
| **AP1, AP2** | AccessPoint-PT | 2 |
| **IOT1** | Any wireless IoT end device | 1 |

### Exact port map

| Device port | Connected port | Role |
|---|---|---|
| **R1 G0/0** | R2 G0/0 | Routed transit |
| **R1 G0/1** | SW1 G0/1 | 802.1Q campus trunk |
| **SW1 G0/2** | SW2 G0/1 | 802.1Q switch trunk |
| **SW1 F0/1** | PC-A F0 | VLAN 10 access |
| **SW2 F0/1** | SRV1 F0 | VLAN 30 access |
| **SW2 F0/2** | PC-B F0 | VLAN 10 access |
| **SW2 F0/3** | AP1 Port 0 | VLAN 10 staff access |
| **SW2 F0/4** | AP2 Port 0 | VLAN 40 IoT access |
| **LAP1 Wireless0** | AP1 radio | Staff wireless |
| **IOT1 wireless** | AP2 radio | IoT wireless |

Use copper straight-through links for all wired connections. Packet Tracer handles Ethernet medium-dependent crossover on these device models.

### Baseline router configuration

Enter this configuration on R1:

```console
enable
configure terminal
hostname R1
no ip domain-lookup
ipv6 unicast-routing
interface g0/0
 description Transit_to_R2
 ip address 10.255.0.1 255.255.255.252
 ipv6 address 2001:db8:255::1/64
 no shutdown
interface g0/1
 no shutdown
interface g0/1.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
 ipv6 address 2001:db8:10::1/64
interface g0/1.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
 ipv6 address 2001:db8:20::1/64
interface g0/1.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
 ipv6 address 2001:db8:30::1/64
interface g0/1.40
 encapsulation dot1Q 40
 ip address 10.10.40.1 255.255.255.0
 ipv6 address 2001:db8:40::1/64
interface g0/1.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
 ipv6 address 2001:db8:99::1/64
ip route 0.0.0.0 0.0.0.0 10.255.0.2
end
copy running-config startup-config
```

Enter this configuration on R2:

```console
enable
configure terminal
hostname R2
no ip domain-lookup
interface g0/0
 description Transit_to_R1
 ip address 10.255.0.2 255.255.255.252
 no shutdown
interface loopback0
 ip address 198.51.100.1 255.255.255.255
ip route 10.10.0.0 255.255.0.0 10.255.0.1
end
copy running-config startup-config
```

### Baseline switch configuration

Enter this shared block on both switches:

```console
enable
configure terminal
vlan 10
 name USERS
vlan 20
 name VOICE
vlan 30
 name SERVERS
vlan 40
 name IOT
vlan 99
 name MANAGEMENT
end
```

On SW1, enter:

```console
configure terminal
hostname SW1
interface g0/1
 description Trunk_to_R1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface g0/2
 description Trunk_to_SW2
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description PC-A
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

On SW2, enter:

```console
configure terminal
hostname SW2
interface g0/1
 description Trunk_to_SW1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
interface f0/1
 description SRV1
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
interface f0/2
 description PC-B
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/3
 description AP1_STAFF
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
interface f0/4
 description AP2_IOT
 switchport mode access
 switchport access vlan 40
 spanning-tree portfast
interface vlan 99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy running-config startup-config
```

### Endpoint setup

Use **Desktop > IP Configuration** on each endpoint:

| Endpoint | IPv4 address | Mask | Gateway | DNS |
|---|---|---|---|---|
| **PC-A** | `10.10.10.10` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **PC-B** | `10.10.10.20` | `255.255.255.0` | `10.10.10.1` | `10.10.30.10` |
| **SRV1** | `10.10.30.10` | `255.255.255.0` | `10.10.30.1` | `10.10.30.10` |

Open each access point's **Config** tab. Give AP1 the SSID `LAB-STAFF` and AP2 the SSID `LAB-IOT`. Select WPA2-PSK when available. Create a lab-only key and keep it out of submitted screenshots. Join LAP1 to AP1 and IOT1 to AP2. Assign LAP1 `10.10.10.30/24` and IOT1 `10.10.40.30/24` with their VLAN gateways.

### Baseline verification

Run:

```console
R1# show ip interface brief
R1# show ip route
SW1# show vlan brief
SW1# show interfaces trunk
SW2# show mac address-table dynamic
PC-A> ping 10.10.10.1
PC-A> ping 10.10.30.10
PC-A> tracert 198.51.100.1
```

Expected facts:

- R1 G0/0 and G0/1 show `up/up`.
- R1 lists connected routes for all five VLANs and `10.255.0.0/30`.
- SW1 and SW2 list VLANs 10, 20, 30, 40, and 99.
- The trunks allow all five VLANs.
- PC-A reaches its gateway, SRV1, and R2 loopback.
- The trace to `198.51.100.1` crosses `10.10.10.1` and `10.255.0.2`.

Save the file as `network-plus-n10-009-baseline.pkt`. Then save a second copy for each checkpoint. Do not edit the baseline file.

### Packet Tracer limits and supplied-evidence route

Packet Tracer does not reproduce every N10-009 technology. Use live Packet Tracer work only where the chosen device supports the command or service. Use the filled sample evidence in the matching lesson for the rest.

| Topic | Course route |
|---|---|
| **Cable maps, optical levels, OTDR, PoE budgets** | Analyze the supplied physical-layer evidence. Do not claim a simulated measurement. |
| **Temperature, humidity, water, power, and NetFlow** | Analyze the supplied CSV-style samples and thresholds. |
| **LTE, 5G, real RF surveys** | Analyze supplied radio and survey data. |
| **Cloud IAM, billing, direct connectivity** | Use the local paper design and supplied route-policy fixture. No cloud account or charge is required. |
| **SNMPv3, NTS, PTP, syslog TLS, advanced RADIUS** | Use supplied command transcripts and event samples when Packet Tracer omits the feature. |
| **VRRP, load balancers, clusters, power, recovery sites** | Use the supplied failure-domain record. Run only link and route failover in Packet Tracer. |
| **Physical access, cameras, badges, disposal, firmware failure** | Use fictional records. Do not treat project deletion as physical control or media sanitization. |

### Baseline setup

1. Build the exact device inventory and port map.
2. Apply the router and switch configurations.
3. Apply the endpoint and wireless settings.
4. Run every baseline verification command.
5. Fix any mismatch before starting checkpoint 1.
6. Save the read-only baseline and export the device configurations.

**Expected baseline evidence:** Each endpoint reaches its gateway. PC-A reaches SRV1. R1 reaches R2 at `10.255.0.2`. The switch MAC table lists each attached endpoint on the expected access port.

**Baseline artifact:** Save `00-topology.png`, `00-address-plan.md`, `00-connectivity.txt`, and the exported configurations. Record simulator name and version.

### Checkpoint rules

Every lesson produces a numbered artifact. Each artifact must include:

- **Change record** with purpose, affected devices, risk, and rollback step
- **Before evidence** from a command, capture, diagram, counter, or record
- **Fault evidence** from the assigned controlled failure
- **Recovery evidence** after the fault is removed
- **Cleanup statement** naming the restored snapshot or retained approved change

A checkpoint passes when the expected evidence matches, the fault is diagnosed from evidence, service returns after cleanup, and the named artifact exists.

## Practical Final

Start from a copy of `network-plus-n10-009-baseline.pkt`. Use these three fixed faults so a learner needs no partner:

1. On SW2 enter `interface g0/1` and `switchport trunk allowed vlan 10,20,40,99`.
2. On PC-A open **Desktop > IP Configuration** and replace the default gateway with `10.10.10.254`.
3. On R2 remove `ip route 10.10.0.0 255.255.0.0 10.255.0.1` and add `ip route 10.10.0.0 255.255.0.0 Null0`.

Apply one fault at a time without reading the repair steps below. Save each faulty copy. Diagnose and repair it through the course method.

1. Open a ticket and record scope, affected users, safety limits, and start time.
2. Draw the expected packet path.
3. Collect interface, VLAN, route, address, name-resolution, and service evidence.
4. Rank at least two theories. Test the least disruptive theory first.
5. Repair each confirmed cause through a written change record.
6. Verify user traffic, management traffic, logs, time, and monitoring after the repair.
7. Restore the clean snapshot and repeat the core connectivity tests.

**Submit:** `final-ticket.md`, `final-topology.png`, `final-before.txt`, `final-captures.pcapng`, `final-changes.md`, `final-after.txt`, and `final-configs/`.

**Expected diagnoses:** Fault 1 isolates SRV1 while VLAN 10 traffic still crosses the trunk. Fault 2 stops PC-A beyond its local subnet. Fault 3 permits traffic to leave R1 but breaks the return path from R2.

**Repair check:** Restore the SW2 allowed list to `10,20,30,40,99`, PC-A gateway to `10.10.10.1`, remove the R2 Null0 route, and restore `ip route 10.10.0.0 255.255.0.0 10.255.0.1`. Repeat the baseline commands and compare the output with `00-connectivity.txt`.

**Pass gate:** Identify all three faults, avoid unrelated changes, preserve before and after evidence, restore every required service, explain each packet path, and return to the exact baseline state.

### Practical final with supplied evidence

Use this **transcript route** for the three-fault final when a simulator or packet capture is unavailable. Each row represents a separate run from the clean baseline. PCs A and B use VLAN 10. SRV1 uses VLAN 30, and R2 owns the loopback. Apply objectives 2.1, 2.2, 5.1, 5.3 and 5.5. Record a likely fault, a competing theory and one check for each row before opening the expected diagnoses above.

| Run | Observations during the fault |
|---|---|
| **A** | PC-A reaches PC-B and its own gateway but cannot reach SRV1. The SW1 trunk lists VLAN 30 as allowed. The SW2 trunk lists VLANs 10, 20, 40 and 99 as allowed. The SRV1 access port is up in VLAN 30. |
| **B** | PC-A reaches PC-B and the baseline gateway by address. Its configured gateway differs from the baseline. The local segment shows unanswered ARP requests for the configured gateway. PC-A fails to reach SRV1 by address, while PC-B succeeds. |
| **C** | PC-A reaches SRV1 and R1 reaches the R2 loopback. R2 records an echo request arriving from PC-A. Its matching route for PC-A is the summary route via `Null0`. PC-A receives no reply. |

**Compare the evidence.** A supports a trunk restriction, even though the same trunk carries VLAN 10. B supports a bad host gateway, even though PC-A reaches the correct router as a local peer. C shows the request reached R2. The return lookup discards the reply, which rules out a missing forward path in this run.

**Verify each repair.** For A, expect VLAN 30 in both allowed lists and successful PC-A and PC-B tests to SRV1. For B, expect the configured gateway to match the baseline and PC-A to reach SRV1 by address. For C, expect R2 to select R1’s transit interface as the next hop to PC-A and PC-A to receive a loopback reply. A successful address test establishes reachability. If the named service still fails, test DNS and the service separately.

**Submit transcript evidence.** For a run without capture export, use **`final-packet-evidence.txt`** in place of **`final-captures.pcapng`**. Label each excerpt `supplied` or `observed` and record the collection point, direction, result and reporting limit. On the supplied-only route, use a drawn topology and expected post-repair and configuration records. Pass the transcript exercise by explaining all three faults and writing the expected repair checks. Mark restored service and snapshot cleanup as untested until you observe both in the simulator.

## Current Exam Scope

The official N10-009 objectives list five domains: Networking Concepts at 23%, Network Implementation at 20%, Network Operations at 19%, Network Security at 14%, and Network Troubleshooting at 24%. Check the issuing organization's document before booking an exam.

- [CompTIA Network+ N10-009 exam objectives](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4)
- [CompTIA Network+ N10-009 objectives, version 6.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
- [IPv6 documentation prefix, RFC 3849](https://www.rfc-editor.org/rfc/rfc3849)

## Numbered N10-009 objective coverage

Use this crosswalk with the version 6.0 PDF in Current Exam Scope. Each link points to a lesson for the numbered topic. Use the PDF for the specific subtopics and record which examples remain outside the simulator's scope.

| Objective | Lesson and coverage |
|---|---|
| 1.1 OSI reference model | [Networking Fundamentals](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) |
| 1.2 Appliances, applications, and functions | [Network Devices](https://simeononsecurity.com/network-plus/introduction-to-networking-devices-roles-features-comparison/), [Network Services](/network-plus/network-services-connectivity-options-architecture/), and [QoS](https://simeononsecurity.com/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) |
| 1.3 Cloud concepts and connectivity | [Cloud Networking](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/) and [Network Services](/network-plus/network-services-connectivity-options-architecture/) |
| 1.4 Ports, protocols, services, and traffic types | [Ports and Protocols](https://simeononsecurity.com/network-plus/mastering-network-ports-protocols-guide-secure-communication-networking/) |
| 1.5 Transmission media and transceivers | [Cables and Addressing](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) and [Cable Troubleshooting](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |
| 1.6 Topologies, architectures, and network types | [Networking Fundamentals](/network-plus/networking-fundamentals-osi-model-topologies-network-types/) and [Network Services](/network-plus/network-services-connectivity-options-architecture/) |
| 1.7 IPv4 network addressing | [Cables and Addressing](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 1.8 Modern network environments | [Cloud Networking](https://simeononsecurity.com/network-plus/cloud-computing-infrastructure-concepts/), [Network Services](/network-plus/network-services-connectivity-options-architecture/), and [Network Hardening](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 2.1 Routing technologies | [Routing](/network-plus/routing-technologies-concepts/) |
| 2.2 Switching technologies and features | [Switching and VLANs](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) |
| 2.3 Wireless devices and technologies | [Wireless Standards](/network-plus/network-plus-course-wireless-standards-technologies/) and [Wireless Security](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 2.4 Physical installations | [Facilities Monitoring](https://simeononsecurity.com/network-plus/environmental-factors-sensors-network-monitoring/) and [Physical Security](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 3.1 Organizational processes and procedures | [Plans and Procedures](https://simeononsecurity.com/network-plus/network-plus-course-plans-procedures-policies/), [Documentation](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/), and [Firmware and Patching](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/) |
| 3.2 Network monitoring technologies | [Performance Monitoring](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/), [Network Logs](https://simeononsecurity.com/network-plus/network-plus-course-understanding-importance-network-logs-logging/), and [Network Tools](/network-plus/network-plus-course-network-software-tools-commands/) |
| 3.3 Disaster recovery concepts | [High Availability](https://simeononsecurity.com/network-plus/network-availability-resilience-enhancement/) and [Backup and Restore](https://simeononsecurity.com/network-plus/network-plus-course-backup-restore-network-stability-resilience/) |
| 3.4 IPv4 and IPv6 network services | [Network Services](/network-plus/network-services-connectivity-options-architecture/), [ARP and NDP](/network-plus/address-resolution-protocol-arp-neighbor-discovery-protocol-ndp/), and [Cables and Addressing](https://simeononsecurity.com/network-plus/cables-connectors-ip-addressing-guide/) |
| 3.5 Network access and management methods | [Network Hardening](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Wireless Security](/network-plus/network-plus-course-wireless-security-iot-access/), and [Network Tools](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Basic network security concepts | [Network Hardening](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) and [Physical Security](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 4.2 Network attacks and impact | [Wireless Security](/network-plus/network-plus-course-wireless-security-iot-access/), [Network Hardening](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), and [General Network Troubleshooting](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 4.3 Network security features and defenses | [Network Hardening](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/), [Patch and Firmware Management](https://simeononsecurity.com/network-plus/network-plus-course-firmware-and-patch-management/), and [Wireless Security](/network-plus/network-plus-course-wireless-security-iot-access/) |
| 5.1 Troubleshooting methodology | [Troubleshooting Methodology](/network-plus/network-troubleshooting-methodology/) |
| 5.2 Cabling and physical interface issues | [Cable Troubleshooting](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) and [Network Tools](/network-plus/network-plus-course-network-software-tools-commands/) |
| 5.3 Network service issues | [Network Services](/network-plus/network-services-connectivity-options-architecture/) and [General Network Troubleshooting](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.4 Performance issues | [Performance Monitoring](https://simeononsecurity.com/network-plus/network-plus-course-performance-monitoring-management/) and [General Network Troubleshooting](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-general-networking-issues/) |
| 5.5 Appropriate tools or protocols | [Network Tools](/network-plus/network-plus-course-network-software-tools-commands/) and [Troubleshooting Methodology](/network-plus/network-troubleshooting-methodology/) |

### Supplemental version 6.0 subtopic mapping

Use these additional lesson links when checking the named bullets in the official version 6.0 document:

| Objective bullet | Lesson evidence |
|---|---|
| 3.2 Port mirroring and SNMP versions | [Ethernet Switching](https://simeononsecurity.com/network-plus/ethernet-switching-vlans-port-configurations-security/) and [Network Hardening](https://simeononsecurity.com/network-plus/network-plus-course-network-hardening-techniques/) |
| 3.5 Clientless, split-tunnel, and full-tunnel VPNs, jump hosts, and in-band or out-of-band management | [Network Services](/network-plus/network-services-connectivity-options-architecture/) and [Network Tools](/network-plus/network-plus-course-network-software-tools-commands/) |
| 4.1 Honeypots and data locality | [Detection and Prevention](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) and [Documentation](https://simeononsecurity.com/network-plus/network-plus-course-documentation-policies-network-management/) |
| 4.2 VLAN hopping, dumpster diving, and shoulder surfing | [Detection and Prevention](https://simeononsecurity.com/network-plus/network-plus-course-detection-prevention-methods/) and [Physical Security](https://simeononsecurity.com/network-plus/network-plus-course-importance-of-physical-security/) |
| 5.4 Wireless roaming | [Wireless Standards](/network-plus/network-plus-course-wireless-standards-technologies/) |
| 5.5 Toner and visual fault locator | [Cable Troubleshooting](https://simeononsecurity.com/network-plus/network-plus-course-troubleshooting-cable-connectivity-issues/) |

## Practice Test Scope

The linked Network+ bank currently contains 68 questions. The lessons and the objective crosswalk on this page provide broader topic coverage, but the bank alone does not demonstrate coverage of every N10-009 objective. Use the official objectives as the source checklist and record a worked example or troubleshooting decision for every topic you mark as studied.
