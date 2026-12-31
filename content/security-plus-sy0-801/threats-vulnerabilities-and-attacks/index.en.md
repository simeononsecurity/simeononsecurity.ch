---
title: "CompTIA Security+ (SY0-801): Threats, Vulnerabilities, and Attacks"
date: 2025-01-01
lastmod: 2026-12-30
toc: true
draft: false
description: "Study the SY0-801 threats domain. Compare threat actors and attack surfaces, interpret incident evidence, and choose controls for conventional and AI risks."
genre: ["CompTIA Security+ Course", "Threat Analysis", "Cybersecurity"]
tags: ["CompTIA Security+", "SY0-801", "threat actors", "attack vectors", "vulnerability analysis", "incident triage", "AI security"]
cover: "/img/cover/comptia-security-plus-sy0-801-threats-vulnerabilities-and-attacks.webp"
coverAlt: "A red magnifying lens highlights an interrupted signal in a network of connected nodes."
coverCaption: ""
---

#### [Click Here to Return To the CompTIA Security+ Course Page](/security-plus-sy0-801-start/)

**Threats, Vulnerabilities, and Attacks account for 24% of the CompTIA Security+ (SY0-801) exam. Learn to trace a suspected incident from its possible entry point to the affected asset, then choose a response supported by the evidence.**

*When two answers sound reasonable, identify which one addresses the exposed asset, the observed behavior, or the decision named in the question.*

## Threats and Vulnerabilities (2.1)

A **threat** is a potential cause of harm. A **vulnerability** is a weakness. An **attack** is an attempt to cause harm or gain unauthorized access. **Risk** captures the likelihood and impact of harm in context. An alert about a vulnerability is evidence of exposure, not proof of an attack.

| Element | Example from a remote service |
|---|---|
| **Threat** | Unauthorized access through a third-party support connection |
| **Vulnerability** | A support account retains write access after its contract ends |
| **Exposure** | The account still reaches a service holding customer records |
| **Potential impact** | Unauthorized changes or disclosure of customer records |
| **Evidence of activity** | A completed session with recorded changes during the exposure window |

**Prioritize in context.** Two devices with the same vulnerability rating do not necessarily pose equal risk. Compare reachability, the privileges at stake and the consequence of failure. An isolated lab display and a broadly reachable clinical data relay warrant different schedules. Fix the relay first if the operational owner approves a safe window and rollback plan. If a patch must wait, reduce its reachability and give the temporary control an expiry date.

A **Common Vulnerabilities and Exposures (CVE)** identifier names a publicly disclosed weakness. The **Common Vulnerability Scoring System (CVSS)** describes technical severity under specific assumptions. Use the identifier to connect scanner results with a vendor advisory, then check the deployed version, network path, and business impact. Neither the identifier nor the score confirms local exploitability or a successful attack.

A **threat feed** supplies indicators or reports. Compare external reporting with vendor advisories and internal observations. Gather evidence, assess relevance, share time-bounded findings, and revisit them as conditions change. A reported domain seen in local logs is a lead. An approved service using shared infrastructure is an alternative explanation.

*Track the threat through its life cycle.* A supplier reports misuse of a support service, your team restricts access, and the supplier later retires the affected version. **Likelihood** falls if you confirm every local connection moved to the replacement. **Impact** stays high if the replacement still handles clinical records. Retire the obsolete indicator after review and keep monitoring privileged changes.

## Threat Actors and Motives (2.2)

Treat an actor label as a working hypothesis. A request for payment provides stronger evidence of a financial motive than an unfamiliar address provides about who controls it.

| Actor or activity | Evidence worth checking |
|---|---|
| **Opportunistic attacker** | Broad probing with little apparent interest in the victim's business |
| **Organized crime** | Data theft followed by an extortion demand or repeated fraud |
| **State-backed actor** | Sustained collection around strategic priorities, with corroborated attribution needed |
| **Hacktivist** | Public claims and demands tied to a political or social cause |
| **Intentional insider** | Authorized access used outside the employee's role or duties |
| **Unintentional insider** | An error, such as a mistaken share, without evidence of malicious intent |

Motives include **financial gain, espionage, sabotage, revenge, ideology,** and **disruption**. Distinguish motive from means. Theft followed by a payment demand supports extortion even when no files were encrypted. Selective, quiet collection suggests espionage, but does not by itself identify a state sponsor. Compare access, resources, persistence, and observed behavior before making an attribution. An unskilled attacker seeking notoriety, a competitor seeking intellectual property, and a terrorist seeking fear or disruption require different hypotheses. An authorized researcher acting within a defined reporting program is different from an attacker who claims an ethical motive.

*Separate access, capability and intent.* An **external** contractor with an approved account has internal access. Funding supports sustained work, while sophistication describes skill. A long-running **advanced persistent threat (APT)** pursues a target over time. Duration alone tells you little about funding or sponsorship.

**Influence** aims to change beliefs or decisions. A false public notice timed around a vote suggests a political motive. **Curiosity** and revenge offer competing explanations for unauthorized access to a personnel file. Check the person's role and documented actions before assigning intent.

## Threat Vectors and Sources (2.3)

A **vector** is the path a threat takes. An identity compromise has several possible entry points: a message, a browser extension, a remote access provider, or a physical handoff. Choose a control at the relevant trust boundary.

| Vector | Practical defense |
|---|---|
| **Email, SMS, collaboration tools, voice, or QR codes** | Verify sensitive requests through an established contact or workflow. Do not use coordinates, numbers, or links supplied by the suspect message. |
| **Attachments and browser content** | Limit executable content, restrict extension permissions, and isolate untrusted documents from privileged sessions. |
| **Remote support and trusted service providers** | Use time-limited scopes and named sessions. Correlate vendor logs with local identity and endpoint evidence. |
| **Software and hardware supply chains** | Verify provenance and integrity, record dependencies and stage updates before wider rollout. |
| **Removable media and physical access** | Use managed media, inspect files before import, and restrict unattended access to sensitive equipment. |
| **Network and wireless access** | Limit reachable services and require authenticated access. Inventory unmanaged devices and isolate guest, sensor, and equipment networks. |

**Worked decision:** A supplier requests new payment details in a thread the accounting team recognizes. Domain authentication passed. Hold the changed payment and call the supplier's previously recorded number. Authentication provides evidence about message origin, not evidence of approval for the business instruction. A second email to the same account is not an independent check.

A **watering hole** is a compromised resource frequently visited by a target group. Watch for altered content and unexpected browser activity from familiar sites. A **living-off-the-land** signal involves abuse of a legitimate system tool. Compare the process and its parent, user, and timing with normal administrative work before blocking a tool used for operations. For low-power radio and operational technology (OT), account for physical access and operational safety before changing the network.

### Follow a support request across systems

| Where the request appears | What to check |
|---|---|
| **Instant message or image** | A familiar chat name or Short Message Service (SMS) sender offers weak identity evidence. Embedded content and quick response (QR) codes obscure destinations. Open the approved support portal independently. |
| **Attachment** | A document macro runs instructions. Rich Text Format and Portable Document Format (PDF) files also carry links or embedded objects. Keep active content disabled and route suspicious files for review. |
| **Browser** | JavaScript runs in the page context. Review extensions with broad page permissions and verify the site before using a password manager. Cookies often carry session tokens, so protect active sessions and revoke suspect ones. |
| **Network and remote access** | A virtual private network (VPN) protects a network path. Remote desktop and Virtual Network Computing provide interactive screen access. Check authorization for each. Review physical and virtual network devices for approved configurations and protect session keys used for traffic encryption. |
| **Endpoint** | Check management status on mobile phones, tablets, workstations and servers. A trusted device still needs current health checks. Compare use of built-in tools with approved maintenance. |
| **Supplier** | A managed service provider administers systems, a logistics provider handles shipments, and a software as a service (SaaS) provider hosts applications. Verify named sessions, equipment custody or tenant activity respectively. |

### Check the physical handoff

**Visitors and contractors** need a verified sponsor. A uniform alone gives an impersonator no entry rights. Reconcile issued keys with locks and passes with entry records. An access vestibule controls passage between doors. Follow the approved fallback when a biometric reader fails.

- **External media.** An unexpected Universal Serial Bus (USB) device presents risks beyond stored files. Keep the device disconnected and report the delivery.
- **Connected equipment.** Inventory Internet of Things (IoT) cameras, sensors and printers. Limit communication to required services. Ask the OT owner to assess safety before isolating a sensor responsible for process control.
- **Radio signals.** Check Bluetooth pairing records, inventory radio frequency (RF) transmitters and verify the source of near-field communication tags. Short range alone provides weak identity evidence.

*Match the control to the source.* A missing shipment seal calls for a custody check even when the supplier account shows no unusual activity.

## Vulnerabilities and Attack Surfaces (2.4)

An **attack surface** is the set of interfaces and relationships exposed to abuse. Inventory public and internal services, cloud permissions, identities, browser extensions, mobile apps, connected devices, and supplier connections. Include equipment without a vendor patch path.

| Weakness | Control matched to the weakness |
|---|---|
| **Broken object-level authorization** | Check access to the specific record at the server. Random identifiers and encrypted transport do not authorize reads. |
| **Unsafe input handling** | Keep incoming data separate from instructions. Use parameterized database queries and context-appropriate output encoding. |
| **Excessive permissions** | Remove unneeded privileges. Give a build consumer pull-only access and isolate publishing privileges. |
| **Exposed default settings** | Replace default credentials, remove unused services, and check configuration drift against a known baseline. |
| **End-of-life equipment** | Plan replacement. Until then, segment the equipment and limit authorized maintenance through an audited access point. |
| **Hardcoded secrets or stale credentials** | Revoke exposed or unused credentials. Move active secrets to controlled storage and restrict their scope. |
| **Time-of-check to time-of-use race** | Bind the check and use to the same approved state. Revalidate when the state changes. |
| **Public repository or object storage** | Remove public access when unnecessary, verify the effective permission boundary, and review historic access. |
| **Unverified dependencies or firmware** | Use trusted sources, review dependencies, verify integrity, and deploy approved updates in stages. |

**Choose a treatment you are able to verify.** Encrypting a service connection protects data in transit. It does not fix user-to-user data exposure. Logging provides visibility but does not reduce an account's write authority. A **zero-day** weakness is newly discovered or exploited before an effective fix is available. Disable an affected feature or restrict access according to the advisory. When a software fix is not immediately available, name the temporary boundary, test its effectiveness, and set a replacement date.

### Identify the missing safeguard

| Finding | Decision |
|---|---|
| **Unpatched, unsupported or obsolete** | An unpatched operating system lacks an available fix. An unsupported product lacks normal vendor support. An obsolete product no longer meets current needs. Schedule updates for the first case and assess replacement for the others. |
| **Unmanaged, rogue or shadow IT** | An unmanaged phone lacks oversight. A rogue access point lacks authorization. An unapproved file-sharing service illustrates shadow IT. Identify the owner, protect business data and move work to an approved system. |
| **Ports, services and virtualization** | A guest firewall protects the guest. Review listening services on the host and access to the virtualization management plane separately. Remove unused services and restrict management access. |
| **Malicious update or unsafe exception handling** | Check release provenance and staged results even for signed software. If an authorization check raises an error, deny the protected action and log a sanitized diagnostic. |
| **Identity provider or cryptographic configuration** | An incorrect trust policy affects connected applications. Check approved issuers, recipients, certificate validity and key custody. Rotate exposed credentials and review sessions issued during the exposure. |
| **Low-power wireless device or language model** | Check whether a sensor supports authenticated updates. For a large language model (LLM), review access to connected data sources. Limited hardware and excessive application permissions call for different remedies. |

*Check for a race condition in the decision record.* A manager approves one invoice amount, then a clerk changes the amount before payment. The **time of check** and **time of use** refer to different versions. Require approval for the exact version paid and reject a changed version pending review.

## Indicators of Malicious Activity (2.5)

An **indicator of compromise (IOC)** is an observable artifact associated with possible compromise, such as a known file hash or unauthorized account change. An **indicator of attack** describes behavior consistent with an attempted or ongoing attack. One weak signal rarely answers both whether an attack occurred and what it affected.

| Evidence pattern | What it suggests | What to verify next |
|---|---|---|
| A few authentication failures per account across many users | Possible **password spraying** | Search nearby successful sessions and compare with expected login activity. |
| Unexpected MFA notices, followed by approval and unfamiliar account changes | Possible identity takeover | Correlate challenge approval, session creation and the identity behind each change. |
| Rapid file rewrites across shares from one unexpected source | Possible **ransomware** or destructive activity | Restrict the source, preserve evidence, and protect known-good recovery copies. |
| Unexpected outbound traffic from a workstation | Possible unauthorized transfer or a new approved service | Match the process, destinations, timing and volume against a known baseline. |
| Many clients fail to reach a service at once | Possible denial of service or ordinary outage | Compare service health, deployment history, network telemetry, and client errors. |
| Conflicting certificate or endpoint identity evidence | Possible impersonation, interception, or configuration error | Verify the approved endpoint identity from a separate trusted source. |

Work from **timestamp, identity, source, action, and outcome**. Separate observation from inference. For example, a failed login is an attempt. An unfamiliar successful login followed by unauthorized forwarding provides stronger evidence of misuse. When harm is ongoing, choose a reversible containment step and preserve the logs at the same time.

### Compare similar signals

A **Trojan** masquerades as legitimate software. A **worm** spreads on its own, while a **virus** infects a host file or program. A **logic bomb** activates under a specified condition. **Fileless malware** usually leaves more evidence in memory and process telemetry than in a standalone executable. **Spyware** gathers information without authorization. A **keylogger** records keystrokes, **adware** displays unwanted ads, and a **rootkit** hides or preserves unauthorized access.

Check the evidence closest to the suspected event. For **tailgating**, compare badge events with access-area observations. For **skimming** or **shoulder surfing**, check the suspected reader or entry point before assuming which credentials were exposed. A suspicious domain resolution warrants comparison with trusted DNS records before declaring **cache poisoning**. An unexpected older protocol warrants a policy and negotiation check before concluding **downgrade**.

Attempts to read unexpected files suggest **directory traversal**. An action repeated with previously accepted authentication data suggests **replay**. Review server authorization decisions when an account gains capabilities outside its role. One successful administrative action is meaningful only after you establish who performed it and what access was approved.

### Compare event records before escalating

| Observation | Interpretation and next check |
|---|---|
| **Broken latch, extra entrant or altered card reader** | Damage suggests forced entry. A second person following one badge holder suggests tailgating. A reader overlay suggests skimming of card data. Shoulder surfing involves watching someone enter sensitive information. Preserve access records and request a physical inspection. |
| **Service saturation from many sources** | Distributed denial of service (DDoS) and a legitimate rush both strain capacity. Compare request patterns, resource consumption and successful transactions with the service baseline. |
| **Unknown access point or unexpected traffic path** | A rogue device lacks approval. Spoofing presents a false identity, sniffing observes traffic, and an on-path intermediary sits between peers. Check inventory, route history and endpoint identity. Passive observation often leaves little endpoint evidence. |
| **Unexpected Domain Name System (DNS) answer** | A false answer stored by a resolver suggests cache poisoning. Compare authoritative data, approved regional differences, change history and record lifetime before drawing a conclusion. |
| **Suspicious message or recording** | Phishing uses deceptive communication. Spear phishing targets a particular recipient. A deepfake imitates a person through synthetic media. Verify a payment request through a separate approved channel. |

### Interpret application and identity alerts

| Alert | Evidence to compare |
|---|---|
| **Injection or buffer overflow** | Injection confuses data with instructions. A buffer overflow writes beyond a buffer's bounds. Review application validation records and memory-safety alerts. A crash alone proves neither cause. |
| **Forgery, replay or privilege escalation** | Forgery presents a false request or identity as genuine. Replay reuses a previous message or credential. Privilege escalation gives greater rights. Check request authenticity, duplicate transaction records and permission history respectively. |
| **User enumeration or brute force** | Enumeration seeks valid account names. Brute force involves repeated guesses. Compare account lookup anomalies, failed sign-ins and lockouts with normal client retries. Check for stale service credentials before declaring an attack. |
| **Multifactor authentication (MFA) bypass** | A successful session without a required factor warrants investigation. Verify policy exceptions, earlier authentication and session reuse. Approval of an unwanted challenge still records a completed factor. |

*Build a timeline from independent records.* A high processor load and an unfamiliar **process** coincide with a new file. Compare the file hash, path and plaintext strings with the approved release. Correlate the process with its destination domain and Internet Protocol (IP) address. Shared hosting weakens attribution from an address alone.

If local **timestamps** conflict with central records, check clock drift and collection delays. Missing entries around the same event warrant a log manipulation review. Preserve both copies and identify the gap before inferring deliberate deletion.

For **directory traversal**, check whether the resolved file path crossed the application's permitted directory boundary. An unexpected file inside the approved directory calls for an object permission review first.

## Threats in AI Usage (2.6)

AI applications introduce separate boundaries at input, retrieval, storage, output, and tool use. Begin by finding where the application accepts outside data and where it performs an action.

| Risk | Defensive response |
|---|---|
| **Prompt injection** | Treat messages, retrieved pages, and attachments as untrusted data. Keep sensitive tool actions behind independent authorization. |
| **Data poisoning** | Track the provenance of training and retrieval inputs. Review changes and compare unexpected behavior against a known-good dataset or index. |
| **Sensitive data leakage** | Enforce source permissions before retrieval. Minimize inputs and review how the provider retains, processes, and shares data. |
| **Hallucination** | Verify material claims and citations against authoritative sources. A plausible answer is not evidence of accuracy. |
| **Bias or manipulated output** | Test relevant populations and edge cases. Check results against independent labels and keep review for consequential decisions. |
| **Synthetic impersonation** | Verify sensitive instructions using a known contact channel and existing approval rules. Do not decide from voice familiarity alone. |
| **Model manipulation, evasion, or jailbreaking** | Test observed outputs against expected behavior. Audit model releases and evaluate whether a control failure is in the model, input classifier, or application policy. |
| **Session hijacking or unsafe code execution** | Use protected, scoped sessions. Keep generated code and tool output untrusted, and prevent model output from running with production authority. |
| **Limited explainability** | Require evidence and a review path for consequential decisions. Record the source and human approval rather than treating the model's explanation as proof. |
| **AI supply-chain compromise** | Verify the model and dependency sources. Restrict deployment privileges and test approved releases before giving them data or tools. |

**Worked decision:** A support assistant summarizes attachments and attempts to close tickets without approval. Keep summarization read-only and require an independently authorized closure. Changing the model's instructions is useful for its normal behavior, but does not enforce the permission boundary. Better transport encryption does not stop a permitted tool from acting on untrusted input.

### Decide which AI control failed

**Poisoning** corrupts data used for training or retrieval. **Model manipulation** changes model behavior, for example through an unauthorized replacement. A prompt injection introduces untrusted instructions during use. **Jailbreaking** targets behavioral restrictions, while **evasion** seeks a missed detection or misclassification. Compare the approved model version, source records and application decisions to locate the failure.

*Consider a support assistant ranking urgent requests.* If equally urgent requests receive different priorities across languages, investigate **bias** with independently reviewed cases. A fabricated case history suggests a hallucination. Give reviewers the original evidence and customers a route to challenge consequential decisions.

**Privacy** also concerns permitted use. Reusing ticket text for unrelated training raises a purpose question even without data loss. Unexpected disclosure to another customer calls for a separate review of retrieval permissions and possible session hijacking. Suspend affected access while preserving the audit trail.

## Exercise: Triage a Vendor Session

A supplier's remote-support platform reports an incident. A local support identity opened a session outside its approved maintenance window. Endpoint logs show an unexpected service change on one staging server. Production uses the same supplier but its logs show no matching change. The staging server supports tomorrow's release. No payment demand or public claim has appeared.

1. Write one sentence each for the possible vector, weakness, and impact.
2. Name the evidence you would preserve and one correlation you would perform.
3. Choose one immediate control. Give a condition for widening it to production.
4. State one conclusion the evidence does not support.

**Expected reasoning:** The likely vector is the trusted support path, with out-of-window access indicating a possible authorization gap. The observed impact is an unexpected staging change. Preserve the session, identity, endpoint, and change records, then map the service change to the supplier session and approved maintenance ticket. Restrict the implicated identity or access path while you assess the release dependency. Widen containment if corroborated production evidence appears or you confirm the same exposed identity still reaches production. Do not claim production compromise or attribute the incident to a specific motive based on staging evidence alone.

## Verify a vendor support request (objectives 2.3 and 2.5)

A rich communication services (RCS) message links to a CAPTCHA and a Rich Text Format (RTF) document. A CAPTCHA checks for automated interaction and gives no assurance about the sender. Confirm the request through the vendor’s established support channel before opening attachments or granting Virtual Network Computing (VNC) access. Treat a near-field communication (NFC) tag as another possible source of an unverified link.

**Smishing** uses text messages, **vishing** uses voice and **quishing** uses QR codes. **Whaling** targets senior decision-makers across channels. A QR code sent by text to a finance executive illustrates how the categories overlap.

If sign-ins suggest impossible travel or concurrent sessions, check VPN exit locations, timestamps and registered devices. Multiple active sessions alone do not prove account misuse.

## Next Steps

Continue to [Security Architecture](/security-plus-sy0-801/security-architecture/) to study how trust boundaries limit exposure. Review [General Security Concepts](/security-plus-sy0-801/general-security-concepts/) or return to the [Security+ course hub](/security-plus-sy0-801-start/). Use the [SY0-801 practice test](/security-plus-sy0-801-practice-test/) to apply these decisions to new scenarios.
