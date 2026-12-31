---
title: "Security+ SY0-701 Security Program Management"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Work a SY0-701 risk register with loss estimates, vendor review, recovery targets, audit evidence, and a measured awareness exercise."
genre: ["CompTIA Security+ Course", "Security Governance", "Risk Management", "Compliance", "Audits", "Security Awareness", "CompTIA Certification", "Information Security", "Third-Party Risk", "Cybersecurity"]
tags: ["CompTIA Security+", "SY0-701", "security governance", "risk management", "third-party risk", "compliance", "audits", "penetration testing", "security awareness", "SLE", "ALE", "ARO", "BIA", "GDPR", "policies"]
cover: "/img/cover/comptia-security-plus-sy0-701-security-program-management.webp"
coverAlt: "An abstract digital illustration showing interconnected nodes and elements representing governance, risk management, compliance, and security audits, with a dark background and vibrant accent colors."
coverCaption: "Master Security Program Management for the SY0-701 Exam"
---

[Click Here to Return To the CompTIA Security+ Course Page](/security-plus-start/)

**Security Program Management and Oversight** is **20%** of the **CompTIA Security+ (SY0-701)** exam. This module covers governance, risk, third-party management, compliance, and awareness. *This is the managerial side of security that ties technical controls to business goals.*

The technical domains protect systems. This domain answers why and how an organization decides what to protect, how much risk it accepts, and who is accountable.

## Security Governance

Governance sets the direction and the rules.

| Document | Purpose |
|----------|---------|
| **Policy** | High-level intent (acceptable use) |
| **Standard** | Mandatory rules (AES-256 for data) |
| **Procedure** | Step-by-step instructions |
| **Guideline** | Recommended best practice |

Governance structures include **boards**, **committees**, and **centralized vs. decentralized** models. Define data roles clearly: the **data owner** sets classification, the **data custodian** maintains it, and the **data processor** handles it on the owner's behalf.

## Risk Management

You identify, assess, and treat risk on a repeating cycle.

- **Identification** finds threats and vulnerabilities.
- **Assessment** can be **qualitative** (high/medium/low) or **quantitative** (dollar values).
- **Analysis** measures likelihood and impact, often on a risk matrix.
- A **risk register** tracks each risk, its owner, and its status.

Quantitative analysis uses three formulas:

| Term | Formula | Meaning |
|------|---------|---------|
| **SLE** | Asset Value × EF | Loss from one event |
| **ARO** | Rate | Times per year an event occurs |
| **ALE** | SLE × ARO | Expected yearly loss |

You then choose a **risk strategy**:

- **Mitigate** reduces the risk with controls.
- **Transfer** allocates some financial impact through a contract or insurance. The organization keeps accountability and uncovered impact.
- **Accept** keeps the risk when cost outweighs benefit.
- **Avoid** stops the activity that creates the risk.

Compare control cost with expected loss, legal duties, safety needs, and operational impact before deciding.

## Third-Party Risk Management

Vendors extend your attack surface, so you vet them.

- Assess with **vendor questionnaires**, **right-to-audit clauses**, and **independent assessments**.
- Watch the **supply chain** for tampered hardware or compromised software.

Know the agreement types:

| Agreement | Purpose |
|-----------|---------|
| **SLA** | Service performance targets |
| **MOU/MOA** | Intent to work together |
| **MSA** | Master terms for ongoing work |
| **SOW** | Specific deliverables and scope |
| **NDA** | Protects confidential information |
| **BPA** | Terms between business partners |

**Check the response-time agreement (5.3).** The SLA requires a first response within one hour for at least 98% of eligible support tickets. The monthly report shows 97 timely first responses out of 100 eligible tickets. The observed 97% misses the target by one percentage point. Check the received and first-response timestamps and apply only the exclusions defined in the agreement. If the result holds, record it as a missed target and ask the contract owner to review the remedy and corrective plan.

## Compliance and Privacy

Compliance work evaluates whether defined activities meet specified requirements within an assessed scope and time period. An audit result does not prove that every system is secure or will remain compliant.

- **Regulatory** duties have legal force where applicable, such as GDPR and HIPAA. PCI DSS is an industry standard mainly enforced through payment contracts and card-brand or acquirer programs. Check the obligations that apply to your organization.
- Non-compliance brings **fines**, **sanctions**, and **reputational damage**.
- **Data privacy** covers **data sovereignty** (laws of where data lives), **classification**, **retention**, and **legal holds**.

Compare popular privacy tools in [best privacy browsers](/articles/best-privacy-browsers-librewolf-brave-firefox-tor/).

## Frameworks and Standards

Frameworks give you a proven structure instead of starting from scratch.

| Framework | Focus |
|-----------|-------|
| **NIST CSF 2.0** | Govern, Identify, Protect, Detect, Respond, Recover |
| **ISO 27001** | Information security management system |
| **SOC 2** | AICPA examination and report on controls relevant to selected Trust Services Criteria |
| **PCI DSS** | Cardholder data protection |

## Audits and Assessments

You verify that controls work.

- **Internal audits** are run by staff for self-assessment.
- **External audits** bring independent third parties for attestation.
- **Penetration tests** can be **offensive**, **defensive**, or **integrated**, run as **known**, **unknown**, or **partially known** environments.

## Security Awareness

People need clear reporting paths and training which matches their work.

- Run **phishing campaigns** to train and measure user response.
- Teach **anomalous behavior recognition** so users report odd activity.
- Track **metrics** such as simulation click rate and report rate alongside observed behavior, reporting quality, and follow-up. A single rate does not establish program effectiveness.

## Business Continuity and Disaster Recovery

You plan to keep the business running through disruption.

- A **Business Impact Analysis (BIA)** ranks critical functions.
- **RTO** is how fast you must recover, and **RPO** is how much data loss you can accept.
- **Tabletop exercises** rehearse the plan without touching production.

## Practice: Make a Risk Decision

Harbor Library estimates a ransomware event would affect a records service valued at $40,000. For this fictional exercise, the exposure factor is 0.25 and the annual rate of occurrence is 0.2. Compute single loss expectancy: $40,000 × 0.25 = $10,000. Compute annual loss expectancy: $10,000 × 0.2 = $2,000. These are planning estimates, not a forecast. Test a low and high assumption, then record the range. A $3,000 annual control is not automatically wrong or right because safety, legal duties, and other harms also matter.

Create this risk-register row, then update the missing fields:

| Risk | Evidence | Owner | Treatment | Due | Residual risk | Verification |
|------|----------|-------|-----------|-----|---------------|--------------|
| Export service lacks a tested restore | Last backup exists, no restore record | Library IT lead | Test isolated restore and restrict backup write role | Set a date | Document after test | Restore log and access test |

Add one vendor question: who can access the backup, how is access logged, and how long does the vendor retain copies? Record the source and date of the answer. For a business impact analysis, identify the critical service and its users. Use the previous lesson's fictional RTO of 8 hours and RPO of 24 hours. Explain which restore evidence checks each target.

Write a policy statement, a mandatory standard, a step-by-step procedure, and an optional guideline for the export workflow. For audit evidence, name the owner, control, scope, test date, result, and exception. For awareness, run a tabletop with synthetic phishing messages and measure both reporting rate and quality of reports. Do not send simulated phishing to real staff without authorization.

**Use the current scope checklist.** The [SY0-701 version 5.0 PDF](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf) lists the individual exam topics. The older Partner Resources link below opens the general catalog.

Pass when your register records a decision owner, assumptions and uncertainty, vendor evidence, a measured recovery test, and an exception or follow-up for any failed control. [NIST CSF 2.0](https://www.nist.gov/cyberframework) includes governance. [PCI SSC](https://www.pcisecuritystandards.org/standards/pci-dss/) defines PCI DSS as an industry standard for payment account data; determine applicability from the actual payment environment rather than assuming it covers every library system. Match your study notes to the [CompTIA SY0-701 objectives](https://partners.comptia.org/docs/default-source/resources/comptia-security-sy0-701-exam-objectives-(4-0).pdf).

## Exam objective expansion: risk evidence and program measures

For a quantitative risk estimate, state the assumptions behind asset value, exposure factor, and annualized rate of occurrence. For example, an asset valued at $20,000 with a 10% exposure factor has a $2,000 single loss expectancy. At an estimated 0.5 occurrences per year, the annualized loss expectancy is $1,000. These estimates support comparison. They do not predict an exact loss or replace legal, safety, and operational judgment. Record the source and confidence for each input, then revisit the estimate after new evidence.

Security testing has different purposes and permission boundaries. A vulnerability scan looks for known conditions. A penetration test attempts to demonstrate impact within an approved scope. An audit checks defined requirements and evidence. A tabletop exercise tests decisions and communication without changing production systems. Record scope, evidence period, exclusions, owner, and follow-up for each activity. A clean result means no issue was found within those limits, not that no risk exists.

Measure awareness and resilience with multiple indicators. A phishing simulation click rate is one signal. Pair it with report rate, reporting quality, repeat behavior, and remediation completion. For continuity, a BIA identifies critical functions and dependencies before selecting recovery priorities. RTO defines the target time to restore a service. RPO defines the acceptable data-loss interval. Keep the approved targets, test result, exception owner, and next test date together so the register reflects demonstrated recovery, not an unverified plan. Consult the [SY0-701 objectives](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf) for additional examples and terminology.

## Worked governance package and score key

A completed risk-register entry reads: `R-04`, member-export restore failure, owner Library IT lead, evidence no recorded test, likelihood estimate 0.2 per year, single loss estimate $10,000, annual estimate $2,000, treatment test isolated restore and restrict backup write access, due 2026-11-01, residual risk pending test, status open. At 0.1 events per year, the annual estimate is $1,000; at 0.4 it is $4,000. These values are fictional and highly uncertain. They do not establish the correct control budget by themselves.

| Artifact | Filled example |
|----------|----------------|
| BIA | Records service supports staff access. RTO 8 hours, RPO 24 hours. Owner Records lead. |
| Vendor question | Who reads backup objects and which logs prove access? Vendor answer: `not obtained`. Follow-up owner: Library IT lead. |
| Policy | Member exports need an approved purpose and restricted audience. |
| Standard | Only the records role may export named records. |
| Procedure | Request, approve, export count-only when sufficient, log, review, delete on schedule. |
| Guideline | Use an approved template for the count-only report. |
| Audit record | Control backup restore; scope Harbor Library; test date pending; result unrun; exception open. |
| Awareness tabletop | Five synthetic messages reviewed. Four were reported, three reports included useful evidence. No real staff campaign occurred. |

The tabletop reporting rate is 4/5 and the useful-report rate is 3/5 in this fictional exercise. A small sample does not estimate an organization's security culture. Do not invent a vendor answer or a restore result to complete the table. Assign follow-up and leave the status open.

Award one point each for correct SLE/ALE and sensitivity math, decision owner and due date, vendor question and honest answer state, BIA tied to a test, policy/standard/procedure distinction, and audit plus awareness evidence. Pass at 6 of 6 for the written package. A real recovery sign-off requires the actual restore record.

## Set risk limits and interpret reliability measures (objective 5.2)

Risk appetite states the broad amount and type of risk leadership accepts while pursuing objectives. Tolerance sets the permitted variation around a target. A threshold marks the point that triggers review or action. For example, an organization with low tolerance for privileged-account exposure might set a threshold of any unapproved admin account and require immediate owner escalation.

Mean time to repair (MTTR) measures average time to restore a failed service or component under the chosen reporting definition. Mean time between failures (MTBF) estimates average operating time between failures for a repairable component. Compare both with a stated target and observation window. A lower MTTR does not erase repeated failures, and MTBF is not a guarantee of future uptime.

**Check the average and the slowest repair (5.2).** A repairable service ran over a 720-hour observation window with three failures. Repairs lasted one, two and three hours with no overlap or other downtime. Operating time was 714 hours, so the estimated MTBF is 238 hours under a constant failure-rate model. MTTR is two hours. The three-hour repair still missed a two-hour limit for each outage. [NIST reliability and repair-rate estimation](https://www.itl.nist.gov/div898/handbook/apr/section4/apr451.htm)

Privacy duties depend on jurisdiction, covered data, organization role, processing purpose, and applicable law or contract. Location alone does not determine which privacy rule applies. A controller determines purposes and means of processing; a processor handles data on the controller's instructions, subject to the governing terms and law. For an erasure request, verify identity and scope, then check legal retention duties and holds before deleting. Record the decision, exception basis, and review owner.

## Govern a new library application (objectives 5.1 through 5.4)

A software development lifecycle (SDLC) policy assigns responsibility for security requirements, review, testing and release approval. Require evidence of an access check before accepting a new export feature.

- **Assessment timing.** Use a one-time assessment for initial acceptance, an ad hoc assessment after an unexpected change, recurring reviews each quarter and continuous monitoring for changes to public access.
- **Risk appetite.** An expansionary posture accepts more uncertainty for a larger potential benefit. A conservative posture limits exposure. A neutral posture weighs expected costs and benefits without a preference for taking or avoiding risk. Mandatory duties apply in all three cases.
- **Supplier review.** Due diligence includes checking evidence behind vendor claims. Disclose conflicts of interest and assign an independent evaluator when needed. Agree on written rules of engagement covering scope, timing, contacts and stop conditions before any assessment.
- **Privacy.** For a right-to-erasure request, also called the right to be forgotten, verify identity and determine which law applies. Check retention duties and legal holds before acting. Record the decision and explain any lawful exceptions.

## Assign Governance Roles and Review Dates (5.1 and 5.2)

A board sets direction. A committee tracks policy decisions and exceptions. Government bodies set or enforce rules in their jurisdictions. A centralized organization assigns one office to publish standards. A decentralized organization delegates selected decisions while keeping an escalation path. Separate policies for acceptable use, information security, change, incident response, continuity and recovery. Use standards for measurable password, access control, physical security and encryption requirements. Give onboarding, offboarding and incident response a procedure and a review schedule.

A controller determines the purpose and means of personal data processing. A processor handles the data under the controller's instructions. An internal data owner sets classification and permitted use. A steward maintains definitions and quality. A custodian applies storage or access controls. Verify which legal, regulatory and industry duties apply at each relevant jurisdiction before approving policy changes.

Choose a key risk indicator with an owner and threshold, such as the number of unapproved privileged accounts. Record its measured value in the risk report. An exception is a documented departure from a requirement, normally for a defined period. An exemption excludes a case from the requirement under specified conditions. Link either approval to its residual risk and review date.

**Apply the risk threshold to the rate (5.2).** Escalate to the records lead when at least 2% of reviews due in a month are overdue. April has two overdue of 100 due. May has three overdue of 200 due. April reaches the threshold at 2% and May stays below at 1.5%. Assign the overdue reviews for follow-up and report each month's count and denominator. [NIST guidance on cybersecurity risk indicators](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286r1.pdf)

## Review Vendor Terms and Compliance Records (5.3 and 5.4)

A work order authorizes or schedules specific work. A statement of work defines its scope, deliverables and acceptance. A memorandum of agreement records particular commitments. A memorandum of understanding records the parties' shared understanding. Review the terms and applicable law to determine whether either creates enforceable obligations.

Pair the vendor questionnaire with internal audit evidence, an independent assessment or an authorized penetration test report scoped to the service. Compare the dates and exclusions. Track subcontractors and dependencies as part of supply chain review. After selection, collect contractual service metrics, control exceptions and changes to vendor access for the next review date.

Write an internal compliance report for decision owners and an approved external report for the regulator, customer or auditor as required. Track due diligence before selection and due care through continued oversight. An acknowledgment confirms receipt or acceptance of a requirement; an attestation asserts defined facts about compliance or controls. Use automation to collect dated evidence and flag missed reviews. Check actual controls separately. Depending on the applicable terms, noncompliance might lead to contract remedies, sanctions or license loss.

## Select an Assessment Record (5.5)

An internal self-assessment collects the control owner's evidence. An internal audit reviews it under an approved charter and reports outcomes to the audit committee or assigned oversight body. External regulatory examinations and independent third-party audits apply their own criteria, scope and reporting duties. Record which party made a claim, which sampled records support it and the period covered.

Physical assessment examines site controls. Offensive assessment evaluates weaknesses, defensive assessment evaluates how controls prevent or respond, and an integrated exercise compares both sets of outcomes. In a report, distinguish passive reconnaissance based on existing sources from active reconnaissance involving interaction with assessed systems. Check authorization, permitted scope and evidence before accepting conclusions.

## Rehearse Reporting and Follow-Up (5.6)

Draft initial and recurring training around the library's handbook and reporting route. Show how to recognize an unexpected request, avoid plugging in an unknown cable, protect confidential work during a hybrid shift and verify a sender independently. Include password management, operational security, situational awareness and insider risk. An unintentional error or an unfamiliar action deserves context and follow-up before anyone assigns intent.

For a written phishing scenario, score whether the learner recognized the request, reported through the approved path and retained useful evidence without forwarding harmful content. Assign a reviewer, response time and follow-up owner. Repeat the scenario with different details after fixing a reporting gap.

## Review a Laptop Loan Program (5.1 to 5.6)

**Policy revision.** A branch starts lending laptops. Compare local and regional library rules, national obligations and cross-border requirements with the proposed loan policy. Assign a reviewer for changes in law or service scope. Add a lost-device playbook to the incident procedure. List the intake contact, escalation owner, evidence to preserve and decision deadline.

**Risk reporting.** An annual rate of 0.2 events describes an expected count per year. The probability of at least one event during a year requires a model or separate observation. For example, two incidents in one year followed by nine quiet years give 0.2 events per year. Only one of the ten years had any incident. Report both numbers with the observation period.

**Vendor and privacy review.** A patron asks the library to erase loan records. The patron is the data subject. Trace the records through the data inventory, including supplier copies, retention periods and holds. Check the service agreement for deletion evidence and notification deadlines. Ask the privacy lead to confirm the decision and record any outstanding copies.

**Assessment brief.** In a known-environment assessment, the sponsor supplies extensive system information. A partially known environment gives the assessor selected details. An unknown environment provides little advance technical detail. All three require defined authorization. Check the report for the information supplied, excluded services and which controls the reviewer assessed.

**Awareness drill.** A remote employee reports an unexpected request to copy loan records to a personal USB drive. Treat the unusual request as a possible social engineering attempt. Using unapproved removable media would create risk. An accidental attachment to the wrong ticket requires a separate disclosure review. Acknowledge the report, preserve the original message through the approved channel and ask the response lead to check for other recipients. Compare initial and repeat reporting times and use missed steps to revise the next exercise.

**Change procedure.** Before changing the loan limit, record the business reason, request approval, test the new limit with synthetic accounts and identify the rollback owner. After release, reconcile the lending rules with the handbook and retain evidence of the review.

### Check the training response (5.6)

**Shift handoff.** A colleague asks to borrow your login while a patron stands near the screen. Lock the display and direct the colleague to account recovery. Keep the patron's details out of an open discussion. Report repeated pressure to share credentials through the insider threat reporting route. Record what you saw and leave intent for the reviewer to determine.

## Next Steps

You have now covered all five SY0-701 domains. Revisit [Security Operations](/security-plus/security-operations/), [Security Architecture](/security-plus/security-architecture/), and [General Security Concepts](/security-plus/general-security-concepts/) as needed, then take the [CompTIA Security+ Practice Test](/security-plus-practice-test/) and review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/). Return to the [CompTIA Security+ Course](/security-plus-start/).
