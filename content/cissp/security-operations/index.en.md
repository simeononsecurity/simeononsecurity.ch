---
title: "ISC2 CISSP: Security Operations"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master Security Operations for the ISC2 CISSP exam. Learn investigations, logging and monitoring, configuration management, incident management, recovery, disaster recovery, and physical security."
genre: ["ISC2 CISSP Course", "Security Operations", "Incident Management", "Disaster Recovery", "Digital Forensics", "ISC2 Certification", "Information Security", "Business Continuity", "Monitoring", "Cybersecurity"]
tags: ["ISC2 CISSP", "CISSP", "security operations", "investigations", "digital forensics", "SIEM", "UEBA", "incident management", "disaster recovery", "business continuity", "physical security", "configuration management"]
cover: "/img/cover/isc2-cissp-security-operations-monitoring-incident-management.webp"
coverAlt: "A futuristic control room with a cybersecurity professional analyzing multiple screens showing data, logs, and monitoring dashboards against a dark background with vibrant colors."
coverCaption: "Master Security Operations for the CISSP Exam"
---

[Click Here to Return To the ISC2 CISSP Course Page](/cissp-start/)

**Security Operations** is **13%** in the April 2024 CISSP outline and **12.8%** in the April 2027 outline. This module covers the daily work of running security: monitoring systems, handling incidents, recovering from disaster, and keeping the business running. *This is the operational heart of the security program, where policy meets practice.*

The **13%** weight follows the April 2024 outline. For exams starting April 15, 2027, use **12.8%** and the [updated CISSP study guide](/cissp-start/#prepare-for-the-april-2027-cissp-outline).

Operations is where security lives or dies. A perfect architecture means nothing if nobody watches the logs, responds to alerts, or tests the backups. This domain teaches you to run security as an ongoing discipline, not a one-time project.

## Investigations and Digital Forensics

You conduct investigations to understand what happened and to support legal action.

**Evidence handling** uses a documented **chain of custody**. Record who collected each item, when, where, and every transfer. A gap raises questions about integrity and weight. A court determines admissibility under the applicable law and facts.

You collect evidence in **order of volatility**, capturing the most fragile data first:

1. CPU registers and cache
2. RAM and running processes
3. Network connections and ARP cache
4. Disk and swap files
5. Logs and archived media

Investigation types differ by their standard of proof:

| Type | Standard of proof | Goal |
|------|-------------------|------|
| **Administrative** | Lowest | Internal policy and HR matters |
| **Civil** | Preponderance of evidence | Disputes between parties |
| **Criminal** | Beyond a reasonable doubt | Prosecution by the state |
| **Regulatory** | Varies by regulator | Compliance enforcement |

### Validate the timeline (7.1)

A phone and a workstation show different times for one file transfer. Preserve the **original timestamps**, time zones and known clock offsets. Use a validated forensic viewer on a working copy and compare the file identifier with the application audit record and network event. Record the tool version, settings and any missing sources.

*Matching timestamps alone do not identify the person responsible.* Separate **observations** from inferences in your investigation report and document any uncertainty about event order.

## Logging and Monitoring

You watch systems continuously so you detect threats before they cause harm.

- **SIEM** (Security Information and Event Management) collects logs from across the environment, correlates them, and alerts on suspicious patterns.
- **Continuous monitoring** keeps watch on controls and configurations in real time.
- **Egress monitoring** inspects outbound traffic to catch data exfiltration and command-and-control.
- **Threat intelligence** feeds known indicators into your detection so you spot known-bad activity.
- **UEBA** (User and Entity Behavior Analytics) baselines normal behavior and flags anomalies, like a user downloading gigabytes at 3 a.m.

```bash
# Tail authentication logs for failed logins during an investigation
grep "Failed password" /var/log/auth.log | tail -n 20

# Watch active network connections for unexpected outbound traffic
ss -tunp | grep ESTAB
```

You connect monitoring back to the testing in [Security Assessment and Testing](/cissp/security-assessment-and-testing/), where log reviews confirm your monitoring captures what you need.

### Tune a noisy alert (7.2 and 7.7)

A **machine learning** model flags the payroll batch as unusual outbound traffic. Compare the job identity, destination, timing and volume with the approved schedule. A next-generation firewall with application visibility helps distinguish the payroll service from unrelated traffic on the same connection type.

Limit any **alert exception** to the verified activity and give the exception an expiry date. Replay approved sample records through a test copy of the rule. *Expect fewer routine alerts while an unexpected destination still triggers review.* Retain the source logs under the applicable schedule.

## Configuration Management

You control how systems are built and changed so they stay secure and consistent.

- **Provisioning** deploys systems from a known-good template.
- **Baselining** defines a secure standard configuration every system must meet.
- **Automation** checks or enforces the baseline at scale for devices and settings within its scope. Tools like Ansible help maintain the desired state, as covered in [Ansible for beginners](/articles/ansible-for-beginners/).

### Reconcile a baseline report

**April 2024 and April 2027, objective 7.3.** A team provisions 20 kiosks from an approved image. The current baseline requires a five-minute screen lock. An automated comparison reports 16 matches, two ten-minute settings and two missing reports. One ten-minute setting has an approved exception through Friday. Today is Thursday.

*How many kiosks match the baseline?* **16 of 20, or 80%.** The exception authorizes a temporary difference. The two silent kiosks have unknown status. Automation checks only the settings and devices within its reach.

1. Compare the inventory with the reporting devices. Restore reporting on the two silent kiosks and check their actual settings.
2. Correct the unapproved difference through change control. Verify the lock activates after five idle minutes on the affected kiosk.
3. Check the exception again at expiry. If both silent kiosks match and the correction passes, report **19 matches and one active exception** before expiry. Require a fresh result after expiry before reporting all 20 as compliant.

## Foundational Operations Concepts

These principles limit what any one person can do and reduce insider risk.

| Concept | What it does |
|---------|--------------|
| **Need-to-know** | Access only the data required for a task |
| **Least privilege** | The minimum rights to do the job |
| **Separation of duties (SoD)** | Split critical tasks so no one person controls a whole process |
| **Privileged account management** | Tightly control and monitor admin accounts |
| **Job rotation** | Move people through roles to detect fraud |
| **Mandatory vacation** | Force time off so hidden fraud surfaces |

## Incident Management

You follow a repeatable lifecycle for every incident so response is fast and consistent.

1. **Detection** identifies a possible incident from alerts or reports.
2. **Response** activates the team and contains the initial damage.
3. **Mitigation** stops the incident from spreading further.
4. **Reporting** notifies stakeholders, regulators, and law enforcement as required.
5. **Recovery** restores affected systems to normal operation.
6. **Remediation** removes the root cause so it cannot happen again.
7. **Lessons learned** reviews the incident to improve the process.

## Detection and Preventative Measures

You operate layered defenses that detect and block threats.

- **Firewalls** filter traffic by rules at network boundaries.
- **IDS/IPS** detect (IDS) or detect and block (IPS) malicious traffic.
- **Sandboxing** runs untrusted code in isolation to study its behavior safely.
- **Honeypots** are decoy systems that lure and study attackers.
- **Anti-malware** blocks known and behavior-based threats on endpoints.
- **AI-based tools** detect novel threats by learning normal behavior, a fast-moving area covered in [the state of AI in cybersecurity](/articles/state-of-ai-cybersecurity-2026/).

## Authorize an emergency patch without losing evidence

An incident affects a records service during a holiday. A vendor supplies a fix and the service owner requests immediate restoration. *Which decisions need separate evidence?*

1. **Protect the records (7.5).** Restrict access to evidence copies, record media transfers and protect files in storage and transit. Coordinate collection with the incident lead so urgent safety actions proceed.
2. **Prioritize the fix (7.8).** Confirm the affected build, exposure, business impact and available compensating controls. If a patch risks an outage, document a temporary restriction with an owner and expiry.
3. **Control the change (7.9).** Use the emergency approval path. Capture the previous configuration, pilot the fix and define the rollback trigger before rollout. Record any deviation from normal review.
4. **Verify recovery (7.10 to 7.13).** Check the installed version, repeat the control check and reconcile a sample transaction with the process owner. Compare elapsed time and the restored data point with the recovery objectives. Schedule a follow-up exercise if the incident left the alternate site untested.

### Decide whether to expand a patch pilot

**April 2024 and April 2027, objectives 7.8 and 7.9.** An emergency change approves a patch on one pilot node. The release plan requires the patched build and a successful test invoice before any rollout to the second node. The change record says to drain the pilot from service if invoice processing fails.

| Record | Observed result |
|---|---|
| **Patch inventory** | Pilot runs the fixed build. The second node runs the previous build. |
| **Pilot service check** | Health check replies. A synthetic invoice remains queued past the acceptance deadline. |
| **Release record** | One pilot approval. No approval for the second node. |

**Stop expansion and follow the drain plan.** The installed build satisfies the pilot version check. The missing invoice result fails the change acceptance test. Record the second node as open and keep the existing mitigation in place. Compare invoice acceptance at the next pilot with the documented pass condition. Require a fresh rollout decision after both checks pass.

## Recovery, Disaster Recovery, and Continuity

You plan for failure so the business survives it. Two metrics drive every recovery decision:

| Metric | Defines |
|--------|---------|
| **RTO** (Recovery Time Objective) | How fast you must restore a system |
| **RPO** (Recovery Point Objective) | How much data you can afford to lose |

You choose a **recovery site** based on cost and speed:

| Site type | Ready in | Cost |
|-----------|----------|------|
| **Hot site** | Minutes to hours | Highest |
| **Warm site** | Hours to days | Medium |
| **Cold site** | Days to weeks | Lowest |

**Backup strategies** balance speed and storage. A full backup is complete but slow. Incremental backups are fast but slower to restore. The **3-2-1 rule** keeps three copies on two media types with one offsite.

You test **Business Continuity (BC)** plans with increasing realism:

1. **Read-through** of the plan on paper
2. **Tabletop** discussion of a scenario
3. **Walkthrough** step by step
4. **Simulation** of a realistic event
5. **Parallel** test running the backup site alongside production
6. **Full interruption** that fails over completely, the most thorough and most disruptive

### Size the alternate site (7.10 through 7.13)

Two sites each process **600 orders per hour** at peak. One surviving site supports 900. With demand unchanged, the backlog grows by 300 orders per hour. A cloud backup supplies records, while a **capacity agreement** specifies how much extra processing power the provider reserves and how soon staff receive access.

*If extra capacity arrives after two hours, how many orders await processing?* The queue holds **600 orders**. Restoring capacity to 1,200 per hour only keeps pace with new demand. At 1,500 per hour, staff clear the backlog in two more hours, assuming steady arrivals and no other bottlenecks.

During a **parallel exercise**, have the recovery lead verify capacity with synthetic orders while operations staff rehearse manual intake and reconciliation. Record the decision to activate the plan, update stakeholders and check notification duties with counsel. Assign an owner to revise the plan and train staff before the next exercise.

**Disaster recovery (7.11)** restores the order service. **Business continuity (7.13)** keeps orders moving during the outage. Before returning to normal operations, reconcile manual orders against restored records, resolve duplicates and obtain business approval to end manual intake.

## Physical Security and Personnel Safety

You protect facilities and people because *human life always takes priority over assets*. You use access controls, cameras, lighting, and guards, and you plan for evacuation and safety. You also watch for **insider threats**, using behavior analytics and separation of duties to catch malicious or careless employees.

## Include traveler safety and identity abuse in response plans (7.15)

Travel guidance should include a trusted contact path, emergency numbers, device loss reporting, and a way to request help without exposing a traveler to additional risk. Duress procedures need a discreet signal and a clear response owner. For MFA fatigue, deny unexpected prompts, report the event, revoke exposed sessions when appropriate, and verify any credential or factor reset through a trusted channel. Do not approve a prompt to quiet repeated requests.

## Separate backup copies from alternate processing capacity (7.10 and 7.12)

Onsite and offsite copies protect recoverable data. An alternate processing site supplies facilities or systems for continued operations. One does not automatically provide the other. Record copy location, isolation, recovery time, transfer method, and restore test evidence separately from alternate-site readiness.

Name an accountable owner to report each test's status, evidence, exceptions, and remediation date. A scheduled test that lacks a result or owner is not a completed continuity test.

## Coordinate a service outage (7.1, 7.2, 7.4, 7.5, 7.7 and 7.10 through 7.15)

1. **Preserve evidence.** Correlate a mobile device alert, workstation record and network log by time zone and event identifier. Document collection authority and custody. Encrypt evidence in transit and at rest, restrict access to the media and log each handoff.
2. **Check detection quality.** Ask the managed security provider which events its service-level agreement covers. Use threat hunting to check whether similar events preceded the alert. Compare an AI-generated alert with primary records before changing intrusion detection and prevention thresholds. An isolated network of decoys, or honeynet, supplies another observation point.
3. **Choose a recovery design.** High availability aims to minimize downtime. Fault tolerance sustains service through a specified failure. Quality of service (QoS) prioritizes critical traffic during congestion. Verify standby capacity against peak demand and agree on a manual fallback with business owners.
4. **Plan communications.** During a tabletop exercise, assign a spokesperson, an alternate contact method and a decision owner for required notifications. Check perimeter entry and internal room access separately. Include social media disclosure risks in staff training and record follow-up actions after the exercise.

### Choose where to enforce a rule (7.7)

An **allowlist** permits approved entries and rejects other entries by default. A **denylist** blocks named entries and leaves unlisted entries subject to the remaining policy. For a kiosk with three approved applications, an allowlist also stops an unfamiliar fourth application. Plan an approval path for software updates.

A **web application firewall (WAF)** inspects HTTP requests where application content is visible. A network firewall might permit HTTPS to a server while the WAF rejects an unexpected request method. The application still needs to check whether the signed-in user owns the requested record.

## Review a payroll alert (April 2027 objectives 7.2, 7.4, 7.5 and 7.7)

A **data loss prevention (DLP)** rule flags a payroll export headed to an unfamiliar destination. The alert records a policy match. Check the recorded action and transfer status before reporting whether any data left the organization.

| Question | Evidence to request |
|---|---|
| Who reviewed the alert? | A **security orchestration, automation and response (SOAR)** workflow links the original alert to a case, assigns a reviewer and records approvals. Check the acknowledgment and escalation times. |
| Which systems saw the event? | **Endpoint detection and response (EDR)** records activity on the workstation. **Extended detection and response (XDR)** correlates available endpoint, identity and other telemetry. Check which sources supplied records. |
| Which provider owns the response? | A **managed security service provider (MSSP)** triages alerts within its contract. A **distributed denial-of-service (DDoS) scrubbing service** filters disruptive traffic to preserve availability. Check the contracted scope before routing the case. |

**Defense in depth** combines independent controls. Limit export privileges, require separate approval and monitor transfers. If the approval workflow fails, check whether the other controls still restrict access and record events.

**Protect the evidence copy.** Restrict the analyst’s workspace while records are in use. Encrypt the transfer and the stored archive. Before media reuse or disposal, check retention and legal holds, then document the approved sanitization method and verification.

## Measure recovery (April 2027 objectives 7.10 through 7.13)

An **immutable backup** restricts alteration or deletion for a retention period. **Encryption** protects confidentiality. Check both properties independently. Restore a sample into an isolated location with authorized key access and compare the recovered records with the expected inventory.

In a fictional service report, two failures interrupt **300 operating hours**. The team resolves the incidents in 30 and 90 minutes. Its baseline is 180 operating hours between failures and 45 minutes to resolve an incident.

| Measure | Calculation | Comparison |
|---|---|---|
| **Mean time between failures (MTBF)** | 300 operating hours divided by 2 failures gives 150 hours | Failures occurred more often than in the baseline. |
| **Mean time to resolve (MTTR)** | 120 minutes divided by 2 incidents gives 60 minutes | Resolution took 15 minutes longer on average. |

*Did both incidents meet a 75-minute resolution target?* **No.** The 60-minute average met the target. The 90-minute incident exceeded it. Use the same start and end events for each interval. Track service restoration separately if resolution includes work after service returns.

**Exercise check.** During a parallel test, a simulated outage interrupts the normal staff messaging channel. Send urgent safety instructions first through the designated alternate channel. Record the internal recovery update and assign a spokesperson to rehearse any required external notice with fictional recipients. Compare delivery times and missed acknowledgments before revising the plan.

## Decide when to stop manual intake (7.12 and 7.13) {#decide-when-to-stop-manual-intake}

The [grant-intake continuity exercise](/cissp-start/#grant-intake-continuity-exercise) records an outage at 09:00 UTC. Staff accept a first manual submission at 09:14. The restored application accepts a permitted test submission at 09:40. At 09:46, the reconciliation record shows two manual receipts mapped to restored submissions and one receipt awaiting reconciliation.

**Decision.** The 14-minute manual result meets the 30-minute intake target. The 40-minute permitted submission result meets the 45-minute recovery target for that path. Continue the approved manual intake procedure while the unmatched receipt, reviewer independence, and cross-department access check remain open. Obtain the business owner's documented acceptance before retiring the manual process.

Give the intake owner the unmatched receipt reference and have them verify the original receipt time and authorized review group. Have the business owner communicate the active intake channel while reconciliation continues. Record the technical recovery time, the unresolved continuity conditions, and the actual time of business acceptance when obtained.

## Next Steps

Finish the course with [Software Development Security](/cissp/software-development-security/), then ground operations in [Security and Risk Management](/cissp/security-and-risk-management/) and verify controls with [Security Assessment and Testing](/cissp/security-assessment-and-testing/). Return to the [ISC2 CISSP Course](/cissp-start/).
