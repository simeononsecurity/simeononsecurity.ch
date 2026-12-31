---
title: "ISC2 CISSP: Security Governance and Risk Management"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study CISSP ethics, governance, and risk. Review supplier access and AI-assisted decisions for the April 2027 outline."
genre: ["ISC2 CISSP Course", "Security Management", "Risk Management", "Security Governance", "Compliance", "ISC2 Certification", "Information Security", "Supply Chain Risk", "Security Policy", "Cybersecurity"]
tags: ["ISC2 CISSP", "CISSP", "security and risk management", "professional ethics", "CIA triad", "governance", "risk management", "BIA", "SCRM", "security awareness", "compliance", "NIST"]
cover: "/img/cover/isc2-cissp-security-risk-management-illustration.webp"
coverAlt: "A cybersecurity professional analyzes a holographic display of a complex network topology, surrounded by abstract representations of risk management concepts and vibrant data flows in various colors."
coverCaption: "Master Security and Risk Management for the CISSP Exam"
---

[Click Here to Return To the ISC2 CISSP Course Page](/cissp-start/)

**Security Governance and Risk Management** is **13.6%** in the April 2027 outline. The April 2024 outline names this domain **Security and Risk Management** and assigns **16%**. This module covers the managerial foundation of the whole certification: ethics, core security concepts, governance, compliance, and risk. *The CISSP thinks like a manager, not a technician. When two answers seem right, pick the one that protects the organization and follows policy.*

**Exam date.** The 16% weight above follows the April 15, 2024 outline. The outline effective April 15, 2027 names this domain **Security Governance and Risk Management** and assigns **13.6%**, tied with Identity and Access Management.

## Professional Ethics

You promote **professional ethics** above all else. The **ISC2 Code of Professional Ethics** has four canons you must apply in order:

1. Protect society, the common good, public trust, and the infrastructure
2. Act honorably, honestly, justly, responsibly, and legally
3. Provide diligent and competent service to principals
4. Advance and protect the profession

When canons conflict, the earlier canon wins. You also follow your **organizational ethics** and code of conduct.

## Core Security Concepts

You apply the **5 Pillars of Information Security**. The classic **CIA triad** is the core, extended with authenticity and non-repudiation.

| Concept | Meaning |
|---------|---------|
| **Confidentiality** | Only authorized people see the data |
| **Integrity** | Data stays accurate and unaltered |
| **Availability** | Authorized users reach the data when needed |
| **Authenticity** | The source of data or a message is genuine |
| **Non-repudiation** | A party cannot deny an action they took |

**Non-repudiation** gives a reviewer evidence to evaluate a disputed action. For a signed payment approval, check the signed record, the signer’s authority and who controlled the signing key. Shared credentials weaken attribution even when the signature verifies.

## Security Governance

**Security governance** aligns the security function to business strategy, goals, and objectives. Security exists to support the mission, not to block it. You translate business needs into a hierarchy of documents:

| Document | Role | Mandatory? |
|----------|------|------------|
| **Policy** | High-level management intent | Yes |
| **Standard** | Specific mandatory requirements | Yes |
| **Procedure** | Step-by-step instructions | Yes |
| **Guideline** | Recommended best practice | No |

### Put a policy into practice (1.6 and 1.8)

A payroll **policy** requires independent approval for bank changes. The **standard** requires two distinct staff identities. The **procedure** tells the clerk how to submit the change and the supervisor how to verify and record approval. A **guideline** suggests a quiet location for verification calls.

When a supervisor leaves, **termination procedures** should revoke access and reassign pending approvals. Name a policy owner, publish the approved revision and train both roles. *Check one pending request after a departure. The new approver should see the request, and the former supervisor should lose access.*

## Legal, Regulatory, and Compliance

You understand the **investigation types** because each has a different burden of proof and goal:

- **Administrative** - internal, policy violations
- **Criminal** - law enforcement, "beyond a reasonable doubt"
- **Civil** - disputes between parties, "preponderance of evidence"
- **Regulatory** - a government regulator enforcing rules
- **Industry standards** - frameworks like PCI DSS

**Follow the exam edition.** The list above follows the April 2024 outline. For April 2027, study the four investigation types under 1.5 and review requirements such as PCI DSS under 1.4.

**Jurisdiction matters (1.4 and 1.5).** The civil and criminal examples above describe common US trial standards. At intake, identify who owns the inquiry, which records need preservation and who has authority to release them. Ask counsel to check privacy, licensing, export restrictions and cross-border transfer obligations before sharing evidence with a foreign supplier.

**Cybercrime and breach duties (1.4 and 1.5)** raise separate questions. A suspected attempt to divert a payment warrants investigation even if no personal records left the company. An accidental disclosure to the wrong recipient needs a privacy assessment even without evidence of criminal intent. Document the facts, preserve relevant records and ask counsel which reporting deadlines apply.

## Business Continuity

You identify **Business Continuity (BC)** requirements through a **Business Impact Analysis (BIA)**. The BIA finds critical processes and sets the key recovery metrics:

| Metric | Meaning |
|--------|---------|
| **RTO** | Recovery Time Objective, how fast you must restore a process |
| **RPO** | Recovery Point Objective, how much data loss you can accept |
| **MTD** | Maximum Tolerable Downtime before the business fails |

**Budget time for the business process (1.7).** A payroll team tolerates eight hours of disruption before missing a payment deadline. An application recovery target of five hours leaves three hours for reconciliation and release. A four-hour reconciliation would exceed the limit even if IT met its target. Include the bank's cutoff and any manual fallback in the impact analysis.

## Risk Management

**Risk management** is the heart of this domain. You identify threats and vulnerabilities, analyze risk, then choose a response.

Quantitative analysis uses formulas you must know:

- **SLE** (Single Loss Expectancy) = Asset Value x Exposure Factor
- **ALE** (Annualized Loss Expectancy) = SLE x ARO (Annualized Rate of Occurrence)

You then pick a **risk response**:

| Response | Action |
|----------|--------|
| **Mitigate** | Apply controls to reduce risk |
| **Transfer** | Shift risk to a third party, like insurance |
| **Avoid** | Stop the risky activity |
| **Accept** | Acknowledge and live with the risk |

You ground this in **risk frameworks** such as **ISO 27005**, **NIST RMF (SP 800-37)**, **COBIT**, **SABSA**, and **PCI DSS**.

### Measure risk improvement (1.9 through 1.11)

Use **STRIDE** to examine a payroll transfer. For each data flow, consider spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege. An unauthorized bank change threatens integrity. A supplier retaining unnecessary account details creates a separate privacy risk even when every payment reaches the right recipient.

Set **minimum supplier requirements** for change approvals and data deletion. Agree on a deadline for reporting exceptions. Sample approval records and deletion evidence separately. Send internal findings to the risk owner and report externally when the contract or applicable law requires disclosure.

*What would show greater **risk management maturity**?* A one-time review finds a late deletion. A repeatable program measures overdue deletions each month, assigns corrective work and verifies the trend after the supplier changes its process.

## Supply Chain Risk Management

**SCRM** addresses risk from vendors and suppliers. Watch for product tampering, counterfeits, and weak vendor security. A silicon root of trust supports hardware integrity checks. An **SBOM** lists components within its declared scope and helps identify affected dependencies. Verify its freshness and coverage before treating an absent component as absent from the product.

## Security Awareness and Training

People are the most common attack vector, so you build a **security awareness, education, and training program**. Awareness changes behavior, training builds skill, and education builds understanding. You measure it with simulated phishing and track improvement over time.

**Refresh the exercise (1.12)** when a supplier starts accepting cryptocurrency. Ask staff whether a blockchain record proves the receiving address belongs to the supplier. *A recorded transfer shows the destination address. Verify ownership through an established supplier contact before approving a change.*

## Review a payroll contractor's transfer

A payroll contractor moves to recruiting. HR reports the transfer on time, but the contractor still belongs to the payment approval group. *Which control failed, and how would you show the fix worked?*

- **Personnel security (1.8)** starts with screening appropriate to the role, agreements and a named sponsor. Require the sponsor to review access on transfer and set an end date for the new role. Revoke obsolete physical and logical access.
- **Threat modeling (1.10)** follows the payroll export from the application to the bank. Mark where control changes hands. An obsolete approver role creates a path to unauthorized release. Separate preparation and approval, then check whether the former approver still has effective access.
- **Due care and due diligence (1.3)** work together. Management sets the separation requirement and funds enforcement. A reviewer samples transfers against access records and follows up on exceptions. For training (1.12), compare overdue removals per transfer before and after the sponsor exercise.

## Reassess governance during acquisition and update the program (1.3, 1.4, and 1.12)

An acquisition can inherit policies, liabilities, systems, identity stores, contracts, and unresolved findings. A divestiture can leave orphaned accounts, shared data, and unclear service ownership. Add each change to governance review and assign owners for integration or separation decisions.

Cross-border data handling needs jurisdiction-specific review. GDPR, CCPA/CPRA, China's PIPL, and South Africa's POPIA differ in scope and duties. Map processing and transfers with legal counsel rather than treating one privacy framework as a substitute for another.

Security-awareness programs need recurring content review and measurable practice. Use champion-led discussions, short scenario exercises, and carefully designed gamification to reinforce decisions. Review content after policy, threat, technology, or incident changes. Measure behavior and reporting quality, not quiz completion alone.

## Decide whether to approve a payroll supplier (1.3, 1.4 and 1.7 through 1.12)

A supplier plans to move payroll processing abroad. Ask the governance committee to name a decision owner. Have counsel review software licensing, intellectual property rights, import and export controls, cross-border transfers and breach reporting duties. A FedRAMP authorization for a cloud service addresses a defined scope. Check which services and customer duties fall outside the assessment.

- **Continuity and personnel.** Include the bank cutoff and the supplier’s recovery time in the business impact analysis. Require lawful screening appropriate to each role, signed confidentiality terms and a named sponsor before onboarding contractors.
- **Risk measurement.** Model a false payment approval at the supplier boundary. Separate approvers to prevent the error, reconcile payments to detect discrepancies and document how to correct them. Track overdue reviews each month and escalate repeated misses to the risk owner.
- **Supplier assurance.** A physically unclonable function (PUF) uses manufacturing variation to help identify a device. Device identity alone gives no assurance about later software changes or unauthorized implants. Check supplier provenance, update commitments and the software bill of materials.
- **Training.** Give staff a fictional AI-generated voice request to redirect payroll. Measure how often staff use the approved callback procedure and report the request.

### Choose a framework by purpose (1.3 and 1.9)

| Management question | Starting point |
|---|---|
| **Who directs and evaluates enterprise technology?** | COBIT defines governance and management objectives. |
| **How do business needs shape the security architecture?** | SABSA traces security requirements to business goals. |
| **How should a team manage information security risk?** | ISO/IEC 27005 offers risk management guidance. |
| **How should a system owner select, assess and monitor controls?** | The NIST Risk Management Framework connects these activities across the system lifecycle. |

*Check binding requirements first.* A payroll supplier accepting card payments for another service still needs a **PCI DSS scope assessment** for the relevant payment environment. An enterprise governance review alone does not establish payment security compliance.

## Review a supplier’s decisions under the April 2027 outline

*A payroll supplier’s AI flags a worker for fraud. Should payroll withhold pay on the score alone?* **Pause the recommendation (1.1).** Have an authorized reviewer check the source records, give the worker a way to challenge errors and restrict access to the case. Compare false alarms across groups using approved data to check for unfair outcomes.

- **Governance and reputation (1.3 and 1.11).** Wrongful accusations by a supplier put employee trust in your organization at risk. Before renewal, ask for evidence of corrected decisions. Assign a committee member to review unresolved appeals each quarter.
- **Contractor access (1.8).** A service-level agreement (SLA) requires removal within one hour of the sponsor’s notice. Compare the notice time with the time access ended. A ticket acknowledgment alone proves only receipt.
- **Training (1.12).** Ask payroll staff and worker representatives where reporting stalled. Revise the exercise and compare the proportion of disputed cases routed to a reviewer on time before and after the change.

**Review the supplier’s access deadline (1.8 and 1.11).** The sponsor sends a removal notice at 14:05. The supplier acknowledges the ticket at 14:12 and the access log shows revocation at 15:19. The one-hour deadline was 15:05. Record the 14-minute breach against the supplier SLA. Ask the access owner to confirm that existing sessions ended and that a subsequent request was denied. Bring the missed deadline and the proposed corrective action to the governance committee.

### Check which obligations apply (1.4, 1.5 and 1.9)

**HIPAA** is the US Health Insurance Portability and Accountability Act. For a hospital’s claims service, first establish whether the hospital is a covered entity and the supplier acts as a business associate. For regulated entities, assess risks to the confidentiality, integrity and availability of electronic protected health information. A risk framework helps organize the assessment. The law defines the duties.

The April 2027 investigation list covers **administrative, criminal, civil and regulatory** matters. Check industry standards separately under compliance requirements (1.4).

## Define what must continue during an outage (1.7) {#define-continuity-requirements-for-intake}

In the [grant-intake continuity exercise](/cissp-start/#grant-intake-continuity-exercise), the university's impact analysis identifies two deadlines. The approved manual intake channel must receive submissions within 30 minutes of the outage. The application must restore its supported online submission path within 45 minutes. Both channels must preserve receipt time and restrict access to the assigned review group.

**Decision.** Ask the business owner to approve the manual channel, the staff roster, and the record retention rules before the exercise. Require evidence for each deadline and each continuing safeguard. Record the time the first manual submission was accepted separately from the time the online path passed its recovery test. The two measurements answer different business questions.

## Next Steps

With the management foundation set, move to [Asset Security](/cissp/asset-security/) to classify and protect data, then [Security Architecture and Engineering](/cissp/security-architecture-and-engineering/). Compare frameworks further in the [cybersecurity certifications comparison guide](/articles/cybersecurity-certifications-comparison-guide-2026/), and return to the [ISC2 CISSP Course](/cissp-start/) for the full path.
