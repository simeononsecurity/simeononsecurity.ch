---
title: "CompTIA SecOT+ SOT-001 Course and Recovery Tabletop"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Review 31 SecOT+ SOT-001 objectives. Use a six-domain recovery tabletop to verify safety, backup identity, and release approval."
genre: ["CompTIA SecOT+ Course", "SOT-001 Certification", "OT Security", "Operational Technology", "Industrial Control Systems", "SCADA Security", "ICS Security", "CompTIA Certification", "Critical Infrastructure", "OT Cybersecurity"]
tags: ["CompTIA SecOT+", "SOT-001", "OT security", "operational technology", "industrial control systems", "SCADA", "PLC", "DCS", "safety instrumented system", "ISA/IEC 62443", "NERC CIP", "MITRE ATT&CK for ICS", "OT risk management", "OT threat intelligence", "OT incident response", "Purdue model", "CompTIA certification"]
course_landing: true
course_keywords: ["industrial control systems", "SCADA security"]
cover: "/img/cover/index.en.md.webp"
coverAlt: "Cover image for: CompTIA SecOT+ Course: Complete Study Guide for the SOT-001 Exam"
coverCaption: "Master CompTIA SecOT+ and Secure Operational Technology Environments"
---

**SecOT+ SOT-001 is active.** CompTIA launched the exam on December 8, 2026. Start with the [published exam objectives and lesson crosswalk](#final-sot-001-objective-reference).

Use the six published domains below to plan study time. In each lesson, record the affected process, the safety constraint, and the evidence you would collect before approving a change.

| Domain | Title | Exam weight |
|--------|-------|-------------|
| 1.0 | OT Systems and Safety Foundations | 14% |
| 2.0 | OT Risk Management | 17% |
| 3.0 | OT Threat Intelligence | 14% |
| 4.0 | OT Cybersecurity Architecture, Design, and Engineering | 18% |
| 5.0 | OT Security Operations | 22% |
| 6.0 | OT Incident Management | 15% |

**Start with process safety.** For a controller update on a production line, identify who authorizes the outage, what evidence shows the line reached a safe state, and what condition triggers rollback. Revisit those decisions in the incident and recovery lessons.

**Practice with supplied records.** Reconcile [support session records](/secot-plus/ot-risk-management/#audit-the-inspection-station-records-24), check [response times against a process deadline](/secot-plus/ot-cybersecurity-architecture-design-engineering/#check-the-response-deadline-41), and compare [insurer and customer notice deadlines](/secot-plus/ot-incident-management/#compare-two-fictional-notice-deadlines-66).

Use the [field device lesson](/secot-plus/ot-systems-safety-foundations/#ot-components-and-field-devices) to distinguish a command from a position reading. Then check who may receive a [sector intelligence record](/secot-plus/ot-threat-intelligence/#final-sot-001-objective-expansion-intelligence-for-defense) and verify a [media retirement receipt](/secot-plus/ot-security-operations/#follow-a-drive-from-purchase-to-retirement).

Review [recovery account evidence](/secot-plus/ot-cybersecurity-architecture-design-engineering/#review-the-recovery-account-after-a-directory-outage-46) and [align an OT event timeline](/secot-plus/ot-security-operations/#align-an-ot-event-timeline-52) before closing the access and monitoring checks.

Complete the [return-to-service tabletop](#return-to-service-tabletop) to turn the six lessons into one shift handoff.

## Current Exam Status

SecOT+ has up to 95 multiple-choice and performance-based questions, a 90-minute time limit and a passing score of 750 on a 100–900 scale. Review the [CompTIA SecOT+ certification page](https://www.comptia.org/en-us/certifications/secot/) for current booking details.

### Final SOT-001 objective reference

CompTIA has published the [final SOT-001 objectives, version 2.1 PDF](https://lecbyo.files.cmp.optimizely.com/download/3ae2627223ac11f19647eae88d659b93). This final document confirms the six domain weights as 14%, 17%, 14%, 18%, 22%, and 15%, and objective ranges 1.1–1.5, 2.1–2.5, 3.1–3.4, 4.1–4.6, 5.1–5.5, and 6.1–6.6. Use this final PDF and its subordinate bullets as the exam checklist.

| Final domain | Weight | Numbered objective topics |
|---|---:|---|
| [1. OT Systems and Safety Foundations](/secot-plus/ot-systems-safety-foundations/) | 14% | 1.1–1.5: safety, OT components, control theory, communications and infrastructure |
| [2. OT Risk Management](/secot-plus/ot-risk-management/) | 17% | 2.1–2.5: governance, program management, risk assessment, monitoring and change |
| [3. OT Threat Intelligence](/secot-plus/ot-threat-intelligence/) | 14% | 3.1–3.4: intelligence foundations, historical events, threat landscape and defensive analysis |
| [4. OT Cybersecurity Architecture, Design, and Engineering](/secot-plus/ot-cybersecurity-architecture-design-engineering/) | 18% | 4.1–4.6: architecture, physical controls, hardware, hosts and applications, network security and identity |
| [5. OT Security Operations](/secot-plus/ot-security-operations/) | 22% | 5.1–5.5: assets, operational data analysis, remediation, vulnerability management and portable devices |
| [6. OT Incident Management](/secot-plus/ot-incident-management/) | 15% | 6.1–6.6: frameworks, OT considerations, preparation, response, data analysis and recovery |

The mapping follows the final objective titles at the numbered-topic level. Check every subordinate bullet in the official PDF against the linked lesson and record any missing explanation, scenario, or practice evidence before marking an objective complete.

The practice bank contains 765 questions. The 45 final-outline additions cover 15 concepts, including control acceptance criteria, auditability and incident data collection. Use the bank to check recall, and use the lesson cases to check whether you select and verify controls under operational constraints.

The [CompTIA SecOT+ SOT-001 Objective Review](/secot-plus-sot-001-practice-test/) adds one scenario for each of the 31 numbered objectives. Use supplied records to practice safety, authorization, verification and recovery decisions.

## Resources

Use the [published SOT-001 objective reference](#final-sot-001-objective-reference) to study the active exam. The certification page lists current exam and booking details.

- [Tips for Passing CompTIA Exams](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [CompTIA SecOT+ Practice Test](/secot-plus-practice-test/) - Test your readiness
- [Official CompTIA SecOT+ certification page](https://www.comptia.org/en-us/certifications/secot/)
- [Cybersecurity Career Playbook](/cyber-security-career-playbook-start/)
- [CompTIA Security+ Course](/security-plus-start/) - Recommended foundation
- [CompTIA CySA+ Course](/cysa-plus-start/) - Recommended for security operations
- [Additional Learning Resources](/recommendations/learning_resources/)

-----

## Domain 1: OT Systems and Safety Foundations (14%)

### [OT Systems and Safety Foundations](/secot-plus/ot-systems-safety-foundations/)

- Put **safety first**, including lockout/tagout, job safety analysis, personal protective equipment, and safety briefings and outbriefs
- Identify **OT components**, including sensors, actuators, controllers, PLCs, HMIs, variable frequency drives, intelligent electronic devices, and remote terminal units
- Distinguish **OT systems**, including SCADA, distributed control systems, safety instrumented systems, historians, engineering workstations, and manufacturing execution systems
- Understand **control logic and programming**, including ladder logic, function block diagrams, structured text, process variables, and set points
- Compare **OT protocols** by transport, including serial Modbus and DNP3, Ethernet Profinet and OPC UA, and wireless VSAT and 802.11
- Contrast **legacy and modern infrastructure**, including embedded and real-time operating systems, virtualization, software-defined networking, and cloud
- Recognize the realities of **IT/OT convergence** and the role of real-time and embedded operating systems

-----

## Domain 2: OT Risk Management (17%)

### [OT Risk Management](/secot-plus/ot-risk-management/)

- Define **risk fundamentals**, including risk appetite, likelihood, impact, inherited risk, and residual risk
- Apply **risk frameworks and standards**, including ISA/IEC 62443, NIST, and NERC CIP
- Conduct **risk assessments**, including qualitative and quantitative methods, architecture reviews, penetration tests, and adversarial emulation
- Choose **risk treatments**, including acceptance, transfer, avoidance, and mitigation
- Manage **governance artifacts**, including policies, standard operating procedures, RACI models, and risk registers
- Handle **agreements and third parties**, including MSAs, SLAs, MOUs, statements of work, and supply chain risk
- Control **change**, including change management workflows and rollback plans

-----

## Domain 3: OT Threat Intelligence (14%)

### [OT Threat Intelligence](/secot-plus/ot-threat-intelligence/)

- Use **intelligence disciplines**, including HUMINT, SIGINT, OSINT, IMINT, and MASINT
- Apply **analysis models**, including the Diamond Model, the intelligence life cycle, MITRE ATT&CK for ICS, and the ICS Cyber Kill Chain
- Study **landmark OT threats**, both direct attacks like Stuxnet, TRISIS, BlackEnergy, Industroyer, and FrostyGoop, and indirect events like Colonial Pipeline, SolarWinds, and NotPetya
- Profile **threat actors**, including nation-states, advanced persistent threats, hacktivists, cybercriminals, and intentional and unintentional insiders
- Recognize **OT threat vectors**, including removable media, phishing and vishing, lateral movement, IT-to-OT pivots, and rogue base stations
- Share and consume intelligence using **indicators of compromise, YARA, STIX, ISACs, and threat feeds**

-----

## Domain 4: OT Cybersecurity Architecture, Design, and Engineering (18%)

### [OT Cybersecurity Architecture, Design, and Engineering](/secot-plus/ot-cybersecurity-architecture-design-engineering/)

- Apply **design principles**, including least privilege, defense in depth, compartmentalization, redundancy, high availability, and operational resilience
- Secure **physical access**, including access control vestibules, biometric access, bollards, port blockers, and distribution frames
- Harden **devices**, including Secure Boot, Trusted Platform Modules, tamper detection, drive encryption, code signing, and default password changes
- Segment the **network**, including the industrial demilitarized zone, zones and conduits, VLANs, data diodes, and unidirectional gateways
- Deploy **detection and management**, including OT-aware intrusion detection, host-based controls, out-of-band management, and jump boxes
- Control **identity and access**, including RBAC, ABAC, MAC, multifactor authentication, PKI, RADIUS, TACACS+, and privileged access management

-----

## Domain 5: OT Security Operations (22%)

### [OT Security Operations](/secot-plus/ot-security-operations/)

- Build and maintain an **asset inventory** using passive, active, and manual discovery, plus a configuration management database
- Collect and analyze **operational data**, including packet captures, syslog, process logs, historians, SIEM, SOAR, and a collection management framework
- Detect threats through **baselining, threat hunting, and IDS rule tuning**
- Manage **vulnerabilities**, including triage, exposure and exploitability, software bills of materials, the National Vulnerability Database, and remediation verification
- Apply **patches and compensating controls**, including mitigating controls, version management, and scheduling planned downtime
- Secure **media and field devices**, including removable media scanning, sanitization kiosks, write blockers, media destruction, and calibration equipment

*At 22% this is the heaviest-weighted domain, so build deep hands-on familiarity with asset visibility, monitoring, and vulnerability management in OT.*

-----

## Domain 6: OT Incident Management (15%)

### [OT Incident Management](/secot-plus/ot-incident-management/)

- Follow a **response model**, including the PICERL phases and the Incident Command System adapted for ICS (ICS4ICS)
- Coordinate **response and communication**, including crisis management, IT and OT coordination, mutual aid, ISACs, and escalation
- Prepare **plans and playbooks**, including incident response plans, runbooks, decision matrices, and incident response retainers
- Practice with **exercises**, including tabletop, purple-team, and full simulation drills, plus flyaway kits
- Recognize **OT-specific incident effects**, including loss of view, loss of control, loss of safety, and manipulation of view and control
- Perform **investigation and forensics**, including chain of custody, memory capture, historian data, sequence of events, and root cause analysis
- Execute **containment through recovery**, including isolation, quarantine, eradication, bare metal restore, hot swaps, lessons learned, and mandatory reporting

-----

Work through all six domains, then test your readiness with the [CompTIA SecOT+ Practice Test](/secot-plus-practice-test/) before exam day. *SecOT+ pairs well with Security+ and CySA+, so review those foundations if you need them.* For more certification courses and hands-on playbooks, visit [Courses and Playbooks](/courses-and-playbooks/).

## Return-to-service tabletop {#return-to-service-tabletop}

You are taking over the shift in a fictional training-cell exercise. The operator display lost fresh data at 09:00 UTC and was available again at 09:21. The recovery team asks for a decision at 09:25. Read the six supplied records. Write a handoff for the process owner with the current status, evidence behind each decision, and the next verification and owner.

| What the handoff must cover | Lesson |
|---|---|
| Current safety evidence and the earlier hold observation | [Safety foundations](/secot-plus/ot-systems-safety-foundations/#verify-the-current-safety-observation) |
| Scope of the restoration approval and the separate release authority | [Risk management](/secot-plus/ot-risk-management/#match-recovery-to-approval-scope) |
| Advisory applicability to the operating gateway and the spare | [Threat intelligence](/secot-plus/ot-threat-intelligence/#match-supplier-advisory-to-revision) |
| Backup identity and spare compatibility | [Architecture and engineering](/secot-plus/ot-cybersecurity-architecture-design-engineering/#verify-recovery-backup-identity) |
| Whether two displays supply two independent observations | [Security operations](/secot-plus/ot-security-operations/#count-independent-recovery-observations) |
| Technical recovery, process validation, and release time | [Incident management](/secot-plus/ot-incident-management/#time-recovery-and-operational-release) |

**Check your handoff.** Keep the 09:25 decision on hold. The reported display recovery is a technical milestone. The owner still needs current safety evidence, verified recovery artifacts, independent process evidence, and the defined signers' approval. The follow-up package supports a signed tabletop release at 09:38. Record the **21-minute technical restoration**, **38-minute operational release**, and **three-minute miss against target** separately. Leave the cause of the display interruption open unless other evidence supports a finding.

Give your handoff one point per domain when it states the decision, cites the decisive record, and names who owns the next check or sign-off. Require all six points. Rewrite any row that treats repeated display values as independent evidence or uses a technical recovery time as the operational release time.
