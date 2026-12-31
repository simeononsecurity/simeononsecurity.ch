---
title: "Cisco CCNA (200-301): IP Connectivity and Routing"
date: 2025-01-01
lastmod: 2026-10-10
toc: true
draft: false
description: "Configure a two-router CCNA v1.1 lab, test longest-prefix routing and OSPF neighbors, then diagnose and repair one controlled link failure."
genre: ["Cisco CCNA Course", "Networking", "Routing", "OSPF", "Static Routing", "IP Connectivity", "Cisco Certification", "Routing and Switching", "Network Architecture", "IT Networking"]
tags: ["Cisco CCNA", "200-301", "IP connectivity", "routing table", "static routing", "default route", "floating static", "OSPFv2", "neighbor adjacencies", "DR", "BDR", "router ID", "first hop redundancy", "administrative distance"]
cover: "/img/cover/cisco-ccna-routing-ip-connectivity-illustration.webp"
coverAlt: "An illustration of interconnected routers on a dark background, featuring glowing data flows in blue and green and a detailed routing table overlay with various network components."
coverCaption: "Master IP Connectivity and Routing for the CCNA 200-301 Exam"
---

[Click Here to Return To the Cisco CCNA Course Page](/ccna-start/)

**IP Connectivity** is the heaviest domain on the **Cisco CCNA (200-301)** exam at **25%**. This module covers how routers choose paths and how you configure static and OSPF routing. *Spend extra lab time here, because this domain carries the most weight.*

Routing connects separate networks. You learn to read the routing table, predict the forwarding decision, and build both static and dynamic routes.

The opening domain label and weight apply to **CCNA v1.1**. The separately labeled transition examples use the **v2.0** objective numbers.

## The Routing Table

Every line in the routing table tells you how to reach a network.

| Field | Meaning |
|-------|---------|
| **Protocol code** | How the route was learned (C, S, O, D) |
| **Prefix and mask** | The destination network |
| **Next hop** | The address to forward toward |
| **Administrative distance** | Trust level of the source |
| **Metric** | Cost within a protocol |
| **Gateway of last resort** | The default route |

```text
! View the IPv4 routing table
Router# show ip route
```

## Forwarding Decisions

When several routes could match, the router applies clear rules in order:

1. **Longest prefix match** wins first, since the most specific route is preferred.
2. **Administrative distance** breaks ties between protocols.
3. **Metric** breaks ties within the same protocol.

| Source | Administrative distance |
|--------|-------------------------|
| Connected | 0 |
| Static | 1 |
| OSPF | 110 |
| RIP | 120 |

## Static Routing

You configure **static routes** by hand for predictable paths. A **default route** sends all unknown traffic toward one next hop, and a **floating static** route backs up a dynamic route with a higher administrative distance.

```text
! IPv4 static and default routes
Router(config)# ip route 10.2.2.0 255.255.255.0 192.168.1.2
Router(config)# ip route 0.0.0.0 0.0.0.0 192.168.1.1

! IPv6 static route
Router(config)# ipv6 route 2001:db8:2::/64 2001:db8:1::2
```

## Single-Area OSPFv2

**OSPFv2** is a link-state protocol that builds neighbor adjacencies and picks paths by cost. On broadcast networks, routers elect a **DR** and **BDR** to reduce flooding. An explicitly configured router ID wins. Without one, Cisco IOS selects the highest active loopback IPv4 address, then the highest active interface IPv4 address when no loopback exists. An existing OSPF process may need a restart before a changed ID takes effect.

```text
! Enable OSPF process 1 in area 0
Router(config)# router ospf 1
Router(config-router)# router-id 1.1.1.1
Router(config-router)# network 192.168.1.0 0.0.0.255 area 0
```

Verify adjacencies with `show ip ospf neighbor`. An absent or stuck neighbor has several possible causes, including interface state, subnet, area, timers, authentication, or network type. Compare both ends before changing configuration.

## First Hop Redundancy

**First hop redundancy protocols (FHRP)** give hosts a default gateway that stays available. Two or more routers share one virtual IP, so if the active router fails, the standby takes over without changing client settings. **HSRP** is the common Cisco option.

## Lab 3: Route Between VLANs and to a Server

Continue the [course topology](/ccna-start/) after VLAN 10 and VLAN 20 trunks work. Enter the following in a disposable Packet Tracer project, adapting interface names to your model. R1 `g0/0` connects to S1's trunk. R1 `g0/1` connects to R2 `g0/0`. R2 `g0/1` connects to SRV1. Save a copy before each routing change.

```text
R1(config)# interface g0/0
R1(config-if)# no shutdown
R1(config)# interface g0/0.10
R1(config-subif)# encapsulation dot1Q 10
R1(config-subif)# ip address 10.10.10.1 255.255.255.0
R1(config)# interface g0/0.20
R1(config-subif)# encapsulation dot1Q 20
R1(config-subif)# ip address 10.10.20.1 255.255.255.0
R1(config)# interface g0/1
R1(config-if)# ip address 192.0.2.1 255.255.255.252
R1(config-if)# no shutdown
R2(config)# interface g0/0
R2(config-if)# ip address 192.0.2.2 255.255.255.252
R2(config-if)# no shutdown
R2(config)# interface g0/1
R2(config-if)# ip address 198.51.100.1 255.255.255.0
R2(config-if)# no shutdown
```

Set PC-A, PC-B, and SRV1 to the static addresses in the hub. Each should ping its gateway. A PC-A ping to SRV1 should fail until R1 learns `198.51.100.0/24` and R2 learns the return path. First practice static routes:

```text
R1(config)# ip route 198.51.100.0 255.255.255.0 192.0.2.2
R2(config)# ip route 10.10.10.0 255.255.255.0 192.0.2.1
R2(config)# ip route 10.10.20.0 255.255.255.0 192.0.2.1
```

Collect `show ip route`, `show ip interface brief`, and PC-A to SRV1 ping results. Remove those three static routes with the same commands prefixed by `no`, then enable OSPF area 0:

```text
R1(config)# router ospf 1
R1(config-router)# router-id 1.1.1.1
R1(config-router)# network 10.10.10.0 0.0.0.255 area 0
R1(config-router)# network 10.10.20.0 0.0.0.255 area 0
R1(config-router)# network 192.0.2.0 0.0.0.3 area 0
R2(config)# router ospf 1
R2(config-router)# router-id 2.2.2.2
R2(config-router)# network 192.0.2.0 0.0.0.3 area 0
R2(config-router)# network 198.51.100.0 0.0.0.255 area 0
```

`show ip ospf neighbor` should show the other router in FULL state. `show ip route ospf` on R1 should include `198.51.100.0/24`; on R2 it should include both `10.10` VLAN networks. If a command is unsupported on your simulated model, record that and use `show ip route` instead. Test PC-A and PC-B pings to SRV1.

For a controlled fault, shut R1 `g0/1`. Neighbor and remote route should disappear after convergence. Restore `no shutdown` and capture the return to FULL. Before changing anything else, compare local interface state, peer address and mask, OSPF area, and timers. Do not diagnose a mismatch only from an empty neighbor table.

On paper, choose between `198.51.100.0/24` and `198.51.100.10/32` for destination `198.51.100.10`. The `/32` wins by longest prefix. For equal prefixes from different protocols, compare administrative distance, then a protocol's metric as appropriate.

Your checkpoint is a port and address map, static-route output, OSPF neighbor and route output, successful end-to-end ping, fault symptom, repair, and final state. Pass when you explain both the forward and return paths and distinguish a router-ID choice from an adjacency failure. [Cisco's OSPF configuration guide](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_ospf/configuration/15-mt/iro-15-mt-book/iro-cfg.html) supports the ID selection order. Match exam scope to the [CCNA v1.1 topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf).

## Separate OSPF router identity from election preference (objective 3.4)

On a broadcast multiaccess network, OSPF elects a designated router using interface priority first, then router ID to break a tie. A priority of zero excludes an interface from the election. On a point-to-point link, there is no DR/BDR election. The router ID identifies the OSPF process and is not chosen by the interface priority. Verify the network type, current DR/BDR, interface priority, and neighbor state.

A host route identifies one IPv4 address with a `/32` prefix or one IPv6 address with a `/128` prefix. When multiple routes match a destination, the router selects the most specific matching prefix before comparing route preference among equal prefixes. Check the installed route and next hop rather than assuming a broader network route carries the traffic.

## Decode an installed route (3.1 and 3.2)

Read this illustrative entry on R1 after convergence.

```text
O 198.51.100.0/24 [110/2] via 192.0.2.2, 00:01:10, GigabitEthernet0/1
```

**O** identifies OSPF. The prefix covers a network with mask `255.255.255.0`. The brackets give administrative distance 110 and OSPF cost 2. R1 forwards toward `192.0.2.2` through G0/1. Compare costs 2 and 8 for otherwise equivalent intra-area OSPF paths. Cost 2 wins.

Separate **route installation** from **packet forwarding**. For the same prefix, the router prefers an eligible static route at distance 1 over OSPF at 110. For each packet, the router uses the longest installed match. A default route with distance 1 loses to the OSPF /24 for SRV1. If no specific route matches, look for the gateway of last resort. Without a matching route or default, the router drops the packet.

## Test four static route types in both families (3.3)

Use two blank lab routers with G0/0 and G0/1 connected in parallel as **separate routed links**. Enable `ipv6 unicast-routing` globally on both. Assign the addresses below and enable both physical interfaces. Use the same prefix length at both ends.

| Interface | R1 | R2 |
|---|---|---|
| G0/0, primary | `192.0.2.1/30`, `2001:db8:1::1/64` | `192.0.2.2/30`, `2001:db8:1::2/64` |
| G0/1, backup | `192.0.2.5/30`, `2001:db8:2::1/64` | `192.0.2.6/30`, `2001:db8:2::2/64` |
| Loopback0 | Leave unused | `198.51.100.10/24`, `2001:db8:3::10/64` |

Before adding routes, ping each directly attached peer from R1. Then add these pairs in order on R1. After each pair, inspect `show ip route` and `show ipv6 route`. Ping both R2 loopback addresses from R1 using the outgoing interface's address as source.

```text
ip route 0.0.0.0 0.0.0.0 192.0.2.2
ipv6 route ::/0 2001:db8:1::2
ip route 198.51.100.0 255.255.255.0 192.0.2.2
ipv6 route 2001:db8:3::/64 2001:db8:1::2
ip route 198.51.100.10 255.255.255.255 192.0.2.2
ipv6 route 2001:db8:3::10/128 2001:db8:1::2
ip route 198.51.100.0 255.255.255.0 192.0.2.6 200
ipv6 route 2001:db8:3::/64 2001:db8:2::2 200
```

1. Expect the **default**, then the **network**, then the **host** route to provide the longest match. Record the winning prefix each time.
2. The **floating network routes** have distance 200. Check the configuration for both while the primary network routes still win. Remove the host and default pairs with their exact `no` forms to isolate network failover.
3. Shut R1 G0/0 in this copy. Expect the /24 and /64 to move to G0/1 via `192.0.2.6` and `2001:db8:2::2`. Repeat both pings. Restore G0/0 with `no shutdown` and verify the primary next hops return. Both paths end on R2, so this test covers a link failure only.

### Check route predictions without a router

Save the worksheet as `route-worksheet.py` and run `python3 route-worksheet.py` to check the eight supplied static routes. Predict the winning prefix and next hop for each loopback first. The model picks the lowest distance among reachable routes to the same prefix, then uses the longest installed match. `backup` uses the G0/1 next hops above. The link state is supplied to the worksheet.

```python
from ipaddress import ip_address, ip_network

routes = (
    ("default", "0.0.0.0/0", "192.0.2.2", 1),
    ("default", "::/0", "2001:db8:1::2", 1),
    ("network", "198.51.100.0/24", "192.0.2.2", 1),
    ("network", "2001:db8:3::/64", "2001:db8:1::2", 1),
    ("host", "198.51.100.10/32", "192.0.2.2", 1),
    ("host", "2001:db8:3::10/128", "2001:db8:1::2", 1),
    ("backup", "198.51.100.0/24", "192.0.2.6", 200),
    ("backup", "2001:db8:3::/64", "2001:db8:2::2", 200),
)


def lookup(destination, enabled, primary_up):
    installed = {}
    for role, prefix, next_hop, distance in routes:
        if role not in enabled or (role != "backup" and not primary_up):
            continue
        network = ip_network(prefix)
        if network not in installed or distance < installed[network][1]:
            installed[network] = (next_hop, distance)
    address = ip_address(destination)
    matches = [network for network in installed if address in network]
    if not matches:
        return "no match"
    best = max(matches, key=lambda network: network.prefixlen)
    return f"{best} via {installed[best][0]}"


stages = (
    ("defaults", {"default"}, True),
    ("networks", {"default", "network"}, True),
    ("hosts", {"default", "network", "host"}, True),
    ("before failover", {"network", "backup"}, True),
    ("after failover", {"network", "backup"}, False),
    ("restored", {"network", "backup"}, True),
)
for stage, enabled, primary_up in stages:
    print(stage)
    for destination in ("198.51.100.10", "2001:db8:3::10"):
        print(" ", lookup(destination, enabled, primary_up))
for destination in ("203.0.113.10", "2001:db8:40::10"):
    print(destination, lookup(destination, {"network", "backup"}, True))
```

**Expected result.** The prefix lengths for IPv4 and IPv6 progress through `/0` and `/0`, `/24` and `/64`, then `/32` and `/128`. After removing the host and default routes, the `/24` and `/64` win again. The backup next hops appear only in the failover stage. The primary next hops return when restored. Both outside addresses print `no match`. Record the selected paths as worksheet evidence. Use the router exercise for interface, neighbor and packet results.

## Compare OSPF network types (3.4)

Return to the saved Lab 3 topology. Record `show ip ospf interface g0/1` on R1 and the equivalent for R2 G0/0. On broadcast Ethernet, identify the elected DR and BDR. A higher-priority router arriving after the election does not displace a healthy DR.

**Predict the next election (v1.1 3.4.c).** In a shared broadcast lab, R1 is the designated router and R2 its backup. R3 joins with a higher priority and reaches both. R1 and R2 keep their roles. If R1 leaves, R2 becomes DR and R3 becomes BDR when it is the only remaining eligible backup candidate. Priority zero makes a router ineligible for either role. Compare the reported roles before and after the change. [OSPFv2 election rules](https://www.rfc-editor.org/rfc/rfc2328#section-9.4)

In a copy, apply `ip ospf network point-to-point` at both ends of this two-router link. After convergence, expect a FULL adjacency without DR or BDR roles. Compare network type, router IDs and the remote prefixes with the broadcast baseline. Restore the saved copy before Lab 4.

## Add an IPv6 OSPF area for CCNA v2.0 (3.3–3.4)

Keep the IPv4 OSPFv2 lab above. In a separate two-router IOS XE copy, connect the routers through `2001:db8:12::/64` and give each router a unique OSPF router ID. Use `2001:db8:12::1/64` on R1 and `2001:db8:12::2/64` on R2. The router ID uses dotted-decimal notation even in the IPv6 address family. Use the interface names supported by your image. [Cisco IOS XE OSPFv3 address families](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ip-routing/b-ip-routing/m_ip6-route-ospfv3-add-fam-xe.html)

This is the R1 example. On R2, use router ID `192.0.2.2`, the peer address above, and enable the same area on the transit interface. Add an R2 loopback with `2001:db8:30::2/128` and include it in area 0 using the same interface-level OSPFv3 command.

```text
ipv6 unicast-routing
router ospfv3 10
 router-id 192.0.2.1
 address-family ipv6 unicast
 exit-address-family
 exit
interface GigabitEthernet0/0
 ipv6 address 2001:db8:12::1/64
 ospfv3 10 area 0 ipv6
 no shutdown
 end
```

Check the OSPFv3 neighbor for FULL state and the IPv6 routing table for R2’s loopback. Ping the loopback from R1 and record the outgoing interface. If the neighbor fails, compare address family, area, link state, network type and the two router IDs. On the broadcast link, identify the DR and BDR. In a separate copy, apply `ospfv3 network point-to-point` at both ends of the transit link. Use `show ospfv3 interface` to confirm the type and check the neighbor reaches FULL without a DR or BDR election. [Cisco OSPFv3 network command](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/ipv6/command/ipv6-cr-book/ipv6-m1.html) An image without OSPFv3 support leaves the configuration and traffic tests unrun.

**Interpret a redundant gateway.** HSRP reports an active and standby router. VRRP reports the active router and backup routers, with some device output calling the active router the master. On both, compare the virtual IP, the role on each device and the endpoint’s configured default gateway. A failover reading needs two observations, before and after the role changes. A healthy election alone leaves upstream routing and end-to-end connectivity unverified.

**Troubleshoot the selected route (v1.1 3.2–3.3, v2.0 3.2).** Both links are up. The routing table on R1 shows a primary IPv6 `/64` through G0/0 and an unexpected `/128` through G0/1 at distance 200. Only the server address follows G0/1. The installed `/128` is the longest match for the server. Its administrative distance applies to competition between routes to the same prefix. Compare both prefixes and next hops before testing link failover. [Cisco route selection guide](https://www.cisco.com/c/en/us/support/docs/ip/enhanced-interior-gateway-routing-protocol-eigrp/8651-21.html)

**Read a gateway handoff (v2.0 3.4).** Use a separate `192.0.2.0/24` LAN with client `192.0.2.20`. The redundant group uses virtual address `192.0.2.1`. R1 at `192.0.2.2` was active. R2 at `192.0.2.3` now holds the active role. The client still uses `192.0.2.2` as its default gateway. Set the client to the approved virtual address in the exercise and test its connection to the remote service after failover. Record the client gateway, group role and service result as separate checks.

## Next Steps

Add network services in [IP Services](/ccna/ip-services-nat-dhcp-qos-snmp/) and protect your routers in [Security Fundamentals](/ccna/security-fundamentals-acls-vpn-layer2-security/). Review the switching base in [Network Access](/ccna/network-access-vlans-spanning-tree-wireless/) and return to the [Cisco CCNA Course](/ccna-start/).
