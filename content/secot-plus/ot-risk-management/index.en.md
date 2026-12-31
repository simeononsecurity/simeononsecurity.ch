---
title: "CompTIA SecOT+ (SOT-001): OT Risk Management"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecOT+ SOT-001 risk management. Audit support sessions, assess controls and review change approvals."
genre: ["CompTIA SecOT+ Course", "OT Risk Management", "ISA/IEC 62443", "NERC CIP", "Risk Assessment", "Governance", "Supply Chain Risk", "Operational Technology", "SOT-001", "Cybersecurity"]
tags: ["CompTIA SecOT+", "SOT-001", "risk appetite", "risk register", "ISA/IEC 62443", "NERC CIP", "NIST framework", "qualitative risk assessment", "quantitative risk assessment", "residual risk", "risk treatment", "supply chain risk", "third-party risk", "RACI", "change management", "rollback plan"]
cover: "/img/cover/comptia-secot-plus-ot-risk-management-illustration.webp"
coverAlt: "A control room scene with engineers analyzing risk management data on screens, featuring turbine controls and safety monitoring systems, all set against a dark background."
coverCaption: "Assess and Treat Risk in OT Environments"
---

**CompTIA launched SecOT+ SOT-001 on December 8, 2026.** This lesson follows domain 2 of the published version 2.1 exam objectives.

Use the [CompTIA SecOT+ page](https://www.comptia.org/en-us/certifications/secot/) for current exam details. The exercises help you practice OT decisions. They do not establish exam readiness.


[Click Here to Return To the CompTIA SecOT+ Course Page](/secot-plus-start/)

**OT Risk Management** accounts for **17%** of the SecOT+ (SOT-001) exam. This domain teaches you how to find risk in an OT environment, decide how much risk the business will tolerate, and choose treatments that do not break the process. *In OT, a control that interrupts production or safety can be worse than the risk it addresses, so risk decisions must include the engineers who run the plant.*

Risk in OT carries physical and safety weight that IT risk does not. A breach can stop a turbine, contaminate a batch, or endanger workers, so impact ratings reach far beyond data loss.

## Governance, Risk, and Compliance Foundations

**Governance, risk, and compliance (GRC)** is the framework that directs OT security and keeps it aligned with the business. Good GRC balances two forces that often pull against each other.

- **Security** wants tighter controls, more monitoring, and frequent change.
- **Operations** wants uptime, safety, and stability above all else.

*The exam wants you to balance security against operations. The right answer protects the process without stopping it.*

**Safety exception (2.1).** A site loses its only approved means of confirming safe process conditions. Escalate under the emergency plan. The designated operations authority decides whether continued operation is safe. An uptime target gives no authority to override a safety requirement. [NIST OT security guide](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-82r3.pdf)

You should know the **business drivers** that justify an OT security program, because they frame why a control matters.

| Driver | Why It Matters |
|--------|----------------|
| **National security** | Critical infrastructure failure can harm a nation, not just a company |
| **Regulatory compliance** | Laws and standards require specific controls |
| **Non-compliance** | Fines, sanctions, and lost licenses follow a failure to comply |
| **Reliability** | Customers and the public depend on continuous service |
| **Legal exposure** | Lawsuits and liability follow incidents and negligence |

A breach also creates **business impact** you must be able to categorize.

- **Financial** impact includes lost revenue, fines, and recovery cost.
- **Reputational** impact erodes customer and public trust.
- **Quality** impact ruins product batches and damages output.
- **Operational** impact stops or slows production.
- **Safety** impact is the most serious, including **loss of life** and **environmental** harm.

Two recovery disciplines round out the foundation. **Business continuity** keeps essential functions running during a disruption, and **disaster recovery** restores systems and data after one.

**Safety takes precedence over uptime.** If the site cannot maintain safe operation, follow the approved emergency plan. Business continuity planning accounts for a controlled interruption and alternative service arrangements.

**Consequence review**. A spill near a public intake raises two separate questions. An immediate exposure might cause loss of life. Contamination might also damage habitat long after people leave the area. Record each consequence separately. Ask the compliance lead which legal requirements govern worker protection, release notification and preservation of records.

## Risk Fundamentals

You build every assessment from a few core ideas.

| Term | Meaning |
|------|---------|
| **Risk appetite** | The amount of risk the organization will accept to meet objectives |
| **Likelihood** | The probability that a risk event occurs |
| **Impact** | The consequence or severity if the event occurs |
| **Inherited risk** | Risk passed in from a connected system, vendor, or partner |
| **Residual risk** | The risk that remains after controls are applied |
| **Risk level** | A combined rating of likelihood and impact used to prioritize |

## Frameworks and Standards

OT security maps to published standards. The exam expects you to match each one to its scope.

| Framework | Scope |
|-----------|-------|
| **ISA/IEC 62443** | The core series for securing industrial automation and control systems |
| **NIST framework** | Broad guidance for managing cybersecurity risk |
| **NERC CIP** | Critical Infrastructure Protection standards for the North American electric grid |
| **NIS2 Directive** | European Union rules raising security requirements for essential services |
| **Cyber Resilience Act (CRA)** | European Union rules for security of products with digital elements |

*ISA/IEC 62443 is the standard you will see most on this exam. Know that it introduces the zones and conduits model and the security levels used to rate OT segments.*

**Framework choice** depends on the decision. Use the NIST Cybersecurity Framework to compare current and target security outcomes across the organization. Use ISA/IEC 62443 to examine industrial requirements for a particular zone or conduit. A program assessment and a system design review answer different questions.

## Building the Risk Program

A mature program is more than a single assessment. You manage it with structure and documentation.

- A **risk register** lists identified risks with owner, status, and treatment.
- A **maturity assessment** evaluates how developed the program's capabilities are.
- A **benchmark** compares your program against peers and standards.
- A **roadmap** sequences improvement initiatives over time.
- A **RACI model** assigns who is Responsible, Accountable, Consulted, and Informed.
- **Stakeholder management** keeps operators, engineers, and executives engaged in risk decisions.
- **Metrics** track program performance with measurable indicators.
- **Training and awareness** prepare staff to recognize and avoid OT threats.
- **Criticality** ranks assets so the most important systems get the most protection.

You also document the program so it is repeatable and defensible. **Policies** state intent, **processes** describe how work flows, **standards** set required configurations, and **standard operating procedures (SOPs)** give step-by-step instructions for routine tasks.

## Agreements and Procurement

OT depends heavily on vendors and integrators, so you manage their risk through contracts. **Procurement** is where many of these terms are set, so security requirements belong in the purchase.

| Agreement | Purpose |
|-----------|---------|
| **Master service agreement (MSA)** | Sets general terms for future work |
| **Service-level agreement (SLA)** | Defines the expected level of service and its metrics, for internal or external parties |
| **Memorandum of understanding (MOU)** | Describes shared intent without binding the parties |
| **Statement of work (SOW)** | Defines specific deliverables, tasks, and timelines |

### Set ownership before buying support (2.1 and 2.2)

A plant needs remote support for a **quality inspection station**. The governance structure gives the process owner authority over production changes. The security lead reviews access. A steering committee decides exceptions beyond the site’s risk appetite. Site safety rules and legal requirements still apply.

- **Procurement requirements** include named support staff, maintained software and evidence of access reviews. Put measurable obligations in the contract. Legal counsel checks whether any memorandum creates binding duties.
- **Internal service level** measures how quickly the duty engineer acknowledges a request. An external SLA measures the supplier’s response once the request reaches the supplier. Record both start times.
- **Program measure** counts completed reviews. A metric compares completed reviews with those due. If nine of twelve finish on time, report 75% and identify owners for the three late reviews.
- **Maturity evidence** shows whether teams repeat the review reliably across shifts. Add staff training and a follow-up check to the improvement road map.

**RACI example**. A service coordinator performs the monthly review and is responsible for the report. The plant manager answers for the result as the accountable owner. Consult engineering before accepting exceptions. Inform shift supervisors of the decision.

## Risk Assessment Methods

You assess risk with the right tool for the question. First you define the **scope** and map the **threat surface**, the sum of all points an attacker could reach. Then you weigh the **risk variables** of likelihood and impact.

| Method | Description |
|--------|-------------|
| **Qualitative risk assessment** | Uses descriptive ratings such as high, medium, and low |
| **Quantitative risk assessment** | Uses numeric values such as monetary loss |
| **Scenario-based assessment** | Walks through a specific attack story to find gaps |
| **Failure mode and criticality analysis** | Examines how parts can fail and how severe each failure is |
| **Supply chain assessment** | Reviews hardware and software sourcing for risk |
| **Third-party assessment** | Evaluates the security of vendors and integrators |
| **Architecture review** | Assesses system design to find weaknesses |
| **Penetration test** | Runs an authorized simulated attack to find exploitable weaknesses |
| **Adversarial emulation** | Mimics a specific threat actor's tactics and techniques |

*Be cautious with active testing in live OT. A scan that is harmless on IT can crash a fragile PLC, so penetration testing in OT is often done on test systems or with great care.*

**Supply chain evidence** differs by component. Check a replacement module’s supplier, serial record and custody. For its software, verify the approved release, publisher and update support period. A valid purchase record alone leaves software provenance unresolved.

## Controls and Catalogs

Once you understand a risk, you select controls to address it.

- A **controls catalog** is a published library of controls you can choose from.
- **Control acceptance criteria** define what a control must achieve to be approved.
- **Control maturity indicators** show how well a control is implemented and managed.
- A **controls calendar** schedules recurring control activities such as reviews and tests.

### Document a risk decision (2.3 and 2.4)

**Scope** the inspection station, its software, the support gateway and the network boundary. A supplier account used outside an approved window is one scenario. The threat actor might be an unauthorized user, the attack vector is remote access and the exposure depends on when access stays available.

| Risk record field | Example entry |
|---|---|
| **Consequence** | Loss of inspection records holds a batch for quality review. |
| **Control documentation** | The access owner records the approval, named user, permitted station, expiry and session evidence. |
| **Acceptance criteria** | Every sampled session matches an approved work order and ends within its window. |
| **Review and escalation** | The owner checks records monthly. Escalate an unmatched session immediately under the site response plan. |
| **Residual risk** | A permitted support action still risks downtime. Record who accepts the remaining exposure and when the decision expires. |

*Insurance might transfer some financial losses. The plant still owns safe operation and product quality.*

## Risk Treatment and Disposition

After assessment, you choose a **disposition** for each risk.

- **Risk mitigation** reduces a risk's likelihood or impact.
- **Risk transfer** shifts a risk to another party such as an insurer.
- **Risk avoidance** eliminates the activity that causes the risk.
- **Risk acceptance** acknowledges and tolerates a risk within appetite.

The chosen action is the **risk treatment**, and what remains afterward is the **residual risk**. *You can never reach zero risk in OT. The goal is to drive residual risk down to within the organization's appetite.*

## Auditing, Reporting, and Escalation

You verify that controls work and keep leadership informed.

- An **internal audit** is performed by the organization's own staff.
- An **external audit** is performed by an independent third party.
- **Reporting** communicates risk status to stakeholders in clear, prioritized terms.
- **Escalation** raises a risk that exceeds appetite or authority to the right decision-maker.

### Audit the inspection station records (2.4)

An **internal auditor** samples three support sessions. Each starts under a matching approved work order for 15:00 to 16:00 UTC. Session A ends at 15:55. Session B ends at 16:04. Session C has a start record but no end record. Which sessions meet the acceptance criteria above?

**Record three findings.** A passes. B exceeds the window by four minutes. C lacks evidence of timely closure. Report one verified pass, one violation and one unresolved result. Refer B to the access owner for review and request the missing record for C. Keep the sample separate from any claim about the full month.

**Reconcile the missing record.** A gateway event with C’s session ID and an end time of 15:58 would support closure if the gateway clock agrees with the audit clock. A generic logout for the same technician leaves C unresolved. Record the session ID, clock and source alongside each finding.

## Change Management

**Change management** is the controlled process of identifying, evaluating, approving, and communicating changes. In OT it protects a live process, so it follows a careful sequence.

1. **Identification** captures the proposed change and its reason.
2. **Determination** confirms the change is applicable and that a fix is available.
3. **Testing and rollback** validate the change and prepare a way to revert it.
4. **Communication** informs stakeholders, department heads, and the system, process, and asset owners.
5. **Approval** authorizes the change before it touches production.

Every change to an OT system needs a **rollback plan**, a prepared procedure to revert a change that fails, so a bad update does not strand the process.

**Change example (2.5)**. A vendor offers an update for the inspection station. Availability answers whether the supplier provides the release. Applicability depends on the installed model and version. If a rehearsal loses inspection records, withhold approval, document the rollback result and notify system owners, process owners, asset owners and department heads before rescheduling.

**Change notice**. Give each stakeholder a decision or task. Department heads confirm staffing. The system owner checks compatibility and recovery. The process owner defines acceptable production conditions. The asset owner confirms the correct unit and maintenance history. Record unresolved objections before the approval meeting.

## Final SOT-001 objective expansion: program tracking

Keep one risk registry with the asset or process, scenario, likelihood, consequence, existing safeguards, treatment, owner, due date, and current disposition. Pair it with a maturity assessment and a dated roadmap so leadership sees both current capability and the work needed to improve it. Assign RACI responsibilities for decisions and evidence. SLAs, training records, and controlled documentation support accountability, but they do not prove a control works. Track audit findings and escalation through closure or an approved risk disposition.

Use the [final CompTIA SecOT+ objectives](https://www.comptia.org/en-us/certifications/secot/) as the current checklist.

## Match the recovery decision to the approval scope (2.5) {#match-recovery-to-approval-scope}

In the [recovery tabletop](/secot-plus-start/#return-to-service-tabletop), approved change RCV-9 covers restoring the display and collecting test evidence. A 09:25 shift note says release is approved. The note contains no approval reference or authorized signers. The exercise procedure gives the process owner and the designated safety representative joint authority for the separate return-to-service decision.

**Decision.** Keep RCV-9 open through its validation steps. Record the shift note as an unverified claim. Obtain the actual release record with the scope, signers, time, and required evidence. If either designated authority is unavailable, contact the documented alternate and preserve the hold until approval is recorded.

## Next Steps

With risk under control, continue to [OT Threat Intelligence](/secot-plus/ot-threat-intelligence/) to study the adversaries you defend against. Return anytime to the [CompTIA SecOT+ Course](/secot-plus-start/).
