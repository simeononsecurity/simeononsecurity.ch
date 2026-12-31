---
title: "CompTIA SecOT+ (SOT-001): OT Incident Management"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecOT+ SOT-001 incident response. Review containment, evidence, recovery checks and notification deadlines."
genre: ["CompTIA SecOT+ Course", "OT Incident Management", "Incident Response", "PICERL", "ICS4ICS", "Digital Forensics", "Disaster Recovery", "Operational Technology", "SOT-001", "Cybersecurity"]
tags: ["CompTIA SecOT+", "SOT-001", "incident response", "PICERL", "ICS4ICS", "Incident Command System", "tabletop exercise", "loss of view", "loss of control", "loss of safety", "chain of custody", "root cause analysis", "containment", "eradication", "recovery", "lessons learned", "mandatory reporting"]
cover: "/img/cover/comptia-secot-incident-management-ot-response.webp"
coverAlt: "An industrial control room scene with a central figure analyzing screens, surrounded by team members coordinating responses. Graphs and schematics are visible in vibrant colors against a dark background."
coverCaption: "Lead OT Incident Response from Detection to Recovery"
---

**CompTIA launched SecOT+ SOT-001 on December 8, 2026.** This lesson follows domain 6 of the published version 2.1 exam objectives.

Use the [CompTIA SecOT+ page](https://www.comptia.org/en-us/certifications/secot/) for current exam details. The exercises help you practice OT decisions. They do not establish exam readiness.


[Click Here to Return To the CompTIA SecOT+ Course Page](/secot-plus-start/)

**OT Incident Management** accounts for **15%** of the SecOT+ (SOT-001) exam. This domain teaches you to respond when prevention fails. You follow a structured model, coordinate IT and OT teams, preserve evidence, and restore the process safely. *In OT, the response itself can cause harm, so every action weighs safety and physical impact, not just data recovery.*

OT incident response is different because the stakes are physical. An incident can blind operators, take away their control, or defeat a safety system, and your job is to restore safe operation as fast as possible.

## Response Model

You work from a defined model rather than improvising.

| Phase (PICERL) | Action |
|----------------|--------|
| **Prepare** | Build plans, tools, and skills before an incident |
| **Identify** | Detect and confirm that an incident is underway |
| **Contain** | Limit the spread and impact |
| **Eradicate** | Remove the threat and its artifacts |
| **Recover** | Restore systems to normal operation |
| **Lessons learned** | Review to improve future response |

The **Incident Command System (ICS)** provides a standardized command structure, and **ICS4ICS** adapts it specifically for industrial control system incidents.

## Coordination and Communication

OT incidents pull in many teams at once, so coordination is a skill the exam tests directly. Safety comes first, which can mean calling for physical response before cyber response.

- **Cybersecurity and physical response** may both be needed, including **emergency services** and an **emergency shutdown (ESD)**.
- **Crisis management** leads the broad organizational response and messaging.
- **Facilities** teams handle the building, power, and physical environment.
- **IT and OT coordination** aligns two teams that think differently about uptime and safety.
- **Escalation and notification** raise the incident to the right leaders and authorities on time.

You also reach outside the organization for help through **mutual aid**.

- **Internal** teams and other sites can lend staff and resources.
- **ISACs** share sector intelligence and coordinate a common response.
- **Incident response retainers (IRRs)** pre-arrange outside expert support.

**Command roles (6.1 and 6.2)**. PICERL organizes work over time. ICS4ICS assigns authority and coordination during the event. In a plant incident, operations assesses process conditions, engineering checks dependencies and maintenance confirms equipment status. The site emergency lead coordinates physical response under the emergency plan.

**External notification** follows separate paths. A peer site might lend staff under a mutual aid agreement. Sector partners share approved observations. The notification lead checks deadlines and required recipients, including government agencies and regulators. A sector message alone does not satisfy a reporting obligation.

**Emergency escalation**. A credible threat to life triggers the site emergency plan and contact with emergency services under local procedures. Notify the shift lead and incident commander through the internal call tree. The designated operations authority handles emergency shutdown decisions under approved safety procedures.

**External contacts**. A government response agency might coordinate assistance. A regulator receives reports under a specific legal duty. Record the applicable trigger and contact for each role even if the same agency performs both functions.

## Plans, Playbooks, and Exercises

You prepare the documents and skills response depends on long before an incident.

| Document | Role |
|----------|------|
| **Incident response plan (IRP)** | Documents the overall response approach |
| **Playbook** | Guides response to a specific type of incident |
| **Runbook** | Gives detailed step-by-step operational procedures |
| **Decision matrix** | Guides choices such as declaration, shutdown, or payment |

You focus the plan on **high-value assets** and the **attack surface** that protect the process. Then you practice.

- A **tabletop exercise (TTX)** walks through a scenario in discussion.
- A **purple-team exercise** has offensive and defensive teams work together.
- A **simulation** is a realistic practice run of response.

### Prepare a loss-of-view tabletop (6.3)

A **shift supervisor** reports a blank display on a high-value line. Use a paper exercise. Mark the display, its data source and the shared support service on the approved diagram. Identify which connections add exposure and which functions depend on each service.

**Update the playbook** with the declaration authority, the alternate contact and the approved source of independent process information. Ask the next shift to locate all three without coaching. If the alternate contact fails, assign an owner, correct the call list and repeat the exercise.

**Plan revision**. Update the OT incident response plan with delegated authority, alternate communication channels and the escalation route for unavailable staff. In a purple-team review, exercise designers and defenders compare a prepared event timeline with the alerts and handoffs staff expected. Record a missed notification and repeat the paper scenario with the revised plan.

**Simulation option**. Give a training team prerecorded display updates and a simulated service outage. Ask participants to use the runbook to locate the alternate source of process information. Compare the time and escalation choice with the plan. Keep the exercise separate from live controls.

## Decisions, Triage, and Forensics

When an incident is declared, you make hard calls and gather evidence at the same time. A **flyaway kit** with **PPE** and **tooling** lets a team respond on site.

**Flyaway kit check**. Match personal protective equipment to the site hazard assessment. Include approved communications equipment, custody forms, clean evidence storage and current offline contact lists. Confirm tool approvals with the host site before travel.

Decision matrices guide three critical choices.

- **Declaration** decides when an event becomes a formal incident.
- **Shutdown** decides whether to bring the process to a safe stop.
- **Payment** decides on any ransom, with an **OFAC** check because paying a sanctioned entity is illegal.

*An OFAC consideration matters before any ransom payment. The decision matrix should route that choice to legal and leadership, never to a single responder.*

**Sanctions review**. The U.S. [Office of Foreign Assets Control advisory](https://ofac.treasury.gov/recent-actions/20210921) describes sanctions risks associated with ransomware payments. Counsel determines which rules and authorizations apply to the parties and circumstances. A responder’s checklist alone gives no legal clearance.

### Compare process and host evidence (6.4)

You then **triage** and **scope** the incident, and you protect evidence with a **chain of custody** that preserves its integrity. Advanced collection in OT goes beyond a normal disk image.

- **Historian data**, a **sequence of events**, and **operator logs** reconstruct what happened to the process.
- **Memory**, **disk**, **registry**, and **user logs** capture the host side of the attack.

Finally, **root cause analysis (RCA)** examines contributing causes so the team can reduce recurrence risk and verify corrective actions.

**Process evidence**. Historian samples show how a value changed. A sequence-of-events record orders discrete state changes, such as an alarm followed by an acknowledgment. Operator logs explain what staff observed and why they acted. Compare clock accuracy and sampling intervals before inferring which event came first.

**Reconcile the source and forwarded records (6.4 and 6.5).** Compare two synthetic exports from the same closed time window. The source lists event IDs `101, 102, 103, 104`. The forwarded log lists `101, 102, 102, 104`. Forwarding is expected to preserve each unique ID exactly once. Both exports have four rows. The forwarded export lacks `103` and repeats `102`. Preserve both records and request evidence from the forwarding path. The row counts leave the cause unresolved. [NIST OT security guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf)

**Triage and scope (6.4)** answer different questions. Triage ranks urgency by immediate danger and loss of critical functions. Scoping identifies affected sites, devices, accounts and time periods. Escalate a credible safety concern before waiting for a complete asset list.

**Evidence scope**. Separate volatile memory on a workstation, server or embedded device from persistent disk and registry records. Collection on a running controller risks disrupting the process. Use existing records when safe acquisition lacks approval. Record the missing evidence and its effect on confidence.

**Host evidence**. Workstation memory might reflect an operator session. Server memory might reflect a shared service used by several stations. A disk record preserves saved application files, while a Windows registry record helps establish configured settings. Document the source host and time before comparing records.

**Access logs** place an account in a session. Activity logs describe recorded actions during the session. Preserve source, time zone, clock offset, custodian, transfer time and integrity checks for each item. Compare operator notes and sequence-of-events records before assigning cause.

**Check the evidence transfer (6.4).** A transfer log identifies the original collector and final reviewer but omits an intermediate handoff. Preserve the original log and document the gap. Ask the custodians for records from the time of the transfer. A matching integrity check supports unchanged contents and leaves the missing handoff unresolved. [NIST incident response recommendations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)

## OT-Specific Incident Effects

OT attacks produce primary impacts you must recognize and name. The exam pairs each loss with its manipulation twin.

| Effect | What Happens |
|--------|--------------|
| **Loss of view** | Operators can no longer see the process state |
| **Loss of control** | Operators can no longer control the process |
| **Loss of safety** | Safety functions stop protecting the process |
| **Manipulation of view** | The attacker falsifies what operators see |
| **Manipulation of control** | The attacker alters commands sent to the process |
| **Manipulation of safety** | The attacker tampers with safety functions |

*Manipulation of view is especially dangerous. Stuxnet showed operators normal readings while the centrifuges tore themselves apart. Trust your independent instrumentation, not just the HMI.*

## Investigative Data Sets

You pull evidence from three data sets, each telling part of the story.

- **System documentation** reveals a **deviation from baseline**, **anomalous behavior**, or a **deviation from design**.
- **Network data** includes **flow**, **firewall**, **ICS protocol**, **pcap**, **IDS**, **deception**, **ISP**, and **syslog** records.
- **Host data** includes **disk**, **OS events**, **application logs**, **security logs**, **sudo**, and **systemd** records.

### Compare the timeline with the design (6.5)

In a **tabletop scenario**, two displays stop updating at 09:12. The historian continues recording. All times below share a verified clock. Which explanation deserves review first?

| Evidence | What the record supports |
|---|---|
| **System documentation** | Both displays share a reporting service. The historian uses a separate path. |
| **Host records** | The systemd journal records a service exit at 09:11. Application logs report a startup failure. Check sudo and security logs for related privileged activity. |
| **Network records** | Flow data and firewall logs show permitted connections. Packet captures show no fresh application replies on the observed path. |
| **Additional sources** | Compare industrial protocol events with IDS alerts and forwarded syslogs. Request ISP logs for an affected provider link. Check deception alerts only where decoy systems exist. |

**Expected finding**. Investigate the shared reporting service first. Continued historian updates help narrow the scope. They do not establish safe process conditions or explain why the service exited. Check independent indications through operations and preserve the uncertainty in the incident record.

### Distinguish an anomaly from a design discrepancy

**Baseline and design** answer different questions. A five-minute reporting delay differs from a usual ten-second interval. The delay is anomalous even if the approved design permits temporary buffering. A shared reporting service violates the design only if the approved specification requires independent services.

**Network comparison**. Industrial protocol records show whether updates arrived at the monitored point. Check IDS alert times against device messages forwarded through syslog. A decoy interaction raises a separate question about unexpected contact. Missing IDS coverage or absent deception systems leave no evidence from those sources.

**Host comparison**. Operating system events show starts and stops. Security logs show authentication outcomes. On Linux, sudo logs record elevation requests and their outcomes when configured. Compare the request time with the service exit before linking the events.

## Containment Through Recovery

You stop the spread, remove the threat, and restore safe operation in order.

*Treat the following actions as options for authorized responders. Before isolation, account suspension or disconnection, have operations check dependencies for alarms, safety functions, shared accounts and operator visibility. Follow site emergency procedures for immediate hazards.*

**Containment** limits the damage.

- **Isolate** and **quarantine** the affected systems.
- **Disconnect IT from OT** to stop a pivot.
- **Block malicious traffic** and **suspend compromised accounts**.

**Eradication** removes the threat.

- **Remove malicious components and malware** from affected systems.
- **Reset credentials** that may have been exposed.

**Recovery** brings the process back safely.

- **Restoration** returns systems to a known good state.
- A **bare metal restore** rebuilds a system from the ground up.
- A **hot swap** replaces supported hardware while the host stays powered.
- **Process validation** confirms the process runs correctly before going live.
- A **redesign** addresses the identified weakness. Validate the change and monitor for related failure paths.

After the incident, you close the loop.

- A **hot wash** or **debrief** reviews the response while details are fresh.
- A **postmortem** and **lessons learned** drive lasting improvement.
- **Mandatory reporting** satisfies **regulatory**, **insurance**, **emergency notification**, and **contractual** duties.

**Recovery choice (6.6)**. Quarantine limits contact while evidence and scope remain uncertain. If safe eradication on a critical device is infeasible, retain approved containment and plan replacement or a rebuild from trusted media. A hot swap requires explicit equipment support and site approval. Confirm process acceptance with operations before returning service.

**Check equipment support before replacing a module (6.6).** A redundant unit is available and the swap would take five minutes. The service manual requires power removal from the affected host. Rule out a hot swap and refer the job to authorized maintenance for the approved isolation and recovery plan. Confirm the alternate unit supports the required process before scheduling downtime.

**Check the restored display (6.6).** The display starts normally, but its latest sample predates the outage. Keep the return-to-service decision open. Confirm the recovery team verified the backup before use. Ask operations to compare fresh readings with an approved independent source and confirm alarm behavior against site acceptance criteria. Record the results and the authorized release decision. [NIST incident response recommendations](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)

**Reporting clocks** start according to each obligation. Record the trigger, deadline, recipient and delivery confirmation as the incident unfolds. Emergency notifications and time-sensitive reports take priority over a complete postmortem.

### Compare two fictional notice deadlines (6.6)

In a tabletop exercise, an insurance policy requires notice within **two hours of incident declaration**. A customer contract requires notice within **one hour of confirmed service impact**. The team declares the incident at 23:40 UTC on Monday and confirms impact at 00:25 UTC on Tuesday. Which notice falls due first?

**The customer deadline comes first.** Both deadlines fall on Tuesday. The customer notice is due by 01:25 UTC and the insurer notice by 01:40 UTC. The exercise log shows a customer receipt at 01:18 UTC and an unsent insurer draft. Mark the customer notice on time. Flag the open insurer notice to the designated sender and request delivery confirmation.

### Compare response options and reporting duties

**Containment choice**. Isolation limits a system’s connections. A traffic block restricts a specified flow. Account suspension limits use of an identity across dependent services. Ask operations which essential functions each option affects before seeking approval.

**Eradication choice**. Remove or replace a compromised component when its integrity is uncertain. Use approved malware remediation only where the owner supports the method and verification. Coordinate credential resets with service owners to avoid an unplanned loss of dependent functions.

**Postmortem**. Build a verified timeline, identify contributing conditions and assign each corrective action an owner and retest date. Compare the regulatory reporting record with the legal trigger. Check customer and supplier notices against contract terms separately.

## Final SOT-001 objective expansion: collection and coordination

Prepare the data collection plan before an incident. Name the approved sources, collection order, time references, responsible roles, and storage location for process historian records, controller and host logs, network evidence, and physical access events. Correlate cyber and physical observations without assuming a single cause. Record notification criteria and who evaluates mandatory reporting. Identify mutual-aid contacts and escalation paths before an event, then exercise the plan with OT operators, safety, facilities, legal, and security participants. Preserve chain-of-custody records and keep actions inside authorized scope.

Use the [final CompTIA SecOT+ objectives](https://www.comptia.org/en-us/certifications/secot/) as the current checklist.

### Choose the right incident response retainer (6.4)

An incident response retainer (IRR) reserves access to agreed support. A **third-party responder** might coordinate evidence preservation across several manufacturers. An **equipment vendor** supplies product-specific diagnostics and recovery guidance. An **insurer** might require prompt notification or an approved response firm for coverage.

Before an outage, record who activates each agreement, expected response times and limits on sharing process data. During an incident, route proposed equipment changes through the site’s operations and safety authority.

## Time technical recovery and operational release separately (6.6) {#time-recovery-and-operational-release}

The [recovery tabletop](/secot-plus-start/#return-to-service-tabletop) starts at 09:00 UTC. The exercise sets a 35-minute target for documented operational release. The display is technically available at 09:21. The 09:25 review still lacks the required backup, independent process, and release evidence.

At 09:33, the exercise follow-up records a current safety observation by the designated representatives, an independently corroborated display check, and a passed simulated alarm check. At 09:34, engineering verifies that backup B19 matches the intended gateway and documents the approved restore result on the E5 spare. At 09:38, the process owner and safety representative authorize release. These records satisfy the exercise's documented release conditions.

**Decision.** At 09:25, hold. At 09:38, record the signed tabletop release. The display took **21 minutes** to return. Verified operational release took **38 minutes**, missing the exercise's 35-minute target by **three minutes**. Preserve both times. Assign a corrective action to the owner of the validation sequence and rehearse the checks again without reducing coverage.

## Next Steps

You have completed all six SecOT+ domains. Review any that need reinforcement, starting with [OT Systems and Safety Foundations](/secot-plus/ot-systems-safety-foundations/), then test your readiness with the [CompTIA SecOT+ Practice Test](/secot-plus-practice-test/). Return anytime to the [CompTIA SecOT+ Course](/secot-plus-start/).

## Supplemental objective note

### Compare incident response retainer arrangements (6.4)

A third-party incident response retainer reserves specialist capacity under stated activation terms. A vendor retainer might cover a product investigation, while an insurer's panel arrangement can govern breach coach, forensics, and notification support. Compare scope, hours, response time, covered costs, conflicts, evidence handling, escalation, and who has authority to activate each agreement. Record the decision owner before an incident begins.
