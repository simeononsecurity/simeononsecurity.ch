---
title: "SecOT+ (SOT-001): OT Cybersecurity Architecture"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecOT+ SOT-001 architecture. Check response times, network boundaries, device hardening, and recovery access evidence."
genre: ["CompTIA SecOT+ Course", "OT Architecture", "Network Segmentation", "Industrial DMZ", "Zones and Conduits", "Device Hardening", "Defense in Depth", "Operational Technology", "SOT-001", "Cybersecurity"]
tags: ["CompTIA SecOT+", "SOT-001", "defense in depth", "least privilege", "industrial DMZ", "zones and conduits", "data diode", "unidirectional gateway", "network segmentation", "VLAN", "Secure Boot", "TPM", "jump box", "RBAC", "ABAC", "multifactor authentication", "privileged access management"]
cover: "/img/cover/comptia-secot-cybersecurity-architecture-design.webp"
coverAlt: "An illustration of a cybersecurity architecture for operational technology, featuring elements like firewalls, biometric access controls, and segmented networks, set against a dark background with vibrant colors."
coverCaption: "Design Resilient, Segmented OT Architecture"
---

**CompTIA launched SecOT+ SOT-001 on December 8, 2026.** This lesson follows domain 4 of the published version 2.1 exam objectives.

Use the [CompTIA SecOT+ page](https://www.comptia.org/en-us/certifications/secot/) for current exam details. The exercises help you practice OT decisions. They do not establish exam readiness.


[Click Here to Return To the CompTIA SecOT+ Course Page](/secot-plus-start/)

**OT Cybersecurity Architecture, Design, and Engineering** accounts for **18%** of the SecOT+ (SOT-001) exam. This domain teaches you to build OT systems that resist attack and keep running through one. You apply layered controls, harden fragile devices, and segment the network so a compromise on one side cannot reach the process on the other. *Architecture is where you prevent the IT-to-OT pivot you studied in threat intelligence, so give this heavily weighted domain deep, hands-on attention.*

Good OT architecture assumes a breach will happen. The goal is to contain it, keep the process safe, and keep operators in control.

## Design Principles

You start from sound principles that shape every later decision.

| Principle | Meaning |
|-----------|---------|
| **Least privilege** | Grant only the access needed to function |
| **Least functionality** | Run only the services and features the system requires |
| **Defense in depth** | Layer controls so no single failure is fatal |
| **Compartmentalization** | Isolate parts so a compromise cannot spread freely |
| **Criticality** | Protect the most important assets the most |
| **Simplicity** | Prefer simple designs that are easier to secure and maintain |
| **Interoperability** | Ensure components work together and stay compatible |

**Operational resilience** is the ability to endure and recover from disruption. It is built from four properties you should know.

- **Endurance** keeps the process running under stress.
- **Redundancy** duplicates components that take over on failure.
- **High availability** keeps systems running with minimal downtime.
- **Recoverability** restores service quickly after a failure.

A secure design also needs records and predictable timing. **Auditability** helps reconstruct events, and **observability** exposes selected system state. Deterministic processing alone does not guarantee a fixed response time. Define the required real-time deadline, measure worst-case behavior, and validate the complete control path.

*Deterministic behavior matters in OT. The system must respond predictably in time, so any control you add cannot introduce latency that breaks the process. Performance is a security requirement here, not just a convenience.*

**Design check (4.1)**. Two redundant servers share one power supply. Loss of either server leaves a spare, but loss of the supply stops both. Check common dependencies and measure failover time against the process deadline before accepting a high-availability claim.

**Measure the service and data gaps separately (4.1).** A tabletop reporting-service drill records the last recoverable data at 09:42, the outage at 10:00 and verified service at 10:24, all on the same clock. A 30-minute recovery time objective passes at 24 minutes. A 15-minute recovery point objective fails because the recoverable point is 18 minutes before the outage. Record the interval for reconciliation and repeat the drill after the data protection change. [NIST OT security guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf)

### Check the response deadline (4.1)

A simulator repeats the same decision for identical inputs and starting state. The design requires **every response within 20 milliseconds**. Four recorded times from input arrival to output delivery are 12, 13, 14 and 21 milliseconds. Should you accept the design?

**Withhold approval.** The average is 15 milliseconds, but the last response misses the deadline by one millisecond. A repeatable decision alone gives no timing guarantee. Keep the late trace and its load conditions. After correction, repeat the simulator test under the same load and check each response against the deadline.

## Physical Access Control

Physical security is a frontline OT control because touching a device often defeats network defenses. You layer perimeter, room, and cabinet controls.

| Control | Purpose |
|---------|---------|
| **Access control system** | Badges, fobs, readers, biometrics, and turnstiles that gate entry |
| **Access control vestibule** | Reduces tailgating when paired with monitoring and operating procedures. It does not guarantee one-person passage. |
| **Room and cabinet security** | Locked rooms, locked cabinets, and cable locks on equipment |
| **MDF and IDF protection** | Securing the main and intermediate distribution frames where wiring lands |
| **Surveillance** | Video, motion sensors, and a spectrum analyzer to detect rogue wireless |
| **Fences and bollards** | Perimeter barriers that stop people and vehicles |

A **walkdown** is a physical inspection of the facility to confirm the environment matches the documented design and to spot unauthorized devices or connections.

**Physical walkdown (4.2)**. Trace the protected cable route from the main distribution frame to the intermediate distribution frame and locked cabinet. Compare door reader events with video and motion detection records. A spectrum analyzer shows radio energy. Check the approved wireless inventory before attributing an unfamiliar signal to an unauthorized device.

**Entry sequence**. A fence marks and restricts the perimeter. Bollards limit vehicle access. At a staff entrance, a reader checks a badge or fob. A biometric check compares a physical trait with an enrolled reference. A turnstile controls passage. Review emergency egress with the safety lead before approving the layout.

**Cable route**. The main distribution frame concentrates major connections. An intermediate distribution frame serves a smaller area such as a floor. A locked main room still leaves cabling at risk if local closets lack access controls.

## Hardware Hardening

You harden each device against tampering and unauthorized code before and after deployment.

| Control | Protection |
|---------|-----------|
| **Secure Boot** | Allows only trusted, signed code to run at startup |
| **Root of trust / TPM** | A Trusted Platform Module stores keys and verifies system integrity |
| **Tamper detection** | Reveals or responds to physical interference |
| **Drive encryption** | Protects data stored on the device |
| **Firmware updates** | Apply tested vendor firmware to close known flaws |
| **Port lockers and blockers** | Physically block unused USB and network ports |

You also manage how a device behaves and connects.

- A **PLC operating mode** such as run, program, or remote controls how a PLC accepts changes. Leaving it in remote-program can let an attacker push logic.
- A **backup strategy** captures device configuration and logic so you can restore after failure.
- **Port, protocol, and service management** disables everything the device does not need.
- **Hardware access control** restricts who can physically connect to the device.
- **Secure removable media** handling prevents USB drives from carrying malware into the device.

### Review a replacement controller (4.3)

A **replacement PLC** arrives with the correct model number and a different firmware release. Before acceptance, confirm the vendor supports the saved logic and settings on the replacement. Require a versioned backup of both, protected storage and a successful restore rehearsal on approved spare equipment.

**Hardware checks** include seal condition, custody of keys, port blockers and the approved operating mode. Secure Boot checks signatures under the configured trust policy. A Trusted Platform Module protects keys and records measurements for comparison with a trusted baseline. Neither proves the restored logic meets process requirements.

**Media acceptance**. Check the drive against the approved inventory, verify custody and review the scan result before accepting a restore file. Confirm the file belongs to this controller and release. A clean scan alone provides no assurance of compatibility or origin.

## Host and Application Security

Workstations and servers in OT need IT-grade host controls tuned for fragile systems.

| Control | Function |
|---------|----------|
| **Host firewall** | Filters traffic to and from a single host |
| **HIDS** | Host-based intrusion detection that watches a host for malicious activity |
| **EPP / EDR** | Endpoint protection platform and endpoint detection and response |
| **EPM** | Endpoint privilege management that limits what local accounts can elevate |
| **Patches** | Tested updates that close software vulnerabilities |
| **Code signing** | Checks integrity and control of a signing key. Verify signer identity and key custody before trusting source claims. |

You also lock down the host configuration.

- **OS benchmarks** apply a hardened baseline such as a CIS benchmark.
- **Integrity verification** confirms files and software have not changed.
- **Deactivating debug interfaces** removes maintenance backdoors before production.
- **Read and write protection** prevents unauthorized changes to critical files.
- **Access control models** such as **role-based (RBAC)**, **attribute-based (ABAC)**, and **mandatory access control (MAC)** decide who can do what.

### Select workstation controls (4.4)

An **operator** needs read access to a recipe. A quality engineer approves revisions. Use role-based access control for job duties. Attribute-based access control adds conditions such as an approved workstation and shift. Mandatory access control enforces centrally assigned labels beyond the file owner’s discretion.

**Endpoint protection** aims to prevent unwanted activity. Endpoint detection and response supplies investigation records and response options. Test both against approved applications and timing limits. If automatic isolation would interrupt operator visibility, route the alert to an authorized responder for a safety decision.

**Release check**. Compare the host with its approved OS benchmark. Confirm debug interfaces stay disabled outside authorized maintenance, operators lack write access to protected files and the signed update matches the approved release. Document any vendor-required exception and its review date.

## Network Architecture and Segmentation

Segmentation is the heart of OT defense. You divide the network into zones and tightly control what crosses between them.

- **Segmentation** can be **physical** with separate hardware or **logical** with **subnetting** and **VLANs**.
- **Zones and conduits** is the ISA/IEC 62443 model that groups assets into zones linked by controlled conduits.
- The **industrial demilitarized zone (IDMZ)** is a buffer network between the OT and IT networks.
- A **data diode** allows data to flow in only one direction.
- A **unidirectional gateway** enforces one-way transfer in hardware.

*The IDMZ is the single most important architectural control in OT. No IT system should ever talk directly to an OT device. Traffic terminates in the IDMZ and is brokered across.*

You enforce and watch the boundary with these controls.

| Control | Role |
|---------|------|
| **ACLs and firewall policy** | Explicit allow and block lists that permit only required traffic |
| **NAC** | Network access control using MAC, certificate, or token-based checks |
| **Proxy** | Brokers and inspects traffic between zones |
| **OT-aware IDS/IPS** | Understands industrial protocols to detect and stop attacks |
| **Out-of-band management** | Administers devices over a separate network from production |
| **Wireless management** | Controls and monitors wireless access in the plant |

Internal monitoring keeps the segmented network honest. You aggregate **traffic, flow, and logs**, build a **baseline** of normal behavior, and apply **DNS security** with query logging and reverse lookups to spot suspicious resolution. You also choose the **encryption location** carefully, because encryption can blind the OT-aware sensors that protect the process.

### Review a historian connection (4.5)

A **reporting service** needs a copy of production totals. Choose a one-way export if reports require no return traffic and the transfer supports one-way operation. If acknowledgments are essential, evaluate an authenticated proxy in the IDMZ. Restrict services at both the endpoint and network boundary.

- **Explicit firewall policy** permits the approved flow and denies unrelated traffic. A block list excludes named traffic but leaves unspecified traffic subject to the remaining rules. Check enforcement between subnets and VLANs.
- **Network admission** based on a media access control address identifies a claimed address. Certificate-based checks verify a credential bound to the device. Token-based checks depend on token validity and scope.
- **Encryption location** determines visibility. Keep sensitive traffic protected in transit. Use authorized endpoint or proxy logs for application details when a passive sensor sees only encrypted traffic.
- **Baseline** the sending asset, reporting application, service user and network path. Compare flow volumes with packet timing and aggregated logs. DNS query records show requested names. A reverse lookup supplies a name for an address without proving identity.

*An intrusion detection system alerts on activity. An inline prevention system also affects delivery. Validate failure behavior and timing before approving inline enforcement.*

**Temporary admission**. A contractor’s network token expires at the end of the maintenance window. Check the permitted network, who revokes access if work ends early and whether existing sessions end with the token. Expiration alone does not establish session termination.

### Check where traffic crosses a boundary

**Subnetting** divides an IP address range into smaller networks. A virtual local area network (VLAN) separates groups of switch ports into logical broadcast domains. Review the routing and firewall policy between groups before crediting separation as an access control.

**Collection choice** depends on the question. A packet capture shows observed message timing and visible content. Flow records summarize communicating endpoints, duration and volume. Log aggregation brings firewall, application and identity events together for comparison. Document time offsets and collection gaps.

**Example baseline**. The reporting station normally sends one hourly summary through the approved proxy under a service account. Compare the asset identity, application schedule, user and network path separately. An interactive user on the expected route still warrants review.

## Identity and Access Management

You control who can do what with strong identity controls and disciplined account hygiene.

You should recognize the **account types** in an OT environment.

- A **service account** runs an application or process, not a person.
- A **shared account** is used by multiple people and is hard to attribute.
- An **individual account** belongs to one named user.
- A **privileged account** holds elevated rights and needs the most protection.
- A **local account** exists only on a single device.

*Change default passwords on every device and account before deployment. Default credentials are the first thing an attacker tries.*

You centralize and strengthen identity with these services and controls.

| Control | Function |
|---------|----------|
| **Directory services** | Central identity store with Group Policy for configuration |
| **PKI** | Issues device and user certificates through a registration authority |
| **RADIUS / TACACS+** | Centralize authentication, authorization, and accounting |
| **SSO** | Single sign-on across multiple systems |
| **MFA** | Multifactor authentication requiring two or more independent factors |
| **PAM** | Privileged access management to secure and monitor elevated accounts |

A **jump box** or **bastion host** is a hardened, controlled gateway that administrators must pass through to reach OT systems, so all privileged access is funneled and logged.

**Remote maintenance decision (4.6)**. Give a technician a named identity, multifactor authentication and time-limited access through a monitored bastion. Use a user certificate for the person and a device certificate for the workstation. The registration authority checks the enrollment request. The certification authority signs the certificate.

**Protocol choice** depends on the system. RADIUS commonly handles network admission. TACACS+ supports per-command authorization on compatible management devices. Verify the approved role, session record and expiry together. A successful sign-in alone does not establish command authorization.

**Directory controls** serve different purposes. Group Policy distributes configuration to selected users or computers. Single sign-on lets users reuse an authenticated session across approved applications. Verify access rights in each application and test any policy change against workstation requirements before broad rollout.

### Review the recovery account after a directory outage (4.6)

A tabletop exercise assumes the directory is unreachable. The approved recovery plan gives a designated operator temporary local console access to restore the operator display. The policy requires a named approval and excludes remote access for this role. Review the supplied records before signing off.

| Supplied record | Decision |
|---|---|
| The recovery console records the approved display action, and a privileged access management record identifies the operator and expiry. | The approved scope and attribution have supporting evidence. Check the post-exercise account status. |
| The historian service identity appears in a successful interactive console logon. | Flag unexpected use of the service account. Refer the record to the identity owner for review. |
| An older shared recovery identity appears in the console log. Its approval record has no person or session ID. | Leave attribution unresolved. Require the site policy's named approval evidence before counting this route as validated. |

**Verify closure.** Ask the owner to show that temporary privileges ended and normal named sign-in works again. Match the approval and performer to the action and time in the preserved local log. A restored display proves the service outcome. Account expiry and attribution need their own evidence. [NIST Guide to Operational Technology Security](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf)

## Final SOT-001 objective expansion: engineering and access

Include auditability and interoperability in architecture decisions alongside safety and availability. Record which configuration, firmware, and backup state supports a safe recovery, and test restore procedures against an approved maintenance window. Apply OS benchmarks only when the vendor and process owner approve the setting for that asset. Verify code signatures and patch provenance before installation. Firewall rules should name source, destination, protocol, direction, business purpose, owner, and review date. For wireless management and remote access, require an approved path, strong authentication, scoped privileges, logging, and a tested emergency revocation method.

Use the [final CompTIA SecOT+ objectives](https://www.comptia.org/en-us/certifications/secot/) as the current checklist.

## Verify backup identity before accepting a restore (4.3) {#verify-recovery-backup-identity}

In the [recovery tabletop](/secot-plus-start/#return-to-service-tabletop), the team evaluates backup B17 for the contingency spare. B17 passes its integrity check. Its signed manifest identifies a different simulator gateway. The 09:25 handoff also lacks a compatibility result for the intended spare.

**Decision.** Hold backup acceptance. The integrity check supports the recorded artifact. The manifest identifies a different restore target from the intended unit. Ask engineering for a known-good backup with matching asset and configuration identity, a supported spare revision, and an isolated restore result. Require the site process checks after technical validation.

## Next Steps

With the architecture designed, continue to [OT Security Operations](/secot-plus/ot-security-operations/) to run and monitor it day to day. Return anytime to the [CompTIA SecOT+ Course](/secot-plus-start/).
