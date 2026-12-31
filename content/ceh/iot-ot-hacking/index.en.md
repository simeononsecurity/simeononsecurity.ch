---
title: "CEH v13: IoT and OT Hacking"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master IoT and OT hacking for the EC-Council Certified Ethical Hacker (CEH v13) exam. Learn IoT enumeration with Shodan, SCADA and ICS architecture, Modbus, DNP3, default credentials, and OT defenses."
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "iot and ot hacking", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/iot-ot-hacking-security-illustration.webp"
coverAlt: "An illustration showing various interconnected IoT devices and industrial systems like smart home gadgets and SCADA interfaces, representing vulnerabilities in cybersecurity."
coverCaption: "Master IoT and OT Hacking for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**IoT and OT Hacking** targets connected devices and industrial systems in the **EC-Council CEH v13** course. This module covers IoT enumeration, operational technology weaknesses, industrial protocols, and the defenses that protect critical infrastructure. *Never probe live OT or industrial systems without written authorization, because a failed scan can stop a production line or endanger lives.*

IoT devices and operational technology often run legacy, unpatched software with weak defaults. The impact of an attack ranges from a hijacked camera to a disrupted power grid.

## IoT Attack Surface

Most IoT weaknesses follow the **OWASP IoT Top 10**. Devices ship with predictable credentials and expose management interfaces to the internet.

- **Default credentials** like `admin/admin` stay unchanged in the field.
- **Insecure firmware** ships without signing or update support.
- **Unencrypted communication** leaks credentials and telemetry.
- **Exposed interfaces** put web, Telnet, and UPnP services on public IPs.

You find exposed devices with **Shodan**, which indexes internet-facing services and banners.

```text
# Shodan search filters for exposed devices
port:23 default password
product:"IP camera" country:US
"Server: gSOAP"
```

Try the [Shodan IP lookup tool](/shodan_ip/) to see what an address exposes.

## OT, ICS, and SCADA

Operational technology runs physical processes. The CEH exam expects you to know the core terms.

| Term | Role |
|------|------|
| **OT** | Hardware and software that controls physical processes |
| **ICS** | Industrial control systems that run automation |
| **SCADA** | Supervisory control and data acquisition for remote sites |
| **PLC** | Programmable logic controller that drives equipment |

The **Purdue Model** layers OT networks from field devices up to enterprise IT. Attackers who cross from IT into OT can reach the control layer.

## Industrial Protocols

Industrial protocols were built for reliability, not security. Most send commands without authentication or encryption.
Many industrial protocols were designed for reliable process communication and have legacy deployments without modern authentication or encryption. Security depends on the exact protocol variant, device, and configured controls.

| Protocol | Weakness |
|----------|----------|
| **Modbus** | No authentication, plaintext commands |
| **DNP3** | Limited authentication in legacy deployments |
| **Modbus** | Legacy Modbus/TCP often lacks built-in authentication and encryption; Modbus Security adds TLS in supported deployments |
| **DNP3** | Legacy deployments vary; DNP3 Secure Authentication is available on supported devices |
| **Profinet** | Exposed to spoofing and replay |

An attacker who reaches a Modbus network can read and write register values directly, which changes how equipment behaves.

*OT cybersecurity is fundamentally fragile, and you can read why in [this analysis of broken ICS and PLC security](/articles/ot-ics-plc-cybersecurity-fundamentally-broken/).*

## OT and IoT Defense

| Control | Purpose |
|---------|---------|
| **Network segmentation** | Separates OT from IT and the internet |
| **Firmware hardening** | Removes default accounts and signs updates |
| **OT monitoring** | Detects abnormal commands and traffic |
| **Strong credentials** | Replaces default passwords on every device |

Segmentation is the single most effective control, since it keeps a compromised IT host away from the control layer.
Segmentation is a foundational boundary control, but it does not replace asset hardening, identity checks, safe engineering practice, monitoring, and tested recovery.

## Plan for loss of a sensor

A facilities dashboard shows a steady tank level, but the **last update** is twenty minutes old. The value might be stale. Notify the operator and follow the site procedure for independent confirmation before anyone relies on the reading.

The **controls engineer** should identify the effect of lost telemetry and the approved safe response. The network team should document dependencies on gateways and time sources. *A network isolation decision needs a safety review whenever the action affects process visibility or control.*

## Verify the deployed Modbus security variant

Legacy Modbus transports commonly lack built-in authentication and encryption, but Modbus Security adds TLS and certificate-based authentication to supported deployments. Identify the exact device, protocol variant, firmware, network path, and configured security mode. Keep OT discovery passive unless the owner and safety team approve a specific active test, window, and recovery plan.

Network reachability does not grant authorization to read or write a controller register. For an authorized assessment, identify the protocol variant and device role, confirm the approved register range and read/write permissions with the control owner, and check interlocks, process state, and rollback steps with the safety team. Use a simulator or isolated test fixture when possible. Stop before any write that could alter a live process outside the signed test plan.

Apply least exposure to OT services. Permit only required source systems, destinations, protocols, and ports across conduits. Remove unused listeners and remote administration paths, and record each exception with an owner, purpose, review date, and compensating control. Validate the rule against an approved flow inventory and a safe test path.

## Compare unexpected device activity with process evidence

An IoT gateway contacts an unapproved service after a maintenance window. Check firmware provenance, approved destinations and the device’s assigned credentials. An OT controller reports an unplanned setting change. Ask the operations owner to compare the independent sensor readings, controller history and safety limits before changing network or equipment state.

An IoT incident might expose device data. An OT incident also requires a review of physical effects and safe operation. Confirm what the specific system controls before deciding which response procedures apply.

## Escalate an IoT identity finding and an OT visibility finding {#escalate-device-identity-and-process-visibility}

In a fictional exercise, an environmental sensor appears under an unknown inventory identity. A related incident summary says an industrial display stopped updating during the same minute. The approved independent process record shows no unexpected change during its observation window.

**Worked decision.** Ask the sensor owner to reconcile device identity, enrollment, and permitted reporting. Ask the designated operations owner to verify current process conditions through the approved independent source. Preserve the display, inventory, and process records with their time ranges. Keep an unverified sensor identity, a loss of view, and a physical change as separate findings.

## Next Steps

Continue with [Cloud Computing Threats](/ceh/cloud-computing-threats/). Review the previous module on [Hacking Mobile Platforms](/ceh/hacking-mobile-platforms/), read more on [broken OT and ICS security](/articles/ot-ics-plc-cybersecurity-fundamentally-broken/), and test exposure with the [Shodan IP lookup](/shodan_ip/). Return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
