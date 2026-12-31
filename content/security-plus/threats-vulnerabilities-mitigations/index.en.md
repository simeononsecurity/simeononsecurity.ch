---
title: "Security+ SY0-701 Threats, Vulnerabilities, and Mitigations"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Trace a synthetic phishing-to-export chain for SY0-701. Separate evidence from assumptions, select layered controls, and test residual risk."
genre: ["CompTIA Security+ Course", "Threat Analysis", "Vulnerabilities", "Malware", "Social Engineering", "Attack Vectors", "CompTIA Certification", "Information Security", "Mitigation", "Cybersecurity"]
tags: ["CompTIA Security+", "SY0-701", "threat actors", "attack vectors", "vulnerabilities", "malware", "phishing", "social engineering", "ransomware", "SQL injection", "buffer overflow", "DDoS", "mitigation", "hardening", "IoC"]
cover: "/img/cover/comptia-security-plus-threats-vulnerabilities-mitigations.webp"
coverAlt: "A digital illustration showing various cybersecurity threat actors including a shadowy figure, an anonymous hacker, and an insider threat, alongside icons representing different attack vectors like phishing and malware."
coverCaption: "Master Threats, Vulnerabilities, and Mitigations for the SY0-701 Exam"
---

[Click Here to Return To the CompTIA Security+ Course Page](/security-plus-start/)

**Threats, Vulnerabilities, and Mitigations** is **22%** of the **CompTIA Security+ SY0-701** exam, the second-largest domain. This module covers threat actors, attack vectors, vulnerabilities, malicious indicators, and mitigations. *Know the attacker, the attack, and the fix for each scenario the exam presents.*

You cannot defend what you do not understand. This module teaches who attacks, how they get in, where systems are weak, and how you close the gaps. It is the offensive knowledge a defender needs.

## Threat Actors

You profile attackers by motivation and capability.

| Actor | Motivation | Resources |
|-------|-----------|-----------|
| **Nation-state** | May seek espionage or disruption | Varies by actor and operation |
| **Organized crime** | Often seeks financial gain | Varies by group |
| **Hacktivist** | May seek publicity or change | Varies by group |
| **Insider threat** | Revenge, money, mistakes | Trusted access |
| **Unskilled attacker** | Motivation unknown without evidence | May rely on published tools |
| **Shadow IT** | Convenience | Internal, unsanctioned |

**Attributes** differ: internal vs external, resources/funding, and level of sophistication. Do not infer actor identity from a single indicator. Investigate the operation and evidence.

## Attack Vectors and Surfaces

You identify how attackers reach a target.

- **Message-based**: phishing (email), vishing (voice), smishing (SMS).
- **Business email compromise (BEC)** uses a message which appears to come from a known source to induce a fraudulent request. The impersonated person need not be an executive.
- **Supply chain** attacks compromise a trusted vendor or update.
- **Removable media** spreads malware over USB.
- **Unsecured networks** expose wireless and wired traffic.

## Vulnerability Types

You categorize weaknesses by where they live.

| Vulnerability | Example |
|---------------|---------|
| **Application** | Injection, memory leaks, race conditions |
| **Operating system** | Unpatched kernel flaws |
| **Hardware** | Firmware, end-of-life devices |
| **Virtualization** | VM escape, resource reuse |
| **Cloud** | Misconfiguration, weak IAM |
| **Zero-day** | A previously unknown vulnerability at the time of attack. Track awareness, disclosure, exploitation, and fix status separately. |

A zero-day attack exploits a previously unknown vulnerability. Once discovered, the same flaw still needs a patch and exposure review. Track awareness, disclosure, exploitation, and fix status separately. Misconfigurations are one important, preventable source of exposure.

## Indicators of Malicious Activity

You recognize attacks by their signs.

| Attack | Indicator |
|--------|-----------|
| **Malware** | Unexpected processes, beaconing traffic |
| **Ransomware** | Encrypted files, ransom note |
| **Password attack** | Many failed logins, spraying |
| **DDoS** | Traffic spike, service outage |
| **DNS attack** | Redirected or poisoned lookups |
| **On-path (MITM)** | Certificate warnings |

You also know application attacks: **SQL injection** runs database commands, **XSS** runs script in a victim's browser, **buffer overflow** writes past memory bounds, and **CSRF** forces an action with a logged-in session.

## Social Engineering

You defend against attacks on people.

- **Pretexting** invents a believable scenario.
- **Impersonation** poses as IT, a vendor, or an executive.
- **Watering hole** infects a site the target trusts.
- **Tailgating and piggybacking** bypass physical access.
- **Pharming** redirects users to fake sites.

Training, reporting channels, and technical controls reduce the impact of social engineering.

## Mitigation Techniques

You reduce risk with layered controls.

| Technique | Effect |
|-----------|--------|
| **Patching** | Closes known vulnerabilities |
| **Encryption** | Protects data confidentiality |
| **Segmentation** | Limits lateral movement |
| **Least privilege** | Shrinks the blast radius |
| **Monitoring** | Detects activity early |
| **Hardening** | Removes unneeded services and defaults |
| **Access control (ACL)** | Restricts who reaches what |

**Hardening** disables unused ports and services, changes default credentials, and applies secure baselines. To see why legacy systems stay exposed, read [why OT/ICS PLC cybersecurity is fundamentally broken](/articles/ot-ics-plc-cybersecurity-fundamentally-broken/).

## Practice: Trace an Attack Chain

Continue the fictional Harbor Library case. An employee receives a message asking them to open a new invoice. An attachment runs a script on `laptop-17`. The security log later shows an unusual sign-in to the `archive` account and a member export to `/tmp/out`. The observed facts are message, script execution, sign-in, and export. The actor's identity and intent are unknown.

Build a six-column worksheet: observation and timestamp, attack vector, exploited weakness, possible impact, control, and validation. For example, the message is a possible phishing vector; the attachment execution needs verification through endpoint telemetry. The export suggests a confidentiality risk, but you still need destination, owner, and authorization evidence.

Choose at least three layered controls: block or isolate risky attachments, use phishing-resistant MFA for the archive role, and restrict exports by role and destination. Add monitoring for unusual exports and a tested backup for recovery. Explain which control is preventive, detective, or corrective. State a residual risk: an authorized user or compromised endpoint might still misuse permitted access. Validate with synthetic negative and positive access cases; mark them unrun if no disposable lab exists.

**Use the current scope checklist.** The [SY0-701 version 5.0 PDF](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf) lists the individual exam topics. The older Partner Resources link below opens the general catalog.

Pass when the worksheet distinguishes indicator from conclusion, avoids naming a threat actor without evidence, names an owner for each control, and gives a test which would show a control working. Review the [CompTIA SY0-701 objectives](https://partners.comptia.org/docs/default-source/resources/comptia-security-sy0-701-exam-objectives-(4-0).pdf) and [NIST CSF 2.0](https://www.nist.gov/cyberframework).

## Exam objective expansion: attack indicators and mitigation fit

Compare indicators with competing explanations. A reflected or amplified DDoS combines spoofed requests with services which return larger responses. DNS manipulation redirects a name to an unexpected destination. An on-path attack observes or alters traffic, but a certificate warning alone does not establish one. Credential replay reuses captured authentication material. Application indicators include unexpected privilege changes, forged requests, directory traversal attempts, and buffer errors. A cryptographic downgrade suggests negotiation of weaker options. A collision attack seeks two inputs with the same hash, while a birthday attack uses probability to make such a collision more feasible. Record the log source, timestamp, baseline, and corroborating evidence before drawing a conclusion.

Match mitigations to the path and weakness. Segmentation limits reachable systems. ACLs restrict source, destination, protocol, or action. Application allow lists constrain executable software. Isolation limits a suspected system's connections while preserving approved evidence. Patching addresses known flaws, while configuration enforcement and hardening prevent unsafe settings from returning. Encryption protects confidentiality, monitoring supports detection, and decommissioning removes unsupported exposure. A mitigation needs an owner and a validation step, such as a permitted request succeeding while a prohibited request fails. Do not treat one control as proof that an entire attack chain is blocked. Use the [official SY0-701 objective list](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf) to add examples beyond this case.

## Worked attack-chain answer

The following evidence is fictional and exists only in this lesson. `laptop-17` reports an attachment launch at 09:00. Two archive-account failures occur at 09:01 and 09:02, then a successful sign-in at 09:04. The records app reports a member export at 09:06. No destination or account-owner statement is available.

| Observation | Vector | Weakness to test | Possible impact | Control | Validation |
|-------------|--------|------------------|-----------------|---------|------------|
| Invoice message at 08:58 | Message-based | Sender trust decision unknown | User opens file | Report and isolate suspicious message | Confirm mailbox record and report |
| Attachment launch at 09:00 | File-based | Execution rule may allow untrusted file | Endpoint code runs | Attachment policy and endpoint protection | Benign test file blocked and approved file allowed |
| Two failed sign-ins | Credential attack is possible | MFA status unknown | Account probing | Phishing-resistant MFA and alert | Synthetic failures alert; normal sign-in allowed |
| Successful sign-in | Access via archive account | Account authorization unclear | Restricted data access | Least privilege and owner confirmation | Allowed read and denied export cases |
| Member export | App action | Destination control unknown | Data disclosure | Export restriction and monitoring | Approved count-only export succeeds; named export denied |

Do not label the actor from this sequence. Ask for source telemetry, account-owner confirmation, approved work record, export destination, and file access rules. A benign explanation remains possible. Residual risk: an authorized user might misuse permitted export access. The records lead decides whether the role needs export rights and reviews the test evidence.

Award one point each for a correct observation sequence, at least two alternative explanations, three layered controls, an owner and positive/negative test for each control, and a stated residual risk. Pass at 5 of 5. Mark any unperformed test `not run`, never `passed`.

## Distinguish malware and software abuse cases (objectives 2.2–2.4)

Typosquatting uses a look-alike name or domain to mislead a user. Sideloading installs an app from outside the platform's usual store or management channel. Jailbreaking or rooting removes platform restrictions or privilege boundaries. A worm self-propagates, a Trojan disguises malicious behavior as legitimate software, and a virus attaches to a host file or program. Spyware collects information covertly, a keylogger records input, bloatware adds unwanted software, a logic bomb triggers on a condition, and a rootkit hides privileged access or activity. One incident can involve more than one category. Classify by observed behavior and evidence.

## Assess reports during a library incident (objectives 2.2, 2.4 and 2.5)

A patron repeats an inaccurate closure notice in good faith. This is **misinformation**. Someone deliberately publishing a false notice to mislead patrons spreads **disinformation**. Verify the source before inferring intent. For an unexpected Bluetooth pairing request on a shared laptop, decline the request and compare the accessory with the approved device inventory.

Cloned radio frequency identification (RFID) badges and shared credentials complicate attribution. Compare badge events with staff schedules. For account lockouts, concurrent sessions or apparent impossible travel, check timestamps, VPN exits and approved devices before concluding a compromise occurred.

A **host-based intrusion prevention system (HIPS)** enforces rules on the endpoint. If a policy blocks an unexpected process launch, check the recorded rule, action and affected process. An alert alone does not establish successful prevention.

## Classify the Channel and Evidence (2.1 to 2.4)

Separate a stated motive from observed actions. Data exfiltration is an action. Espionage, extortion, financial gain, revenge, political influence, wartime objectives and deliberate disruption are possible motives. An authorized researcher might report a weakness for ethical reasons. Shadow IT describes unapproved internal systems or services; record the operational need and responsible team before assuming malicious intent.

| What the library receives | Defensive decision |
|---|---|
| An image, file, chat message or phone call that requests access | Resolve the sender using the approved directory. Review file and image content through the organization's intake process. Use message metadata and the request history to distinguish impersonation or typosquatting from an approved support channel. |
| A supplier asks to install a client or use an agentless management connection | Record where the installed client would run and where the agentless service would act. Verify the supplier, managed service provider or hardware provider independently. Compare access, update provenance and retained logs before granting either path. |
| An inventory record lists an unsupported application, an open port or an unchanged default credential | Confirm the owner and exposure. Separate wired, wireless and Bluetooth connectivity. Restrict services to expected clients and replace unsupported components or put a dated exception in place. |
| Reused virtual resources or a modified application image | Check isolation, ownership, data cleanup and signature verification records. Compare the observed memory or update anomaly with an approved version before deciding if an incident occurred. |

Misinformation is inaccurate information shared without necessarily intending to deceive. Disinformation is deliberately misleading. For a bulletin using the library's brand, verify the publishing account and timestamp, then record whether the wording is wrong, the sender is unverified or both.

Environmental hazards affect physical systems through conditions such as water, heat or power loss. For a suspected copied access badge or repeated physical access attempts, compare badge logs, camera timestamps and staff reports before assigning a cause. Account lockouts, simultaneous sessions, impossible travel, blocked content, resource inaccessibility, unusual consumption or missing and out-of-cycle logs each warrant a baseline comparison. Check whether a published vendor advisory describes the affected asset before treating an alert as evidence of compromise.

## Match Hardening to the Path (2.5)

Use filesystem permissions to limit who opens the export and a network ACL to limit which systems reach its service. Use host-based intrusion prevention for endpoint enforcement within its supported scope. Deploy endpoint protection and remove unnecessary applications, ports and protocols. Monitor a permitted staff export and a blocked test path after applying the approved baseline. Retire a permanently unsupported application after verifying its replacement, removing credentials and closing dependent access.

## Read an Incident Report Without Assuming a Cause (2.1 to 2.5)

**Blackmail** involves a threat to disclose damaging information unless someone meets a demand. A service outage alone tells you little about motive. A person seeking chaos, a group promoting a political or philosophical belief and a failed software update all warrant different evidence. Record any demand separately from the service symptoms.

| Report | What to check |
|---|---|
| An instant message displays the library logo | Brand impersonation copies familiar branding. Verify the sender through a separate approved channel. |
| An application review flags a race condition | Compare the time of check (TOC) with the time of use (TOU). A permission decision risks becoming stale if the resource changes between those events. Ask the owner how the application keeps the decision tied to the correct resource. |
| Endpoint protection reports possible memory injection | The alert concerns unexpected code in a running process. Check the process history and approved software inventory. A memory leak instead means a program fails to release memory. |
| A supplier withdraws a potentially malicious update | Separate the software provider's release record from the hardware provider's firmware inventory and the service provider's deployment records. Suspend the affected rollout pending an approved replacement. |
| A service uses a retired encryption configuration | Treat the configuration as a cryptographic risk. Compare the approved baseline with the service record and assign the migration to the service owner. |
| The same approved transaction appears twice | Application replay repeats a request. Check the transaction identifier and normal retry policy before concluding misuse. A forged request raises a different question about authenticity. |

### Distinguish similar alerts (2.4 and 2.5)

- **Network traffic.** Reflection describes replies arriving from intermediaries. Amplification describes a larger response volume than request volume. The two properties sometimes coincide. For a wireless alert, compare the reported access point with the authorized inventory and check the change calendar.
- **Repeated failures.** A monitoring report showing failures across many accounts raises a password spraying concern. Repeated guesses against one account suggest a concentrated brute-force attempt. Check for expired credentials on scheduled jobs. Physical brute force involves damage or pressure against a barrier, such as a broken door frame.
- **Host firewall.** A network access list governs traffic crossing its enforcement point. A host-based firewall still filters connections reaching a laptop away from the library network. Confirm the active profile and review local block records.
- **Application access.** An unexpected increase in an account's permissions raises a privilege escalation concern. A directory traversal alert concerns access outside an allowed directory. Check the effective permissions, requested resource and final allow or deny decision. For a malicious code alert, distinguish a blocked download from confirmed execution using endpoint records.

### Separate hardware age from isolation failures (2.3)

**Legacy hardware** still in service sometimes retains vendor support. End-of-life hardware has reached a vendor lifecycle milestone. Confirm the final security update date and plan replacement before support ends. For a virtualization incident, distinguish a guest crossing its isolation boundary into the host (VM escape) from residual data left on storage reassigned to another guest (resource reuse).

**Published indicators.** A vendor bulletin identifies a malicious file by its digest. Compare the recorded digest with the bulletin and verify the source and publication date. A match supports file identification. You still need endpoint records to establish execution.

## Next Steps

Continue with [Security Architecture](/security-plus/security-architecture/) to design defenses, and [Security Operations](/security-plus/security-operations/) to detect and respond. Review the [General Security Concepts](/security-plus/general-security-concepts/) module for controls. Return to the [CompTIA Security+ Course](/security-plus-start/).
