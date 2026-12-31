---
title: "Cisco CCNA (200-301): Security Fundamentals"
date: 2025-01-01
toc: true
draft: false
description: "Apply a named CCNA v1.1 ACL in a disposable lab, test allowed and denied flows, then assess switch, AAA, and wireless safeguards and rollback."
lastmod: 2026-10-10
genre: ["Cisco CCNA Course", "Networking", "Network Security", "Access Control Lists", "VPN", "Layer 2 Security", "Cisco Certification", "Wireless Security", "AAA", "IT Networking"]
tags: ["Cisco CCNA", "200-301", "security fundamentals", "ACLs", "VPN", "IPsec", "DHCP snooping", "dynamic ARP inspection", "port security", "AAA", "WPA2", "WPA3", "device access control", "MFA"]
cover: "/img/cover/cisco-ccna-security-fundamentals-network-illustration.webp"
coverAlt: "An illustration of a secure network environment featuring routers, switches, and visual data flow lines. The background is dark navy with vibrant blue, green, and purple accents representing cybersecurity elements."
coverCaption: "Master Security Fundamentals for the CCNA 200-301 Exam"
---

[Click Here to Return To the Cisco CCNA Course Page](/ccna-start/)

**Security Fundamentals** is **15%** of the **Cisco CCNA (200-301)** exam. This module covers how you protect devices, traffic, and access. *Security questions blend with configuration tasks, so know both the theory and the commands.*

This domain mixes concepts with hands-on configuration. You define the threats, then lock down devices, filter traffic, and secure both wired and wireless access.

## Core Security Concepts

You separate four related terms.

| Term | Meaning |
|------|---------|
| **Threat** | A potential cause of harm |
| **Vulnerability** | A weakness that can be exploited |
| **Exploit** | The method used against a vulnerability |
| **Mitigation** | A control that reduces the risk |

**Security program elements** include user awareness, training, and physical access control. Training, reporting paths, and technical controls each address different security risks.

## Device Access Control

You protect device access with strong local credentials and a clear **password policy**. Cover management, complexity, and alternatives such as **MFA**, certificates, and biometrics.

```text
! In a disposable lab, replace each bracketed placeholder with a unique secret
Router(config)# enable secret <unique-secret>
Router(config)# username labadmin secret <different-unique-secret>
Router(config)# service password-encryption
```

Do not enter the angle brackets or copy a published example password onto a device. `service password-encryption` only obscures certain stored passwords and does not replace strong secrets or secure management access. For password guidance, read [how to create strong passwords](/articles/how-to-create-strong-passwords/).

## AAA and VPNs

**AAA** separates three functions:

- **Authentication** confirms who you are.
- **Authorization** decides what you can do.
- **Accounting** records what you did.

A **RADIUS** or **TACACS+** server centralizes AAA across many devices. **VPNs** protect traffic across untrusted networks. **IPsec** secures both remote access and site-to-site tunnels with encryption and integrity.

## Access Control Lists

**ACLs** filter traffic by source, destination, protocol, and port. Standard ACLs match source only, while extended ACLs match much more.

```text
! Lab 5 supplies a scoped named ACL, its interface placement, tests, and rollback.
R1# show ip access-lists
```

Order matters, because the router reads top to bottom and stops at the first match. An implicit `deny any` sits at the end of every ACL.

## Layer 2 Security

Switches need their own protections against local attacks.

| Feature | Protects against |
|---------|------------------|
| **Port security** | MAC flooding and rogue devices |
| **DHCP snooping** | Rogue DHCP servers |
| **Dynamic ARP inspection** | ARP poisoning |

```text
! Limit a port to one learned MAC
Switch(config-if)# switchport port-security
Switch(config-if)# switchport port-security maximum 1
Switch(config-if)# switchport port-security violation shutdown
```

## Wireless Security

Wireless protocols improved over time. **WPA** is legacy, **WPA2** uses AES with CCMP, and **WPA3** adds stronger key exchange with SAE. In the WLC GUI you create a WLAN and apply **WPA2 PSK** for a pre-shared key network.

## Lab 5: Prove an ACL Decision

Continue the [course topology](/ccna-start/) and save a clean copy. On SRV1, turn on its HTTP service in Packet Tracer's Services tab. Before filtering, use PC-A and PC-B browsers to open `http://198.51.100.10`; record the observed result from both. If routing or the service is broken, repair that first. The later deny test has no value without a passing baseline.

The goal is to block HTTP from VLAN 20 to SRV1 while allowing VLAN 10 and leaving ICMP available for diagnosis. Apply the ACL inbound on R1's VLAN 20 subinterface so the source is filtered as it enters routing.

```text
R1(config)# ip access-list extended GUEST_FILTER
R1(config-ext-nacl)# deny tcp 10.10.20.0 0.0.0.255 host 198.51.100.10 eq 80
R1(config-ext-nacl)# permit ip any any
R1(config)# interface g0/0.20
R1(config-subif)# ip access-group GUEST_FILTER in
R1# show ip access-lists GUEST_FILTER
R1# show running-config interface g0/0.20
```

Expected matrix: PC-A HTTP to SRV1 succeeds, PC-B HTTP to SRV1 fails, and PC-B ping to SRV1 succeeds. The `permit ip any any` line is intentional for this narrow lesson. It is not a production policy. If PC-B was changed to DHCP in the IP Services lesson, the subnet-wide rule still matches its address. ACL counters should increase for matching traffic, but a simulator may not model every counter. Use its packet inspection if needed.

Inject one fault: reverse the ACL rule order so the broad permit comes first. PC-B's HTTP request may then succeed. Explain first-match processing, restore the deny-first order, and run all three tests again. Roll back the whole exercise with `no ip access-group GUEST_FILTER in` under `g0/0.20`, followed by `no ip access-list extended GUEST_FILTER` in global configuration, then retest the baseline. Do not perform this on a production interface.

For a Layer 2 review, draw the trusted switch uplink toward an authorized DHCP server. DHCP snooping should trust only the server-facing path. Dynamic ARP Inspection relies on valid IP-to-MAC bindings, often learned through DHCP snooping, or explicit bindings for static devices. Check your simulated model's support before configuring either. Record `not run` if unsupported. In a separate worksheet, name the AAA authentication source, authorization rule, and accounting record for a network administrator. Mark WLC, VPN, and RADIUS configuration as exam theory unless you add authorized equipment and verify the result.

Your checkpoint is a before-and-after packet matrix, ACL output, one fault and repair, rollback result, and a Layer 2 trust-boundary sketch. Pass when the intended denial is selective, the allowed flows still work, and you can explain why the ACL is inbound on VLAN 20. Cisco's [named ACL guide](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/sec-vpn/b-security-vpn/m_sec-acl-named.html) covers matching and interface attachment.

## Distinguish WPA3-Personal and WPA3-Enterprise (objective 5.9)

WPA3-Personal uses SAE for password-based authentication. WPA3-Enterprise uses 802.1X with an EAP method and backend authentication service. WPA2-Personal commonly uses a pre-shared key. Confirm the selected mode in the access-point GUI, then inspect the client's association, authentication result, lease, and permitted access. A successful association alone does not prove that the correct VLAN or policy was applied.

## Check who gets access (5.2–5.5 and 5.8)

A contractor needs one afternoon of access to a wiring closet. **Awareness** tells staff to report an unescorted visitor. **Training** gives staff practice checking a work order and contacting the site owner. **Physical controls** limit entry with a time-bound badge and a locked rack. Compare the badge log with the approved window.

For device access, give each operator a separate identity. Use a password manager to generate a long, unique secret meeting the platform's length and character rules. Replace exposed secrets and revoke access when work ends. A certificate binds an identity to a public key. A biometric checks a physical trait. MFA combines distinct factors, such as a hardware key and a PIN. Two passwords still use one factor.

In a disposable router copy, configure the local user and enable secret above, then apply Lab 4's `login local` and SSH-only transport to the lab VTY lines. Keep the console open and start a fresh SSH session from an authorized client. A successful login verifies **authentication**. Compare `show privilege` before and after `enable` to check the permitted privilege change. With the default local user level and a valid enable secret, expect levels 1 then 15. **Accounting** requires a separate event record. Record only the outcome and privilege levels.

Choose **remote-access IPsec** for one managed laptop connecting to a gateway. Choose **site-to-site IPsec** for two gateways protecting traffic between office subnets. Identify the tunnel endpoints and permitted networks in each case.

## Verify a DHCP-backed access port (5.7)

Use a separate switch with one DHCP client on F0/1 and an authorized DHCP server directly attached to F0/2. Create VLAN 10 and place both ports in access mode in VLAN 10. Configure a matching server scope. Keep other devices off this exercise. On a supported IOS switch, start with snooping and port security.

```text
ip dhcp snooping
ip dhcp snooping vlan 10
interface fastethernet0/2
 ip dhcp snooping trust
 ip arp inspection trust
 exit
interface fastethernet0/1
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation shutdown
 end
```

1. Renew the client's lease. Check `show ip dhcp snooping` for VLAN 10 and its trusted server port. Match the client address, MAC, VLAN and port in `show ip dhcp snooping binding`. If no binding appears, check the server scope and support for relay information (Option 82) before proceeding.
2. With the binding present, enable `ip arp inspection vlan 10` in global configuration. The server port bypasses inspection in this isolated example because the server uses a fixed address. Keep the client port untrusted. Send normal client traffic to the server and inspect `show ip arp inspection statistics` for forwarded ARP requests. Use a fresh ARP exchange if the client already cached the server address.
3. Check `show port-security interface f0/1` for a secure port, one learned address and zero violations. Save the evidence and restore the copy. If your simulator lacks a command, mark the corresponding behavior unverified.

## Configure a WPA2-Personal test WLAN (5.9 and 5.10)

Use a separate authorized wireless lab with a joined AP, a controller, a working VLAN 20 path and DHCP. The wired course project lacks these wireless components. Treat these steps as a GUI interpretation exercise until you have a compatible controller.

1. In the WLAN list, create a profile with an unused ID and SSID `LAB-GUEST`. Map the WLAN to VLAN 20 through its interface or policy profile. Confirm the AP advertises the profile after activation.
2. In Layer 2 security, choose **WPA2**, **AES/CCMP** and **PSK** key management. Disable legacy WPA/TKIP for this profile. Enter a unique lab passphrase privately, enable the WLAN and apply the settings. Keep secrets out of screenshots.
3. Join from a test client. Confirm the controller reports the expected SSID and successful authentication. Check for a VLAN 20 lease and test the permitted gateway. Authentication failure calls for checking the security mode and saved credentials. A successful join without a lease calls for checking the VLAN path and DHCP scope. Restore the original wireless configuration.

## Next Steps

Finish the blueprint with [Automation and Programmability](/ccna/automation-programmability-apis-ansible-sdwan/), built on the services from [IP Services](/ccna/ip-services-nat-dhcp-qos-snmp/). Strengthen your fundamentals with the [CompTIA Security+ Course](/security-plus-start/) and return to the [Cisco CCNA Course](/ccna-start/).
