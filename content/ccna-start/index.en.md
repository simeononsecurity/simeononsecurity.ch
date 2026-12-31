---
title: "Cisco CCNA 200-301 Course: v1.1 and v2.0 Labs and Cases"
date: 2025-01-01
toc: true
draft: false
description: "Build a CCNA 200-301 Packet Tracer network or diagnose supplied records. Practice v1.1 and v2.0 switching, routing, and access checks."
lastmod: 2026-12-31
genre: ["Cisco CCNA Course", "Networking Certification", "Network Fundamentals", "Routing and Switching", "Network Security", "Cisco Certification", "IP Connectivity", "Network Automation", "Wireless Networking", "IT Networking"]
tags: ["Cisco CCNA", "200-301", "networking", "routing", "switching", "OSPF", "VLANs", "spanning tree", "subnetting", "IPv4", "IPv6", "NAT", "DHCP", "DNS", "ACLs", "network security", "wireless", "automation", "Ansible", "SDN", "Cisco certification"]
course_landing: true
course_keywords: ["VLANs", "subnetting", "IPv4", "IPv6", "DHCP", "network automation"]
cover: "/img/cover/cisco-ccna-200-301-exam-preparation-illustration.webp"
coverAlt: "An illustration of a modern training environment for Cisco CCNA exam preparation, featuring a laptop with a network diagram, routers, and switches, all set against a dark background with vibrant colors."
coverCaption: "Build and verify a CCNA 200-301 practice network"
---
Cisco lists CCNA 200-301 v1.1 through February 2, 2027, with v2.0 starting February 3, 2027. Use the [v1.1 lab path](#numbered-200-301-v11-objective-crosswalk) through February 2 or the [v2.0 transition lessons](#numbered-200-301-v20-transition-crosswalk) from February 3. Each edition has its own objective review. Check the [official v1.1 topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf) and [current CCNA page](https://www.cisco.com/site/us/en/learn/training-certifications/exams/ccna.html) before booking. The lessons explain the topics and build one isolated simulated network. Lab results show specific skills; they do not guarantee exam or workplace readiness.

You need basic IP addressing and command-line familiarity. If subnet masks, gateways, or a switch port are new terms, work through [Network+ fundamentals](/network-plus-start/) first. Set aside six sessions of 60 to 90 minutes plus a final fault exercise. Work only in a simulator or equipment you own and have permission to configure.

Check [Cisco's certification schedule](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html) for the last v1.1 test date and the first v2.0 test date.

For v2.0 objectives 1.5 and 1.6, use [three wireless client cases](/ccna/network-fundamentals-osi-tcp-ip-switching/#compare-wireless-client-records) to separate authentication, address assignment and radio performance problems.

## Set up Cisco Packet Tracer

1. Enroll in Cisco Networking Academy's free [Getting Started with Cisco Packet Tracer](https://www.netacad.com/courses/getting-started-cisco-packet-tracer/1000) course. Download Packet Tracer through that authorized route. Do not download device images or `.pkt` projects from unofficial mirrors.
2. Start a blank project. In the device palette, place two routers with two Gigabit Ethernet ports, two switches with Fast Ethernet access ports and Gigabit uplinks, two PCs, and one server. The common Packet Tracer router and switch models work for the basic lab. Interface names differ by model, so replace the sample names with the actual names shown in your project.
3. Use the connection tool to wire the ports in the table. Save `ccna-base.pkt`. Keep a separate copy after every module so you can reverse a broken configuration.

| Cable | End A | End B |
|-------|-------|-------|
| 1 | PC-A FastEthernet0 | S1 FastEthernet0/1 |
| 2 | PC-B FastEthernet0 | S2 FastEthernet0/1 |
| 3 | S1 GigabitEthernet0/2 | S2 GigabitEthernet0/1 |
| 4 | S1 GigabitEthernet0/1 | R1 GigabitEthernet0/0 |
| 5 | R1 GigabitEthernet0/1 | R2 GigabitEthernet0/0 |
| 6 | R2 GigabitEthernet0/1 | SRV1 FastEthernet0 |

Use this fictional address plan. `192.0.2.0/24`, `198.51.100.0/24`, and `2001:db8::/32` are documentation ranges, not live internet targets.

| Segment | Network | Gateway or node |
|---------|---------|-----------------|
| VLAN 10, PC-A | `10.10.10.0/24` | R1 `.1`, PC-A `.10` |
| VLAN 20, PC-B | `10.10.20.0/24` | R1 `.1`, PC-B `.10` |
| R1 to R2 | `192.0.2.0/30` | R1 `.1`, R2 `.2` |
| R2 to SRV1 | `198.51.100.0/24` | R2 `.1`, SRV1 `.10` |

Do not configure every feature at once. The Network Access lesson creates VLANs and trunks. IP Connectivity creates R1 subinterfaces, the R1 to R2 link, routes, and OSPF. IP Services adds controlled NAT and services. Keep a screenshot or text record of intended state, command output, a failure injection, the repair, and the final state at every stage.

| Order | Domain | Weight | Checkpoint |
|-------|--------|--------|------------|
| 1 | [Network Fundamentals](/ccna/network-fundamentals-osi-tcp-ip-switching/) | 20% | Address worksheet and frame-path prediction |
| 2 | [Network Access](/ccna/network-access-vlans-spanning-tree-wireless/) | 20% | VLAN and trunk verification |
| 3 | [IP Connectivity](/ccna/ip-connectivity-routing-ospf-static-routes/) | 25% | Route choice and OSPF neighbor evidence |
| 4 | [IP Services](/ccna/ip-services-nat-dhcp-qos-snmp/) | 10% | NAT, DHCP, NTP, and logging record |
| 5 | [Security Fundamentals](/ccna/security-fundamentals-acls-vpn-layer2-security/) | 15% | ACL allow and deny tests |
| 6 | [Automation and Programmability](/ccna/automation-programmability-apis-ansible-sdwan/) | 10% | Read-only JSON and reviewed change plan |

Packet Tracer models a subset of production features. When a device lacks a feature, study its syntax and use a supplied output example. Label the task `simulated` or `not run`. Never claim a simulator proves live wireless controller, VPN, API, or automation behavior.

Use the [route prediction worksheet](/ccna/ip-connectivity-routing-ospf-static-routes/#check-route-predictions-without-a-router) and [JSON counter worksheet](/ccna/automation-programmability-apis-ansible-sdwan/#check-json-counter-values) with Python 3. Record the expected and observed worksheet results separately from packet tests and device output.

## Final practical assessment

Save a clean copy. Ask another person to insert one fault, or insert the following yourself and hide the answer until diagnosis: change S2's trunk native VLAN, shut R1's link to R2, or place a deny ACL before an intended permit. For each fault, record the baseline, symptom, affected path, two candidate causes, the command or packet test, the observed result, one correction, and the restored result. Then restore the clean project.

Pass when PC-A reaches its default gateway, PC-B reaches its default gateway, an allowed PC reaches SRV1, a denied flow fails for the intended ACL reason, and the evidence points to the actual fault rather than a guess. Explain what your simulator did not verify. Review the [Cisco CCNA practice test](/ccna-practice-test/) and the [official exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf) for theory gaps.

### Diagnose the final using supplied records

Use the completed routing and ACL checkpoints as the reference states. Each row describes a separate simulated incident. Predict the smallest correction and write two positive checks and one limit for the resulting evidence.

| Fault record | Diagnosis and retest |
|---|---|
| S1 reports native VLAN 99 on the uplink. S2 reports native VLAN 1 on the opposite end. The IPv4 client tests in tagged VLANs 10 and 20 still pass in this record. | The inter-switch native VLANs disagree. Compare and restore the intended native VLAN on both ends. Check the reported native VLAN and forwarding state per required VLAN. The tagged client results leave the treatment of untagged traffic unresolved. |
| R1's transit interface reports administratively down. PC-A reaches its VLAN gateway and the OSPF neighbor record on R1 is empty. | Restore the intended interface state. Check link and neighbor recovery, the learned route to SRV1, and reachability from the client. An interface reporting up leaves the neighbor and installed route checks open. |
| Lab 5's VLAN 20 inbound ACL has a broad deny before the rules for the lab. PC-B's HTTP and ping to SRV1 fail. Its ping reaches the intended R1 interface, and the simulated ACL records a match on the broad deny. PC-A's HTTP succeeds. | Restore the Lab 5 list and verify it is attached in the intended direction. PC-B should regain ping and remain denied HTTP for the specific HTTP rule. PC-A should retain HTTP. |

For the third row, use the [Lab 5 evidence matrix](/ccna/security-fundamentals-acls-vpn-layer2-security/#lab-5-prove-an-acl-decision) to compare an intentional deny with the fault. Label these three records `supplied` in your submission. Record actual service recovery and cleanup only after observing them in the lab. [Cisco access list guide](https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html) · [Cisco spanning tree troubleshooting](https://www.cisco.com/c/en/us/support/docs/lan-switching/spanning-tree-protocol/28943-170.html)

For an exam date on or after February 3, 2027, use Cisco's [v2.0 topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf) and the v2.0 lesson crosswalk below. Browse the [course index](/courses-and-playbooks/) for related paths.

The [Cisco CCNA 200-301 v1.1 Objective Review](/ccna-v1-1-practice-test/) adds one scenario for each of the 53 numbered objectives. Use this review with the six-domain v1.1 lessons for exam dates through February 2, 2027.

## Practice Test Scope

The linked CCNA practice bank currently contains 117 questions and its source items do not carry numbered objective identifiers. Use the Cisco v1.1 exam topics and the six course checkpoints as the coverage checklist. The bank is additional practice, not evidence that every subtopic has been tested. For exam dates on or after February 3, 2027, use the v2.0 crosswalk and objective review below.

## Numbered 200-301 v1.1 objective crosswalk

Use the [official Cisco v1.1 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf) as the item-level checklist. The rows map all numbered objectives to a lesson. Review every lettered subtopic in the PDF, including interface troubleshooting, WLAN configuration, routing-table interpretation, and CLI verification. A lesson link does not prove that each item has a hands-on example.

| Domain | Numbered objectives | Lesson |
|---|---|---|
| 1. Network Fundamentals | 1.1–1.13 | [Network Fundamentals](/ccna/network-fundamentals-osi-tcp-ip-switching/) |
| 2. Network Access | 2.1–2.9 | [Network Access](/ccna/network-access-vlans-spanning-tree-wireless/) |
| 3. IP Connectivity | 3.1–3.5 | [IP Connectivity](/ccna/ip-connectivity-routing-ospf-static-routes/) |
| 4. IP Services | 4.1–4.9 | [IP Services](/ccna/ip-services-nat-dhcp-qos-snmp/) |
| 5. Security Fundamentals | 5.1–5.10 | [Security Fundamentals](/ccna/security-fundamentals-acls-vpn-layer2-security/) |
| 6. Automation and Programmability | 6.1–6.7 | [Automation and Programmability](/ccna/automation-programmability-apis-ansible-sdwan/) |

Record one configuration, interpretation, or verification result for each numbered objective. Mark a topic as a study gap when the lesson only names it or when Packet Tracer does not implement the required behavior. Cisco v2.0 replaces this checklist for exam dates beginning February 3, 2027.

## Numbered 200-301 v2.0 transition crosswalk

The [Cisco CCNA 200-301 v2.0 Objective Review](/ccna-v2-0-practice-test/) adds one scenario for each of the 29 numbered objectives. Use the v2.0 feedback and transition exercises for exam dates beginning February 3, 2027.

Cisco starts testing **CCNA v2.0 on February 3, 2027**. Keep the v1.1 checklist above for earlier test dates. For v2.0, use the five domains and the [published v2.0 outline](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf). The links below point to existing labs and added transition exercises. Record a lab result for configuration and troubleshooting objectives, and mark any unsupported commands or device features as unrun.

### 1. Network Infrastructure and Connectivity (25%)

| Objective | Topic | Lesson and evidence |
|---|---|---|
| 1.1 | Interface and copper or fiber faults | [Client path exercise](/ccna/network-fundamentals-osi-tcp-ip-switching/#diagnose-a-client-path-for-ccna-v20-1116). Compare signal or pair-map evidence with the interface and both ends of the link. |
| 1.2 | Hypervisor, VM and container roles | [Client path exercise](/ccna/network-fundamentals-osi-tcp-ip-switching/#diagnose-a-client-path-for-ccna-v20-1116). Choose a VM when you need a separate guest kernel. |
| 1.3 | IPv4 configuration, assignment and subnetting | [Client path exercise](/ccna/network-fundamentals-osi-tcp-ip-switching/#diagnose-a-client-path-for-ccna-v20-1116). Compare the public or private address, lease, subnet and gateway. |
| 1.4 | IPv6 address and prefix sizing | [Client path exercise](/ccna/network-fundamentals-osi-tcp-ip-switching/#diagnose-a-client-path-for-ccna-v20-1116). Verify the unicast prefix separately from modified EUI-64. |
| 1.5 | Wireless principles | [Client path exercise](/ccna/network-fundamentals-osi-tcp-ip-switching/#diagnose-a-client-path-for-ccna-v20-1116). Separate band, channel, RF interference and security settings. |
| 1.6 | Wired and wireless client connectivity | [Client path exercise](/ccna/network-fundamentals-osi-tcp-ip-switching/#diagnose-a-client-path-for-ccna-v20-1116). Compare the same adapter, route and connection evidence on Windows, macOS and Linux. |
| 1.7 | IOS DHCPv4 client, server and relay | [DHCP and DNS exercise](/ccna/ip-services-nat-dhcp-qos-snmp/#trace-an-address-lease-and-a-dns-answer-for-ccna-v20-17-and-44). Trace the pool, relay path and endpoint lease as distinct checks. |

### 2. Switching and Network Access (25%)

| Objective | Topic | Lesson and evidence |
|---|---|---|
| 2.1 | Switch and router interconnection | [Edge connectivity exercise](/ccna/network-access-vlans-spanning-tree-wireless/#check-edge-connectivity-for-ccna-v20-2125). Select physical Layer 2 or Layer 3, 802.1Q trunk, routed or switched LACP, or SVI. |
| 2.2 | Edge-host VLAN, PoE and link settings | [Edge connectivity exercise](/ccna/network-access-vlans-spanning-tree-wireless/#check-edge-connectivity-for-ccna-v20-2125). Build a port plan for a desktop, printer, IoT device, AP, phone, virtual host or appliance. |
| 2.3 | CDP and LLDP documentation validation | [Edge connectivity exercise](/ccna/network-access-vlans-spanning-tree-wireless/#check-edge-connectivity-for-ccna-v20-2125). Match local and remote port evidence with the drawing. |
| 2.4 | Layer 2 and Layer 3 connectivity | [Edge connectivity exercise](/ccna/network-access-vlans-spanning-tree-wireless/#check-edge-connectivity-for-ccna-v20-2125). Use scoped show output, logs, ping, source-specific ping, trace route or a supplied capture. |
| 2.5 | Rapid PVST+ roles, states and guards | [Edge connectivity exercise](/ccna/network-access-vlans-spanning-tree-wireless/#check-edge-connectivity-for-ccna-v20-2125). Verify root and secondary root, port roles and state, PortFast and the intended guard. |

### 3. IP Routing (20%)

| Objective | Topic | Lesson and evidence |
|---|---|---|
| 3.1 | Routing-table interpretation | [Routing table exercise](/ccna/ip-connectivity-routing-ospf-static-routes/#decode-an-installed-route-31-and-32). State the winning prefix and next hop. Distinguish metric and administrative distance from longest match. |
| 3.2 | IPv4 and IPv6 static routing | [Static route lab](/ccna/ip-connectivity-routing-ospf-static-routes/#test-four-static-route-types-in-both-families-33). Compare default, network, host and floating routes, then verify the affected path. |
| 3.3 | Single-area OSPFv2 and OSPFv3 | [OSPF and gateway exercises](/ccna/ip-connectivity-routing-ospf-static-routes/#add-an-ipv6-ospf-area-for-ccna-v20-3334). Configure and verify the address family, router ID, adjacency and network type. |
| 3.4 | HSRP and VRRP operational status | [OSPF and gateway exercises](/ccna/ip-connectivity-routing-ospf-static-routes/#add-an-ipv6-ospf-area-for-ccna-v20-3334). Match the virtual IP and active or backup roles to the endpoint gateway. |

### 4. Network Services and Security (20%)

| Objective | Topic | Lesson and evidence |
|---|---|---|
| 4.1 | Local users and AAA clients | [Management and IPsec exercise](/ccna/security-fundamentals-acls-vpn-layer2-security/#validate-device-management-access-for-ccna-v20-41-and-45). Compare TACACS+ or RADIUS authentication and the approved local fallback. |
| 4.2 | SFTP and SCP | [Transfer and log exercise](/ccna/ip-services-nat-dhcp-qos-snmp/#verify-secure-transfers-and-review-log-evidence-for-ccna-v20-42-and-56). Check platform support, transfer direction, authorization and the saved file. |
| 4.3 | IOS XE NAT and PAT | [NAT lab](/ccna/ip-services-nat-dhcp-qos-snmp/#lab-4-translate-and-assign-addresses). Read translations and verify permitted traffic and its return path. |
| 4.4 | DNS diagnosis | [DHCP and DNS exercise](/ccna/ip-services-nat-dhcp-qos-snmp/#trace-an-address-lease-and-a-dns-answer-for-ccna-v20-17-and-44). Compare A, AAAA, CNAME, MX, NS and PTR records with the failing lookup. |
| 4.5 | Remote-access and site-to-site IPsec | [Management and IPsec exercise](/ccna/security-fundamentals-acls-vpn-layer2-security/#validate-device-management-access-for-ccna-v20-41-and-45). Identify endpoints, permitted traffic, protocol and transport or tunnel mode. |
| 4.6 | IPv4 ACLs | [ACL lab](/ccna/security-fundamentals-acls-vpn-layer2-security/#lab-5-prove-an-acl-decision). Compare standard and extended rules, named and numbered forms, order and interface direction. |
| 4.7 | Layer 2 protections | [Access-port protections](/ccna/security-fundamentals-acls-vpn-layer2-security/#verify-two-more-access-port-protections-for-ccna-v20-47cd). Verify DHCP snooping, DAI, storm control, RA guard and port security using the related checks. |

### 5. AI and Network Operations and Management (10%)

| Objective | Topic | Lesson and evidence |
|---|---|---|
| 5.1 | Agentic AI in operations | [Network assistant exercise](/ccna/automation-programmability-apis-ansible-sdwan/#evaluate-a-network-assistant-for-ccna-v20-5153). Limit the assistant to appropriate evidence and verify each proposed action. |
| 5.2 | Generative AI prompt selection | [Network assistant exercise](/ccna/automation-programmability-apis-ansible-sdwan/#evaluate-a-network-assistant-for-ccna-v20-5153). Specify data classification, output format, persona and instructions. |
| 5.3 | Network management approaches | [Network assistant exercise](/ccna/automation-programmability-apis-ansible-sdwan/#evaluate-a-network-assistant-for-ccna-v20-5153). Choose among device, cloud, controller, automation and infrastructure-as-code approaches. |
| 5.4 | SNMP in operations | [Operational evidence exercise](/ccna/ip-services-nat-dhcp-qos-snmp/#interpret-operational-evidence-44-45-and-4749). Distinguish counter polling and notifications from syslog messages. |
| 5.5 | Ansible command execution | [Ansible read exercise](/ccna/automation-programmability-apis-ansible-sdwan/#read-ios-state-through-ansible-for-ccna-v20-55). Run read-only checks in an authorized lab and compare the results with the device. |
| 5.6 | Syslog interpretation | [Transfer and log exercise](/ccna/ip-services-nat-dhcp-qos-snmp/#verify-secure-transfers-and-review-log-evidence-for-ccna-v20-42-and-56). Identify the source, timestamp, facility, severity and message. |
