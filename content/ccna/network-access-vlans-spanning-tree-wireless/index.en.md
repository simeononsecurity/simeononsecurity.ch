---
title: "Cisco CCNA (200-301): Network Access"
date: 2025-01-01
toc: true
draft: false
description: "Build CCNA v1.1 VLANs and trunks in Packet Tracer, inspect STP and LACP, and diagnose a native VLAN mismatch with recorded before and after evidence."
lastmod: 2026-10-10
genre: ["Cisco CCNA Course", "Networking", "Switching", "VLANs", "Spanning Tree", "Wireless", "Cisco Certification", "Network Access", "EtherChannel", "IT Networking"]
tags: ["Cisco CCNA", "200-301", "VLANs", "trunking", "802.1Q", "EtherChannel", "LACP", "spanning tree", "Rapid PVST+", "PortFast", "CDP", "LLDP", "wireless", "WLC", "access points", "network access"]
cover: "/img/cover/cisco-ccna-network-access-vlan-etherchannel-wireless.webp"
coverAlt: "An illustration depicting a network topology with interconnected switches, VLAN configurations, EtherChannel connections, and wireless access points, all on a dark background."
coverCaption: "Master Network Access for the CCNA 200-301 Exam"
---

[Click Here to Return To the Cisco CCNA Course Page](/ccna-start/)

**Network Access** is **20%** of the **Cisco CCNA (200-301)** exam. This module covers VLANs, trunking, EtherChannel, spanning tree, and wireless access. *These are the configuration skills interviewers love to test on a live switch.*

This domain ties the most hands-on configuration to the exam. You build VLANs, connect switches with trunks, bundle links, and keep the topology loop-free.

The opening domain label and weight apply to **CCNA v1.1**. The separately labeled transition examples use the **v2.0** objective numbers.

## VLANs and Access Ports

A **VLAN** splits one physical switch into separate broadcast domains. You assign an access port to a single data VLAN and often a voice VLAN for IP phones.

```text
! Create a VLAN and assign an access port
Switch(config)# vlan 10
Switch(config-vlan)# name SALES
Switch(config)# interface g0/1
Switch(config-if)# switchport mode access
Switch(config-if)# switchport access vlan 10
```

The **default VLAN** is VLAN 1, and best practice moves user traffic off it. Verify your work with `show vlan brief`.

**Record the default access VLAN before changing it (v1.1 2.1.b).** In a fresh switch copy, choose an unused access port without an explicit VLAN assignment. Confirm `show interfaces g0/1 switchport` reports access VLAN 1 before using the example above on that port. After assignment, expect access VLAN 10. Compare the port membership in `show vlan brief` and restore the lab copy. [Cisco Catalyst 9300 VLAN guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-15/configuration_guide/vlan/b_1715_vlan_9300_cg/configuring_vlans.html)

## Trunking and Discovery

A **trunk** carries many VLANs between switches using **802.1Q** tagging. The **native VLAN** rides untagged, so match it on both ends.

```text
! Configure an 802.1Q trunk
Switch(config-if)# switchport mode trunk
Switch(config-if)# switchport trunk native vlan 99
```

**Layer 2 discovery protocols** map neighbors. **CDP** is Cisco-proprietary, and **LLDP** is the open standard.

| Protocol | Scope |
|----------|-------|
| **CDP** | Cisco devices only |
| **LLDP** | Vendor-neutral (IEEE 802.1AB) |

## EtherChannel

**EtherChannel** bundles links into one logical connection for more bandwidth and redundancy. **LACP** negotiates the bundle and is the standard option.

```text
! Bundle two ports with LACP
Switch(config-if-range)# channel-group 1 mode active
```

## Spanning Tree

**Rapid PVST+** prevents Layer 2 loops by blocking redundant paths. Know these roles and states:

| Term | Meaning |
|------|---------|
| **Root bridge** | Switch with the lowest bridge ID |
| **Root port** | Best path toward the root bridge |
| **Designated port** | Forwarding port on each segment |
| **PortFast** | Moves an edge port to forwarding quickly. Use only where a switch is not expected. |

Cisco v1.1 also asks you to identify four safeguards:

| Feature | Purpose | Placement check |
|---|---|---|
| Root guard | Keeps a downstream switch from becoming the root | Designated ports toward downstream switches |
| Loop guard | Reduces loop risk when expected BPDUs stop arriving | Root or alternate ports where supported |
| BPDU guard | Disables an edge port when it receives a BPDU | PortFast edge ports |
| BPDU filter | Suppresses BPDUs under configured conditions | Use only after reviewing the loop risk |

Do not apply a guard by name alone. Draw the intended root and port roles first, then verify the resulting state with `show spanning-tree`.

The switch with the lowest **bridge ID** (priority plus MAC) becomes the root. Set priority manually so the right switch wins.

## Wireless Access

**Cisco wireless architectures** often use a **WLC** to manage lightweight access points. Management access depends on the platform and policy. Cisco v1.1 includes console, SSH, HTTPS, TACACS+/RADIUS, legacy Telnet and HTTP, and cloud-managed access. Prefer encrypted administrative paths. A cloud-managed device uses a remote management service, but you still need to verify its local connectivity and the management account's scope. In a controller GUI, review the WLAN, security mode, and QoS profile before applying a change.

## Lab: Verify the Access Path

Use two lab switches and one test host. Keep the lab separate from a production network.

1. Create VLAN 10 on both switches. Assign the host-facing port to VLAN 10. Configure the interswitch link as a trunk.
2. Record `show vlan brief` and `show interfaces trunk` from both switches. The host VLAN must appear on both ends.
3. Identify the Rapid PVST+ root with `show spanning-tree`. Mark the root port and designated ports in a diagram.
4. Place BPDU guard on a host-only PortFast port in the lab. Connect a second lab switch to that port and observe the protection response. Restore the host port after documenting the event.
5. Compare local HTTPS or SSH management with any available cloud management option. Record which identity grants access and which path stops working when management connectivity is removed.

**Pass condition:** Your diagram matches the observed root and port roles. Both switches carry VLAN 10, the guarded lab port reacts to an unexpected BPDU, and your evidence identifies the tested management path. If the simulator lacks a guard or cloud feature, mark that row untested and use Cisco's [v1.1 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf) for a separate concept check.

## Lab 2: Build the VLAN Paths

Continue the [course topology](/ccna-start/). On both switches create VLAN 10 `STAFF`, VLAN 20 `GUEST`, and VLAN 99 `NATIVE`. Configure PC-A's S1 access port for VLAN 10 and PC-B's S2 access port for VLAN 20. Adapt interface names to your model.

```text
S1(config)# vlan 10
S1(config-vlan)# name STAFF
S1(config)# vlan 20
S1(config-vlan)# name GUEST
S1(config)# vlan 99
S1(config-vlan)# name NATIVE
S1(config)# interface f0/1
S1(config-if)# switchport mode access
S1(config-if)# switchport access vlan 10
S1(config)# interface range g0/1 - 2
S1(config-if-range)# switchport mode trunk
S1(config-if-range)# switchport trunk native vlan 99
S1(config-if-range)# switchport trunk allowed vlan 10,20,99
```

Repeat the three VLAN definitions on S2. On S2 set `f0/1` as access VLAN 20 and `g0/1` as a trunk with native VLAN 99 and allowed VLANs 10,20,99. S1 `g0/1` faces R1, and S1 `g0/2` faces S2. On each switch collect `show vlan brief`, `show interfaces trunk`, and `show spanning-tree vlan 10`. The access ports should appear in the chosen VLANs. Both ends of the S1-S2 trunk should name native VLAN 99. STP selects a root bridge by bridge ID; record the actual root and port roles rather than assuming S1 wins.

In a saved copy, change only S2's trunk native VLAN to 1. Record the CDP or trunk warning if your simulator shows one and compare `show interfaces trunk` on both ends. Restore VLAN 99. A native mismatch can misdirect untagged frames. Do not leave the fault in your clean project.

**Read the permitted VLANs separately.** In a supplied record, S1 and S2 both list VLANs 10 and 20 as allowed, but their native VLANs differ. Record the native mismatch. Check the forwarding state for each VLAN and the packet result before concluding that tagged traffic failed. In a separate record with matching native VLANs, S2's allowed list omits VLAN 20. Trace PC-B from S2 to its gateway through S1. VLAN 20 is missing on that path. After Lab 3 configures the gateways, PC-A's VLAN 10 path to R1 uses S1 alone.

For an optional EtherChannel extension, disconnect the original S1-S2 `g0/2` to `g0/1` link. Add two spare parallel links, configure both ends in the same trunk mode and VLAN set, then use `channel-group 1 mode active`. Verify `show etherchannel summary` shows bundled ports. If your selected switch lacks spare compatible ports, use the command output as a reading exercise and mark the configuration `not run`. A mismatch in one member's trunk settings prevents a sound bundle.

Your checkpoint is the port map, three command outputs, one injected mismatch symptom, the repair command, and the final native VLAN on both ends. Pass when PC-A stays in VLAN 10, PC-B stays in VLAN 20, the trunk agrees at both ends, and you explain the observed STP root and port roles. Wireless controller GUI configuration is exam theory in this topology because no WLC is included. Use Cisco's [CCNA v1.1 topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301-CCNA-v1.1.pdf) for that scope.

## Verify discovery, bundled links, spanning tree, and wireless deployment (2.3–2.9)

Discovery protocols such as LLDP and CDP expose neighbor identity and port data. Verify local and neighbor interfaces with the relevant show command and record whether discovery is enabled on the segment. LACP bundles links only when both sides agree on compatible mode, speed, duplex, and Layer 2 or Layer 3 settings. A routed port channel requires Layer 3 configuration on the logical interface and matching member settings.

Spanning tree uses discarding, learning, and forwarding states in common RSTP terminology. The root port is the switch's best path toward the root. Designated ports forward for their segment; alternate and backup ports provide a standby path. Verify the protocol and displayed port role instead of assuming every non-forwarding port is a fault.

Access points can operate in different modes, including local, FlexConnect, monitor, and bridge modes depending on the platform. A wireless LAN controller may centrally switch client traffic or permit local switching at the access point. On a controller, verify the WLAN-to-VLAN mapping, access-port or trunk path, controller link aggregation, security policy, and client state in the GUI. Packet Tracer does not validate every controller mode, so label unsupported checks as theory or `not run`.

### Verify discovery and routed EtherChannel

Use `show cdp neighbors detail` or `show lldp neighbors detail` to identify a neighbor and local and remote ports, using syntax supported by the device. For a routed LACP bundle, configure member links consistently, create the logical port channel, apply `no switchport` and the Layer 3 address to that logical interface, then verify `show etherchannel summary`, `show ip interface brief`, and route reachability. Record actual platform syntax and output.

## Check a phone port and its uplink (2.1–2.3)

Use a separate lab copy. Normal-range VLAN IDs run from 1 through 1005. VLAN 1 is the default, and Cisco reserves 1002 through 1005 for legacy uses. Create VLAN 30 on both switches and add 30 to the interswitch trunk's allowed list on both ends. On an unused S1 port, select access mode, set `switchport access vlan 10` and add `switchport voice vlan 30`. A compatible phone tags voice frames for VLAN 30 while the attached PC sends untagged data for VLAN 10.

Check `show interfaces f0/2 switchport` if you chose F0/2. Expect access VLAN 10 and voice VLAN 30. Verify the trunk carries both. Keep this phone exercise separate from Lab 5's one-MAC limit. After Lab 3 configures routing, test PC-A to PC-B across VLANs 10 and 20. A working trunk alone provides no routing.

On isolated Cisco lab switches, enable `cdp run` and `lldp run` globally where supported. On the interswitch ports, enable `cdp enable`, `lldp transmit` and `lldp receive`. After advertisements arrive, compare both neighbor tables. Expect S1 G0/2 to report S2 G0/1 and the reverse mapping on S2. Missing LLDP with working CDP warrants a check of LLDP transmit and receive settings at opposite ends.

## Compare a routed bundle with a standby path (2.4 and 2.5)

For a separate **Layer 3 EtherChannel**, use two multilayer switches with two spare routed-capable links. Start with a blank pair, enable IP routing and create the logical interface first. Repeat on the peer with `192.0.2.2` and matching ports. Adjust interface names for your model.

```text
ip routing
interface port-channel 1
 no switchport
 ip address 192.0.2.1 255.255.255.252
 no shutdown
 exit
interface range gigabitethernet1/0/1 - 2
 no switchport
 channel-group 1 mode active
 no shutdown
 end
```

Look for `Po1(RU)` and two `(P)` members in `show etherchannel summary` on IOS platforms using those flags. R means routed, U means in use and P means bundled. Compare with `Po1(SU)` for a Layer 2 bundle. Ping the peer address. If both sides use passive LACP, neither starts negotiation.

For a separate **Rapid PVST+** reading exercise, assume S1 has the lowest bridge ID for VLAN 10 and S2 the next lowest. S1 serves as primary root. S2 takes over as secondary if S1 disappears and no lower ID joins. On S3, a root port forwards toward S1. An alternate port discards frames until the active path fails and the alternate wins selection. A backup port offers redundancy on the same shared segment. During learning, a port records source MACs before forwarding user traffic. Compare roles per VLAN and treat a functioning bundle as one logical link.

## Trace a wireless client through the controller (2.6–2.9)

| Deployment | Traffic path |
|---|---|
| Autonomous AP | The AP holds its own configuration and bridges clients locally. |
| Local mode with central switching | The AP tunnels client traffic to the controller. An access port for AP management often suffices. The controller uplink carries the client VLANs, often over a trunk on a link aggregation group (LAG). |
| FlexConnect with local switching | The AP bridges client data at the branch. Use a trunk for separate local VLANs and match management tagging on both ends. |
| Monitor or bridge | A dedicated monitor listens for radio events without serving clients. A bridge links network segments over wireless. |

Read this fictional GUI record. The enabled guest WLAN maps to VLAN 10, uses WPA2-Personal, shows a voice-priority QoS profile and has client isolation disabled. A guest receives a staff address. **Correct the VLAN mapping** to 20 and check the forwarding path and DHCP scope. Compare the QoS profile with guest policy and the advanced peer-blocking option with the isolation requirement. Neither setting chooses the client subnet.

For management, distinguish a direct console session from remote SSH or HTTPS. Telnet and plain HTTP expose management data in transit. TACACS+ and RADIUS supply centralized identity and access decisions. They serve a different role from the transport carrying your session.

## Check edge connectivity for CCNA v2.0 (2.1–2.5)

Start with an inventory of what should connect to each port. Verify both ends of a switch-to-router or switch-to-switch link. Record whether each physical port is routed or switched, which VLANs an 802.1Q trunk carries, and whether a Layer 2 or Layer 3 LACP bundle groups the members. An SVI is the Layer 3 interface for a VLAN. Inspect the SVI and its VLAN path before treating a failed gateway check as a routing fault.

| Neighbor | What to verify at the edge |
|---|---|
| Desktop, printer or IoT appliance | Match the untagged access VLAN to the device role. Check the authorized power class when the device uses PoE. |
| Standalone or controller-based AP | Confirm power and the AP’s management VLAN. Check whether client VLANs travel on a trunk or through a tunnel to a controller. |
| VoIP phone and attached PC | Compare the voice VLAN with the untagged data VLAN. Check phone power and confirm that both VLANs cross the intended uplink. |
| Virtualized host | Compare the virtual switch VLAN configuration and allowed physical trunk VLANs. Verify bonding or LACP on both ends when used. |
| Network appliance | Determine whether its interfaces expect an untagged handoff, tagged VLANs, independent routed links or a port channel. |

**Validate the drawing.** The diagram shows S1 G0/2 connecting to S2 G0/1. Both CDP and LLDP show S2 G0/3 instead. Inspect the two endpoints and patch labels before updating the diagram. A neighbor record does not establish that the trunk permits the required VLAN. For a failed flow, compare interface and VLAN state, time-matched logs, a client ping and an extended ping sourced from the affected SVI. A trace route shows the responding Layer 3 hops. Where you have an authorized capture, record the observation point and what request or reply it contains.

**Verify PoE separately from data.** On an approved PoE-capable lab port, use `power inline auto`. Connect a compatible lab AP and compare the operational state, requested power, allocation and remaining switch budget in `show power inline`. A powered AP still needs the correct management VLAN. On a separate virtual-host port, test a trunk restricted to the required VLANs and match the virtual switch tagging. Configure an appliance port according to its documented handoff, then verify traffic from the intended VLAN. [Catalyst 9300 interface and hardware command reference](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-15/command_reference/b_1715_9300_cr/interface_and_hardware_commands.pdf)

**Verify a tagged host and an untagged appliance (v2.0 2.2.d–e).** In a separate switch copy, verify VLANs 10 and 20 are active and have reachable lab gateways. Configure a virtualized host for two LACP links with VLANs 10 and 20 tagged. On two matching spare switch ports, use `switchport mode trunk`, `switchport trunk allowed vlan 10,20` and `channel-group 5 mode active`. In `show etherchannel summary`, look for `Po5(SU)` and two members marked `(P)`. Check both VLANs in `show interfaces trunk`. For an appliance documented to use an untagged VLAN 20 link, set `switchport mode access` and `switchport access vlan 20` on a separate port. Test the intended gateway from each endpoint. [Catalyst 9300 EtherChannel guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-15/configuration_guide/lyr2/b_1715_lyr2_9300_cg/configuring_etherchannels.html)

**Rapid PVST+ check.** In an isolated switch lab, assign the intended primary and secondary roots for one VLAN and verify their bridge IDs. At a downstream switch, identify its root port and compare the designated or alternate role with the forwarding or discarding state. Apply PortFast only at intended end-device edges. Choose BPDU guard for host-facing ports, root guard where a neighbor must never become root, and loop guard for appropriate redundant switch links where loss of expected BPDUs needs protection. Compare normal state and failover with the saved topology before applying any guard to another port.

**Build and verify in a separate switch copy.** Create VLAN 130 on both lab switches. Place one host-facing port in access VLAN 130 and verify the lab trunk carries it. If you reuse the restricted allowlist above, apply `switchport trunk allowed vlan add 130` on both ends. Configure `interface vlan 130` with `ip address 192.0.2.1 255.255.255.0` on S1 and `no shutdown`. Confirm the SVI comes up with an active forwarding member port and that a test client at `192.0.2.20/24` reaches the SVI.

Use `spanning-tree mode rapid-pvst` on the isolated switches, `spanning-tree vlan 130 root primary` on S1 and `spanning-tree vlan 130 root secondary` on S2. On the host-only interface, apply `spanning-tree portfast` and `spanning-tree bpduguard enable`. On separate switch-facing ports where the approved topology requires them, choose `spanning-tree guard root` or `spanning-tree guard loop` according to the port role. Check `show spanning-tree vlan 130` for the expected root and port state. Record any missing model support. Restore the copy after the lab. [Catalyst 9300 spanning-tree guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-15/configuration_guide/lyr2/b_1715_lyr2_9300_cg/configuring_spanning_tree_protocol.html)

**Read a redundant path (both versions 2.5).** Draw a triangle between S1, S2 and S3. All three links carry VLAN 130 and have equal path cost. S1 has the lowest bridge ID and S2 has the next lowest. S3 reports `Root FWD` toward S1 and `Altn BLK` toward S2. The second link is on standby. If S1 fails and S2 becomes root, expect the surviving S3 link to show `Root FWD` after convergence. A `BKN*` entry marked `*ROOT_Inc` indicates a root inconsistency. Check the planned root and neighbor before changing any guard. [Catalyst 9300 Layer 2 command reference](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-15/command_reference/b_1715_9300_cr/layer_2_3_commands.html)

**Find the missing VLAN path (v2.0 2.1.b and 2.1.d).** Use the separate lab from above with `192.0.2.1/24` on S1's VLAN 130 switch virtual interface (SVI) and `192.0.2.20/24` on the test client. VLAN 130 is active on both lab switches, and the client uses an access port in VLAN 130 on S2. S1 has no connected access ports in VLAN 130. Its SVI is enabled, but the line protocol is down. The only trunk between S1 and S2 permits VLANs 10 and 20.

Which setting should you change first? Add VLAN 130 to the allowed list at both ends, preserving 10 and 20. With default settings in this lab, S1 needs at least one port forwarding traffic for VLAN 130 before the SVI comes up. Verify the trunk forwards VLAN 130, then confirm the SVI is up and the client reaches `192.0.2.1`.

## Next Steps

Route between your VLANs in [IP Connectivity](/ccna/ip-connectivity-routing-ospf-static-routes/), then secure access in [Security Fundamentals](/ccna/security-fundamentals-acls-vpn-layer2-security/). Review the foundations in [Network Fundamentals](/ccna/network-fundamentals-osi-tcp-ip-switching/) and return to the [Cisco CCNA Course](/ccna-start/).
