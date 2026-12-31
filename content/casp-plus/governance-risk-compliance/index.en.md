---
title: "CompTIA SecurityX (CAS-005): Governance, Risk, and Compliance"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecurityX governance, compliance, and threat modeling. Apply risk tolerance and test supplier evidence in a claims-service cutover."
genre: ["CompTIA SecurityX Course", "Governance Risk Compliance", "Risk Management", "Compliance", "Threat Modeling", "Security Governance", "CASP+", "Enterprise Security", "AI Security", "Cybersecurity"]
tags: ["CompTIA SecurityX", "CASP+", "CAS-005", "governance", "risk management", "compliance", "COBIT", "ITIL", "PCI DSS", "ISO 27001", "SOC 2", "NIST CSF", "CIS Controls", "GDPR", "CCPA", "MITRE ATT&CK", "STRIDE", "threat modeling", "AI security", "supply chain risk", "BIA", "ALE", "CMMC", "privacy engineering"]
cover: "/img/cover/comptia-securityx-governance-risk-compliance.webp"
coverAlt: "An illustration showing a cybersecurity governance framework with interconnected elements representing policies, risk management, compliance, and threat modeling on a dark background."
coverCaption: "Master Governance, Risk, and Compliance for the CAS-005 Exam"
---

[Click Here to Return To the CompTIA SecurityX Course Page](/casp-plus-start/)

**Governance, Risk, and Compliance** is **20%** of the **CompTIA SecurityX (CAS-005)** exam. This domain covers how you set direction, measure risk, and prove your program meets legal and contractual obligations across a large enterprise. *SecurityX tests you as an architect who advises leadership, so think in terms of business risk and organizational outcomes, not individual controls.*

Governance sets the rules. Risk management decides where to invest. Compliance proves you met your obligations. Together they turn security from a technical hobby into a business function leadership trusts and funds.

## Governance Components

Security programs need a documented hierarchy so every employee knows what is required and why.

| Document | Binding? | Changed by | Example |
|----------|----------|------------|---------|
| **Policy** | Mandatory | Senior leadership | Acceptable Use Policy |
| **Standard** | Mandatory | Security team | Password complexity requirement |
| **Procedure** | Mandatory | Operations | Step-by-step patch process |
| **Guideline** | Optional | Security team | Recommended browser settings |

Policies state intent. Standards make it measurable. Procedures tell people exactly what to do. Guidelines offer flexibility when a prescriptive standard would cause more harm than good.

You align the program to a recognized **governance framework** to demonstrate maturity:

- **COBIT** (Control Objectives for Information and Related Technologies) links IT goals to business goals through governance and management objectives.
- **ITIL** (IT Infrastructure Library) organizes IT service management around a service lifecycle, emphasizing continual improvement.

### Security Program Maturity

Maturity models let you measure how repeatable and optimized your program is:

| Model | Used for |
|-------|----------|
| **CMMC** | Defense industrial base contractors, DoD supply chain |
| **SSE-CMM** | Systems security engineering processes |
| **NIST CSF Tiers** | Cybersecurity risk management sophistication (1–4) |

*On the exam, recognize that a Tier 1 (Partial) organization acts ad hoc while a Tier 4 (Adaptive) organization integrates threat intelligence into real-time decisions.*

**CSF Tiers (1.1)** describe how an organization governs and manages cybersecurity risk. Treat the tier as context for a target profile. A higher number alone gives no evidence about the effectiveness of an individual control. Assign a responsible operator, an accountable owner, consulted specialists and informed stakeholders in a **RACI** matrix. Ask the owner for a measurable outcome.

## Change and Configuration Management

Unauthorized changes create vulnerabilities. You control changes through a formal process: request, approve, test, implement, and verify.

A **Configuration Management Database (CMDB)** records every asset and its relationships. It answers: "If I patch this server, what else breaks?" An accurate **inventory** is the foundation of every other control. You cannot protect what you do not know exists.

The **asset management life cycle** follows the asset from procurement through deployment, maintenance, and secure decommissioning. End-of-life assets without a disposal plan become unpatched attack surface.

**Reconcile the records before approval (1.1).** A CMDB lists services A, B and C. An observed service inventory for the same scope and time lists A, B and D. The totals match but the entries differ. Ask the owner to verify C's status and D's dependencies before approving the change. The lists leave retirement and authorization unresolved. [NIST SP 800-53 Rev. 5, CM-8](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

**Verify retirement for the right asset (1.1).** The retirement request names asset A17, but the disposal receipt names A71. Keep A17 open and ask the owner to reconcile the asset tag, serial number and custody record. Before marking A17 retired, require the approved disposal verification for that serial and record who accepted the evidence. A valid receipt for A71 does not establish what happened to A17.

### Govern a staging copy (1.1)

A developer requests a production payroll export to reproduce a rounding error. **Start with synthetic records** in development. Give quality assurance (QA) the same boundary values in staging. If the defect depends on real data, ask the data owner to approve a minimal, masked sample, named testers and a deletion date. Include temporary exports and backups in the retention decision.

Map the policy to a control in your **GRC tool**. Record the approved dataset, owner and expiry. Automate a daily comparison against the staging inventory. An expired copy opens a remediation ticket. Close the ticket after an independent check confirms removal or documents an approved retention exception.

**Practice the reporting path.** A caller posing as a manager follows a phishing email with an urgent request for the export. This social engineering attempt tests situational awareness. Operational security also means keeping payroll schedules and internal escalation details out of the reply. Train staff to stop the transfer, verify the request through a known channel and report both contacts without forwarding payroll data. Give management the reporting delay and unresolved exceptions so leaders know where to fund a change.

## Risk Management Activities

Risk management is a repeatable cycle: identify, assess, respond, and monitor. You measure risk two ways depending on data availability:

| Method | Uses | Strength |
|--------|------|----------|
| **Quantitative** | Dollar values (SLE, ARO, ALE) | Objective, supports cost-benefit analysis |
| **Qualitative** | Ratings like high/medium/low | Fast, works when data is unavailable |

The core quantitative formulas the exam tests:

```text
SLE  = Asset Value × Exposure Factor
ALE  = SLE × ARO
```

**SLE** (Single Loss Expectancy) is the loss from one event. **ARO** (Annualized Rate of Occurrence) is how often it happens per year. **ALE** (Annualized Loss Expectancy) is the expected annual loss — you compare it against the annualized cost of a control. If a control costs less than the ALE it eliminates, it pays for itself.

### Risk Responses

After calculating ALE, you choose one of four responses:

- **Mitigate** — implement a control to reduce impact or likelihood.
- **Transfer** — shift risk to another party through insurance or contracts.
- **Accept** — document the risk and choose not to act, often because the cost to fix exceeds the ALE.
- **Avoid** — eliminate the activity that creates the risk entirely.

*Avoid is the strongest response but often the least practical. Every response except avoid leaves residual risk you must still monitor.*

### Business Impact Analysis

A **Business Impact Analysis (BIA)** identifies critical processes and quantifies what downtime costs. Key outputs:

- **RTO** (Recovery Time Objective): the target time for restoring a system or resource after disruption. Set the target inside the business downtime limit.
- **Maximum tolerable downtime (MTD)** covers the entire business interruption. Apply the RTO above to the system resource. Reserve time within the MTD for work after restoration, such as reconciling orders. [NIST SP 800-34 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf)
- **RPO** (Recovery Point Objective) — maximum acceptable data loss measured in time.
- **MTBF** (Mean Time Between Failures) — average uptime between failures; higher is better.
- **MTTR** (Mean Time to Repair) — average time to restore service after failure; lower is better.

The BIA feeds directly into [Security Architecture](/casp-plus/security-architecture/) decisions about redundancy and recovery design.

**Separate the recovery target from the impact limit (1.2).** If a warehouse tolerates six hours of downtime and needs two hours to reconcile orders, set the system recovery time objective at four hours or less. A 15-minute recovery point objective separately limits how far back the restored records should go.

**Score the warehouse drill (1.2).** The outage begins at 08:00. The application returns at 11:30, reconciliation ends at 14:15, and the newest restored order is from 07:40. The 3-hour-30-minute restore meets the four-hour RTO. The 6-hour-15-minute interruption misses the six-hour business limit, and the 20-minute data gap misses the 15-minute RPO. Ask separate owners to reduce reconciliation time and verify the backup or replication schedule.

**Compare the change in expected loss.** A safeguard lowers estimated annual loss from $50,000 to $20,000 at an annual cost of $24,000. The expected net benefit is $6,000. Revisit the decision if frequency estimates change, residual risk exceeds tolerance or a contract mandates the safeguard.

### Test a payroll outage against risk tolerance (1.2)

**Risk appetite** describes the exposure leadership accepts in pursuit of a goal. **Tolerance** sets a boundary for a specific outcome. A company accepts occasional delays in payroll reporting but sets a four-hour limit on payment interruptions.

Use a risk assessment framework such as NIST SP 800-30 to document an extreme but plausible event. The payroll service and its connected backup both fail. The team restores an isolated copy in three hours and needs two more hours to validate payments. *Does the recovery meet tolerance?*

The five-hour interruption exceeds the limit by one hour. Ask the continuity lead to test a shorter reconciliation process or an approved alternate payment method. Compare restored totals with a separately protected journal and check file hashes against trusted records before release. Restrict who writes the journal and alert on interference with replication. Escalate unresolved discrepancies to the crisis lead.

If the exercise also reveals a leaked biometric enrollment file, start a separate **breach response**. Restrict access, preserve evidence and identify affected people, storage jurisdictions and notification duties. Replacing a password leaves the exposed physical trait unchanged. Review alternative authenticators and data subject requests with the privacy lead. **Data sovereignty** concerns which laws govern those records. Check location and jurisdiction before restoring a copy abroad.

## Third-Party Risk

Your security posture equals the security of your weakest link, which is often a vendor. You assess third-party risk across the whole chain:

- **Supply chain risk** covers tampering, counterfeits, and compromised software updates inserted before the product reaches you.
- **Vendor risk** covers a supplier's own security posture. Review scoped SOC 2 reports, questionnaires, and right-to-audit clauses as evidence alongside your own risk assessment.
- **Subprocessor risk** covers the vendors your vendors use — often the hidden weak link in large SaaS platforms.

Request a **Software Bill of Materials (SBOM)** to identify reported components inside software you buy or deploy. Check its scope, format, and completeness. A current SBOM helps trace exposure when a new CVE affects a listed dependency.

| Third-Party Assessment Method | What it tells you |
|-------------------------------|-------------------|
| **SOC 2 Type I** | Auditor's opinion on control design at a stated point in time and within stated scope |
| **SOC 2 Type II** | Auditor's opinion on control design and operation over the report's stated review period. Read scope, exceptions, and dates. |
| **Questionnaire / SIG** | Self-reported posture — use as a starting point only |
| **Penetration test report** | Technical verification of claimed controls |
| **Right to audit** | Contractual ability to verify posture yourself |

*Type II gives evidence across a stated period, while Type I addresses a point in time. Neither report proves every vendor service or control is secure. Check the auditor's scope, exceptions, and period against your use case.*

## Compliance Frameworks and Regulations

Compliance frameworks shape your security strategy because noncompliance carries fines, lost contracts, and reputational harm.

| Framework | Scope | Key Requirement |
|-----------|-------|-----------------|
| **PCI DSS** | Payment card data | 12 requirements around card data protection |
| **ISO/IEC 27001** | Information security management | ISMS with formal risk treatment |
| **ISO/IEC 27002** | Controls guidance for 27001 | 93 controls across 4 themes |
| **SOC 2** | Service provider controls | Trust Services Criteria: security, availability, processing integrity, confidentiality, privacy |
| **NIST CSF 2.0** | Voluntary risk framework | Six functions: Govern, Identify, Protect, Detect, Respond, Recover |
| **CIS Controls v8** | Prioritized defensive actions | 18 controls organized by implementation group |
| **CSA CCM** | Cloud services | Cloud-specific controls mapped to ISO and NIST |

### Privacy Regulations

Privacy regulations add legal duties tied to personal data collection and processing:

| Regulation | Region | Key Requirement |
|-----------|--------|-----------------|
| **GDPR** | European Union | Lawful basis for processing; right to erasure; 72-hour breach notification |
| **CCPA / CPRA** | California | Right to know, delete, and opt out of data sale |
| **LGPD** | Brazil | Similar to GDPR; DPA, legal basis, data subject rights |
| **COPPA** | United States | Parental consent required for children under 13 |
| **HIPAA** | United States | Protected Health Information (PHI) safeguards |

*The exam may ask you to apply GDPR's right to erasure or COPPA's age verification in a scenario. Focus on what each regulation requires of the organization.*

**Apply the notification threshold (1.3).** Under [GDPR Article 33](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32016R0679), a processor alerts the controller without undue delay after learning of a personal data breach. The controller must notify the competent supervisory authority without undue delay and, where feasible, within 72 hours of awareness unless risk to people's rights and freedoms is unlikely. Document the breach and assessment even when notification falls outside the requirement. Explain any delay beyond 72 hours when filing a late notification.

### Audit Types

Understanding audit types helps you advise leadership on evidence preparation:

- **Attestation** — an independent practitioner reports an opinion or conclusion on defined assertions, scope, and period. Read the exceptions and limitations.
- **Examination** — deep independent review of specific assertions.
- **Agreed-upon procedures (AUP)** — auditor performs procedures both parties agree on; no opinion issued.
- **Internal audit** — conducted by the organization's own audit function; less independence.

### Match evidence to an obligation (1.3)

A hospital asks for an access review covering patient records. A payment processor asks about the cardholder data environment. For a government contract or utility, identify the covered system, regulator and contract clauses first. Before granting overseas support access, ask counsel whether export controls restrict the technology or technical data involved.

An **assessment** compares current practice with a target, such as a CIS configuration benchmark. An **audit** evaluates evidence against defined criteria. **Certification** provides formal recognition within a stated scope. Check which sites and services fall inside a supplier’s ISO/IEC 27001 certificate before relying on the result.

## Threat Modeling

Threat modeling focuses defense where attackers actually operate. You pick the model that fits the question being asked.

| Framework | What it answers |
|-----------|----------------|
| **MITRE ATT&CK** | What real adversary TTPs look like, mapped to detection and response |
| **CAPEC** | Common attack patterns against software and systems |
| **Cyber Kill Chain** | Stages of an intrusion from reconnaissance to actions on objectives |
| **Diamond Model** | Relationships between adversary, capability, infrastructure, and victim |
| **STRIDE** | Six threat categories against a component or data flow |
| **OWASP Top 10** | Most critical web application security risks |
| **PASTA** | Process for Attack Simulation and Threat Analysis — risk-centric, attacker-focused |

### STRIDE in Practice

**STRIDE** is the most commonly tested threat-modeling method because it maps neatly to countermeasures:

| Threat | Countermeasure |
|--------|----------------|
| **Spoofing** | Authentication |
| **Tampering** | Integrity controls, signing |
| **Repudiation** | Audit logging and non-repudiation |
| **Information Disclosure** | Encryption and access control |
| **Denial of Service** | Availability controls, rate limiting |
| **Elevation of Privilege** | Least privilege, authorization checks |

Apply STRIDE to each component in a data flow diagram. Every arrow and process bubble has a different threat profile.

### Model a payroll approval before and after deployment (1.4)

An **abuse case** describes an unwanted outcome. Here, one person submits and approves a pay change. A shared approver account is an **antipattern** because the audit trail loses individual accountability. Draw an **attack tree** with the unwanted outcome at the root and alternative causes below, such as conflicting roles or an unreviewed exception. A graph also shows dependencies shared across branches.

During design, mark the trust boundary between payroll and the approval service. Compare the authority, technical knowledge, budget and time available to an employee and a supplier. Supply chain access changes which controls need independent verification. Require separate named approvers in the design. After deployment, reconcile the diagram with actual role assignments, supplier connections, public services and unsanctioned cloud accounts. Review authorization code and sample approval records after staffing changes.

## AI Security Challenges

SecurityX adds AI threats because both attackers and defenders now use machine learning. Understand the attack mechanisms so you can recommend controls.

| AI Attack | Mechanism | Mitigation |
|-----------|-----------|------------|
| **Prompt injection** | Crafted input overrides model instructions | Input sanitization, output filtering |
| **Training data poisoning** | Corrupts a model by inserting malicious training examples | Data provenance, integrity checks |
| **Model theft** | Extracts a proprietary model through repeated queries | Rate limiting, query monitoring |
| **Model inversion** | Reconstructs sensitive training data from model outputs | Differential privacy, output minimization |
| **Deep fakes** | Generates convincing fake media for fraud or disinformation | Detection tooling, multi-channel verification |
| **Adversarial examples** | Subtly altered inputs that fool a classifier | Adversarial training, ensemble methods |

For a broader look at how AI is reshaping the threat landscape and what governance frameworks struggle with, read [the state of AI in cybersecurity](/articles/state-of-ai-cybersecurity-2026/) and the critical review of [AI governance certifications](/articles/ai-cybersecurity-governance-certifications-disappointing/). The [CompTIA SecurityAI+ course](/secai-plus-start/) covers AI security in far greater depth if this is a focus area for you.

### Review an AI service before procurement

A supplier proposes sending support tickets to an external summarizer. **Compliance (1.3)** starts with the processing agreement, permitted locations, retention duties and deletion exceptions. Check which obligations apply to each party. Record the approval owner and evidence required from subprocessors.

For **threat modeling (1.4)**, draw the flow from ticket to model to case record. A ticket author controls part of the input. A generated summary might include misleading instructions. For **AI adoption (1.5)**, restrict the integration to drafting, enforce case access before retrieval and require an analyst to approve changes. *Reject a design where writing text in a ticket grants authority to change another case.*

### Trace information through an AI service (1.5)

- **Before inference**, limit sensitive input with data loss prevention (DLP). Check the origin and approval history of model packages and retrieval sources. An unauthorized change in the ingestion pipeline risks corrupting later answers.
- **During inference**, apply per-user workload limits and preserve capacity for urgent cases. A few expensive requests risk a model denial of service even at low request counts.
- **After inference**, treat generated text as untrusted data. Render a summary as plain text, check disclosure against the recipient’s permissions and keep generated instructions out of automated actions. Input filtering alone leaves these decisions unresolved.

For a live video request to change payroll details, verify the caller through a known contact method. An interactive deepfake still allows a conversation. Require a second approver for the change.

**Set an acceptable-use policy.** Assign an ethics reviewer to assess unequal outcomes and define an appeal process. Treat claims of automated exploit generation as a reason to review exposure and patch readiness. A generated claim alone gives no evidence of compromise.

## Governance Exam Tips

- When a question asks you to choose a governance document, ask: is it binding? Policies and standards are. Guidelines are not.
- ALE math appears on the exam. Practice: Asset = $500,000, EF = 20%, ARO = 0.5. SLE = $100,000. ALE = $50,000.
- For ongoing vendor controls, review the Type II period, scope, exceptions, and complementary user entity controls. A Type I report can still help assess a newly implemented control.
- STRIDE maps directly to countermeasures. Memorize the six categories and what stops each one.
- GDPR's 72-hour breach notification window is a frequent distractor question.

## Address cross-border obligations and corporate change (objective 1.3 and 1.4)

The EU Digital Markets Act sets duties for designated gatekeepers. It is not a general privacy law for every organization. Cross-border privacy obligations differ by jurisdiction, including GDPR in the EU, CCPA/CPRA in California, PIPL in China, and POPIA in South Africa. Map data subjects, processing, transfer path, legal basis, contract, and responsible counsel before choosing a control.

A merger or divestiture changes trust boundaries, identity ownership, asset inventory, records retention, and vendor access. Add it as a governance trigger. Before a system or business unit moves, inventory identities and data flows, assign accountable owners, set transition access, and schedule a post-change control review.

## Govern AI agency, guardrails, and disclosure (objective 1.5)

For an AI assistant that drafts a policy change, allow read-only review and proposal generation. Require a human owner to approve release or external communication. Define input boundaries, accessible data, allowed tools, rate or cost limits, logging, and escalation before deployment. Disclose AI involvement when policy, contract, or the recipient requires it. Do not infer consent to broader action from an assistant's generated recommendation.

### Separate legal hold from cross-border e-discovery

A legal hold suspends ordinary deletion for identified information relevant to a matter. Cross-border e-discovery adds jurisdiction, transfer, data localization, privacy, and conflict-of-law questions to collection and production. Preserve the hold notice and custodian scope, then have counsel approve collection, access, transfer, and production paths before moving records across borders.

### Review an automated account decision (1.5)

An explainable model gives reviewers a way to examine the factors behind a decision. A non-explainable model offers limited insight into how those factors combined. For example, a reviewer might trace a decision tree to an unusual sign-in location. A fluent explanation from a separate assistant offers no proof of the original model’s reasoning.

Guard against **overreliance** by requiring an independent check before suspending an account. Compare the alert with recent travel approvals and sign-in records. Track reversals to learn where reviewers need better evidence.

## Evaluate a supplier’s recovery assistant (objectives 1.2 through 1.5)

- **Recovery.** Remote journaling sends a record of changes to another location for replay. A connected backup supports rapid access. A disconnected copy reduces exposure to incidents affecting online systems. Check journal completeness and the age of the last isolated restore point.
- **Governance.** Due diligence includes investigating the supplier’s recovery claims and reviewing test evidence. Due care includes maintaining safeguards such as separate recovery credentials and tested backups.
- **Threat modeling.** Consider geopolitical pressure, activism, notoriety and espionage alongside financial gain. A public disruption and a quiet loss of sensitive records suggest different priorities. Neither event establishes motive by itself.
- **AI integration.** An insecure plug-in might give a support assistant permission to restore production data when the user requested a status report. Limit the plug-in to read access and require an independent authorization decision for recovery actions.

## Trace a Control Through Routine Review (1.1 and 1.2)

A payroll policy requires approval from two named roles. Map the policy to a configuration standard, an operator procedure, a training exercise and a review schedule. The security program owner documents the control and reports its status. Management approves staffing and resolves exceptions. A configuration-system report checks policy drift. Compare it with sampled approvals before accepting the automated status.

For the staging copy, name the approved data at creation, who may use or share it, and how the team removes it when testing ends. Check the deletion record and any legal hold. If a data leak affects privileged records, follow the incident and crisis plans in parallel. Record the incident's severity, business consequence, affected people and next decision time. An extreme but plausible exercise combines unavailable payroll with a compromised supplier account and a missed recovery deadline. Test the continuity response and the confidentiality response separately.

## Check Design Assumptions After a Transfer (1.3 to 1.5)

For a utility, record which operations, safety and reporting rules apply to the specific service. For a healthcare organization, identify covered records, processing parties and retention duties. Map each applicable requirement to a security framework or industry benchmark and then to evidence from the actual environment. A framework mapping helps organize a review. A certification concerns the scope and period defined by its issuer.

Before a company acquires or sells a service, compare diagrams, source review records, public service listings and owner inventories. Assign responsibility for unapproved accounts, externally reachable services and retained vendor connections. For an existing system, compare these records with the approved boundary. For a proposed system, document an abuse case, the exposed asset, the control selection and the acceptance evidence. An attack tree or graph records plausible relationships among events. Use it to compare defensive controls and do not treat a path in the model as evidence of actual access.

For an AI plug-in, require a narrow purpose, explicit tool permissions and an approved output destination. Inventory model packages, data sources and software dependencies. Check whether a model-generated output could cause a tool action or disclose restricted data. Give reviewers a separate approval control and a way to confirm what an automated decision used as input.

### Prioritize two payroll findings (1.2)

A restored export matches its approved hash, but the access log shows a privileged account retrieved the source file outside the approved window. The hash addresses file integrity only. Check the recipient, account use and affected records before assessing confidentiality and privacy impact. Use the incident response exercise to test notification and escalation as well as technical recovery.

Rank the unapproved access and the failed recovery separately by likelihood and business impact. Record uncertainty, name the remediation owners and set an evidence requirement for each closure. For integrity, verify the approved signing or hashing record and tamper alerts independently of the restored system. For confidentiality, verify access removal and review subsequent activity.

### Compare the same threat across two organizations (1.4)

A supplier has support access to payroll at one company and no access at another. The actor’s motive and resources might be identical, but the exposed paths differ. Compare available time, funding, specialist knowledge and access to upstream components. An actor capable of introducing a flaw into a supplier’s build poses a different risk from an actor who only knows about an existing flaw. Use supplier change records, approved software inventories and public service listings to check which exposure applies. Review the design before deployment and reconcile the same boundary against production records afterward.

### Assign a decision owner during a breach (1.2 and 1.3)

The crisis lead decides whether to invoke alternate payroll and coordinates approved communications. The incident lead contains the access path and preserves evidence. For an encrypted payroll database, check application reads and key-use records before ruling out disclosure. An authorized application might return plaintext even when storage encryption works as designed.

For an online service aimed at children, ask counsel to check whether the service and its collection of personal information fall within COPPA. Covered operators generally need verifiable parental consent before collection, subject to the rule’s exceptions. An unverified age field alone gives no evidence of consent.

For actor capability in objective 1.4, distinguish a public claim about a weakness from independent evidence of a working exploit linked to a specific actor. Record the source, confidence and affected technology. Use the assessment to prioritize patching and protective monitoring. Avoid attributing a local incident from a public claim alone.

## Reconcile a remote journal before replay

**Integrity risk (1.2).** In a recovery exercise, the primary system sends each committed payment to a **remote journal**. The test restore posts one ledger entry per journal row. A protected settlement report lists three payments. The recovery team sees three entries in the journal and matching totals.

| Payment ID | Settlement report | Remote journal |
|---|---:|---:|
| A | $40 | $40 |
| B | $60 | $60 twice |
| C | $60 | Missing |

*Should the payment owner approve replay?* **Hold the batch.** Both totals reach $160. Replaying all three entries would record B twice and omit C. Removing the duplicate alone leaves only $100.

Check the replication logs for interruptions and retries. Review access records for possible interference before assigning a cause. Preserve the journal and reconstruct a separate test copy from approved records. Require one entry per committed ID, the correct recipient and amount for each payment, and a matching settlement total before the owner approves release.

## Set the claims cutover limits (1.2) {#set-claims-cutover-limits}

A benefits administrator plans to move its claims approval service to a new deployment. The owner permits read-only claim status for at most 25 minutes during a cutover. Every approval still requires a current authorization decision. A report from the hosting supplier measures public endpoint availability. Its tests exclude the policy service and staff approval path.

| Supplied record | What to decide |
|---|---|
| Approved maintenance window ends at 14:25 UTC | Restore the approved service and finish the business checks by the end of the window. |
| Rehearsal RC-1 shows nine minutes to revert the application and four minutes to validate it | Calculate the latest time to order a backout. Treat the stages as sequential. |
| Test checklist requires a status read, an authorized approval and a denied approval without a current decision | Define who should verify each outcome before normal operation resumes. |

**Worked decision.** The latest backout time is **14:12 UTC**. The cutover lead orders the backout. The claims service owner verifies the allowed status read and authorized approval, and the security owner verifies denial of approval without a current decision. The supplier's report covers the public endpoint. Attach separate end-to-end approval evidence to the change record. If the read-only limit or backout window will be exceeded, return the decision to the business owner and follow the continuity plan.

Carry the backout deadline and approval rule to [the architecture check](/casp-plus/security-architecture/#test-claims-degraded-mode).

## Next Steps

With governance, risk, and compliance established, move to [Security Architecture](/casp-plus/security-architecture/) to design resilient systems that serve the risk strategy. Then continue to [Security Engineering](/casp-plus/security-engineering/) to implement those designs. When you have covered all four domains, test your readiness with the [CompTIA SecurityX Practice Test](/casp-plus-practice-test/) and review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/).
