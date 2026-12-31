---
title: "Cisco CCNA (200-301): IP Services"
date: 2025-01-01
lastmod: 2026-10-10
toc: true
draft: false
description: "Configure and verify CCNA v1.1 NAT and DHCP in a two-router lab, then assess time synchronization, logging, SSH, and QoS with bounded evidence."
genre: ["Cisco CCNA Course", "Networking", "IP Services", "NAT", "DHCP", "QoS", "Cisco Certification", "Network Operations", "Network Management", "IT Networking"]
tags: ["Cisco CCNA", "200-301", "IP services", "NAT", "PAT", "NTP", "DHCP", "DNS", "SNMP", "syslog", "QoS", "per-hop behavior", "SSH", "TFTP", "FTP", "remote access"]
cover: "/img/cover/cisco-ccna-ip-services-network-management.webp"
coverAlt: "A digital illustration of a futuristic control panel with glowing buttons, set against a dark cityscape filled with servers and routers, symbolizing network management and IP services."
coverCaption: "Master IP Services for the CCNA 200-301 Exam"
---

[Click Here to Return To the Cisco CCNA Course Page](/ccna-start/)

**IP Services** is **10%** of the **Cisco CCNA (200-301)** exam. This module covers the services that make a network usable and manageable. *These features show up constantly in real networks even though the domain weight is small.*

These services translate addresses, keep time, hand out configuration, and report what the network is doing. You configure and verify each one.

The opening domain label and weight apply to **CCNA v1.1**. The separately labeled transition examples use the **v2.0** objective numbers.

## Network Address Translation

**NAT** maps private addresses to public ones so internal hosts reach the internet. **Static NAT** maps one inside address to one outside address, a **pool** maps many to many, and **PAT** (overload) maps many private hosts to one public address with port numbers.

```text
! Lab 4 supplies the full PAT configuration and verification.
R1# show ip nat translations
```

Verify translations with `show ip nat translations`.

## DHCP, DNS, and NTP

| Service | Role |
|---------|------|
| **DHCP** | Assigns IP, mask, gateway, and DNS to clients |
| **DNS** | Resolves names to IP addresses |
| **NTP** | Synchronizes clocks across devices |

A **DHCP relay** (`ip helper-address`) forwards requests when the server sits on another subnet. Accurate **NTP** time matters, because logs and certificates depend on it.

```text
! Point an interface to a DHCP server on another subnet
Router(config-if)# ip helper-address 10.10.10.5

! Sync to an NTP server
Router(config)# ntp server 10.10.10.6
```

## Management and Logging

**SNMP** polls device health and sends traps for events. **Syslog** records messages by **facility** and **severity level**.

| Level | Keyword |
|-------|---------|
| 0 | Emergency |
| 3 | Error |
| 6 | Informational |
| 7 | Debugging |

Lower numbers are more severe, so a level 0 message needs immediate attention.

## Secure Remote Access

You manage devices remotely with **SSH**, which encrypts the session. Avoid Telnet, since it sends credentials in clear text. **TFTP** and **FTP** move configuration files and IOS images, with FTP supporting authentication.

```text
! Disposable lab only. Replace the placeholder with a unique secret.
R1(config)# hostname R1
R1(config)# ip domain-name example.test
R1(config)# username labadmin secret <unique-lab-secret>
R1(config)# crypto key generate rsa modulus 2048
R1(config)# ip ssh version 2
R1(config)# line vty 0 4
R1(config-line)# login local
R1(config-line)# transport input ssh
```

## Quality of Service

**Per-hop behavior (PHB)** decides how each device treats a packet. The steps are **classification**, **marking**, **queuing**, congestion management, **policing**, and **shaping**. Policing drops or remarks traffic over a limit, while shaping buffers it to smooth bursts. This keeps voice and video usable when links fill.

## Lab 4: Translate and Assign Addresses

Continue the [course topology](/ccna-start/) with OSPF working. Save `ccna-routing-clean.pkt` before adding services. On R1, `g0/0.10` and `g0/0.20` are inside interfaces, and `g0/1` faces the R2 outside test network. A standard ACL selects which sources receive translation. Cisco's [NAT configuration example](https://www.cisco.com/c/en/us/support/docs/ip/network-address-translation-nat/13772-12.html) shows the same inside, outside, selection, and overload parts.

```text
R1(config)# access-list 1 permit 10.10.0.0 0.0.255.255
R1(config)# interface g0/0.10
R1(config-subif)# ip nat inside
R1(config)# interface g0/0.20
R1(config-subif)# ip nat inside
R1(config)# interface g0/1
R1(config-if)# ip nat outside
R1(config)# ip nat inside source list 1 interface g0/1 overload
```

From PC-A, ping SRV1 at `198.51.100.10`, then inspect `show ip nat translations` and `show ip nat statistics` on R1. The inside local source should be `10.10.10.10`. The inside global source should use R1's `192.0.2.1` outside interface. A simulation may expire ICMP entries quickly; generate fresh traffic before calling the table empty. Do not send this test to the real internet. Compare the result with the pre-NAT routing checkpoint.

Next, reserve `.1` through `.20` and give VLAN 10 a DHCP pool. In Packet Tracer, switch PC-A from static to DHCP after recording its first address. It should receive a free address from the VLAN 10 pool and keep gateway `.1`.

```text
R1(config)# ip dhcp excluded-address 10.10.10.1 10.10.10.20
R1(config)# ip dhcp pool VLAN10
R1(dhcp-config)# network 10.10.10.0 255.255.255.0
R1(dhcp-config)# default-router 10.10.10.1
R1(dhcp-config)# dns-server 198.51.100.10
R1# show ip dhcp binding
```

A missing lease suggests the PC did not switch to DHCP, the VLAN or trunk is wrong, or the pool and gateway do not match. Do not blame DNS for a missing lease. Add a separate VLAN 20 pool only after this first case works. Record the lease, mask, gateway, and renewal result. Restore the intended static address before the next lesson, or update its worksheet with the assigned address.

For an NTP and syslog review, label SRV1 as a fictional management server. If your Packet Tracer server offers those services, enable them in its Services tab, point R1 to `198.51.100.10` with `ntp server` and `logging`, and inspect `show ntp associations` and the server's log. If the simulator omits a feature, mark `not run` and describe the evidence a real device would need. Use SNMPv3 where supported in a real authorized environment. Do not expose a community string or management credential in this course record.

For QoS, consider a 10 Mb/s link receiving 12 Mb/s of traffic. Policing at 10 Mb/s drops or remarks excess at the enforcement point. Shaping at 10 Mb/s buffers bursts and adds delay within queue limits. Record the tradeoff and which measurement, such as drops, queue depth, or latency, would test the policy. This is a reasoning task, not a Packet Tracer performance measurement.

Your checkpoint is a complete NAT configuration, translated-source observation, DHCP lease, one injected failure and repair, and a services evidence table with `observed`, `simulated`, or `not run`. Pass when you can explain the source translation and verify the new lease and gateway without treating a successful command as proof of end-to-end service.

## Test NAT types and service evidence separately (4.1, 4.5, and 4.6)

Static NAT uses a fixed one-to-one mapping. Dynamic pooled NAT assigns an address from a configured public pool to an inside host. PAT shares an outside address and distinguishes flows by transport port. In an isolated lab, record the before/after translation for one static mapping and one pooled lease separately. Do not treat a PAT result as evidence of those other translation modes.

Syslog severity levels are 0 Emergency, 1 Alert, 2 Critical, 3 Error, 4 Warning, 5 Notice, 6 Informational, and 7 Debug. A lower number is more severe. Confirm the configured threshold and the server's received message before claiming delivery.

The sample DHCP helper at `10.10.10.5` is a separate server address, not one of VLAN 10's client-pool addresses. Place the helper on a reachable server subnet or explicitly document its location. Verify the relay from a client subnet different from the DHCP server subnet, then confirm the assigned scope, gateway, DNS, and lease.

### Place and verify DHCP relay and NAT

Configure `ip helper-address <DHCP_SERVER_IP>` on the client-facing Layer 3 interface or SVI that receives DHCP broadcasts. The address identifies the reachable DHCP server on another subnet. Check the client VLAN interface, helper destination, forward and return routes, and server scope for the client subnet. For NAT, compare configured static mappings and dynamic pools with observed translations, and confirm the inside and outside interface roles.

Clarification: the earlier placement sentence describes reachability to the server, not where to configure the relay. The helper command belongs on the client-facing routed interface or SVI. A safe syntax sketch for distinct NAT types is:

```text
interface GigabitEthernet0/0/0
 ip nat inside
interface GigabitEthernet0/0/1
 ip nat outside
ip nat inside source static 10.0.10.10 198.51.100.10
ip nat pool LAB_POOL 198.51.100.20 198.51.100.29 netmask 255.255.255.0
access-list 10 permit 10.0.20.0 0.0.0.255
ip nat inside source list 10 pool LAB_POOL
```

Use only addresses and interfaces assigned in an isolated lab. Verify configuration and observed state with platform-supported `show ip nat translations`, `show ip nat statistics`, and the running configuration. A dynamic pool is not PAT unless the configuration adds overload.

## Verify the return path before translating (4.1)

Keep the preceding syntax sketch separate from the course topology. Its global address overlaps SRV1. For a test with the course addresses, open a copy of the clean routing checkpoint **before PAT or DHCP**. Set the same inside and outside roles as Lab 4. On R2, route an unused documentation block back toward R1 with `ip route 203.0.113.0 255.255.255.0 192.0.2.1`. On R1, use these rules.

```text
ip nat inside source static 10.10.10.10 203.0.113.10
ip nat pool GUEST 203.0.113.20 203.0.113.29 netmask 255.255.255.0
access-list 10 permit 10.10.20.0 0.0.0.255
ip nat inside source list 10 pool GUEST
```

Look for the fixed mapping before traffic. Ping SRV1 first from PC-A and then from PC-B. Capture the translation table during traffic. Expect PC-A to use `203.0.113.10` and PC-B to use one pool address from .20 through .29. If the mapping appears but no reply returns, check R2's route for the translated address. Restore the clean project.

## Test time service and DHCP relay (4.2, 4.3 and 4.6)

- **Time server and client.** In an isolated routing copy with no other clock sources, use `ntp master 8` on R2 to serve its lab clock and `ntp server 192.0.2.2` on R1 to request time. Allow several polling intervals. Compare `show ntp status` on both routers and `show ntp associations` on R1. Expect R1 to select R2 and report stratum 9. Agreement with a lab clock gives no guarantee of accurate UTC. Keep this local clock source off production networks.
- **Relay.** On SRV1 enable DHCP with a VLAN 20 scope starting at `10.10.20.21`, mask `255.255.255.0`, gateway `10.10.20.1` and DNS `198.51.100.10`. Keep R1 free of a competing VLAN 20 pool. Apply `ip helper-address 198.51.100.10` to R1 G0/0.20. Switch PC-B to DHCP. Confirm a lease from the intended scope. The relay supplies the client subnet information for scope selection.
- **Router as client.** In a separate two-device lab, connect a spare router directly to a DHCP server with a matching local scope. On its unaddressed Ethernet interface, set `ip address dhcp` and `no shutdown`. Compare `show ip interface brief` with the server lease. Expect the leased address on the router interface. Keep the course gateways static.
- **Name resolution.** On SRV1 enable DNS and map `portal.example.test` to `198.51.100.10`. Compare a ping by address with a lookup by name from PC-B. If the address responds but the name fails, check the leased DNS option and server record before changing routing.

## Interpret operational evidence (4.4, 4.5 and 4.7–4.9)

| Observation | Decision |
|---|---|
| An SNMP poll shows rising output drops. No trap arrived. | Polls request counters. Traps report selected events asynchronously. Check the counter change over time and the configured notifications. |
| A collector accepts `local7` through severity 4. Messages arrive from `local7` at 3 and 6. | The facility groups the source. The threshold admits the error at 3 and excludes the informational message at 6. |
| Voice and backup traffic fill one uplink. | Classify the flows, mark the packets and check how each hop maps markings to queues. Under congestion, scheduling controls service order. A marking alone reserves no bandwidth. |
| One SSH session succeeds. | Check `show ip ssh` for version 2 and inspect every VTY range. Apply the same SSH-only and local-login policy to any remaining remote lines in the lab. Keep console access during verification. |
| A transfer requires authentication and confidentiality. | TFTP uses UDP without built-in user authentication. FTP uses TCP with separate control and data connections. Plain FTP exposes credentials. Choose an approved encrypted transfer service such as SFTP. |

## Trace an address lease and a DNS answer for CCNA v2.0 (1.7 and 4.4)

**DHCPv4.** In a copy of Lab 4, test each IOS role separately. On a server router, compare the selected pool, exclusions and lease binding with the requested subnet. On a relay router, confirm the helper on the client-facing Layer 3 interface, then check routing to the server and back to the relay. On a client router, verify the leased address and options before testing the gateway. A successful relay ping gives no evidence that the server selected the intended pool.

**DNS.** Use this supplied record set to separate lookup failures from application failures. The names and addresses are reserved for examples.

| Type | Example | Diagnostic check |
|---|---|---|
| A | `web.example.test. → 192.0.2.10` | Compare the IPv4 answer with the server’s assigned address. |
| AAAA | `web.example.test. → 2001:db8::10` | Compare the IPv6 answer and route separately from IPv4. |
| CNAME | `portal.example.test. → web.example.test.` | Follow the alias and verify the target’s address records. |
| MX | `example.test. → 10 mail.example.test.` | Resolve the named mail host separately. A smaller preference value has higher priority. |
| NS | `example.test. → ns1.example.test.` | Identify the expected authoritative server and check delegation when the resolver reaches the wrong zone. |
| PTR | `10.2.0.192.in-addr.arpa. → web.example.test.` | Compare the reverse answer with the expected name. A reverse record gives no assurance of a matching forward record. |

If the portal opens by IPv4 address but fails by name, compare the resolver’s A and AAAA answers with the expected values, then test each address family. A corrected record can coexist with an older cached answer until its TTL expires.

## Verify secure transfers and review log evidence for CCNA v2.0 (4.2 and 5.6)

**Choose the transfer direction.** Confirm which endpoint initiates the transfer and verify the supported role for the installed image. Cisco documents an SFTP client with no SFTP server on the Catalyst 9200 example release. Cisco’s IOS XE router SCP server mode separately requires SSH and appropriate authorization. Receive or send a harmless file to an approved lab destination, verify the peer identity and review the completed file. For a configuration backup, restrict access to the saved file. For a software image, verify the approved release and vendor integrity evidence before an installation decision. [Catalyst 9200 IOS XE 17.18 SFTP guide](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9200/software/release/17-18/configuration_guide/sec/b_1718_sec_9200_cg/configuring_sftp.html) · [IOS XE Secure Copy guide](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/sec-vpn/b-security-vpn/m_sec-usr-ssh-sec-copy-0.html)

For the documented Catalyst 9200 SFTP client lab, enable SSH and set `ip ssh source-interface` to the approved lab interface. Verify reachability from the selected path. On a lab device whose local filesystem appears as `flash:`, use `copy flash: sftp:` to send a harmless file and `copy sftp: flash:` to receive it into a fresh path. Enter the file, server and account values at the prompts. Keep credentials out of the command line and course notes. Compare the source and restored bytes before treating the transfer as verified.

**Verify the SCP client separately.** Use an approved lab server and an image listing `scp:` as a copy destination. Start a test with `copy flash: scp:` and a harmless file. Verify the SSH server identity before authenticating, then compare the completed file with the source. Repeat with `copy scp: flash:` into a fresh path if the image supports SCP as a source. The switch initiates both transfers. Record unsupported directions as untested. [Cisco IOS XE copy command reference](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/xe3se/3850/fundamentals-xe-3se-3850-cr-book/archive-tar-setup-xe-3se.html)

**Trace a log from device to collector.** In the supplied record `2026-12-30T12:15:00Z S1 local7.err uplink changed state`, the timestamp gives the correlation point, S1 is the reported device, `local7` is the syslog facility and `err` is severity 3. A collector that accepts severity 4 and more severe messages should include 3. Check facility, filtering, device clock and path before concluding that a missing log means no event occurred. SNMP counter polling supplies different evidence from either syslog events or SNMP notifications.

**Read a traffic burst (v1.1 4.7).** A backup class exceeds its configured rate briefly. In one policy, the queue grows and then drains with zero drops. In another, the exceed and drop counts rise together. The shaper buffers excess packets within its queue limit. The second policy uses a policer configured to drop. Other policer actions include remarking. Compare the policy, queue and class counters over the same interval. [Cisco policing and shaping comparison](https://www.cisco.com/c/en/us/support/docs/quality-of-service-qos/qos-policing/19645-policevsshape.html)

## Next Steps

Secure these services in [Security Fundamentals](/ccna/security-fundamentals-acls-vpn-layer2-security/) and automate them in [Automation and Programmability](/ccna/automation-programmability-apis-ansible-sdwan/). Review routing in [IP Connectivity](/ccna/ip-connectivity-routing-ospf-static-routes/) and return to the [Cisco CCNA Course](/ccna-start/).
