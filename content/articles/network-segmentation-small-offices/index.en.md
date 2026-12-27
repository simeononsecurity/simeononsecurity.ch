---
title: "Network Segmentation for Small Offices: VLANs, Guest Wi-Fi and the Cabling Behind Them"
date: 2026-12-27
lastmod: 2026-12-27
toc: true
draft: false
description: "Plan seven branch VLANs, map cabling and guest Wi-Fi, and verify shared services and routed access to headquarters."
genre: ["Network Security", "Networking", "Small Business"]
tags: ["network segmentation", "VLANs", "guest Wi-Fi", "structured cabling", "managed switches", "small office networking"]
cover: "/img/cover/network-segmentation-small-offices.webp"
coverAlt: "An Ethernet switch, a wireless access point, and three colored patch leads on a dark workbench."
coverCaption: ""
---

A 35-person commercial branch takes orders through a corporate application, prints shipping labels in the warehouse, and receives calls on desk phones. A visitor asks for Wi-Fi at reception. **How do you give the visitor internet access and keep the phones, cameras, printers, and network controls available only to the people and services who need them?**

Build seven network zones around the branch’s actual work. Route traffic between zones through a firewall, permit named service paths, and give guest Wi-Fi local internet access. Start at reception with staff, guest, and management networks. Expand once the receptionist prints a slip, the administrator retains access, and guest isolation passes.

The fictional branch has two access closets and a routed virtual private network (VPN) to headquarters. Follow its outlet records, rule examples, and acceptance checks to build a change sheet for your own branch. Device names, capacities, test entries, and times below illustrate the plan.

## Choose a zone for each branch service

A **virtual local area network (VLAN)** separates Ethernet traffic into its own local network. Give each zone a distinct subnet and a gateway on the branch firewall. The firewall controls routed traffic between networks. See [subnets and VLAN design](/articles/networking-basics-what-are-subnets-and-vlans/).

{{< figure open="Open full-size diagram (new tab)" src="branch-segmentation-zones.webp" alt="Seven branch VLANs separate staff, guests, management, voice, printers, facilities, and local services around a routed firewall boundary." caption="Fictional branch design. Each traffic rule starts with a device role and a required destination." >}}

| VLAN and role | Branch occupants | Required work |
|---|---|---|
| 10 Staff | Managed laptops and desk PCs | Orders at headquarters, local print queue, approved internet |
| 20 Guest | Visitor and personal devices | Local address and name services, public internet |
| 30 Management | Switches, APs, firewall management, secured admin jack | Administration from named devices |
| 40 Voice | Desk phones | Register with the corporate voice controller and carry authorized calls |
| 50 Printers | Label and office printers | Receive jobs from the named branch print service |
| 60 Facilities | Warehouse cameras | Supply video to the named branch recorder |
| 70 Local Services | Print server and video recorder | Deliver print jobs and retrieve camera streams |

A shared zone deserves its own review. The branch groups the print server and recorder in VLAN 70 for operational simplicity. Device firewalls restrict each host to its own role. If facilities staff operate the recorder under different access rules, assign the recorder its own service zone. A routed firewall rule has no visibility into a direct conversation on the same VLAN.

### Assign a subnet per zone at each site

Pick **non-overlapping subnets**. Check other sites and VPN routes for overlaps before assigning addresses. Give each IPv4 client segment its own Dynamic Host Configuration Protocol (DHCP) scope. Configure IPv6 prefixes and router advertisements separately where you use IPv6.

Keep the **firewall in the routing path**. If the switch also supports routing, leave these VLAN gateways on the firewall unless the switch enforces an equivalent policy. Restrict the firewall, switch, and AP admin interfaces to approved management sources. Use device-side access rules where supported because traffic within a VLAN never reaches the routing firewall.

Use site-specific names in the address plan. For example, reserve separate prefixes for Branch Staff, Branch Voice, HQ Staff, and HQ Voice in your address register. Two sites sharing the VLAN number 10 still need distinct routed prefixes. Check the VPN peer’s routes, remote-access client pools, and planned acquisition ranges before approval.

Record subnet owner, gateway, DHCP source, static reservations, and which prefixes enter the VPN. Reserve capacity for peak users and device replacement. For example, 35 assigned staff laptops plus six spare devices and four pilot stations need 45 simultaneous leases if all connect together. Phones, visitors, and printers draw addresses from their respective scopes.

| Example address-plan entry | What to reserve | Corporate route? |
|---|---|---|
| Warehouse branch Staff 10 | Own prefix, gateway, and at least 45 concurrent leases in this example | Yes, for named corporate services |
| Warehouse branch Guest 20 | Separate prefix, local gateway and guest DHCP scope | No |
| Second branch Staff 10 | Different prefix and a lease count based on its own devices | Only for approved corporate paths |

### Decide which device enforces the boundary

The branch firewall owns all seven gateways. Closet A houses the firewall and distribution switch. Closet B carries warehouse devices back to A over a fiber trunk. The access switches forward frames within each VLAN. Inter-zone traffic crosses the firewall even when both endpoints plug into the same switch.

A larger site often combines distribution and core functions in a Layer 3 switch pair. Before moving a gateway there, assign an enforcement point for every flow. A local switch route between staff and printers bypasses a firewall farther upstream. Check policy in both directions, state handling, logs, and traffic returning from headquarters. [Cisco’s campus LAN and WLAN design guide](https://www.cisco.com/c/en/us/td/docs/solutions/CVD/Campus/cisco-campus-lan-wlan-design-guide.html).

### Fit the branch into the enterprise routing design

The fictional enterprise has a headquarters campus, a regional hub, and multiple branches. Headquarters owns Orders, voice, and central authentication. Each branch owns its local print and recording services. This branch uses its primary internet circuit for the headquarters tunnel and a second circuit to reach the regional hub during an outage. The secondary path reaches the same corporate services through the enterprise WAN.

{{< figure open="Open full-size diagram (new tab)" src="enterprise-branch-routing.webp" alt="The branch firewall reaches headquarters directly or through the regional hub. Both paths lead to the same approved corporate services. Guest Wi-Fi uses local internet." caption="Example enterprise WAN. Both corporate paths enforce the branch policy, and visitor traffic exits locally." >}}

Build a shared branch template with VLAN roles, policy objects, service owners, and acceptance tests. Keep each site's prefixes, circuit details, and exception owners in the site record. Reuse the role numbers where helpful. Keep the corresponding Layer 2 networks local to each site.

| Design decision | Branch implementation | How to verify |
|---|---|---|
| Routed WAN | Advertise only approved corporate branch prefixes. Headquarters and the hub use the intended return path. Guests stay outside the corporate routing policy. | Compare the expected route and firewall decision at both ends on each circuit. Open Orders from staff and check the visitor deny on both paths. |
| Independent user and management access | Staff reaches named work services. The HQ jump host uses a separately approved management path. | Repeat both tests during failover. An Orders session coming back proves little about switch recovery access. |
| Site-to-site isolation | The nearby branch uses the same VLAN roles and different subnets. No inter-branch access exists by default. | Verify an approved branch test endpoint stays unreachable from staff at the other branch. Confirm the test endpoint responds from its own authorized network first. |

At headquarters, document where separate routing tables or firewall zones enforce policy. For example, staff and facilities might have separate virtual routing and forwarding (VRF) instances. Exchange only the routes needed to reach the inspection point. Keep the actual service permit on the enforcement device. Record the traffic path for the reply, particularly if each direction takes a different WAN path or firewall.

## Pilot reception without exposing the branch

{{< figure open="Open full-size diagram (new tab)" src="office-network-topology.webp" alt="The firewall and switch carry three tagged VLANs. The access point serves two Wi-Fi networks beside separate staff and admin jacks." caption="Example reception office with two wired outlets and one shared access point." >}}

During the reception pilot, the firewall uplink carries tagged VLANs 10, 20, and 30. Add 40, 50, 60, and 70 to this trunk as the corresponding gateways and policies enter service. The AP link carries tagged staff and guest traffic. This example uses untagged traffic for AP management, with VLAN 30 as the native VLAN on the switch port. The receptionist's jack delivers untagged staff traffic. A jack inside the locked closet delivers untagged management traffic.

## Map the cables and switch ports

Trace each **wall jack and AP cable** back to its patch-panel position and switch port. Record the outlet label, room, device, switch port, VLAN role, and PoE need. The patch panel continues the cable run. The switch assigns the traffic to VLANs.

| Link | Example switch configuration |
|---|---|
| **Firewall to switch, pilot** | Carry VLANs 10, 20, and 30 as tagged traffic. Drop untagged traffic if both ends support a tagged-only link. Otherwise configure a matching unused native VLAN with no clients or routed interface. |
| **Switch to AP** | Tag VLANs 10 and 20 for the staff and guest Wi-Fi names. Match the AP management setting for VLAN 30, whether the AP uses tagged management or the untagged native VLAN. |
| **Switch to staff jack** | Untagged access port in VLAN 10. Assign incoming untagged frames to VLAN 10. |
| **Switch to admin jack** | Untagged access port in VLAN 30. Put the jack where only authorized staff have physical access. |

An **access port** serves a single VLAN for ordinary endpoints. A **trunk** carries multiple VLANs, typically with IEEE 802.1Q tags. Use a matching **native VLAN** on both ends when the trunk carries untagged traffic. Allow only the VLANs the link needs and disable unused wall-jack ports. See [Cisco's VLAN trunking guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr2-fwd/vlan/vlan-configuration-guide/configure-vlan-trunks.html).

Confirm the AP's **management VLAN** before changing its switch port. Some access points use the native network for management until you configure a tagged management network. Preserve a working admin connection while making the change. See [Ubiquiti's switch-port examples](https://help.ui.com/hc/en-us/articles/26136855808919-Switch-Port-VLAN-Assignment-Trunk-Access-Ports).

### Fill the outlet record before changing a port

Follow the receptionist's desk patch lead to the wall jack. The fixed cable behind the wall ends at the patch panel. A second patch lead connects the panel to the switch. Label both endpoints of the fixed run and record the current switch connection. Moving the closet lead changes the active port while the jack and panel labels stay the same.

{{< figure open="Open full-size diagram (new tab)" src="ethernet-jack-to-switch.webp" alt="The desk patch lead enters the wall jack. Fixed cable reaches the patch panel, then a closet patch lead reaches the switch." caption="Example cable path for the receptionist's desk, from laptop to closet switch." >}}

| Outlet and device | Panel and switch port | Port role and power |
|---|---|---|
| R-01, reception desk laptop | Panel A01 to switch 3 | Untagged access VLAN 10. No PoE needed. |
| R-02, reception ceiling AP | Panel A02 to switch 4 | Tagged 10 and 20, native 30 for AP management. PoE required. |
| C-01, locked closet admin jack | Panel A03 to switch 5 | Untagged access VLAN 30. No PoE needed. |
| Firewall uplink, closet A pilot | Direct patch lead to switch 1 | Tagged 10, 20, and 30. No PoE needed. |

Treat this table as the planned state. Before editing a pilot port, copy its current settings into the change ticket. When a jack label and switch records disagree, trace the run or use a cable identifier before assigning the VLAN. An unused reception jack should never inherit a management profile.

### Assign profiles for phones, printers, and cameras

In closet B the installer records each job against the warehouse panel and verifies the intended endpoint before activating the port. Apply a profile to one port first. A spare jack stays disabled until someone assigns an owner and purpose.

| Example endpoint | Closet B record | Port profile |
|---|---|---|
| Warehouse desk phone with a PC behind the phone | W-04, panel B04, switch 6 | Untagged Staff 10 for the PC, tagged Voice 40 for the phone, PoE enabled |
| Shipping label printer | W-08, panel B08, switch 9 | Untagged Printers 50, powered locally |
| Loading-bay camera | W-12, panel B12, switch 13 | Untagged Facilities 60, PoE enabled |
| Warehouse AP | W-14, panel B14, switch 15 | Tagged 10 and 20, native 30 for management, PoE enabled |

The phone and switch must support the same voice-VLAN discovery or provisioning method. Verify the phone receives a Voice lease and the attached PC receives a Staff lease. A negotiated voice VLAN assigns traffic to a network. Device admission still needs a separate control where the business requires one. [Cisco’s voice VLAN configuration guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960x/software/15-2_7_e/configuration_guide/b_1527e_consolidated_2960x_cg/m_vlan_voice_cg_2960-x.html).

If an older phone lacks compatible tagging or a PC pass-through port, give the phone a dedicated jack in VLAN 40 and give the PC a separate staff jack. Keep VLAN 40 off the AP trunk unless the wireless service design explicitly requires voice clients there.

### Define what happens when port authentication fails

On managed staff ports, the branch switch uses **IEEE 802.1X** to request admission from a central RADIUS authentication service. Managed laptops present device certificates. A successful authorization gives the laptop the Staff profile. A rejected or unknown device stays blocked. For a printer without 802.1X support, use a dedicated restricted Printer profile with a named owner and no Staff access.

{{< figure open="Open full-size diagram (new tab)" src="branch-port-admission.webp" alt="Managed laptops enter Staff after authentication. Failed authentication and new sessions during RADIUS outages stay blocked. Legacy printers use restricted ports." caption="Example port admission decisions. A dedicated printer port has a separate policy from a managed staff port." >}}

Pilot the policy on one staff-only jack before applying the profile to phone-and-PC jacks. Ask the switch and identity owners to verify the phone and PC authenticate or receive their approved profiles independently. Test a valid laptop, an unregistered device, and a new connection during a planned RADIUS outage simulation. At this site, a new staff session stays blocked if RADIUS is unavailable. Test an existing session and its next reauthentication separately. Record the result, stop criteria, and local console recovery method before expanding.

### Verify the physical run

Use the **same Ethernet cabling** for access and trunk links. For a new office installation, specify Category 6 copper cabling and matching termination hardware unless the required speed or distance calls for a different design. For a conventional 100-meter structured copper channel, budget up to 90 meters for the permanent link and include patch cords in the channel length. Verify the limits for your installed equipment and cable design. See [Fluke Networks' link length guidance](https://www.flukenetworks.com/knowledge-base/dsx-cableanalyzer-series/length-measurements-dsx-5000-cableanalyzer).

Match the AP's **Power over Ethernet (PoE)** standard and power requirement to each switch port. Sum the demand from all powered devices and compare the total with the switch's available budget. Check both values before adding an AP. See [Cisco's AP power requirements reference](https://www.cisco.com/c/en/us/support/docs/wireless/catalyst-9100-access-points/215467-cisco-access-point-power-requirements-qu.html).

**Example budget check.** Two devices each reserve 18 watts. Adding a third with the same allocation brings the reserved total to 54 watts. On a switch with a 60-watt budget, six watts remain. Check the switch's reported allocation after the AP starts and confirm the port meets the AP's required standard.

Use a **wire map test** to check termination. Use a qualification test for an existing run's ability to carry the required Ethernet speed, or request certification reports for a new installation where category compliance matters. See [Fluke Networks' cable test guide](https://www.flukenetworks.com/knowledge-base/cableiq/verification-qualification-and-certification).

{{< figure open="Open full-size diagram (new tab)" src="branch-copper-test-selection.webp" alt="A wire map checks termination, qualification checks a run against the required Ethernet speed, and certification checks the installed cabling category." caption="Example cable handover checks. Record the outlet and keep the result for the test your installation requires." >}}

### Connect the warehouse closet and check its power budget

The label printer, desk phone, camera, AP, and managed switch in closet B need VLANs 10, 20, 30, 40, 50, and 60 on the inter-closet trunk. The print server and recorder live in A. Leave VLAN 70 off the B trunk because traffic to either service reaches its gateway in A first.

For a fiber uplink, record the patch-panel positions, fiber type and length, connector type, optics at both ends, and configured speed. Match switch support, wavelength, reach, fiber type, and polarity. Small form-factor pluggable (SFP) describes a module format. Matching module shapes alone tell you little about optical compatibility.

{{< figure open="Open full-size diagram (new tab)" src="warehouse-fiber-and-poe.webp" alt="Fiber links the closet switches through two panels. Closet B carries six VLANs and supplies local PoE. Local Services stays in closet A." caption="Example warehouse path. Follow the fiber between closets and check power at the switch serving the endpoint." >}}

Check link state, negotiated speed where supported, error counters, and optical diagnostics where available. Save a baseline during a busy shipping period. A clean idle link tells you little about queueing while cameras stream and staff print labels.

**Fictional warehouse power worksheet.** Six phones at 7 watts, four cameras at 12 watts, and two APs at 18 watts reserve 126 watts total. A 150-watt switch leaves 24 watts at these allocations. Recheck the per-port standard and actual reserved power. Confirm the remaining power budget after a supported power-supply failure if the site promises continued service.

## Install the traffic policy before enabling guest Wi-Fi

Leave the guest Wi-Fi name disabled while you create the interfaces and rules. First establish a working admin connection, export the firewall, switch, and AP configurations, and record the old port settings. Schedule a short window when the receptionist is available to check printing.

On the firewall, create the three pilot gateways and the client address scopes. Prepare the other four zone policies before moving their endpoints. On the switch, set the firewall uplink, the pilot staff jack, and the secured admin jack. Change the AP uplink and management settings from a connection independent of the AP. Verify admin access after each change.

Use the following policy to decide what crosses each boundary. In this office the guest gateway supplies DHCP and DNS. If a separate server provides either service, allow only the required path to the designated service, including a DHCP relay where needed.

| From | Permit | Deny |
|---|---|---|
| **Guest** | Required DHCP and DNS, and approved internet traffic | Staff, management, other internal networks, and router administration |
| **Staff** | Normal work services and internet | Management interfaces and other inter-network traffic without an approved rule |
| **Admin devices** | Named management destinations and required services | Unneeded access between networks |

Set a **default deny** for new connections between these networks. Add narrow allow rules above the deny where your firewall uses first-match ordering. Treat access to the firewall itself separately from traffic forwarded through the firewall. Restrict guest access to local DNS and address services as needed.

### Write a service rule with a named destination

A rule entry needs a source, destination, required service, direction, business owner, and positive and negative checks. Use the actual configured application protocol and port from your service owner. Save the original rule order and a rollback reference in the ticket.

{{< figure open="Open full-size diagram (new tab)" src="enterprise-print-service-path.webp" alt="Staff in VLAN 10 submit jobs to a VLAN 70 print service. Only the service sends jobs to VLAN 50 printers." caption="Example shipping-label path. The rule set blocks direct printing from a staff laptop." >}}

| Example permit | Business reason | Acceptance check |
|---|---|---|
| Staff 10 to Branch Print in 70, configured queue service | Managed staff submit labels | Staff submits a sample job. Print server records the job ID. |
| Branch Print in 70 to Shipping Printer in 50, configured print service | The spooler delivers the job | Warehouse receives the label. Direct staff-to-printer access stays blocked. |
| Branch Recorder in 70 to named Cameras in 60, configured stream service | Recorder pulls camera streams in this example | A fresh frame reaches the recorder. Staff cannot open the camera directly. |
| Phones in 40 to HQ Voice Controller, configured signaling | Desk phones register and establish calls | Phone registers. Place a test call and check for audio in both directions. |
| Staff 10 to HQ Orders, approved application service | Office enters customer orders | Test account opens the training order screen. Guest access stays blocked. |

**Voice needs signaling and media.** In this branch, the voice team anchors media at a named HQ media relay. Scope the additional media rule to the relay, approved range, and initiation directions from the voice design. Registration alone leaves one-way or missing audio undetected. A deployment with direct endpoint media needs its own approved path.

**Facilities needs an owner.** The recorder initiates streams in this example. For a camera which pushes events, document the reverse initiation separately. Name the approved time source so camera timestamps line up with recorder events. Restrict management access to authorized operators and retain footage under the branch policy.

### Route approved corporate work through the VPN

{{< figure open="Open full-size diagram (new tab)" src="branch-uplink-management.webp" alt="Staff and voice use approved headquarters services. A headquarters jump host reaches branch management. Guests use the branch internet gateway." caption="Example routed site link. A corporate route still requires an explicit traffic permit." >}}

The branch firewall forwards Staff traffic to HQ Orders and Voice traffic to the named controller and media relay. Headquarters needs return routes to the relevant branch prefixes. Use the VPN design’s route filters or tunnel selectors and enforce the same intended access at the applicable firewalls.

Give headquarters administrators a named management path. In this example an authorized administrator signs in with multifactor authentication to an HQ jump host. The jump host reaches only the approved branch management interfaces using named administration services. Device-side rules admit the jump host and the secured local admin workstation. Deny admin access for ordinary HQ and branch staff.

Give the switches a separate permit for central authentication. Record the switch management source address and interface, named HQ RADIUS destinations, and approved services with the identity owner. Verify both WAN paths carry the request and its reply. A working jump-host connection alone does not prove a switch has a working path to RADIUS.

Guest traffic exits through the branch internet gateway. Exclude the guest prefix from the corporate route exchange or tunnel selectors where supported. Add explicit denies for corporate and other private destinations before the guest internet permit. Check the forwarding decision as well as policy, especially if the VPN supplies a default route. A guest permit tied only to a broad destination list risks sending visitor traffic into the tunnel.

### Enable the pilot Wi-Fi after the rules

Apply the **same boundaries to IPv6** if you route IPv6. Retain the local control traffic your IPv6 network needs, including neighbor discovery and router advertisements. If the equipment cannot enforce guest IPv6 routing policy, leave guest IPv6 routing disabled until you have a verified policy. Keep peer isolation enabled either way.

Once the rules are active, map the staff Wi-Fi network name (SSID) to VLAN 10 and the pilot guest SSID to VLAN 20. Assign separate credentials. Enable guest client isolation before turning on the pilot guest SSID. Keep the pilot credentials with the testers until acceptance.

| Pilot Wi-Fi assignment | Verify before expanding |
|---|---|
| Staff SSID to VLAN 10 | Managed laptop receives a Staff lease and opens the approved print queue. |
| Guest SSID to VLAN 20 | Visitor test device receives a Guest lease, exits locally, and stays isolated from other guest devices. |

Gateway rules govern routed traffic. Traffic between two guests on the same VLAN bypasses the routing firewall. Use AP or switch isolation for local peers and test on the same AP and across APs. [Ubiquiti's network and client isolation guide](https://help.ui.com/hc/en-us/articles/18965560820247-Implementing-Network-and-Client-Isolation-in-UniFi).

## Test reception before enabling the next room

First establish working controls. At R-01, check the staff lease and print a test slip. At C-01, use the approved admin device to open each management interface. Pick a harmless test service on a guest test device and confirm the service works from an authorized control connection. An unavailable service gives the same visible symptom as successful isolation.

{{< figure open="Open full-size diagram (new tab)" src="guest-isolation-test.webp" alt="A guest receives VLAN 20 addressing and DNS. Internet access succeeds while staff, management, and guest peer connections are blocked." caption="Example acceptance checks before sharing the reception guest network name and password." >}}

### Record the result of each pilot check

The sheet below shows what to test and what evidence to collect. Fill in the observed result, device, time, and tester during your maintenance window. Use normal clients against your own approved test destinations.

| Pilot check | Acceptance evidence to save |
|---|---|
| Join guest Wi-Fi on two test devices | Lease details match the VLAN 20 scope, gateway, and assigned DNS. Neither device receives staff settings. |
| Resolve a public name and open the site | The assigned resolver returns an answer and the page loads over guest Wi-Fi, with cellular fallback disabled. |
| Open the staff test service and a management screen from guest Wi-Fi | Both connections fail. Record matching firewall denies for routed traffic and local firewall policy evidence for the gateway's own screen. |
| Connect from the first guest to the second device's known-working service | The normal client fails. Record both devices and their AP assignments. Same-VLAN isolation often leaves no routed firewall log. |
| Return to R-01 and C-01 | Staff printing still works. The approved admin device still reaches the required interfaces. Record both results. |

**Example entry, 6:20 p.m.** Reception guest test device opened a public site. The same device failed to open the staff test service, which loaded from R-01. The firewall logged the routed deny. The tester saved the lease details and deny event with the change record.

Repeat routed checks for IPv6 when enabled. When you add a second AP, keep the expanded guest coverage restricted to testers. Verify isolation between clients on different APs before releasing the expanded coverage. Record a single-AP result separately from the cross-AP result.

### Recover from a failed check

- **No AP power or link.** Verify the closet patch lead, panel position, permanent link, and switch PoE status against R-02. Stop before changing firewall rules.
- **No guest lease or a staff lease.** Disable the pilot guest SSID. Compare its VLAN mapping, the tags allowed on both uplinks, native VLAN settings, and the guest DHCP scope. Retest with a fresh lease.
- **Guest reaches a staff, admin, or peer service.** Disable the pilot guest SSID. For routed destinations, inspect the gateway and firewall rule order. For guest peers, inspect isolation settings on each AP and the switching path. Repeat the failed check and its working control.
- **Staff or admin loses access.** Use the preserved admin connection or local recovery access. Restore the changed port profile and AP settings from the change record, then repeat the staff and admin checks before resuming the pilot.

Release the guest credentials when the pilot checks pass for the enabled area and address families. Save the verified outlet map and rule list with the test sheet. Move one room or AP at a time and repeat the checks for each new path.


## Migrate by business function and keep a rollback owner

Move reception first, then one warehouse phone and PC, one printer, and one camera. Keep the existing service available during the cutover where the equipment supports parallel operation. Move remaining devices only after the business owner signs off on the representative workflow.

| Change stage | Acceptance evidence | Stop or recover |
|---|---|---|
| Phone and PC at W-04 | Two leases in the intended scopes, registration, two-way audio, order application from PC | Restore previous port and phone profiles if either user task fails. |
| Label printer at W-08 | Sample job ID, printed label, correct server-to-printer path | Restore previous queue and port profile if shipping cannot print. |
| Camera at W-12 | Live image, recorded playback with current timestamp, operator access | Restore previous camera profile and recorder destination if recording stops. |
| Corporate orders | Test account opens the approved app, return path works, guest denied | Restore scoped VPN and firewall changes if the app fails. Retain guest isolation. |

**Fictional change record, warehouse printer.** At 18:35 the shipping lead accepts sample label T-14. The print queue records the same ID. The branch firewall records Branch Print reaching Shipping Printer and denies a direct attempt from the authorized staff test laptop. The technician saves the two policy events and queue entry against W-08. Acceptance covers this printer and queue.

A job stuck in the spooler despite a working staff queue points toward the service-to-printer leg. Check the printer reservation, configured queue destination, and rule hit for Branch Print. If the printer works directly from the staff laptop, close the broad permit and repeat both tests.

For a phone with successful registration and one-way audio, check the actual media endpoints, approved directions, and return routes with the voice owner. For an order screen which fails only at the branch, compare the resolved service address, branch route, VPN policy, and HQ return route before changing application permissions.

### Test the failure your redundancy plan promises to survive

Map each dependency to the staff who lose service. Losing the only working closet B fiber path takes warehouse clients off the branch gateway. Losing both WAN paths blocks HQ Orders and voice in this design. Local printing and recording depend on usable local credentials, DNS, power, and service reachability. Test those dependencies before promising offline operation.

{{< figure open="Open full-size diagram (new tab)" src="branch-failover-checks.webp" alt="Uplink, primary WAN, and dual WAN failures each require different checks for warehouse services, headquarters access, and local continuity." caption="Example failover test plan. Measure the effect on each service and verify access rules while a backup path carries traffic." >}}

For two uplinks, use only a topology the equipment supports. Link aggregation across separate switches requires a supported stacking or multi-chassis feature. With an approved spanning-tree design, confirm the expected forwarding and standby ports. Parallel cables with no supported loop protection are a service risk.

In a maintenance window, preserve local console access and start a call, print a test job, and open the training order screen. Take one approved redundant member out of service, record the interruption, restore the member, and verify the normal topology returns. A surviving member in the same conduit proves link-member recovery only. Record common conduit, switch, firewall, and power dependencies separately.

For the WAN test, record the old and new forwarding paths. Repeat an Orders task, a two-way call, the jump-host check, and a guest deny. Connect a managed laptop for a fresh certificate admission. Confirm the switch reports success and assigns Staff. If admission fails after failover, ask the identity owner to verify the RADIUS path and use the recorded stop criteria. Set the acceptable interruption with the branch lead before testing. Restore the primary path if a required check fails or the agreed time expires.

### Monitor the same paths after handover

Keep a dated copy of the port map, address plan, firewall rules, VPN prefixes, and test evidence. Assign a branch owner for each service and a technical contact for both ends of the corporate link.

- **Each workday:** Check switch and AP reachability, uplink errors, DHCP scope usage, PoE allocation, and VPN status. Tie a failed probe to a service owner and a specific branch task.
- **After a policy or firmware change:** Repeat the guest deny checks, print a sample label through the queue, place a test call, retrieve a current camera clip, and open the training order screen.
- **At the next scheduled review:** Remove retired devices and expired supplier access, compare current trunk VLAN lists with the outlet map, and review unexpected inter-zone denies with each service owner.

Close the rollout when each room has a verified port record, each service has a working control and an expected deny where applicable, and someone owns the rollback and the next review.
