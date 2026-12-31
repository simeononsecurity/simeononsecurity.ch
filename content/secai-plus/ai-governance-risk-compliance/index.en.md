---
title: "CompTIA SecAI+ (CY0-001)"
date: 2025-01-01
lastmod: 2026-12-30
toc: true
draft: false
description: "Master AI governance, risk, and compliance for the CompTIA SecAI+ CY0-001 exam. Learn AI governance structures, AI roles, responsible AI principles, AI-specific risks, shadow AI, and frameworks like the EU AI Act, OECD, ISO, and NIST AI RMF."
genre: ["CompTIA SecAI+ Course", "AI Governance", "Risk Management", "Compliance", "Responsible AI", "AI Ethics", "AI Security", "CY0-001", "NIST AI RMF", "EU AI Act"]
tags: ["CompTIA SecAI+", "CY0-001", "AI governance", "AI Center of Excellence", "responsible AI", "fairness", "transparency", "explainability", "accountability", "consistency", "shadow AI", "shadow IT", "EU AI Act", "OECD AI Principles", "ISO AI standards", "NIST AI RMF", "differential privacy", "data sovereignty", "sensitive data governance", "third-party compliance", "AI risk management"]
cover: "/img/cover/comptia-secai-plus-ai-governance-risk-compliance.webp"
coverAlt: "A diverse team of professionals collaborates around a high-tech table in a futuristic office, reviewing AI models and compliance documents, with digital screens in the background."
coverCaption: "Govern AI Responsibly for the CY0-001 Exam"
---

[Click Here to Return To the CompTIA SecAI+ Course Page](/secai-plus-start/)

**AI Governance, Risk, and Compliance** is **19%** of the **CompTIA SecAI+ (CY0-001)** exam. This domain covers how an organization sets rules for AI, assigns responsibility, manages AI-specific risk, and meets a fast-growing body of law. *Think like an advisor to leadership here, not a hands-on engineer. The exam tests judgment about policy, accountability, and compliance.*

AI without governance is a liability. Clear roles, ethical principles, and compliance with emerging law turn AI from a risky experiment into a trusted business capability. This domain has three objectives: explain governance structures, explain AI risks, and summarize the impact of compliance on AI use and development.

## AI Governance Structures

You give AI a home and a rulebook so its use stays consistent and accountable instead of scattered across teams making their own choices.

- An **AI Center of Excellence** is a central team that sets AI standards, vets tools, shares best practices, and guides projects across the organization.
- **AI policies and procedures** are the documented rules that govern how AI is selected, built, approved, and used.

*A Center of Excellence is the governance answer to shadow AI. When teams have a sanctioned path and clear guidance, they stop reaching for unapproved tools.*

## AI Roles and Responsibilities

Securing and governing AI takes a team with clear divisions of labor. Know who builds, who operates, and who oversees.

| Role | Responsibility |
|------|----------------|
| **Data scientist** | Builds models and extracts insight from data |
| **AI architect** | Designs the overall structure of AI systems |
| **Machine learning engineer** | Builds and deploys production ML systems |
| **MLOps engineer** | Automates and operates the model deployment pipeline |
| **Data engineer** | Builds and maintains the data pipelines that feed AI |
| **Platform engineer** | Builds the infrastructure AI workloads run on |
| **AI security architect** | Designs the security controls for AI systems |
| **AI governance engineer** | Builds controls that enforce AI policy and compliance |
| **AI risk analyst** | Identifies and assesses risks in AI initiatives |
| **AI auditor** | Independently reviews AI systems for compliance and quality |

*Separate the builders from the reviewers. The AI auditor and AI risk analyst provide independent oversight, so they should not report to the team shipping the model they review.*

## Responsible AI Principles

You hold AI to ethical standards. These principles appear throughout the objectives and across every major framework.

- **Fairness** ensures the system does not produce discriminatory outcomes.
- **Reliability and safety** ensures it performs consistently without causing harm.
- **Transparency** makes how the system works and decides understandable to stakeholders.
- **Privacy and security** protects the data and the integrity of the system.
- **Explainability** describes why a model produced a given output.
- **Inclusiveness** designs AI that serves diverse users and needs.
- **Accountability** assigns clear, named responsibility for the system's outcomes.
- **Consistency** ensures the model produces stable, repeatable results for similar inputs.

**Measure agreement across runs (4.2).** Use the same ten synthetic test records in the same order and keep the configuration fixed. Encode the approved reference decisions as `1011010010`. Two model runs produce `0111010010` and `1000010010`. Each matches eight reference decisions. The runs agree with one another on only six records and differ on records 1 through 4. Report correctness against the reference and repeat-run agreement as separate measures. [NIST AI Risk Management Framework, Measure](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)

Two supporting practices reinforce these principles:

- **Differential privacy** limits how much one person's data affects an output under a defined privacy budget. Implementation choices, repeated queries, and other released data still need review. It does not guarantee that no person can be identified.
- **Awareness training** educates staff on the safe, ethical, and approved use of AI.

*Transparency and explainability sound alike but differ. Transparency is being open about how the overall system works, while explainability is justifying one specific output.*

## AI Risks

AI introduces risks beyond traditional IT, and leadership expects you to name and rank them.

| Risk | What can go wrong |
|------|-------------------|
| **Introduction of bias** | The model produces systematically skewed or unfair results |
| **Accidental data leakage** | Sensitive data is unintentionally exposed through prompts or outputs |
| **Reputational loss** | AI failures or misuse damage the organization's standing |
| **Model accuracy and performance** | A model that degrades or underperforms leads to bad decisions |
| **Intellectual property risk** | Proprietary data or models are exposed, or AI output infringes others' IP |
| **Autonomous systems risk** | AI acts without sufficient human control or oversight |

Beyond these, unsanctioned use is its own category of risk:

- **Shadow IT** is technology used without IT approval or oversight.
- **Shadow AI** is the AI-era version, where staff use unapproved AI tools and paste sensitive data into public services.

*Shadow AI is the standout risk for this exam. Employees feed confidential data into public tools and the organization never knows. Sanctioned tools, a Center of Excellence, and awareness training are your best defenses.*

## Laws and Frameworks

You comply with a growing body of AI regulation and guidance. Know what each one is and where it comes from.

| Framework | What it is |
|-----------|-----------|
| **EU AI Act** | European Union law that regulates AI by risk category, with strict rules for high-risk uses |
| **OECD AI Principles** | International guidelines from the OECD for trustworthy AI adoption |
| **ISO AI standards** | International standards, such as ISO/IEC 42001, for AI management systems and quality |
| **NIST AI RMF** | A voluntary US framework for managing AI risk across the model life cycle |

*The EU AI Act is risk-tiered. It bans unacceptable-risk uses, tightly regulates high-risk ones, and applies lighter duties to limited-risk uses. The NIST AI RMF, by contrast, is voluntary guidance, not law.*

## Governing AI Adoption

You decide what AI the organization trusts, where its data goes, and who is allowed to use which model.

- **Sanctioned AI** is formally approved for use, while **unsanctioned AI** is used without approval.
- A **private model** is hosted internally so data stays under organizational control, while a **public model** is a third-party service that may retain or expose submitted data.
- **Sensitive data governance** sets rules for what data may be sent to which models, enforced through classification labels and policy.
- **Third-party compliance evaluation** assesses a vendor's AI controls and certifications against your requirements before you adopt their tool.
- **Data sovereignty** is the principle that data is governed by the laws of the country where it physically resides.

*Sensitive data governance and the private-versus-public model choice work together. Confidential data belongs in a private or sanctioned model, never pasted into a public chatbot that may train on it.*

## Decide whether to approve an external transcription service

**Separate hosting from approval (4.2 and 4.3).** A private deployment sometimes runs on vendor infrastructure. An employee running an unapproved model on a company laptop still creates shadow AI risk, even if no data leaves the device. Check the approved use, data class and account before sharing a recording.

A team wants to transcribe support calls in a dedicated vendor tenant. The contract lists one storage region but leaves support access, backups and model training unspecified. *Which evidence would justify a pilot?*

1. **Governance (4.1).** The business owner defines the purpose. Privacy and security reviewers map the recording, transcript, summary and deletion path. Assign someone to suspend the pilot if the provider changes terms.
2. **Risk (4.2).** Compare transcription errors across languages and audio conditions using approved sample recordings. Record missed negations separately because a transcript turning “do not cancel” into “cancel” changes the customer's instruction. Require confirmation before account changes.
3. **Compliance (4.3).** Distinguish storage location, processing location and applicable jurisdiction. Ask about subprocessors, access from other regions, retention, training rights and deletion evidence. Have counsel assess the applicable obligations. Hosting labels alone settle none of those questions.

**Pilot decision.** Use synthetic calls until the data owner approves the documented flow. Keep a dated record of the approved purpose and review the service again before using transcripts for employee evaluation.

**What belongs in the review record (4.3)?** Apply the four functions in the [NIST AI RMF 1.0 Playbook](https://www.nist.gov/itl/ai-risk-management-framework/ai-rmf-playbook) to the pilot.

| Function | Example evidence |
|---|---|
| **Govern** | Named owner with authority to suspend transcription |
| **Map** | Diagram showing who receives recordings and transcripts |
| **Measure** | Missed negations per 100 test calls for each language |
| **Manage** | Decision to require manual confirmation and a date to retest |

**Check the denominator before approving the pilot (4.2).** Two synthetic cohorts have 100 calls each. Forty calls in A contain one true negation each, and the transcription misses two. Ten calls in B contain one each, and it misses one. The other calls contain zero negations. A has two misses per 100 calls and B has one. Among calls with a true negation, the miss rates are 5% for A and 10% for B. B exceeds a fictional maximum of 8% per true negation. Keep manual confirmation in place and repeat with larger comparable groups before drawing conclusions about the difference. [NIST AI Risk Management Framework, Measure](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)

These records support a **risk review**. A separate legal review determines which duties apply to each proposed use.

## Next Steps

You have completed the CompTIA SecAI+ course. Test your readiness with the [CompTIA SecAI+ Practice Test](/secai-plus-practice-test/). Review any weak areas in [Basic AI Concepts](/secai-plus/basic-ai-concepts/), [Securing AI Systems](/secai-plus/securing-ai-systems/), or [AI-assisted Security](/secai-plus/ai-assisted-security/), then return to the [CompTIA SecAI+ Course](/secai-plus-start/) and review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/).
