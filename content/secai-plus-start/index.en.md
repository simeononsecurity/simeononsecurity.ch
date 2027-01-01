---
title: "CompTIA SecAI+ CY0-001: Defensive AI and Release Lab"
date: 2025-01-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Review 15 SecAI+ CY0-001 objectives. Use positive and negative lab tests to verify source lineage, access, workflow actions, and independent approval."
genre: ["CompTIA SecAI+ Course", "CY0-001 Certification", "AI Security", "Machine Learning Security", "LLM Security", "AI Governance Risk Compliance", "CompTIA Certification", "Artificial Intelligence", "Adversarial Machine Learning", "Responsible AI"]
tags: ["CompTIA SecAI+", "CY0-001", "AI security", "machine learning security", "LLM security", "prompt injection", "model poisoning", "data poisoning", "AI governance", "MITRE ATLAS", "OWASP LLM Top 10", "NIST AI RMF", "EU AI Act", "responsible AI", "AI risk management", "CompTIA certification"]
course_landing: true
course_keywords: ["AI security", "prompt injection"]

coverCaption: "Master CompTIA SecAI+ and Secure the AI-Driven Enterprise"
cover: "/img/cover/comptia-secaiplus-cy0-001-ai-cybersecurity-study-guide.webp"
coverAlt: "An abstract digital illustration of an AI brain network intertwined with digital locks, on a dark navy background with vibrant colors. It depicts AI and cybersecurity themes with flowing data streams."
---

**CompTIA SecAI+ (CY0-001)** is the certification for cybersecurity professionals who secure artificial intelligence systems and use AI to defend the enterprise. It validates your ability to understand AI fundamentals, protect AI systems from adversarial attacks, apply AI to security operations, and govern AI use responsibly. This course covers all four exam domains so you build the practical and governance skills needed to pass. *CompTIA recommends 3 to 4 years of IT experience with at least 2 years of hands-on cybersecurity work, plus Security+, CySA+, or PenTest+ knowledge.*

| Domain | Title | Exam Weight |
|--------|-------|-------------|
| 1.0 | Basic AI Concepts Related to Cybersecurity | 17% |
| 2.0 | Securing AI Systems | 40% |
| 3.0 | AI-assisted Security | 24% |
| 4.0 | AI Governance, Risk, and Compliance | 19% |

**Exam details:** Maximum of 60 questions, multiple-choice and performance-based, 60 minutes, passing score of 600 on a scale of 100 to 900. The exam is available in English and launched on February 17, 2026.

**Practice with supplied records.** Read [MCP authorization decisions](/secai-plus/ai-assisted-security/#read-an-mcp-authorization-log-31), compare [source and package scans](/secai-plus/ai-assisted-security/#compare-two-scan-reports-33), and [check a privacy budget](/secai-plus/ai-governance-risk-compliance/#check-a-privacy-budget-41-and-42) before signing off on a report.

Use a [rollback rehearsal](/secai-plus/ai-assisted-security/#rehearse-a-rollback-with-a-changed-record-format-33) to decide whether a previous workflow still accepts queued records. Then [assign evaluation owners](/secai-plus/ai-governance-risk-compliance/#assign-owners-for-an-independent-evaluation-41-and-42) and review overlapping source incidents in training and validation.

Use the [offline release lab](#offline-release-lab) to compare a proposed AI workflow release with its policy and its retest records.

## Resources

Use the [current SecAI+ certification page](https://www.comptia.org/en-us/certifications/secai/) for CY0-001 exam details and booking information. Use the version 4.0 PDF for the study checklist.

- [Tips for Passing CompTIA Exams](/articles/tips-and-tricks-for-passing-comptia-exams/)
- [CompTIA SecAI+ Practice Test](/secai-plus-practice-test/) - Test your readiness
- [CompTIA SecAI+ exam details](https://www.comptia.org/en-us/certifications/secai/)
- [Official CY0-001 objectives, version 4.0 PDF](https://lecbyo.files.cmp.optimizely.com/download/856bb680aa9f11f09c4adeeca108c729)
- [Cybersecurity Career Playbook](/cyber-security-career-playbook-start/)
- [CompTIA Security+ Course](/security-plus-start/) - Recommended foundation
- [CompTIA CySA+ Course](/cysa-plus-start/) - Recommended prerequisite
- [CompTIA PenTest+ Course](/pentest-plus-start/) - Recommended prerequisite
- [Additional Learning Resources](/recommendations/learning_resources/)

-----

## Domain 1: Basic AI Concepts Related to Cybersecurity (17%)

### [Basic AI Concepts](/secai-plus/basic-ai-concepts/)

- Explain core **AI and machine learning concepts**, including generative AI, deep learning, statistical learning, transformers, GANs, and natural language processing
- Compare **model training techniques**, including supervised, unsupervised, reinforcement, and federated learning, plus fine-tuning, pruning, quantization, epochs, and model validation
- Apply **prompt engineering**, including system and user prompts, system roles, templates, and zero, one, and multi-shot prompting
- Manage **data processing for AI**, including cleansing, verification, lineage, provenance, integrity, augmentation, and balancing across structured, semi-structured, and unstructured data
- Describe **grounding techniques**, including retrieval-augmented generation, embeddings, vector storage, and watermarking
- [Verify what signed media provenance supports](/secai-plus/basic-ai-concepts/#verify-signed-media-provenance) and identify what evidence the case still needs
- Secure the **AI life cycle** from business use case through data preparation, deployment, monitoring, and feedback, with human-in-the-loop, oversight, and validation

-----

## Domain 2: Securing AI Systems (40%)

### [Securing AI Systems](/secai-plus/securing-ai-systems/)

- Use **AI threat-modeling resources**, including the OWASP LLM Top 10, OWASP ML Security Top 10, MITRE ATLAS, MIT AI Risk Repository, and the CVE AI Working Group
- Implement **model and gateway controls**, including model evaluation, guardrails, prompt firewalls, rate, token, and input limits, modality limits, and guardrail testing
- Apply **access controls** for models, data, agents, and APIs under least privilege
- Apply **data protection**, including encryption in transit, at rest, and in use, plus anonymization, classification labels, redaction, masking, and minimization
- Monitor AI systems with **prompt monitoring, log sanitization and protection, confidence scoring, rate monitoring, cost monitoring, and quality auditing**
- Defend against **adversarial attacks**, including prompt injection, jailbreaking, data and model poisoning, backdoor, trojan, transfer learning, and skewing attacks, model inversion, theft, and membership inference
- Mitigate **application-layer risks**, including insecure output handling, insecure plug-in design, excessive agency, overreliance, and model denial of service, then map compensating controls to each attack
- [Verify the request behind a masked preview](/secai-plus/securing-ai-systems/#verify-masked-preview-payload) to test masking and minimization at the model boundary

*At 40% this is the heaviest-weighted domain, so build deep hands-on familiarity with adversarial threats and AI-specific controls.*

-----

## Domain 3: AI-assisted Security (24%)

### [AI-assisted Security](/secai-plus/ai-assisted-security/)

- Use **AI-enabled tools**, including IDE, browser, and CLI plug-ins, chatbots, personal assistants, and Model Context Protocol servers
- Apply AI to **defensive use cases**, including signature matching, anomaly detection, pattern recognition, vulnerability analysis, automated penetration testing, incident management, threat modeling, and fraud detection
- Automate **security operations** with low-code and no-code workflows, document synthesis, ticket management, AI-assisted approvals, and automated deployment and rollback
- Integrate AI into the **CI/CD pipeline**, including code scanning, software composition analysis, unit, regression, and model testing
- Recognize **offensive misuse of AI**, including deepfakes, impersonation, misinformation, disinformation, and AI social engineering
- Understand **AI-driven attack techniques**, including reconnaissance, obfuscation, and automated attack generation of vectors, payloads, malware, honeypots, and DDoS

-----

## Domain 4: AI Governance, Risk, and Compliance (19%)

### [AI Governance, Risk, and Compliance](/secai-plus/ai-governance-risk-compliance/)

- Establish **AI governance structures**, including an AI Center of Excellence and AI policies and procedures
- Identify **AI roles and responsibilities**, including data scientists, AI architects, MLOps engineers, AI security architects, governance engineers, risk analysts, and AI auditors
- Apply **responsible AI principles**, including fairness, reliability and safety, transparency, privacy and security, explainability, inclusiveness, accountability, and consistency
- Assess **AI risks**, including bias, accidental data leakage, reputational loss, model accuracy and performance, intellectual property exposure, autonomous systems risk, and shadow AI
- Comply with **AI laws and frameworks**, including the EU AI Act, OECD AI Principles, ISO AI standards, and the NIST AI Risk Management Framework
- Govern **AI adoption**, including sanctioned versus unsanctioned AI, private versus public models, sensitive data governance, third-party compliance evaluation, and data sovereignty

-----

Work through all four domains, then test your readiness with the [CompTIA SecAI+ Practice Test](/secai-plus-practice-test/) before exam day. *SecAI+ pairs well with Security+, CySA+, and PenTest+, so review those foundations if you need them.* For more certification courses and hands-on playbooks, visit [Courses and Playbooks](/courses-and-playbooks/).

The [CompTIA SecAI+ CY0-001 Objective Review](/secai-plus-cy0-001-practice-test/) adds one scenario for each of the 15 numbered objectives. Use the feedback to revisit model evaluation, access controls, evidence handling and AI governance.

## Numbered CY0-001 objective crosswalk

Use the [official SecAI+ CY0-001 objectives PDF](https://lecbyo.files.cmp.optimizely.com/download/856bb680aa9f11f09c4adeeca108c729) to check each numbered objective and its detailed bullets. The table maps the published objective groups to lessons. A link does not establish complete coverage of every item or scenario.

| Domain | Numbered objectives | Lesson |
|---|---|---|
| 1. Basic AI Concepts Related to Cybersecurity | 1.1–1.3 | [Basic AI Concepts](/secai-plus/basic-ai-concepts/) |
| 2. Securing AI Systems | 2.1–2.6 | [Securing AI Systems](/secai-plus/securing-ai-systems/) |
| 3. AI-assisted Security | 3.1–3.3 | [AI-assisted Security](/secai-plus/ai-assisted-security/) |
| 4. AI Governance, Risk, and Compliance | 4.1–4.3 | [AI Governance, Risk, and Compliance](/secai-plus/ai-governance-risk-compliance/) |

For each numbered objective, write one explanation, scenario decision, or test result. Add a study note when the official bullet does not appear in the lesson or cannot be practiced there. The 480-question practice bank provides additional recall practice, but its size does not establish complete topic coverage.

## Offline release lab {#offline-release-lab}

[Download the SecAI+ release lab](/downloads/secai-plus-release-lab.zip) and extract a fresh copy. Use Python 3.10 or later. Open the proposed case and fill in the review table in the included README before running the checker.

| What to verify | Lesson |
|---|---|
| Approved source and revision | [Verify the retrieved source revision](/secai-plus/basic-ai-concepts/#verify-the-retrieved-source-revision) |
| Caller permissions and context at the model boundary | [Check access before inference](/secai-plus/securing-ai-systems/#check-access-before-model-inference) · [Distinguish missing coverage from a failed allowed test](/secai-plus/securing-ai-systems/#compare-authorized-retrieval-controls) |
| Draft versus published action | [Compare workflow actions](/secai-plus/ai-assisted-security/#compare-approved-and-recorded-workflow-action) |
| Authorized independent approval for the specific candidate and evaluation | [Bind approval to the evaluation](/secai-plus/ai-governance-risk-compliance/#bind-independent-approval-to-the-evaluation) |

Run the proposed case and the retest from the extracted `secai-plus-release-lab` folder:

```text
python3 review_release.py policy.json release-proposed.json
python3 review_release.py policy.json release-retested.json
```

The proposed record holds at five failed checks. The retest passes the recorded checks. In your release note, name the affected request or approval, describe the evidence, and give the expected verification for all five findings. Then remove the authorized draft request from a separate retest copy. Confirm the checker reports missing coverage. The lab compares supplied records only, with no model or external services required.
