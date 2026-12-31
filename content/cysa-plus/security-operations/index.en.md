---
title: "CySA+ CS0-004 Security Operations and Threat Intelligence"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master security operations and threat intelligence for the CompTIA CySA+ CS0-004 exam. Learn the SOC, threat intelligence, MITRE ATT&CK, log analysis, SIEM tuning, traffic analysis, and threat hunting."
genre: ["CompTIA CySA+ Course", "Security Operations", "Threat Intelligence", "SIEM", "Threat Hunting", "SOC Analyst", "Log Analysis", "MITRE ATT&CK", "Cybersecurity Analyst", "Network Security"]
tags: ["CompTIA CySA+", "CS0-004", "security operations", "threat intelligence", "MITRE ATT&CK", "Diamond Model", "cyber kill chain", "SIEM", "log analysis", "threat hunting", "EDR", "STIX", "TAXII", "SOC", "network traffic analysis"]
cover: "/img/cover/security-operations-center-soc-cybersecurity-illustration.webp"
coverAlt: "A Security Operations Center with multiple analysts working at desks, monitoring screens filled with colorful graphs and alerts against a dark background."
coverCaption: "Master Security Operations for the CS0-004 Exam"
---

[Return to the CySA+ course](/cysa-plus-start/)

**Security Operations** is the largest domain on the **CompTIA CySA+ (CS0-004)** exam at **34%**. This module teaches how a **Security Operations Center (SOC)** detects threats through intelligence, log analysis, SIEM tuning, traffic analysis, and proactive hunting. *This is the daily work of a cybersecurity analyst, so learn the workflow, not only the terms.*

## The SOC and the Alert Lifecycle

A **SOC** monitors and responds around the clock. Analysts work in tiers:

- **Tier 1** triages alerts and escalates real incidents
- **Tier 2** investigates and contains
- **Tier 3** hunts, reverse-engineers, and tunes detections

An alert moves through a lifecycle: **generation, triage, investigation, escalation or closure**. Record the evidence for confirmed, false and unresolved outcomes.

Measure the **share of false alerts** in your own queue before assuming a majority. If analysts clear 12 of 60 alerts as false, confirm 18 and leave 30 unresolved, only 20% of the queue has a confirmed false verdict. Keep the unresolved group separate.

## Threat Intelligence

**Threat intelligence** turns raw data into context you act on.

- **Indicators of compromise (IoCs)** are artifacts left behind: malicious IPs, file hashes, domains, registry keys
- **Indicators of attack (IoAs)** describe behavior in progress, such as a process spawning PowerShell that downloads a payload
- Intelligence comes in three levels: **tactical** (IoCs for detection), **operational** (campaigns and TTPs), and **strategic** (business risk for leadership)

You share intelligence in standard formats: **STIX** structures the data and **TAXII** transports it between organizations.

## Threat Actors and TTPs

Know who attacks and how:

- **Nation-states** pursue espionage with patience and resources
- **Organized crime** chases money through ransomware and fraud
- **Hacktivists** disrupt for a cause
- **Insiders** abuse legitimate access

Their **tactics, techniques, and procedures (TTPs)** are more durable than IoCs. An attacker changes IP addresses easily but rarely changes their core technique.

## Frameworks: ATT&CK, Diamond, Kill Chain

Three models map adversary behavior, and they complement each other.

- **MITRE ATT&CK** is a matrix of real-world tactics and techniques. Each technique has an ID, for example **T1059** (Command and Scripting Interpreter) and **T1566** (Phishing). You map alerts to technique IDs to measure coverage.
- The **Cyber Kill Chain** breaks an attack into seven sequential phases from reconnaissance to actions on objectives.
- The **Diamond Model** links four vertices: adversary, capability, infrastructure, and victim.

*Use the kill chain to describe stages, ATT&CK to describe specific techniques, and the Diamond Model to pivot between related intrusions.*

## Log Analysis

You correlate evidence across many sources. Learn what each log tells you:

| Source | What you look for |
|--------|-------------------|
| Endpoint/EDR | Process creation, parent-child chains, persistence |
| Firewall | Allowed and denied connections, port scans |
| DNS | Lookups to known-bad or newly registered domains |
| Proxy/web | Downloads, command-and-control beacons |
| Authentication | Failed logins, impossible travel, off-hours access |

A suspicious Windows event chain looks like this:

```
4688  New process: powershell.exe  parent: winword.exe
      CommandLine: powershell -enc SQBFAFgA...
```

*Word spawning an encoded PowerShell command is a classic macro-based attack, which maps to ATT&CK T1059.001.*

## SIEM: Correlation and Tuning

A **SIEM** aggregates logs, **normalizes** them into common fields, and **correlates** events into alerts.

A correlation rule in plain terms:

```
IF failed_logins > 10 from one source IN 1 minute
   FOLLOWED BY a successful login from that source
THEN raise "possible brute force success"
```

A Splunk-style query that counts failed sign-ins over the selected search period:

*The query below checks only the failure count.* To verify the **full sequence**, check event times and the later success in the source records.

```
index=auth action=failure | stats count by src_ip | where count > 10
```

**Alert tuning** removes noise. You suppress known-good sources, adjust thresholds, and add context so analysts trust the queue. *An untuned SIEM buries real incidents under thousands of false positives.*

## Network Traffic Analysis

Inspect traffic to find what logs miss:

- **Wireshark** and **tcpdump** capture and decode packets
- **Zeek** turns traffic into rich connection logs
- **NetFlow** summarizes who talked to whom, how much, and when

Look for **beaconing** (regular small connections to one host), large outbound transfers, and connections to newly registered domains.

```bash
sudo tcpdump -n -i eth0 'tcp port 443 and host 203.0.113.10'
```

## EDR and Endpoint Analysis

**Endpoint detection and response (EDR)** records process trees, network connections, and file changes. You trace an alert backward to the initial access and forward to lateral movement. Watch for **living-off-the-land** tools such as `certutil`, `rundll32`, and `wmic` used in unusual ways.

## Email and Phishing Triage

Read the **message headers** and delivery records to assess the sending path and authentication results:

- **SPF** checks whether the connecting host is authorized to send for the evaluated envelope identity.
- **DKIM** validates the signature for the included headers and covered body content against the signing domain.
- **DMARC policy** communicates the domain owner's requested treatment for messages that fail DMARC evaluation.
- **DMARC** checks whether passing SPF or DKIM results align with the visible `From` domain, then tells receivers how to handle failures

*A failed DMARC result on a message claiming to be from your CEO is a strong phishing signal.*

**DMARC alignment clarification:** A DMARC pass requires at least one passing SPF or DKIM result aligned with the visible `From` domain. A message fails DMARC when neither authentication method passes with the required alignment. An SPF or DKIM pass for a different domain alone does not establish DMARC alignment.

**Separate sender evidence from intent (1.2 and 1.3).** A genuine staff bulletin forwarded by a mailing list fails DMARC. Check the original delivery record before calling the bulletin fraudulent. A passing result supports use of the author domain. The individual writer and their authority still need verification. Estimate email's share of incidents from a defined incident set and time period. [DMARC security and forwarding considerations](https://www.rfc-editor.org/rfc/rfc9989.html#section-4.1)

Track ingestion delay, event-time versus collection-time, clock synchronization source, and retention window before making a timeline claim. A missing event might reflect source loss, delayed ingestion, expired retention, or a parser issue. Distinguish model poisoning, which alters or corrupts model behavior through training or feedback data, from prompt injection, which supplies hostile instructions at inference time.

**Check clock uncertainty (1.1).** A sign-in shows 09:00:12 UTC on a clock measured ten seconds fast. A mailbox change shows 09:00:06 UTC on a clock measured three seconds fast. Subtract the offsets on working copies. The corrected times are 09:00:02 and 09:00:03. With two seconds of uncertainty on either side of each reading, the intervals overlap. Preserve both originals and report the event order as unresolved. [NIST log management guide](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-92.pdf)

## Threat Hunting

Hunting is proactive. You start with a **hypothesis**, not an alert:

> "If an attacker used a scheduled task for persistence, I will find unusual task creation events in the last 30 days."

You then query telemetry, compare against a **baseline**, and investigate deviations. Hunting finds the threats that slipped past automated detection.

## Cloud Monitoring and Automation

Cloud platforms log control-plane actions (CloudTrail-style logs) you review for risky API calls and new IAM grants. **Cloud security posture management (CSPM)** flags misconfigurations such as public storage buckets. Automate repetitive triage with scripts and SOAR playbooks so analysts spend time on judgment, not copy-paste.

## Exam objective expansion: validate AI-assisted analysis

Treat an AI-generated log summary as an analyst lead, not as the source record. Preserve the original events and query, then verify every timestamp, account, host, and inferred relationship against the underlying telemetry. Check for prompt injection in attacker-controlled fields, unsupported claims, omitted events, and exposure of sensitive data to an unapproved service. Record the model and data handling boundary when policy requires it. An analyst remains responsible for incident severity, containment, and escalation.

## Normalize evidence and intelligence before an automated handoff (1.3–1.5)

Preserve the original event, then label the format accurately. EVTX is a Windows event-log container. JSON, XML, and YAML are structured text formats with different syntax and schema expectations. A SIEM parser or detection rule must match the actual event source and format. Keep raw records available when normalized fields are missing or ambiguous.

MISP and OpenCTI organize threat-intelligence indicators and relationships. Record source, confidence, first-seen time, expiration, and context before using an indicator in detection. An IP address without context is weak evidence. The Pyramid of Pain ranks indicators by how costly they are for an adversary to change, from hashes and IPs toward tools, TTPs, and behavior. Higher placement does not make an indicator conclusive.

A webhook can hand a reviewed alert to a SOAR platform or ticketing system. Before enabling automated action, verify authentication, destination, payload minimization, retry behavior, idempotency, and the approval boundary. Keep containment or account changes behind the required human or policy gate. Record a synthetic test event and the resulting ticket or workflow identifier.

## Trace a payment alert across systems (1.1)

A supplier asks finance to change a bank account. A cloud audit log shows a new mailbox forwarding rule. Which systems hold evidence about the change?

| Boundary | Evidence to collect |
|---|---|
| Logging | Configure audit sources for sign-ins, rule changes and exports. Compare source counts with ingestion counts. Restrict writes to the archive and verify integrity against protected digests. Check clock synchronization and retention before interpreting gaps. |
| Operating system | Compare the hardening baseline with installed services, running processes and file permissions. On Linux, distinguish system configuration under `/etc` from logs under `/var/log`. A change to the critical account file `/etc/passwd` needs an owner and change record. |
| Cloud-native workload | A virtual machine has a guest operating system. Containers share a host kernel and often disappear during replacement. Preserve instance identifiers, deployment history and application programming interface (API) requests outside short-lived workloads. |
| Device | Mobile device management (MDM) shows phone enrollment, compliance and policy changes. Endpoint telemetry links laptop activity to a process and user. Verify which device held the session. |
| Network | In a hybrid cloud, trace requests across local and hosted services. Zero trust network architecture (ZTNA) evaluates access to each resource. Secure access service edge (SASE) combines network connectivity and cloud security controls. Compare access decisions with gateway traffic. |
| Identity | Authentication verifies identity, such as a passkey sign-in. Authorization grants actions through roles or policies. Privileged access management (PAM) records elevated sessions. Store service secrets in a managed vault and review retrieval and rotation records. |
| Data | Encrypt traffic in transit and storage at rest. Limit decryption rights and use data loss prevention to flag unusual exports. An authorized session still needs review for misuse. |

Operational technology (OT) controls physical processes. Industrial control systems (ICS) include controllers and supervisory control and data acquisition (SCADA) systems for remote monitoring and control. If a shared identity reaches a plant, coordinate with the operator and use existing passive records. An unplanned isolation risks interrupting production.

## Separate suspicious activity from routine changes (1.2)

Use the payment request as a fictional case. Compare each clue with normal activity and seek a second source.

- **Email and identity.** A lookalike supplier domain suggests typosquatting. A URL shortener obscures the destination. Use approved mail gateway records to inspect the redirect history. Business email compromise (BEC) also occurs through genuine accounts. Verify payment instructions by a known phone number. Check impossible travel against corporate VPN exits before linking unauthorized access to account compromise.
- **Network.** An unregistered device contacting many systems on unexpected ports suggests a rogue device or service enumeration. Compare network admission records with the approved inventory and maintenance calendar.
- **Host.** A CPU spike, unauthorized software, a changed startup file or an unexpected script warrants a process-tree review. Legitimate system utilities, often called living off the land binaries (LOLBins), also serve administrators. Compare the parent, user and timing with approved work.
- **Application and cloud.** A sudden service disruption after a configuration change warrants a deployment check. Compare unusual API calls, new cloud resources, identity grants and outbound volume with billing and storage access records. A large transfer raises an exfiltration question. Confirm the destination, data and authorization before reporting a leak.

### Which system changed?

Suppose a laptop process reads 40 invoices and sends 12 MB to a storage service. The **endpoint record** links the process to the files. A matching upload record identifies the destination. Check the recipient and approved transfer list before reporting data exfiltration. A scheduled backup also reads invoices in bulk.

The **application audit log** shows a billing user exporting 40 invoices after months of single-invoice requests. Check for an approved month-end task. Separately, a cloud audit event shows a new public sharing policy on the destination. The owner denies approving the change. Record the **unauthorized configuration** and review access logs for signs of resource compromise. Public access alone leaves actual downloads unknown.

### Compare the sign-in and mailbox records (1.2)

Two sign-ins for a billing clerk appear 2,000 miles apart at 09:00 and 09:04 UTC. Both source addresses match approved VPN exits. The gateway log ties both sign-in connections to the clerk's managed laptop and records the exit switch at 09:03. At 09:06 the mailbox audit log shows a new rule forwarding invoices to an external address. The clerk's change ticket authorizes a copy to an internal archive. Which finding needs escalation?

The exit switch explains the **impossible travel** alert. A copying error might explain the unexpected address, but the destination falls outside approval. **Escalate the forwarding rule** to the mail owner. Match the rule change to a session and check message traces for external delivery. The rule alone proves neither account compromise nor delivery.

## Choose evidence for the payment investigation (1.3)

Use approved local copies or existing reports. Keep private messages, files, identifiers and hashes out of public services unless disclosure has approval.

| Question | Evidence and limits |
|---|---|
| What did the message contain? | CyberChef decodes an encoded field for inspection without needing to execute the result. MXToolbox reports mail and DNS settings. Current settings alone cannot establish the sender at delivery time. |
| Did the device connect? | Compare Snort or Suricata detection alerts with Zeek connection records. Inspect a saved packet capture with Wireshark or tcpdump for timing and direction. Encrypted traffic limits payload visibility. |
| Is the destination suspicious? | WHOIS supplies registration context. AbuseIPDB collects abuse reports. IP geolocation (Geo-IP) estimates location. Shared hosting and VPNs limit attribution. Compare Open Threat Exchange (OTX) reports with dated MISP or OpenCTI relationships. |
| Did the file run? | Strings extracts readable text. YARA matches patterns. A VirusTotal report summarizes vendor verdicts. Joe Sandbox or Cuckoo Sandbox reports describe behavior in an isolated environment. Verify execution on the affected device with EDR. |
| Is the behavior unusual? | Extended detection and response (XDR) combines signals across sources. Compare MDM status and user and entity behavior analytics (UEBA) alerts from systems such as OpenUBA with the user's normal work. |

For a saved Windows EVTX event, compare the original fields with an XML export and the SIEM's normalized JSON record. Check the names and types against the detection rule's YAML configuration. PowerShell reads Windows event records, Python joins structured exports by event ID and time, and a shell script counts records across local files. A regular expression such as `^invoice-[0-9]+$` matches `invoice-42` and excludes `invoice-old`. Preserve rejected rows for review.

**Check the earlier SIEM example.** The query counts failures per source across the selected search period. The result lacks both a one-minute window and a later success check. Eleven failures spread across an hour fail the stated rule. Eleven failures within 45 seconds followed by success from the same source meet the sequence. Compare account IDs before concluding one person generated every event. Likewise, an encoded command launched by Word warrants investigation. Check approved automation history before assigning intent.

### Compare three saved records

| Record | Observation |
|---|---|
| **Endpoint event** | The billing laptop started the invoice viewer at 09:02. The viewer opened connection C7. |
| **Packet summary** | Traffic on C7 reached the supplier gateway at 09:03. The payload was encrypted. |
| **Mail gateway** | The gateway blocked an attachment from a different message at 09:05. |

*Which record supports execution?* The **endpoint event** establishes a process start. The packet summary supports the destination and timing. Neither establishes which invoice crossed the connection. Preserve the message identifiers before linking the blocked attachment to the viewer.

## Decide how much confidence to place in a lead (1.4)

An advanced persistent threat (APT) pursues sustained access to a target. An insider already holds trusted access. A forwarding rule alone distinguishes neither. Compare public open-source intelligence (OSINT) with restricted provider reports and local records. Score timeliness, relevance and accuracy separately. Share only permitted indicators with their source and expiry.

- An **atomic indicator** marks one value, such as a file hash. A **behavioral indicator** describes a sequence, such as a sign-in followed by forwarding and bulk export. Collect the original events, check for benign matches and scope any detection to relevant systems.
- For **threat mapping**, link observed behavior to ATT&CK techniques. Use a heat map to distinguish tested detections, untested rules and gaps. Technique overlap alone offers weak attribution to a specific group.
- Model the payment workflow with **STRIDE**. Check sender spoofing, amount tampering, repudiation of approval, invoice information disclosure, denial of service and elevation of privilege. Pair each threat with a control, such as an independent approval record for repudiation.
- **Cyber deception** uses a decoy such as an unused synthetic mailbox. Investigate access after excluding authorized monitoring. Never route genuine invoices to the decoy.

Suppose two reports cite the same original sighting from six months ago. Count **one independent source**. A restricted, closed-source feed repeating a public report adds no corroboration. Compare the original observation with recent local mail records. An accurate report about a retired provider has little relevance to today's payment workflow.

## Coordinate triage and automate repeatable checks (1.5)

A playbook assigns decisions to the analyst, finance lead and incident commander. A runbook gives the analyst repeatable steps for preserving the message and checking mailbox history. Record ownership in one case to avoid duplicate calls.

A plug-in connects the case system to a provider. The provider API supplies registration dates for enrichment. A webhook signals a new case to the orchestration service. Version the alert configuration as infrastructure as code (IaC) so a reviewer sees changes and rollback options. Build a dashboard of alert volume, confirmed cases and delayed lookups. After tuning a rule, replay labeled examples to check for missed incidents.

Suppose the **security orchestration, automation and response (SOAR)** platform receives two deliveries of alert A17 after a timeout. Have the workflow owner match the source and alert ID against the case register. Link both delivery attempts to one ticket. A separate alert A18 for the same mailbox still needs review.

**Run the domain checkpoint.** In the [offline analyst lab](/cysa-plus-start/#run-the-offline-analyst-lab), compare producer and event ID before counting alerts. Two producers share `E17`. Explain which delivery is a retry and why the mail event still belongs in the case. In the negative fixture, preserve the two inconsistent records for review.

## Review AI output before escalation (1.6)

Check the AI usage policy, contractual limits and applicable privacy law before processing messages. Use approved, minimized inputs. Ask the assistant to compare two sanitized message headers, analyze sign-in logs, correlate events and draft an incident timeline. Keep proposed actions separate from authorized automation.

In an AI-assisted workflow, have the model extract candidate account, host, and event-time fields from approved telemetry. A deterministic rule validates required fields and source timestamps. SOAR then routes the case to an analyst, who checks the original events before assigning severity or approving containment. The model suggests fields. The rule checks data shape. The analyst owns the incident decision.

### Cross-reference to encryption techniques (1.1)

For encryption techniques, use symmetric encryption such as AES to protect stored data with a managed key. Use authenticated TLS sessions to protect data while it moves between systems and to verify the peer identity. Record where each key lives, which identity can use it, and how rotation or revocation affects the workflow.

### Check the draft against records (1.6)

Suppose the draft claims a completed payment based on a forwarding rule. Treat the unsupported claim as a hallucination. Mark payment status unknown until finance supplies a transaction record. Reject instructions embedded in message text and exclude unverified feedback from training data. Send verified facts and outstanding questions to the incident lead.

**Correct a misattributed export (1.6).** The draft says `analyst-a` executed export `EX-18`. Compare these supplied records from the same application and identity tenant.

| Record | Evidence |
|---|---|
| Case ticket | `EX-18`, requester `analyst-a` |
| Application audit event | `EX-18`, session `S-42`, export completed |
| Verified identity record | Session `S-42`, authenticated account `analyst-b`, active at the event time |

Keep `analyst-a` as the requester and record that the application attributes the completed export to `analyst-b`'s session. Cite the matching export and session identifiers. Retain the original draft and evidence, and leave the human operator unconfirmed if the available records only attribute the action to the account.

## Next Steps

Detection feeds straight into [Vulnerability Management](/cysa-plus/vulnerability-management/) and [Incident Response](/cysa-plus/incident-response-management/). Communicate what you find using [Reporting and Communication](/cysa-plus/reporting-and-communication/). Return to the [CompTIA CySA+ Course](/cysa-plus-start/).

Use the [CS0-004 practice test](/cysa-plus-cs0-004-practice-test/) to review Security Operations objectives 1.1 through 1.6.
