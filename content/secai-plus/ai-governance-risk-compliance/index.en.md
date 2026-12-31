---
title: "CompTIA SecAI+ (CY0-001)"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecAI+ CY0-001 AI governance, roles, and responsible use. Check independent model evaluation, privacy budgets, and vendor evidence."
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

### Assign owners for an independent evaluation (4.1 and 4.2)

A help desk model scores 96% on a validation set. A reviewer finds incident `LAB-17` in the training inventory and a paraphrase of the same incident in the validation inventory. The files have different SHA-256 digests. The release policy requires validation on incidents absent from training.

| Assigned role | Evidence to produce |
|---|---|
| Data engineer | Trace original and derived records to the source incident ID. Build train and validation inventories with distinct incident IDs. |
| Data scientist | Rerun the evaluation on the corrected validation set and record the result by request category. |
| MLOps engineer | Bind the evaluation receipt to the candidate model and the corrected dataset revision in the release pipeline. |
| AI risk analyst | Assess the risk of relying on the original score and record who owns the release decision. |
| AI auditor | Independently check the two inventories, evaluation receipt, and approval against the stated release policy. |

**Hold the release.** Different digests identify different file bytes. The shared incident ID identifies overlapping source material. Keep the original result in the review record with its limit. Resume the release decision when the corrected evaluation and independent review satisfy the policy. [NIST AI Risk Management Framework, Govern and Measure](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)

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

### Check a privacy budget (4.1 and 4.2)

A team publishes differentially private statistics about the same people. Its annual **privacy budget** is 1.0. Under this example policy, add each release’s **epsilon (ε)** to bound cumulative privacy loss. *Which report should the team hold?*

| Report | Requested ε | Release record |
|---|---|---|
| **Call volume** | 0.4 | Published |
| **Wait times** | 0.4 | Published |
| **Repeat calls** | 0.3 | Pending |

**Hold the repeat-call report.** The two published reports used 0.8, leaving 0.2. The proposed total of 1.1 exceeds the limit by 0.1. The sum gives an upper bound on privacy loss. Epsilon does not represent a probability of identification. [NIST guidance on differential privacy](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-226.pdf)

**Verify the decision.** The AI governance engineer configures the publication check to reject the pending report and record the reason. The AI auditor independently compares the decision log with the publication inventory. Expect two published reports and one denial. If the third report appears in the inventory, pause further releases and investigate the discrepancy.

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
- In a **private model** deployment, an organization restricts access to authorized users, whether the organization or a vendor hosts the model. A **public model** service offers access to the general public. Check retention and training terms for either service.
- **Sensitive data governance** sets rules for what data may be sent to which models, enforced through classification labels and policy.
- **Third-party compliance evaluation** assesses a vendor's AI controls and certifications against your requirements before you adopt their tool.
- **Data sovereignty** concerns which jurisdictions have authority over the data. **Data residency** describes where the data resides. Document storage, processing and remote access locations for legal review.

**Decision check (4.3).** Your organization sanctions a dedicated vendor tenant for synthetic calls only. A supervisor wants to upload a confidential customer recording because the vendor stores files locally. *Should you approve the upload?* **No.** The tenant separates your organization from other customers. The approval excludes real recordings. Local storage alone does not settle which laws apply if support staff access recordings abroad. Keep using synthetic calls while counsel reviews access and the data owner evaluates the proposed use.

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

## Bind independent approval to the evaluation (4.1 and 4.2) {#bind-independent-approval-to-the-evaluation}

The [offline release lab](/secai-plus-start/#offline-release-lab) records candidate `triage-v3` evaluated on `validation-b`. The attached approval names `validation-a`, and the builder signed the approval. These findings need separate fixes. An authorized reviewer could still approve the wrong revision. An exact evaluation reference could still carry a self-approval.

Ask the governance owner to obtain an authorized independent reviewer decision naming `triage-v3` and `validation-b`. Preserve the first approval and the replacement record. Require approval and the failed technical checks to pass before advancing the release decision.

## Next Steps

You have completed the CompTIA SecAI+ course. Test your readiness with the [CompTIA SecAI+ Practice Test](/secai-plus-practice-test/). Review any weak areas in [Basic AI Concepts](/secai-plus/basic-ai-concepts/), [Securing AI Systems](/secai-plus/securing-ai-systems/), or [AI-assisted Security](/secai-plus/ai-assisted-security/), then return to the [CompTIA SecAI+ Course](/secai-plus-start/) and review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/).
