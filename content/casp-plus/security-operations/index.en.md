---
title: "CompTIA SecurityX (CAS-005): Security Operations"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecurityX monitoring, response, and forensics. Reconcile approval evidence and measure alert delivery in a claims-service cutover."
genre: ["CompTIA SecurityX Course", "Security Operations", "Threat Hunting", "Threat Intelligence", "Incident Response", "Malware Analysis", "SIEM", "CASP+", "Enterprise Security", "Cybersecurity"]
tags: ["CompTIA SecurityX", "CASP+", "CAS-005", "security operations", "SIEM", "SOC", "threat hunting", "threat intelligence", "STIX", "TAXII", "YARA", "Sigma", "Snort", "malware analysis", "reverse engineering", "incident response", "digital forensics", "root cause analysis", "vulnerability management", "CVSS", "order of volatility", "PICERL", "chain of custody", "OSINT", "ISAC", "honeypot"]
cover: "/img/cover/comptia-securityx-cas-005-security-operations-monitoring-response.webp"
coverAlt: "An illustration of a high-tech security operations center with multiple monitors displaying security analytics. Silhouettes of professionals are engaged in monitoring activities in a dark setting with vibrant blue and green accents."
coverCaption: "Master Security Operations for the CAS-005 Exam"
---

[Click Here to Return To the CompTIA SecurityX Course Page](/casp-plus-start/)

**Security Operations** is **22%** of the **CompTIA SecurityX (CAS-005)** exam. This domain covers how you detect, hunt, analyze, and respond to threats using data, tooling, and threat intelligence. *SecurityX expects you to analyze evidence and recommend action, not just name a tool.*

Operations turns telemetry into decisions. You normalize logs into signal, hunt for what alerts missed, share intelligence in standard formats, and reconstruct what happened after a breach. Strong operational practice directly shortens attacker dwell time — every hour matters.

## Monitoring and Response

### SIEM Architecture and Usage

A **SIEM** (Security Information and Event Management) platform aggregates, normalizes, and correlates logs from across the environment.

| SIEM Capability | What it does |
|----------------|-------------|
| **Event parsing** | Normalizes log fields from heterogeneous sources into a common schema |
| **Correlation** | Matches patterns across multiple events; triggers alerts when thresholds are met |
| **Audit log reduction** | Filters high-volume noise events so analysts focus on meaningful data |
| **Behavior baselines** | Establishes normal patterns so anomalies — unusual login hours, rare processes — stand out |
| **UEBA** | User and Entity Behavior Analytics; detects insider threats through statistical deviation |

A well-tuned SIEM reduces alert volume through aggregation, enrichment, and threshold tuning. Poorly tuned SIEMs generate thousands of false positives per day, causing alert fatigue.

### Test alert delivery from source to analyst (4.1)

A dashboard shows fewer alerts after a migration. Check the reporting population before concluding risk fell. Of 100 expected devices, 92 reported within the monitoring window. Record **92% source coverage** and assign the eight missing devices to their owners. Compare trends across the same reporting population and time period.

During a controlled check, ten distinct test events should each trigger one alert and one notification. The SIEM receives ten, the rule matches nine and the duty queue receives seven. *Where did the three missing notifications go?*

- **One missed match** needs a parsing and rule review. Compare the normalized event with the source record.
- **Two delivery failures** need a routing check. Compare alert identifiers with queue receipts and suppression records.
- **False positives** require a separate set of benign events. The ten expected matches alone give no false-positive rate.

Set retention to cover the required investigation period and verify retrieval from the archive. Index event identifiers for fast lookup and restrict the index to authorized analysts. For a restricted file alert, correlate data loss prevention (DLP) records with application reads, endpoint activity and cloud security posture management (CSPM) findings. A permissive storage setting shows exposure. A recorded transfer to an unauthorized recipient changes the priority and response.

**Verify retrieval of originals (4.1).** A dashboard reduces three audit records to one total. Policy requires 90 days of source record retrieval. On day 60 the archive returns only the summary. Mark the retrieval check failed. Require all three original records in their original order and verify timestamps before closing the finding. [NIST SP 800-53 Rev. 5, AU-7 and AU-11](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

### SOC Tiers and Models

| Model | Description |
|-------|-------------|
| **In-house SOC** | Full internal team; highest control, requires investment in staff and tooling |
| **MSSP** | Managed Security Service Provider monitors on your behalf; faster to stand up |
| **Hybrid** | Internal team handles Tier 2 and 3 escalations; MSSP handles Tier 1 triage |
| **MDR** | Managed Detection and Response — combines EDR tooling with SOC service |

```bash
# Surface the top source IPs hitting a web server log during initial triage
awk '{print $1}' /var/log/nginx/access.log | sort | uniq -c | sort -rn | head -20

# Find failed SSH login attempts in auth.log
grep "Failed password" /var/log/auth.log | awk '{print $11}' | sort | uniq -c | sort -rn | head -10
```

## Vulnerability Management

You run a continuous vulnerability management program to systematically find, prioritize, and remediate weaknesses.

| Phase | Activity |
|-------|---------|
| **Discover** | Scan with Nessus, Qualys, or OpenVAS to identify assets and vulnerabilities |
| **Prioritize** | Use CVSS base score, exploit availability (EPSS), and asset criticality |
| **Remediate** | Patch, reconfigure, isolate, or accept risk with documented justification |
| **Verify** | Re-scan to confirm the fix applied correctly |
| **Report** | Track SLA compliance and trend vulnerability counts over time |

**Interpret the score correctly (4.2).** The Exploit Prediction Scoring System (EPSS) estimates the probability of observing exploitation of a published vulnerability in the wild over the next 30 days. Evidence of available exploit code and evidence of an incident on your system are separate findings. Check applicability, asset criticality and remaining exposure before setting the repair deadline.

### CVSS Scoring

**CVSS** (Common Vulnerability Scoring System) v3.1 scores vulnerabilities 0.0–10.0:

- **Base score** — intrinsic characteristics: attack vector, attack complexity, privileges required, user interaction, CIA impact.
- **Temporal score** — adds exploit maturity and remediation status.
- **Environmental score** — adjusts for your specific environment and asset value.

*The exam tests CVSS as a prioritization tool. A CVSS 10.0 on an isolated internal server matters less than a CVSS 7.0 on internet-facing infrastructure. Always combine CVSS with asset criticality.*

Treat the comparison as an example. Check the affected build, actual attack path, service criticality and available compensating controls before deciding which finding comes first.

## Analyzing Vulnerabilities and Attacks

You recognize attacks by mechanism so you can recommend the right mitigation.

| Attack | Mechanism | Root cause |
|--------|-----------|------------|
| **SQL injection** | Attacker input runs as SQL query | Lack of parameterized queries |
| **Command injection** | Input passed unsanitized to a shell | Lack of input validation |
| **XSS (stored)** | Malicious script saved and rendered to other users | Missing output encoding |
| **XSS (reflected)** | Script reflected from server in response | Missing output encoding |
| **CSRF** | Forged request sent using victim's authenticated session | Missing CSRF token |
| **SSRF** | Server-side request to attacker-specified URL | No URL allowlist on server-side fetch |
| **Deserialization** | Crafted serialized data triggers code execution on deserialize | No type checking, no class allowlist |
| **Race condition (TOCTOU)** | State changes between a check and its use | Non-atomic operations on shared resources |
| **Weak cipher** | Outdated algorithm broken by modern attacks | TLS config allows RC4, 3DES, or export ciphers |
| **Path traversal** | `../` sequences read files outside the web root | Missing path canonicalization |

## Applying Mitigations

You fix root causes. Controls that treat symptoms leave the underlying vulnerability exploitable through a different path.

- **Input validation** rejects malformed input at ingestion. Drives SQL injection and command injection prevention.
- **Output encoding** neutralizes data before rendering. Stops stored and reflected XSS.
- **Parameterized queries / prepared statements** prevent SQL injection by separating code from data.
- **CSRF protection** for cookie-authenticated state changes includes server-side checks for the expected token on each covered endpoint.
- **CSRF tokens** help verify that a request carries an expected session-associated token, but do not prove user intent or a legitimate UI origin.
- **Least privilege** limits the blast radius of any compromised component.
- **Secrets management** keeps API keys and credentials in a vault (HashiCorp Vault, AWS Secrets Manager), not in code.
- **Defense in depth** layers controls so no single failure produces a breach.

### Choose a fix based on the failure (4.2)

| Review finding | Corrective action and evidence |
|---|---|
| A legacy parser uses a deprecated function with a buffer overflow risk | Replace the unsafe operation with a memory-safe alternative. Require boundary checks and passing regression tests. |
| Two workers approve the same refund | Use an atomic state transition. A thread-safe helper alone leaves a gap between a separate check and update. Confirm one approval per refund. |
| A directory group gives former contractors access | Remove obsolete membership, review inherited grants and verify effective access after synchronization. |
| A build contains an embedded secret | Revoke the exposed value, rotate dependent credentials and use a managed secret reference in the replacement image. |
| A supplier warns of a poisoned package or possible implant | Suspend the affected release. Verify provenance and trusted signatures, reconcile dependencies and obtain an approved replacement through the incident process. |

**Track the whole deployment.** A patched operating system leaves the hypervisor, firmware and reusable system images on separate maintenance schedules. Remove unused services under least functionality. Replace unsupported dependencies and verify the next deployment uses the corrected image.

When a policy service fails, **fail secure** by denying an unverified payment. For emergency egress, **fail safe** means preserving escape under applicable life-safety requirements. Identify the harm each decision must prevent before selecting a default.

## Threat Hunting and Threat Intelligence

### Threat Hunting

Threat hunting is proactive: you search for attackers who are already present but have not triggered alerts. Every hunt starts with a **hypothesis**.

| Hunting approach | How it works |
|-----------------|-------------|
| **Hypothesis-based** | Pose a theory ("attackers are using scheduled tasks for persistence"), then search for evidence |
| **Intel-based** | Start from a known TTP or IOC from threat intelligence, search for its artifacts in your data |
| **Anomaly-based** | Baseline normal behavior, then surface statistical outliers |
| **Adversary emulation** | Simulate a real threat actor's TTPs to test detection coverage |

**Honeypots** and **honeytokens** expose decoy assets. Access is worth investigation, but scans, testing, indexing, and configuration mistakes also trigger alerts. Correlate the event with identity, source, and change records before declaring an intrusion. For a passive detection example, see the [ESP32 Wi-Fi canary project](/articles/esp32-wifi-canary-passive-wifi-threat-detection-2026/).

### Threat Intelligence Sources

| Source | Type | Examples |
|--------|------|---------|
| **OSINT** | Open-source | Shodan, VirusTotal, WHOIS, social media |
| **Dark web monitoring** | Closed-source | Ransomware leak sites, criminal forums |
| **ISAC** | Sector-specific sharing | FS-ISAC (financial), H-ISAC (healthcare), E-ISAC (energy) |
| **Commercial TI feeds** | Vendor-curated | Recorded Future, Mandiant, CrowdStrike Intel |
| **Internal telemetry** | First-party | Your own SIEM, EDR, and network flows |

### Decide whether two reports corroborate a claim (4.3)

A threat intelligence platform (TIP) groups two vendor reports under one indicator. Both cite the same original bulletin. Count one independent source. Record its collection date, reliability history, confidence and sharing restrictions. A second vendor repeating the bulletin adds no independent confirmation.

An **indicator of compromise** such as a file digest supports a lookup for a specific artifact. An **indicator of attack** describes behavior, such as a service identity unexpectedly requesting interactive access. Compare identity logs with approved changes, user behavior analytics and known exercise windows. If the behavior predates the bulletin, investigate the earlier activity without assigning an actor from the report alone.

### Intelligence Lifecycle

Good threat intelligence follows a cycle: direction, collection, processing, analysis, dissemination, feedback. The exam tests whether you can identify which phase a described activity belongs to.

## Sharing Indicators of Compromise

You share IOCs in standard formats so automation and partner organizations can act on them immediately.

| Standard | Role | Format |
|----------|------|--------|
| **STIX 2.1** | Structured language to describe threat objects, relationships, and campaigns | JSON |
| **TAXII 2.1** | API-based transport protocol for distributing STIX bundles | REST/HTTPS |
| **Sigma** | Log-based detection rule format. Deployment needs a compatible backend and matching log fields. | YAML |
| **YARA** | Pattern matching to identify malware files and processes by strings or byte patterns | Custom |
| **Snort / Suricata** | Network intrusion detection signatures | Rule-based |

**Check conversion support first.** A [Sigma backend](https://sigmahq.io/docs/digging-deeper/backends.html) translates a rule into a specific query language. If your SIEM lacks a compatible backend, plan a manual translation and review before testing the rule.

*STIX describes the intelligence; TAXII moves it. Both appear on the exam together.*

**Validate a translated detection (4.1 and 4.3).** A shared Sigma rule expects a process creation event with a parent image. The destination log stores only the child name. A successful conversion leaves the rule without a required field. Check a known matching event and a benign comparison. Mark the hunt inconclusive until the relevant telemetry reaches the search platform.

## Incident Response

### The PICERL Phases

CompTIA uses the **PICERL** model for incident response:

| Phase | Key activity |
|-------|-------------|
| **Preparation** | Build playbooks, train team, deploy tooling before an incident occurs |
| **Identification** | Detect and confirm that an incident is occurring |
| **Containment** | Isolate affected systems to stop spread while preserving evidence |
| **Eradication** | Remove malware, close the vulnerability, and remove persistence mechanisms |
| **Recovery** | Restore systems to production from clean backups; validate operations |
| **Lessons Learned** | Post-incident review; update playbooks and controls |

*The PICERL framework lists containment before eradication. In a live incident, coordinate the sequence with the response plan, safety needs, and evidence preservation.*

### Containment Strategies

| Strategy | When to use |
|----------|------------|
| **Network isolation** | Cut the host from the network to stop lateral movement |
| **Forensic image before wipe** | Preserve evidence when legal or compliance requirements exist |
| **Credential rotation** | Rotate all credentials that may have been exposed |
| **Emergency patching** | Patch the exploited vulnerability immediately if exploiting continues |

## Digital Forensics

### Order of Volatility

Evidence must be collected from most volatile to least volatile to maximize what you capture.

**Set the collection order.** Use the table as an example. Protect people and essential operations first. Within the approved response plan, weigh evidence value, volatility and collection effort. The first row assumes separate platform support for register and cache evidence. Volatility analyzes saved memory images. [Order of volatility](https://www.rfc-editor.org/rfc/rfc3227#section-2.1), [NIST forensic guidance](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) and [Volatility documentation](https://volatility3.readthedocs.io/en/latest/getting-started-windows-tutorial.html)

| Order | Data type | How to collect |
|-------|-----------|---------------|
| 1 | CPU registers, cache | Platform-specific capture with documented register or cache support |
| 2 | RAM contents | Live memory dump |
| 3 | Network connections, ARP table | `netstat`, `ss`, `arp -a` |
| 4 | Running processes | `ps`, `tasklist`, process tree |
| 5 | Open files / handles | `lsof`, `handle` |
| 6 | File system (disk) | Forensic image (dd, FTK Imager) |
| 7 | Logs and config | Copy log files; preserve timestamps |
| 8 | Archived / remote logs | SIEM export, cloud log archive |

*A reboot changes or clears live artifacts such as active processes, in-memory buffers and open connections. Check saved captures and external records for independent evidence.*

Rebooting destroys the previous live state. Copies already captured by authorized tools or independent telemetry sources still provide evidence. Verify which records survived. Acquire memory with a supported collection tool before using an analyzer such as Volatility. CPU registers and cache require separate hardware or platform support.

**Choose the evidence after a restart (4.4).** A dispatch workstation restarted before responders arrived. The endpoint collector retained a process record from one minute before restart, and a switch retained connection metadata. Preserve both and record each source's clock offset. Mark the prior memory image unavailable. The process record supports a reported execution, and the switch record supports observed traffic. Neither establishes the contents of the old process memory.

### Forensic Analysis Techniques

- **Malware analysis (dynamic)** runs samples in a sandbox (Any.run, Cuckoo) to observe file writes, network connections, and process behavior.
- **Malware analysis (static)** disassembles or decompiles code to understand logic without executing it. Uses IDA Pro, Ghidra, or strings analysis.
- **Volatile storage analysis** examines RAM for injected code, decrypted strings, network sockets, and running processes.
- **Non-volatile storage analysis** examines disk images for persistence mechanisms, deleted files, browser history, and registry hives.
- **Metadata analysis** reads file creation times, last-modified timestamps, author fields, and GPS coordinates embedded in images.

Only a trained responder should image evidence, under the organization's collection procedure. Confirm the source disk by serial number and size, attach a tested write blocker when appropriate, choose a separate destination with enough space, and record both paths before starting. An incorrect `dd` destination overwrites evidence. After acquisition, hash the saved image and record the hash with the tool version, operator, time, and custody entry:

```bash
sha256sum acquired-evidence.img > acquired-evidence.sha256
```

For more on file hashing in Linux, see [how to get hashes of files on Linux](/guides/how-to-get-hashes-of-files-on-linux/).

### Assess a cloud workload report (4.4)

During a preparedness exercise, a **cloud workload protection platform (CWPP)** reports an unexpected process in a short-lived container. The container disappears before collection. Preserve its workload identifier, deployment record, image digest, network flows and identity audit events. Record the missing volatile state and the limits on recovery.

| Evidence | Supported conclusion |
|---|---|
| A sandbox detonation report lists a file and an outbound connection | These observations supply candidate indicators. Check for matching host and network records in the affected period. |
| A reverse engineering report compares native binaries and managed bytecode | Disassembly describes instructions. Decompilation estimates higher-level logic. Shared code supports variant matching with limited confidence about authorship. |
| A backup contains the same file | Verify the backup date, integrity and source. Recover a copy into an isolated location and preserve the original. |

An employee identity appears in the deployment log. Before escalating an **insider threat** allegation, compare the approval record, service delegation and session history. A recorded identity alone leaves human intent unresolved. End the exercise by assigning an owner to preserve workload evidence automatically before the next shutdown.

### Chain of Custody

Document who collected each item, when, where, how it was stored, and every transfer. A custody gap raises questions about integrity and weight. A court or other decision maker determines admissibility under the applicable rules. Use a suitable write blocker and verify the acquisition method before collecting disk evidence.

## Timeline Reconstruction and Root Cause Analysis

A **timeline** orders every event across all data sources — logs, memory artifacts, network flows, disk timestamps — so you see the attacker's path from entry to action. Tools like Plaso (log2timeline) automate timeline construction from multiple artifact types.

**Root cause analysis** finds the underlying failure that allowed the incident. Common root causes include:

- Unpatched vulnerability exploited via phishing.
- Misconfigured access control granting excessive privilege.
- Credential reuse from a third-party breach.
- Supply chain compromise in a software update.

A post-incident writeup that only documents symptoms rather than root cause leaves the same door open for the next attacker.

## Operations Exam Tips

- Order of volatility: collect RAM before disk, network state before file system. Any question about what to capture first should trigger this knowledge.
- PICERL places containment before eradication as a response framework. Responders adapt the sequence to safety, evidence preservation, and the incident plan. Document any departure and its reason.
- STIX describes intelligence; TAXII transports it.
- CVSS score alone is not enough for prioritization — always factor in asset criticality and exploit availability.
- Hypothesis-based hunting: you start with a theory, then search. This distinguishes hunting from alert-response.
- Keep a chain-of-custody record for evidence. Missing transfers weaken authentication and weight. Admissibility depends on the jurisdiction and case.

## Reassess priority as evidence changes

An isolated server with a **10.0 severity score** manages emergency dispatch. A public server with a **7.0 score** runs a build outside the vendor's affected range. *Which system needs attention first?*

**Exposure review (4.2)** starts by verifying the affected versions. Confirm the public server's build and document the exclusion. Check the dispatch server's maintenance connections, available workarounds and operational impact. Coordinate mitigation with its owner.

**Incident evidence (4.4)** changes the decision if dispatch activity looks abnormal. Preserve available volatile state when safe. If safety requires immediate shutdown, record the reason, time and lost evidence. Retrieve independent network and identity logs and compare clock offsets before ordering events.

## Validate event identity, reporting coverage, and delegated authority (objective 4.1 and 4.2)

Deduplicate repeated events with a stable event identity built from source, event identifier, entity, and occurrence time. Do not discard distinct actions that happen close together. Check source heartbeat and last-seen time so a silent device is not mistaken for a device with no alerts.

A confused deputy uses its own authority to perform an action requested by a caller who lacks that authority. Before delegated automation acts, bind the request to the caller, verify the caller's permission for the specific resource and action, and preserve the decision evidence. A valid service credential does not make every caller's request valid.

**CSRF token limit:** A CSRF token helps a server check that a request carries an expected secret associated with a session. It does not prove user intent or that the request originated from a legitimate visible interface. Also use appropriate SameSite cookies, origin checks, authorization, and transaction confirmation for sensitive actions.

For email or audio/video evidence, preserve the original source, collection method, timestamp context, and available metadata. Corroborate claims with independent records. Metadata can be absent, altered, or generated by a tool, so it does not prove authenticity by itself.

Volatility analyzes an acquired memory image. It is not the memory acquisition tool. Record how the image was collected, its hash, time, host, and custody before analysis.

### Compare decoy alerts with network history (4.3)

A **honeynet** is a network of decoy systems. Isolate the decoys from production and identify expected monitoring traffic before escalating an alert. **Real Intelligence Threat Analytics (RITA)** analyzes network records such as Zeek logs. Unlike a detection rule language, RITA is an analysis tool.

If a decoy receives connections at regular intervals, compare the source, timing and destination with the approved monitoring schedule. A scheduled health check and an unexpected connection pattern deserve different responses. Record any gaps in sensor coverage before drawing conclusions.

## Evaluate an external incident report (objectives 4.1, 4.3 and 4.4)

- **Triage.** A bug bounty program defines eligible reports and reward terms. Separate duplicate submissions from confirmed findings on the dashboard. Track severity, owner and time to resolution.
- **Intelligence.** Counterintelligence considers whether a source is trying to mislead the investigation. Operational security (OPSEC) limits what public updates reveal about internal detection coverage. Corroborate claims with independent records.
- **Evidence.** Preserve original email headers and distinguish trusted mail gateway records from sender-supplied fields. Code stylometry compares patterns across samples. Shared libraries and build tools weaken attribution. A Joint Test Action Group (JTAG) interface supports hardware testing and debugging. Refer device evidence to an authorized specialist who understands the risk of altering state.

## Reconcile a Finding With Evidence From Two Layers (4.1 and 4.2)

A dashboard marks every endpoint healthy. The alert queue shows duplicate events, and the inventory shows two unmanaged laptops. Compare unique device identifiers and last report times before calculating coverage. Use the actual number of reporting devices as the numerator and all expected devices as the denominator. Record duplicate events and missing records separately. A partner report, vulnerability scan, endpoint log and application audit record describe different observation points. Check date, retained data and affected asset before combining their conclusions.

For an application review, distinguish bounds and memory safety, atomicity and concurrency safety. An atomic state update protects the relationship among related changes. A thread-safe component supports concurrent calls according to its contract. A memory-safe implementation still needs authorization, secrets handling and trusted dependencies. Require a defensive test of the corrected policy with authorized and denied requests, then verify the deployed build and evidence period.

Compare fail-secure and fail-safe behavior in the supported service design. An authorization failure might deny a request by default. A safety system might need to enter an approved safe state to protect people. Assign ownership of each failure mode to the system or safety owner and record observed behavior during a controlled acceptance check.

## Interpret an Intelligence Package or Evidence Report (4.3 and 4.4)

Separate a vetted intelligence partner, an industry information sharing and analysis center, and reporting from an internal exercise. Give each report its source, release restrictions, time window and confidence. Compare an indicator of compromise, such as a file digest, with an indicator of attack, such as a suspicious sequence supported by time-stamped records. Corroborate both against local evidence without relying on attribution from a single report.

An email header can record delivery and authentication events. A host report can record which account and process accessed a file. Network records show the path observed by a sensor. Compare time references, acquisition scope and preserved hashes before combining those records. For hardware evidence, identify the asset owner and approved acquisition procedure. Keep data recovery and the original evidence copy separate, and record which claims the results actually support.

### Build a triage view around the decision (4.1)

Compare network flows, system events, user sign-ins and application activity over the same period. Track missing reporters separately from low activity. If a partner reports a rejected transfer, compare the partner’s reported timestamp and destination with the local firewall decision and application audit record. Verify a published vulnerability record against the installed build and current scan evidence before counting affected assets.

For the duty dashboard, put source coverage, alert delivery failures and confirmed incidents in separate series. Group records by asset type and criticality. A malware finding on a system holding restricted data needs a review of containment, confirmed impact and residual risk. Record who made the priority decision and which evidence would change it.

Replay 20 benign test events through the same parser and rule used for the ten expected alert events. If two benign events match, the observed false-positive rate in the benign set is 10%. Measure failed notification delivery separately from incorrect rule matches.

### Match the safeguard to the affected path (4.2)

For an application with a server-side fetch feature, require approved destinations and enforce the service’s egress policy. A valid user session gives no authority for a fetch to a restricted service. A safe implementation validates requests and enforces authorization at the service boundary. Confirm approved requests still work and attempts to reach prohibited destinations are denied using synthetic records.

For an obsolete library or an unapproved binary, track affected builds and current deployment separately. An allowlist restricts which software runs. A verified signature supports integrity and publisher checks. Neither substitutes for dependency maintenance. If the service stores sensitive records, limit access to the data and its encryption keys separately. Use an access-controlled index for deletion and incident lookups, and include derived indexes in retention decisions.

### Reconcile an unknown source and two clocks (4.3 and 4.4)

For internal reconnaissance, compare an unfamiliar source in existing network records with the approved asset inventory, exercise schedule and monitoring service records. Review ownership before treating the source as unauthorized.

A host records a configuration change at 10:03 UTC. Its measured clock offset at the event time was two minutes fast. A synchronized gateway records a policy violation at 10:02 UTC. Record both original times and place the normalized host event at 10:01 UTC. Sequence alone gives no proof of cause. Compare the approved change, observed setting and enforcement results to distinguish the triggering action from the missing safeguard.

### Compare an alert with the correct baseline (4.1 and 4.3)

An application’s login rate doubles at the start of a shift. Compare against previous shift openings for the same service and user population. Compare the host process history and network flow volume separately. Expected sign-ins alongside a new privileged process still warrant review of the process evidence.

In ATT&CK terms, a tactic describes an objective, a technique describes a method, and a procedure describes a specific observed instance. A detector reports an unusual scheduled process. Check the approved maintenance records before treating the observation as evidence of persistence. Public reporting about a leak and access to a restricted forum have different provenance and collection conditions. Record which source the analyst inspected.

### Explain different timestamps on a media copy (4.4)

A video export records a creation time later than the camera event. Compare original capture metadata, the export or transcode log, and the recorded time zone. Preserve both copies and label the times by source. An export timestamp alone gives no evidence of when the recording started.

## Count distinct events before triage

**Event parsing and duplication (4.1).** Two applications each assign unique event numbers within a test run. Both send records to a security information and event management (SIEM) system. The source schema defines `D` as denied and `A` as allowed. All four records below share the same timestamp and test account.

| Source | Event number | Collector | Source result | Parsed result |
|---|---|---|---|---|
| Orders | 41 | East | D | Denied |
| Orders | 41 | West | D | Denied |
| Billing | 41 | East | A | Denied |
| Orders | 42 | East | D | Denied |

*How many distinct denials belong on the dashboard?* **Two.** Both collectors forwarded Orders 41. Orders 42 records a separate denial. Billing 41 uses the same number as Orders 41, but its source result shows an allowed action.

Preserve all four raw records. Correct the Billing parser and group copies by source and event number within this run. Replay the sample and expect **three distinct events, two denied and one allowed**. Grouping by timestamp and account alone would collapse all three actions into one.

## Verify claims alert delivery (4.1 and 4.4) {#verify-claims-alert-delivery}

An analyst checks the [claims rollout failure](/casp-plus/security-engineering/#verify-claims-policy-rollout). The staging exercise requires an approval without a current authorization decision to reach the analyst queue within **30 seconds** of the source event. The system clocks are synchronized in the exercise.

| Evidence for request C32 | Supplied result |
|---|---|
| Authoritative claim ledger | At 14:08:11 UTC, C32 changed to approved without a current decision. |
| Collector receipt | At 14:08:30 UTC, the collector received the ledger event. |
| Analyst queue | At 14:08:56 UTC, the alert became visible to the analyst. |
| Settlement report | The supplied report's coverage ends before the C32 event. |

**Worked decision.** Alert delivery took **45 seconds** from the ledger event to the analyst queue. The 19 seconds to collection and the 26 seconds after collection both count. Report a **15-second miss**. Preserve all original timestamps, the source record, its collector receipt and the queue entry under the same request reference. The settlement report ends too early to establish whether a payment followed. Request authoritative settlement evidence covering the relevant period before reporting financial impact.

Retest by replaying a synthetic unexpected-approval event and an ordinary authorized-approval event through the same staging collection path. Expect the first event to alert within 30 seconds and the ordinary event to stay out of this alert queue. Record the source, collection and queue times. For the ordinary event, record the observation window and the queue result. Return to the [cutover decision](/casp-plus-start/#claims-service-cutover).

## Next Steps

You have now covered all four SecurityX domains. Test your readiness with the [CompTIA SecurityX Practice Test](/casp-plus-practice-test/), then return to review weak areas:

- [Governance, Risk, and Compliance](/casp-plus/governance-risk-compliance/) — for frameworks, risk math, and threat modeling
- [Security Architecture](/casp-plus/security-architecture/) — for Zero Trust, cloud design, and resilient systems
- [Security Engineering](/casp-plus/security-engineering/) — for cryptography, hardware roots of trust, and IAM

Review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/) before exam day, and explore more courses at [Courses and Playbooks](/courses-and-playbooks/).
