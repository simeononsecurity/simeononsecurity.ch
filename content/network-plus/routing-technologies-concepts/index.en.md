---
title: "CompTIA Network+ N10-009: Routing Decisions, Failover, and QoS"
date: 2023-07-07
lastmod: 2027-01-01
toc: true
draft: false
description: "Compare route preference, longest-prefix forwarding and gateway failover for N10-009. Verify OSPF and forwarding in a lab. Inspect QoS queues."
genre: ["CompTIA Network+", "N10-009", "Networking", "Certification Course"]
tags: ["CompTIA Network+", "N10-009", "Routing", "network lab", "network troubleshooting", "exam prep"]
cover: "/img/cover/An_illustration_of_interconnected_network_devi.webp"
coverAlt: "An illustration of interconnected network devices with data flowing between them."
coverCaption: "Navigating the Digital Highway: Optimizing Network Routing for Peak Performance"
---

[Click Here to Return To the Network Plus Course Page](/network-plus-start)

## Introduction

In today's interconnected world, efficient network routing is essential for smooth data transmission and communication. Routing technologies and concepts play a crucial role in directing network traffic and optimizing network performance. This article explores various routing protocols, such as RIP, OSPF, EIGRP, and BGP, along with link state, distance vector, and hybrid routing protocols. We will also delve into the configuration and usage of static routing and default routes. Additionally, we will compare and contrast different devices and their placement on the network.

{{< youtube id="YRzr56cwgCg" >}}

## Dynamic Routing Protocols

Dynamic routing protocols are designed to automate the process of exchanging routing information between routers. They adapt to network changes, such as topology modifications or link failures, by dynamically updating routing tables. Let's take a closer look at some commonly used dynamic routing protocols:

### Routing Information Protocol (RIP) {#routing-internet-protocol-rip}

The Routing Information Protocol (RIP) uses a distance-vector algorithm with hop count as its default metric. A metric of 16 means unreachable, so RIP fits small networks. RIPv2 carries IPv4 routes. RIPng is the separate IPv6 protocol. [RIPv2 specification](https://www.rfc-editor.org/rfc/rfc2453) · [RIPng specification](https://www.rfc-editor.org/rfc/rfc2080)

### Open Shortest Path First (OSPF)

Open Shortest Path First (OSPF) is a link state routing protocol that calculates shortest paths with Dijkstra's algorithm. Administrators assign an output cost to each interface. OSPF adds interface costs along a path and prefers the lowest total cost. Some devices derive a default cost from interface bandwidth, but OSPF does not combine bandwidth, delay, and reliability into one standard metric. Check the device's reference bandwidth and configured costs before comparing routes. See [RFC 2328, section 16](https://www.rfc-editor.org/rfc/rfc2328#section-16).

### Enhanced Interior Gateway Routing Protocol (EIGRP)

Cisco developed Enhanced Interior Gateway Routing Protocol (EIGRP), an advanced distance-vector protocol. Some study materials call it hybrid. EIGRP uses the Diffusing Update Algorithm (DUAL) to calculate routes and supports unequal-cost load balancing and route summarization.

### Border Gateway Protocol (BGP)

Border Gateway Protocol (BGP) is an exterior gateway protocol used for routing between autonomous systems (ASes) in the Internet. BGP is highly scalable and allows autonomous systems to exchange routing information. It uses path attributes and policies to make routing decisions based on factors like network policies, path length, and AS path.

## Link State, Distance Vector, and Hybrid Routing Protocols

Routing protocols can be categorized into link state, distance vector, and hybrid based on their operation and the information they use to determine routes.

### Link State Routing Protocols

Link-state protocols exchange link information. Within an OSPF area, routers build a synchronized link-state database for that area and compute paths from the link costs. Area border routers advertise reachable prefixes between areas.

### Distance Vector Routing Protocols

Distance vector routing protocols, such as RIP, use a simple metric (like hop count) and exchange routing information with neighboring routers. Routers periodically advertise their routing tables to neighboring routers, allowing them to build a picture of the network. Distance vector protocols have limited knowledge of the overall network and can be prone to routing loops.

### Hybrid Routing Protocols

Some training materials call EIGRP hybrid. Its topology table records destinations and paths reported by neighbors. DUAL evaluates those paths and identifies usable alternatives. This table is different from the area link-state database used by OSPF.

## Static Routing and Default Routes

Static routing involves manually configuring the routing table on routers, specifying the paths to reach specific networks. It is typically used in scenarios where network topology changes are minimal or predictable. Static routes are easy to configure and can be useful for small networks or specific network segments.

A default route, also known as the gateway of last resort, is used when no explicit route exists for a destination network. It acts as a catch-all route and is configured on routers to direct traffic to a default gateway when the router has no knowledge of the destination network.

## Administrative Distance, Exterior vs. Interior, and Time to Live

{{< youtube id="HR59xk4umWY" >}}

### Administrative Distance

Administrative distance (AD) ranks sources offering usable routes for the same prefix. On Cisco IOS, the default is 110 for OSPF and 120 for RIP, so the OSPF candidate for an identical prefix is preferred. AD is local and configurable. Compare protocol metrics within that protocol. [Cisco administrative distance reference](https://www.cisco.com/c/en/us/support/docs/ip/border-gateway-protocol-bgp/15986-admin-distance.html)

### Exterior vs. Interior Routing

Exterior routing protocols, like BGP, are used to exchange routing information between autonomous systems (ASes). They handle routing between different organizations and service providers. On the other hand, interior routing protocols, such as RIP, OSPF, and EIGRP, are used for routing within an autonomous system.

### Time to Live (TTL)

IPv4 Time to Live (TTL) bounds how long a packet can remain in transit. Each IPv4 router that forwards a packet decrements TTL by at least one. IPv6 uses the Hop Limit field, decremented by one per forwarding node. Packets that reach zero are discarded, which limits the effect of routing loops. [IPv4 forwarding requirements](https://www.rfc-editor.org/rfc/rfc1812#section-5.2.4.3) · [IPv6 header specification](https://www.rfc-editor.org/rfc/rfc8200#section-3)

Routing selects the path. QoS policies classify, mark, police, shape or schedule traffic. Processing order depends on the device and policy. Study shaping, policing, marking, and queues in [QoS and Bandwidth](/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/#shape-or-police-a-traffic-burst).

## Bandwidth Management

### Traffic Shaping

Shaping delays packets above a configured rate in a finite queue. A full queue drops new packets. Record the traffic direction and approved link rate before evaluating the setting.

### Quality of Service (QoS)

A QoS policy classifies traffic and schedules its queues when they compete for capacity. Set bounds so other traffic classes still make progress.

### Verify delay in the outbound queue {#verify-egress-queue-delay}

During a branch backup, call delay rises and the outbound queue fills. The routing records show the same next hop before and during the backup.

Compare delay and packet loss by traffic class across both intervals. Test the policy for prioritizing approved voice traffic in the lab while the backup is still running. Record call delay, backup throughput, queue drops, and the next hop.

## Device Comparison and Placement

Different devices play specific roles in a network and have varying features that make them suitable for particular tasks. Let's compare and contrast some common network devices and discuss their appropriate placement:

- **Routers**: Routers are responsible for directing traffic between different networks. They operate at the network layer (Layer 3) and use routing protocols to determine the best path for data transmission.

- **Switches**: Switches operate at the data link layer (Layer 2) and facilitate communication between devices within a local area network (LAN). They use MAC addresses to forward data packets to the intended recipient.

- **Firewalls**: Firewalls protect networks from unauthorized access and malicious traffic. They enforce security policies by inspecting network traffic and allowing or blocking specific connections based on predefined rules.

- **Load Balancers**: Load balancers distribute incoming network traffic across multiple servers to optimize resource utilization, improve performance, and ensure high availability.

- **Access Points**: Access points (APs) provide wireless connectivity to devices within a network. They enable wireless communication by transmitting and receiving data between wireless devices and the wired network.

The placement of these devices depends on the network architecture and requirements. **Routers** are typically placed at the network perimeter to handle traffic between networks. **Switches** are deployed within LANs to connect devices and facilitate local communication. **Firewalls** are positioned between networks to protect against external threats. **Load balancers** are placed in front of web servers to distribute traffic efficiently. **Access points** are strategically placed to provide wireless coverage in desired areas.

______

## Conclusion

Understanding **routing technologies and concepts** is crucial for network administrators and IT professionals. **Dynamic routing protocols** like **RIP, OSPF, EIGRP, and BGP** automate the process of exchanging routing information and adapt to network changes. **Link state, distance vector, and hybrid routing protocols** offer different approaches to determine optimal routes. **Static routing and default routes** provide manual control over routing decisions. **Bandwidth management** techniques like **traffic shaping and QoS** ensure efficient network utilization. Comparing and placing network devices appropriately enhances network performance and security.

By mastering **routing technologies and concepts**, network administrators can build **robust and efficient networks** that meet the demands of modern connectivity.

## Exam objective expansion: route selection and gateway redundancy

Route installation and packet forwarding are separate decisions. A routing protocol applies its own metric and policy to select candidates for a prefix. To install a route, the router compares the usable candidates for that exact prefix using source preference or administrative distance. To forward a packet, it uses the longest match among installed routes in the forwarding information base (FIB). The default route applies if there is no more specific match.

N10-009 specifically names BGP, EIGRP, and OSPF as dynamic routing examples. EIGRP is commonly described as an advanced distance-vector protocol. Some study materials call it hybrid, but it does not build the same full topology map as OSPF. RIP and RIPng are useful comparison examples, but they are not named in the current objective list. RIP version 2 carries IPv4 routes. RIPng is the separate IPv6 version.

Network address translation (NAT) changes address information as traffic crosses a boundary. Port address translation (PAT) also uses transport ports so multiple inside hosts share an outside address. A first-hop redundancy protocol (FHRP) lets multiple gateways present a virtual IP address (VIP) to clients. Subinterfaces let one physical router interface handle multiple tagged logical networks. In the shared lab, record which device performs each function, the direction of translation, the client gateway, and how traffic behaves after one gateway fails. The one-router Packet Tracer baseline does not demonstrate gateway failover, so use the supplied evidence route for that part.

Use the [official N10-009 objectives](https://comptiacdn.azureedge.net/webcontent/docs/default-source/exam-objectives/comptia-network-n10-009-exam-objectives-%284-0%29-%281%29.pdf?sfvrsn=f31cc6c4_4) to distinguish required routing topics from useful background examples.
- [current N10-009 objectives, version 6.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)

______


### Read the forwarding and failover records (objective 2.1)

A router has an installed default route and an installed `192.0.2.0/24` route. A packet for `192.0.2.40` follows the /24 because **prefix length** determines the best match among installed routes. Administrative distance helps select between sources offering the same prefix when the router builds its routing table. A lower distance on the default route does not override the /24.

**Translation check.** Two inside clients contact the same remote service from identical source port numbers. In a PAT record, both use the same outside address with distinct translated source ports. The return mappings send each reply to the correct client. A one-to-one static NAT mapping instead dedicates a translated address to one inside address. The baseline has no separate outside service beyond R2, so use these records as a paper exercise.

Use this fictional **FHRP** record for the checkpoint. The two gateways exist only in this paper exercise.

| Observation | Before maintenance | During maintenance |
|---|---|---|
| Gateway A | Active | Offline |
| Gateway B | Standby | Active |
| Client gateway | Shared VIP | Same VIP |
| Client request to a remote service | Success | Timeout |

**Decision.** The role changed as expected. Service recovery still failed. Check Gateway B’s upstream route and the return path before declaring success. Keep the VIP on the client and repeat the service request after repair.

### Decide which route is installed and which forwards (objective 2.1)

Use these supplied records for a router using Cisco defaults. For `192.0.2.0/24`, OSPF offers cost 30 with AD 110, and RIP offers two hops with AD 120. Both next hops are reachable. The routing table installs the OSPF route because both sources offer the same prefix and 110 is lower than 120. The RIP hop count and OSPF cost measure different things.

A static default route selected with AD 1 is also installed. Traffic to `192.0.2.40` still takes the installed /24. Traffic to `203.0.113.7` uses the default in this example. If the OSPF route disappears while the RIP candidate stays valid, the router installs the RIP /24 and traffic to `192.0.2.40` still matches that prefix. Record the chosen prefix, route source, next hop and a service test after the change. Route selection alone does not establish that the service responds.

## Next Steps

Continue with [Bandwidth Management and QoS](/network-plus/bandwidth-management-qos-networkplus-certification-exam-guide/) and return to the [Network+ course](/network-plus-start/).

## Progressive Lab Checkpoint 06: Routing

This checkpoint extends the [shared course topology](/network-plus-start/#progressive-n10-009-lab). Work inside an isolated simulator copy. Save `06-before` before changing state.

**Build and verify:** Create one topic-specific diagram, configuration, capture, log, ticket, or test record covering longest-prefix match, route source, metrics, static and default routes, OSPF cost, NAT, PAT, FHRP, VIPs, and subinterfaces. Tie every choice to R1, R2, SW1, SW2, AP1, SRV1, or an endpoint in the shared topology. Record expected and observed results.

### Fault injection and recovery

Add a more specific route to a wrong next hop. Record route and trace evidence, then remove it.

### Deliverable and pass gate

Submit **`06-routing-technologies-concepts.md`** with purpose, affected nodes, risk, rollback, before evidence, fault evidence, recovery evidence, and cleanup statement.

**Pass:** The artifact covers each named topic, supports the diagnosis with evidence, restores required service, and proves cleanup.

[Previous checkpoint](/network-plus/network-services-connectivity-options-architecture/) | [Next checkpoint](/network-plus/ethernet-switching-vlans-port-configurations-security/)

### Reproducible route and filled sample

Use the hub subinterfaces and routes. Add OSPF with `router ospf 1`, `network 10.10.0.0 0.0.255.255 area 0`, and `network 10.255.0.0 0.0.0.3 area 0` on R1. Add `network 10.255.0.0 0.0.0.3 area 0` and `network 198.51.100.1 0.0.0.0 area 0` on R2. Verify with `show ip ospf neighbor` and `show ip route ospf`. Expected neighbor state is `FULL`. R1 should learn `198.51.100.1/32` through OSPF. Use `show ip route <destination>` for longest-prefix tests. Add NAT/PAT only on R2 after defining inside and outside interfaces. Treat FHRP as supplied transcript evidence because the baseline has one campus gateway.

### Primary reference

- [current N10-009 objectives, version 6.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/35a7403ab73211ef9dcda6f347fbf652)
