---
title: "CySA+ CS0-004 Incident Response and Management"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master incident response and digital forensics for the CompTIA CySA+ CS0-004 exam. Learn the IR lifecycle, containment, chain of custody, memory and disk forensics, malware analysis, and recovery."
genre: ["CompTIA CySA+ Course", "Incident Response", "Digital Forensics", "Malware Analysis", "Cybersecurity Analyst", "Threat Hunting", "Security Operations", "Root Cause Analysis", "Cybersecurity", "SOC Analyst"]
tags: ["CompTIA CySA+", "CS0-004", "incident response", "digital forensics", "chain of custody", "Autopsy", "Volatility", "memory analysis", "malware analysis", "containment", "eradication", "recovery", "root cause analysis", "persistence"]
cover: "/img/cover/comptia-cysa-incident-response-lifecycle-illustration.webp"
coverAlt: "An illustration of the incident response lifecycle in cybersecurity with stages represented as a circular flowchart. Visual elements include a network, a shield, and forensic tools, set against a dark background."
coverCaption: "Master Incident Response for the CS0-004 Exam"
---

[Return to the CySA+ course](/cysa-plus-start/)

**Incident Response and Management** is **24%** of the **CompTIA CySA+ (CS0-004)** exam. This module teaches you to respond to incidents from detection through lessons learned, and to collect forensic evidence that holds up. *Preparation before an incident decides how well you respond during one.*

## The Incident Response Lifecycle

Follow the structured lifecycle from preparation to review:

1. **Preparation**: plans, playbooks, tooling, and training
2. **Detection and analysis**: confirm an event is an incident
3. **Containment**: stop the spread
4. **Eradication**: remove the threat
5. **Recovery**: restore service safely
6. **Lessons learned**: improve for next time

You classify incidents by **severity**, **category**, and **impact**, then **triage** to decide scope. *A documented playbook turns a chaotic event into a repeatable process.*

## Containment Strategies

Contain fast without destroying evidence:

- **Network isolation**: move the host to a quarantine VLAN
- **Account disablement**: lock compromised credentials
- **Segmentation**: block lateral paths

*Pulling the power cord destroys volatile memory evidence, so isolate the network instead when you need forensics.*

## Order of Volatility and Chain of Custody

Collect evidence from most to least volatile: **CPU registers and cache, RAM, network state, disk, then backups and archives**.

Maintain **chain of custody** to support authentication and reliable handling. Document who collected each item, when, where it was stored, and every transfer. A matching hash supports integrity of the bytes measured at two points, but does not by itself prove the collection process or decide legal admissibility:

```bash
sha256sum disk.img > disk.img.sha256
```

## Disk and Memory Forensics

Image first, analyze a verified copy. A trained responder identifies the source by model, serial, and size, uses a suitable write blocker when required, and chooses a separate destination with enough free space. Record tool version, time, source and destination identifiers, acquisition method, and hashes. A copied command using a guessed `/dev/sdX` device can overwrite evidence. Practice the full workflow on disposable lab media before handling an incident device.

- **Autopsy** and **FTK** analyze disk images for files, deleted data, and timelines
- **Volatility** analyzes memory captures for running processes, injected code, and network connections

A memory image reveals what disk forensics misses: decrypted data, in-memory-only malware, and active connections.

## Malware and Root Cause Analysis

Analyze suspicious files two ways:

- **Static analysis**: inspect strings, hashes, and headers without running it
- **Dynamic analysis**: detonate it in a sandbox and watch behavior

Trace the incident to its origin with **root cause analysis (RCA)**. Identify the **initial access** (often phishing or an exposed service), then map how the attacker moved and persisted.

## Identifying Persistence

Attackers stay resident through known mechanisms. Check each:

- **Registry run keys** and scheduled tasks on Windows
- **cron jobs** and systemd units on Linux
- New services, startup folders, and web shells

## Eradication and Recovery

Remove the threat, then restore safely:

- **Eradicate**: remove malware, close the entry point, and rebuild compromised systems from known-good images
- **Recover**: restore from clean backups and monitor closely for reinfection

*Restore from a backup taken before the compromise, since a recent backup may already contain the malware.*

**Choose a restore point (3.3).** A Monday backup predates the first alert on Tuesday. The start of the incident is unknown. Check the backup for signs of compromise and corruption before use. If Monday's copy fails, assess the previous copy and report the additional data gap. Validate the restored service and reconcile missing work with its owner before reopening. [NIST incident response recovery guidance](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)

## Coordination and Review

Coordinate with **legal**, **HR**, and **executives** during response, and meet **breach notification** obligations on time. After recovery, run a **post-incident review** that captures what worked, what failed, and which controls to add. Hunt for recurrence across the defined systems and time window. Record observation gaps and evidence for the recovery decision.

**Check whether the evidence supports release (3.2 and 3.3).** The mailbox review finds no further unauthorized changes in the records examined. One endpoint stopped reporting during the incident. Document the missing interval and assign the endpoint review to its owner. Keep release pending if the required monitoring evidence is missing. A clean search covers the records examined. [NIST incident response recovery guidance](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf)

## Exam objective expansion: evidence acquisition and incident closure

Prioritize evidence collection by volatility and operational impact. Capture volatile memory while the system is running when the approved plan, safety conditions, and response urgency support it. Record the tool, operator, time source, command, output location, and integrity digest. For disk evidence, use an approved acquisition method, preserve the original where practical, and analyze a verified working copy. A memory image exposes running processes, injected code, and active connections. A disk image preserves files, metadata, deleted content, and system state. Neither artifact proves a complete timeline by itself.

Use the incident plan to coordinate legal, HR, privacy, and regulatory review. Notification duties depend on jurisdiction, data type, contracts, and the facts established, so document who assesses the requirement and the decision deadline. During threat hunting after initial containment, check approved endpoint, identity, DNS, proxy, and network telemetry for related activity and lateral movement. Do not broaden collection beyond the authorized scope.

Close with an after-action record that separates confirmed facts from hypotheses. Include impact, timeline, root cause confidence, containment and recovery evidence, missed detections, decisions that delayed work, owners, and due dates. Track each corrective action to verification. A debrief without assigned owners and follow-up evidence does not show that the response improved.

## Test the response plan and define release criteria (objective 3.3)

A tabletop exercise walks participants through a scenario and decisions without changing production systems. A simulation executes controlled actions in a test environment to measure technical behavior. Label the exercise type and its limits in the report.

Before a recovery system or account returns to service, confirm the approved isolation release criteria. Verify the threat is removed or contained, credentials and persistence are addressed, required patches or mitigations are applied, monitoring is ready, and the system owner approves release. A legal hold or investigation requirement can prohibit routine deletion or reset. Record the hold, custodian, and evidence-preservation method before cleanup.

Use the incident frameworks introduced in [Security Operations](/cysa-plus/security-operations/) as plans for coordinated response. The framework name alone does not prove that roles, communications, and recovery decisions were exercised.

## Compare three views of a payment incident (3.1)

A finance employee reports an unexpected bank change request. Mail records show an attachment arrived, and an audit log shows a new external forwarding rule. Which parts of the incident do these records establish?

| Framework | How to use the evidence |
|---|---|
| Cyber Kill Chain | The stages are reconnaissance, weaponization, delivery, exploitation, installation, command and control, and actions on objectives. The message supports delivery. Leave unsupported stages blank. |
| Diamond Model of Intrusion Analysis | Record the finance mailbox as the victim, the forwarding mechanism as a capability and the destination mail system as infrastructure. Leave the adversary unknown. Shared infrastructure alone gives no reliable identity. |
| MITRE ATT&CK | Map the rule to Email Forwarding Rule (T1114.003) as a possible collection technique. Check message traces before claiming collection succeeded. |

## Build a response record from the alert (3.2 and 3.3)

In this fictional case, the response plan assigns declaration and containment authority to the incident commander. The communications plan names an approved channel, recipients, notification deadlines and a backup contact. Finance owns payment decisions. The analyst owns the evidence log.

Write the mailbox playbook as a series of decisions. For each step, record the trigger, accountable role, approved action and expected evidence. Practice the decisions in a tabletop before testing the technical steps in a controlled simulation.

1. **Detect and collect.** At 09:00 UTC a sign-in succeeds. At 09:04 a forwarding rule appears. At 09:08 a security alert reaches the analyst. Preserve sign-in, mailbox and message trace logs with event IDs and time offsets. Keep enrichment separate from originals.
2. **Analyze and prioritize.** Correlate account and session identifiers. Add device ownership, approved change records and mailbox privileges. Finance denies requesting the rule. Escalate promptly because the mailbox handles payments. Record potential fraud separately from confirmed loss.
3. **Contain and notify.** At 09:12 the commander authorizes session revocation and rule suspension. Preserve the rule details and record action results. Ask finance to pause the disputed change through a trusted channel. If revocation fails, escalate to the identity owner and follow the approved fallback.
4. **Eradicate and recover.** Review other delegates, forwarding settings, credentials and recovery methods. Remove unauthorized access under the approved plan. Verify normal delivery with a synthetic message and check the trace for unintended copies. Keep restrictions in place if verification fails.
5. **Review and hand over.** Record the last confirmed activity and any gap in message history. Assign the mail owner a due date to review external forwarding policy. Send the reporting team the timeline, evidence references, impact assessment and next update time. Recheck the control before closing the action.

### Check an evidence transfer

Suppose the **custody log** shows the analyst transferred export E7 to the investigator at 09:15 UTC. The receiving copy's digest differs from the protected collection record. Preserve both records, flag the mismatch and pause analysis of the copy. Ask the custodian for a fresh verified copy. A mismatch alone leaves the cause unknown.

### Decide whether to restore access

Suppose the mail owner approves release, but a synthetic invoice still reaches an unintended recipient. **Keep the account isolated.** Preserve the failed trace and escalate to the mail owner. Repeat the test after correction and record the expected recipient, actual recipients, monitoring status and renewed approval before release.

**Run the domain checkpoint.** In the [offline analyst lab](/cysa-plus-start/#run-the-offline-analyst-lab), the open case records a successful action on a different account. Record the containment status for the approved account. Compare the follow-up action and its read-back against the same approved rule before changing the status.

For **root cause analysis**, separate the forwarding path from the reason an unauthorized change succeeded. Suppose the approved policy blocked external forwarding, but the policy assignment history shows the billing group fell outside scope after a reorganization. This explains the missing control. The original source of account access still needs investigation.

Assign the **corrective action** to the policy owner. Require a group coverage check after each reorganization. Verify coverage on the next change and retain the result with the incident record.

### Check the hold before closing the ticket (3.3)

In a tabletop exercise, the service owner approves mailbox restoration. A **legal hold** covers yesterday's mailbox export and message traces from 08:00 to 12:00 UTC. The custody inventory lists a complete export and traces ending at 11:00. Routine cleanup starts in ten minutes. What needs attention first?

**Keep the covered records out of cleanup.** Ask the evidence custodian to preserve the source records, retrieve the missing hour of traces and document coverage and custody. If the traces are unavailable, record the gap and notify the legal team. Restoration approval covers service access only. Require documented release from the designated legal owner before returning covered records to routine retention.

## Next Steps

Incident response draws on [Security Operations](/cysa-plus/security-operations/) detection and [Vulnerability Management](/cysa-plus/vulnerability-management/) findings. Document the outcome with [Reporting and Communication](/cysa-plus/reporting-and-communication/). Return to the [CompTIA CySA+ Course](/cysa-plus-start/).

Use the [CS0-004 practice test](/cysa-plus-cs0-004-practice-test/) to review Incident Response and Management objectives 3.1 through 3.3.
