---
title: "CySA+ CS0-004 Reporting and Communication"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master reporting and communication for the CompTIA CySA+ CS0-004 exam. Learn vulnerability and incident reporting, security metrics, compliance frameworks, and communicating risk to stakeholders."
genre: ["CompTIA CySA+ Course", "Security Reporting", "Compliance", "Risk Communication", "Security Metrics", "Cybersecurity Analyst", "Governance", "Security Operations", "Audit", "Cybersecurity"]
tags: ["CompTIA CySA+", "CS0-004", "reporting", "communication", "compliance", "MTTR", "KPIs", "KRIs", "NIST CSF", "ISO 27001", "CIS Controls", "PCI DSS", "HIPAA", "GDPR", "risk scoring", "after-action report"]
cover: "/img/cover/comptia-cysa-reporting-communication-compliance-2.webp"
coverAlt: "A dual-screen cybersecurity reporting setup featuring a dashboard with colorful graphs and metrics. An executive in a suit views a summary on one screen, while a technical engineer examines detailed reports on the other."
coverCaption: "Master Reporting and Communication for the CS0-004 Exam"
---

[Return to the CySA+ course](/cysa-plus-start/)

**Reporting and Communication** is **16%** of the **CompTIA CySA+ (CS0-004)** exam. This module teaches you to turn technical findings into reports and metrics that drive decisions. *Analysis only matters when stakeholders understand it and act on it.*

## Writing for Two Audiences

Every report serves two readers, so write for both:

- The **executive summary** gives leadership the risk, the business impact, and the recommendation in plain language
- The **technical detail** gives engineers the evidence, the affected systems, and the exact remediation steps

Document each finding with a **risk rating**, the **affected assets**, and a clear **remediation recommendation**.

## Security Metrics

Metrics show whether the program is improving. Track and report:

- **Mean time to remediate (MTTR)**: how fast you close vulnerabilities
- **Mean time to detect (MTTD)** and **mean time to respond**: how fast you catch and contain incidents
- **Patch compliance rate**: percentage of systems within policy

| Metric | What it measures |
|--------|------------------|
| MTTR | Speed of remediation |
| MTTD | Speed of detection |
| Patch compliance | Coverage of fixes |
| Recurrence rate | Whether fixes hold |

Build **dashboards** so stakeholders see posture at a glance, and separate **KPIs** (performance) from **KRIs** (risk).

## Quantitative vs Qualitative Risk

Report risk in the form the audience needs:

- **Quantitative** uses numbers, for example annualized loss expectancy in dollars
- **Qualitative** uses ratings such as high, medium, and low

*Executives act on dollars and clear ratings, not raw CVSS lists.*

## Compliance and Frameworks

Map findings to the frameworks your organization answers to:

- **NIST CSF**, **ISO 27001**, and **CIS Controls** for security program structure
- **PCI DSS** for payment data, **HIPAA** for health data, **SOC 2** for service providers, and **GDPR** for EU personal data

Mapping findings to controls supports audits and shows where gaps create compliance exposure.

## Communicating and Escalating

Good reporting moves work forward:

- Recommend **remediation timelines** tied to severity
- Analyze **inhibitors to remediation** such as resource limits, legacy dependencies, and business risk acceptance
- **Escalate** unresolved critical vulnerabilities to the right owner with a deadline

Produce **after-action reports (AARs)** after incidents and feed the lessons back into the program. Support **third-party risk assessments** by documenting your own controls for partners and auditors.

## Additional CS0-004 Objective Details

Vulnerability reports should show scan scope and date, compliance findings, risk scorecards, top risks, and a prioritized action plan. Name each owner, dependency, escalation path, and service-level target. Explain remediation blockers such as contracts, governance, production interruption, degraded functionality, legacy or proprietary systems, and missing patches. Tailor the summary to each stakeholder and separate evidence from estimates.

Incident communications follow the approved plan. Identify when to declare and escalate an incident, who needs notice, and when legal, public relations, regulators, law enforcement, or customers need involvement. Preserve handover details across analyst shifts. Post-incident reporting should record the timeline, root cause, lessons, corrective actions, and closure evidence. Track alert volume, false and true positive rates, time to detect, respond, close, and remediate, plus phishing campaign click rate when relevant.

## Turn a scan into an action plan (4.1)

A fictional billing team verified 18 of 20 high-risk fixes within seven days. Last month the team verified 16 of 20. Report a rise from 80% to 90%, or 10 percentage points, after confirming both months used the same scope and timing rules.

- **Scan report.** Record the date, covered assets, missed systems and evidence for each finding. For a compliance finding, name the applicable requirement and the observed deviation.
- **Risk scorecard.** Put the exposed payment service first if the evidence supports the highest business impact. Show the remaining exposure after temporary restrictions. Explain why a lower-risk internal issue ranks second.
- **Service commitment.** Compare 90% with the team's 95% service-level objective. Check the service-level agreement (SLA) for contractual deadlines, exclusions and escalation duties before reporting a breach.
- **Action plan.** Ask the supplier for a patch date on the proprietary system. A support contract limits who performs the update. The legacy system needs a maintenance window because a restart interrupts billing. A failed compatibility check risks degraded invoice processing. Assign the change board a decision date and escalate overdue dependencies to the service owner.

Give finance the expected interruption and fallback. Give engineering the affected builds and verification criteria. Give the risk owner the exception expiry and the decision still needed.

### Separate the supplier response from the repair (4.1)

Only the supplier has contractual approval to install the billing update. The SLA requires acknowledgement within 60 minutes of receipt. The supplier received the ticket at 09:10 UTC and acknowledged receipt at 09:55. At noon the team's seven-day verification deadline passed without an installation date. Which deadline did the team miss?

The supplier met the **acknowledgement SLA** in 45 minutes. Report the missed **internal verification deadline** and escalate the scheduling delay to the service owner. Ask the supplier for an installation window and assign engineering to maintain temporary access restrictions. Give finance the expected billing outage and fallback procedure before the restart. Keep the finding open until engineering verifies the installed build and tests invoice processing.

**Run the domain checkpoint.** In the [offline analyst lab](/cysa-plus-start/#run-the-offline-analyst-lab), count all findings already due at the cutoff. Compare late and unverified findings in the two case files. One overdue finding closes in the follow-up. Explain why the number still open falls while the on-time rate stays at one of three.

## Communicate a suspected mailbox compromise (4.2)

The incident lead declares an incident when the confirmed unauthorized forwarding rule meets the organization's response criteria. Escalate suspected payment fraud to finance immediately. If the mailbox is under investigation, use a separate approved channel and verify recipients before sharing evidence.

**Example executive summary.** An unauthorized forwarding rule affected one billing mailbox. Finance paused the disputed payment change. The team has yet to confirm whether messages left the organization or money moved. The next update is due at 10:00 UTC.

| Audience | Decision or record |
|---|---|
| Legal and privacy teams | Determine affected data, jurisdictions, duties and deadlines. Record who decides whether to notify regulators, customers or law enforcement. |
| Public relations and customer support | Use approved facts and a designated spokesperson. Keep internal evidence and personal data out of public updates. |
| Incoming analyst | Acknowledge the case ID, last verified event, outstanding trace request, containment status, owner, escalation contact and next deadline. |
| Internal threat intelligence team | Report the forwarding behavior, confidence, affected mail platform, local detection coverage and relevant exceptions. Identify teams with similar payment workflows. |

In the after-action report, distinguish the confirmed rule from the still unknown cause of account access. Assign each lesson an owner, deadline and follow-up check.

Keep **external notifications** separate from the internal handover. In this example, legal records the regulatory deadline and reporting authority. The designated liaison coordinates any law enforcement request through the approved evidence process. Customer support uses approved guidance on affected services and protective steps. Public relations handles media questions.

### Write the shift handover

**Example handover at 09:20 UTC.** Case P17 concerns one billing mailbox. Audit record R4 confirms an external forwarding rule at 09:04. Decision log D12 records approval to suspend the rule at 09:12. Finance paused the requested payment change. Payment status and external delivery remain unknown.

**Incoming analyst.** Obtain the suspension result and message trace from the mail owner. Escalate a failed suspension to the incident commander immediately. Keep evidence in the restricted case file and acknowledge ownership before the outgoing analyst leaves. Update finance through the approved alternate channel by 10:00 UTC.

*Approval and completion need separate evidence.* If D12 records only approval, leave containment unconfirmed until the action log shows success.

### Calculate incident metrics from consistent records

Use one time zone and define each clock. For an illustrative incident starting at 09:00, detected at 09:08, first acted on at 09:12, remediated at 09:42 and closed at 10:00, the intervals below use detection as the starting point except for detection delay.

| Measure | Single incident |
|---|---|
| Time to detect | 8 minutes from onset |
| Time to respond | 4 minutes to first response |
| Time to remediate | 34 minutes to verified correction |
| Time to close | 52 minutes to administrative closure |

For each mean, divide the sum of eligible intervals by the number of cases with known endpoints. Report missing timestamps separately.

In a labeled set of 100 malicious and 900 benign events, a detector alerts on 90 malicious and 45 benign events. With one alert per flagged event, alert volume is 135. The true-positive rate is 90/100, or 90%. The false-positive rate is 45/900, or 5%. The share of alerts judged false is 45/135, about 33%.

For a phishing exercise, 12 unique human clickers among 300 recipients with delivered messages give a 4% click rate. Exclude automated link checks and record the exclusions before comparing campaigns.

## Next Steps

Reporting closes the loop on [Security Operations](/cysa-plus/security-operations/), [Vulnerability Management](/cysa-plus/vulnerability-management/), and [Incident Response](/cysa-plus/incident-response-management/). Return to the [CompTIA CySA+ Course](/cysa-plus-start/) and test your readiness once you finish all four domains.

Use the [CS0-004 practice test](/cysa-plus-cs0-004-practice-test/) to review Reporting and Communication objectives 4.1 and 4.2.
