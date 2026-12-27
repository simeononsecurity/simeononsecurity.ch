---
title: "Network Segmentation for Small Offices: VLANs, Guest Wi-Fi and the Cabling Behind Them"
date: 2026-12-27
lastmod: 2026-12-27
toc: true
draft: false
description: "Separate staff, guests, and network management with VLANs, clear cabling plans, and Wi-Fi isolation tests."
genre: ["Network Security", "Networking", "Small Business"]
tags: ["network segmentation", "VLANs", "guest Wi-Fi", "structured cabling", "managed switches", "small office networking"]
cover: "/img/cover/network-segmentation-small-offices.webp"
coverAlt: "An Ethernet switch, a wireless access point, and three colored patch leads on a dark workbench."
coverCaption: ""
---

Put **staff devices, guest Wi-Fi, and network management** on separate networks. Carry those networks across the links they need, then use firewall rules to control traffic between them. Start with one access point and one test jack before moving a room full of devices.

The example assumes a **VLAN-aware firewall, managed switch, and access point (AP)** with per-network Wi-Fi mapping. Match the options in this guide to your equipment. A router with built-in guest Wi-Fi is a smaller change if visitors only need wireless internet and the isolation tests below pass.

## Plan three networks

A **virtual local area network (VLAN)** separates Ethernet traffic into its own local network. In this example, each VLAN has a distinct subnet and a gateway on the firewall. The firewall controls routed traffic between networks. See [subnets and VLAN design](/articles/networking-basics-what-are-subnets-and-vlans/).

| Network | Devices | Intended access |
|---|---|---|
| **Staff / VLAN 10** | Managed workstations and office Wi-Fi | Internet and approved work services |
| **Guest / VLAN 20** | Visitor and personal devices | Internet and the addressing and name-resolution services required to get online |
| **Management / VLAN 30** | Network management interfaces and approved admin workstations | Management access from named admin devices |

Pick **non-overlapping subnets**. Check other sites and VPN routes for overlaps before assigning addresses. Give each IPv4 client segment its own Dynamic Host Configuration Protocol (DHCP) scope. Configure IPv6 prefixes and router advertisements separately where you use IPv6.

Keep the **firewall in the routing path**. If the switch also supports routing, leave these VLAN gateways on the firewall unless the switch enforces an equivalent policy. Restrict the firewall, switch, and AP admin interfaces to approved management sources. Use device-side access rules where supported because traffic within a VLAN never reaches the routing firewall.

## Map the cables and switch ports

Trace each **wall jack and AP cable** back to its patch-panel position and switch port. Record the outlet label, room, device, switch port, VLAN role, and PoE need. The patch panel continues the cable run. The switch assigns the traffic to VLANs.

| Link | Example switch configuration |
|---|---|
| **Firewall to switch** | Carry VLANs 10, 20, and 30 as tagged traffic. Drop untagged traffic if both ends support a tagged-only link. Otherwise configure a matching unused native VLAN with no clients or routed interface. |
| **Switch to AP** | Tag VLANs 10 and 20 for the staff and guest Wi-Fi names. Match the AP management setting for VLAN 30, whether the AP uses tagged management or the untagged native VLAN. |
| **Switch to staff jack** | Untagged access port in VLAN 10. Assign incoming untagged frames to VLAN 10. |
| **Switch to admin jack** | Untagged access port in VLAN 30. Put the jack where only authorized staff have physical access. |

An **access port** serves a single VLAN for ordinary endpoints. A **trunk** carries multiple VLANs, typically with IEEE 802.1Q tags. Use a matching **native VLAN** on both ends when the trunk carries untagged traffic. Allow only the VLANs the link needs and disable unused wall-jack ports. See [Cisco's VLAN trunking guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-vlan-trunks.html).

Confirm the AP's **management VLAN** before changing its switch port. Some access points use the native network for management until you configure a tagged management network. Preserve a working admin connection while making the change. See [Ubiquiti's switch-port examples](https://help.ui.com/hc/en-us/articles/26136855808919-Switch-Port-VLAN-Assignment-Trunk-Access-Ports).

### Verify the physical run

Use the **same Ethernet cabling** for access and trunk links. For a new office installation, specify Category 6 copper cabling and matching termination hardware unless the required speed or distance calls for a different design. For a conventional 100-meter structured copper channel, budget up to 90 meters for the permanent link and include patch cords in the channel length. Verify the limits for your installed equipment and cable design. See [Fluke Networks' link length guidance](https://www.flukenetworks.com/knowledge-base/dsx-cableanalyzer-series/length-measurements-dsx-5000-cableanalyzer).

Match the AP's **Power over Ethernet (PoE)** standard and power requirement to each switch port. Sum the demand from all powered devices and compare the total with the switch's available budget. Check both values before adding an AP. See [Cisco's AP power requirements reference](https://www.cisco.com/c/en/us/support/docs/wireless/catalyst-9100-access-points/215467-cisco-access-point-power-requirements-qu.html).

Use a **wire map test** to check termination. Use a qualification test for an existing run's ability to carry the required Ethernet speed, or request certification reports for a new installation where category compliance matters. See [Fluke Networks' cable test guide](https://www.flukenetworks.com/knowledge-base/cableiq/verification-qualification-and-certification).

## Configure guest Wi-Fi and firewall rules

Map the staff **Wi-Fi network name (SSID)** to VLAN 10 and the guest SSID to VLAN 20. Use separate credentials and enable guest client isolation. Gateway rules govern routed traffic. Same-network peer traffic needs isolation at the AP or switch. Test guests on the same AP and on different APs because isolation features differ. See [Ubiquiti's network and client isolation guide](https://help.ui.com/hc/en-us/articles/18965560820247-Implementing-Network-and-Client-Isolation-in-UniFi).

| From | Permit | Deny |
|---|---|---|
| **Guest** | Required DHCP and DNS, and approved internet traffic | Staff, management, other internal networks, and router administration |
| **Staff** | Normal work services and internet | Management interfaces and other inter-network traffic without an approved rule |
| **Admin devices** | Named management destinations and required services | Unneeded access between networks |

Set a **default deny** for new connections between these networks. Add narrow allow rules above the deny where your firewall uses first-match ordering. Treat access to the firewall itself separately from traffic forwarded through the firewall. Restrict guest access to local DNS and address services as needed.

Apply the **same boundaries to IPv6** if you route IPv6. Retain the local control traffic your IPv6 network needs, including neighbor discovery and router advertisements. If the equipment cannot enforce guest IPv6 routing policy, leave guest IPv6 routing disabled until you have a verified policy. Keep peer isolation enabled either way.

## Test one area before expanding

1. **Prepare recovery.** Export the firewall, switch, and AP configurations. Keep a working management connection, note each changed port's old settings, and schedule a short maintenance window.
2. **Check addressing.** Connect a staff device to the test jack, then connect a visitor device to guest Wi-Fi. Each should receive an address, gateway, and DNS settings for its own network. If the guest device gets staff addressing, stop and check SSID mapping and native VLAN settings.
3. **Prove allowed access.** Open a public website from the guest network and a normal work service from the staff network. From the approved admin device, open the management interfaces.
4. **Prove blocked access.** From a guest device, try a known internal service and a management interface using their normal clients. Keep the tests to systems you own. Check firewall logs for a deny and confirm two guest test devices cannot reach each other as intended. Repeat across APs and over IPv6 where enabled.
5. **Record and expand.** Save the verified port map and allowed traffic list. Move one room or AP at a time. If the pilot breaks staff access, restore the changed settings from the working management connection. If guest isolation fails, disable the pilot guest SSID until the tests pass.

When a test fails, start with the **physical link and DHCP lease**. If the AP lacks power or a link, check the patch lead, permanent link, and PoE status. A working AP with a failed guest lease points to the SSID mapping, tagged path, or DHCP setup. Correct addressing with unexpected internal access points to routing or firewall policy.
