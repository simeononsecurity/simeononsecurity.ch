---
title: "CEH v13: Introduction to Ethical Hacking"
date: 2025-01-01
toc: true
draft: false
description: "Master introduction to ethical hacking for the EC-Council Certified Ethical Hacker (CEH v13) exam. Learn the CIA triad, hacker types, the cyber kill chain, the five hacking phases, and the legal rules of engagement."
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "introduction to ethical hacking", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/ethical-hacking-introduction-cybersecurity-concepts.webp"
coverAlt: "An illustration of a hacker's workstation featuring multiple screens with cybersecurity data and diagrams, all set against a dark background with vibrant colors."
coverCaption: "Master Introduction to Ethical Hacking for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**Introduction to Ethical Hacking** opens the **EC-Council CEH v13** course. This module covers core security concepts, the cyber kill chain, the five hacking phases, and the legal framework that makes testing lawful. *Ethical hacking is legal only with explicit written authorization, so understand the rules before you touch a single system.*

An ethical hacker uses the same tools and techniques as an attacker, but with permission and a defensive goal. You find weaknesses first so the organization fixes them before a real adversary strikes.

## Core Security Concepts

Every assessment protects the **CIA triad**.

- **Confidentiality** keeps data secret from unauthorized parties.
- **Integrity** keeps data accurate and unaltered.
- **Availability** keeps systems and data reachable.

You also separate three related terms:

| Term | Meaning |
|------|---------|
| **Threat** | A potential cause of harm |
| **Vulnerability** | A weakness an attacker exploits |
| **Risk** | The chance and impact of a threat meeting a vulnerability |

## Hacker Types and Attacker Classes

You classify testers and attackers by intent and authorization.

| Type | Authorization | Intent |
|------|---------------|--------|
| **White hat** | Authorized | Defensive, fixes flaws |
| **Black hat** | None | Malicious, personal gain |
| **Gray hat** | Often none | Mixed, discloses after the fact |

Attackers range from low-skill **script kiddies** to organized **nation-states** and **insider threats**.

## Frameworks and the Five Phases

Two frameworks structure attacker behavior. The **Cyber Kill Chain** models an intrusion as a chain from reconnaissance to actions on objectives. **MITRE ATT&CK** maps real-world tactics and techniques you reference during testing.

The CEH methodology breaks an engagement into five phases:

1. **Reconnaissance** gathers information about the target.
2. **Scanning** probes for live hosts, ports, and services.
3. **Gaining access** exploits a weakness to get in.
4. **Maintaining access** keeps a foothold for continued testing.
5. **Clearing tracks** documents the path and, in a real attack, hides it.

## Engagement Types and Legal Rules

You scope an engagement before any testing.

- **Black-box** testing gives you no inside knowledge.
- **White-box** testing gives you full documentation and credentials.
- **Gray-box** testing gives you partial knowledge.

A signed **rules of engagement** and a defined **scope** protect both you and the client. Without written authorization, the same actions break laws like the Computer Fraud and Abuse Act. *Stay inside scope at all times, because one out-of-scope host turns a test into a crime.*

## Who owns the decision?

A client approves an assessment of its storefront. A payment provider operates the checkout page. **Pause at the provider boundary** and record the affected service, owner, and unresolved permission. Ask the engagement lead to obtain the provider’s terms and any required authorization before work resumes.

Treat the written scope as the operating rule for this course. **Legal liability** depends on the applicable law and facts. A scope violation triggers escalation without automatically establishing a criminal offense. *A security standard such as PCI DSS sets control requirements. Only an authorized party grants permission to assess a system.*

## Map security control functions to examples

Preventive controls try to stop an event, such as least privilege or an access badge. Detective controls reveal an event, such as an alert or audit log. Corrective controls restore or improve a state after a failure, such as patching a root cause or restoring a verified backup. One control might serve several functions, so classify it by the outcome in the scenario.

## Decide who should review a supplier

A supplier offers you a referral payment if your client buys its product. The supplier also requests a sample of customer records to explain a billing error. Your client approved an internal review. You have no experience evaluating the supplier’s payment software.

Use the **Code of Ethics** in the [CEH Candidate Handbook, pages 31 and 32](https://cert.eccouncil.org/images/doc/CEH-Handbook-v7.3.pdf) to separate three decisions. Write one action for each before reading the table.

| Duty | Decision in this case |
|---|---|
| **Avoid conflicts of interest** | Decline the payment, disclose the offer to the affected parties and request an independent reviewer. |
| **Protect confidential information** | Withhold customer records. Offer a synthetic billing example. Sharing personal information requires prior client consent and compliance with applicable privacy rules. |
| **Work within your competence** | Explain the gap in your experience. Ask a qualified payment specialist to evaluate the software. |

**Check your decision.** The client now approves sharing a limited sample. Which concerns persist? The referral offer still affects independence. The reviewer still needs relevant expertise. Record who approved the data release, which fields and recipients the approval covers, and any remaining legal restrictions.

## Distinguish exposure, weakness, and impact

A public application is exposed to its intended users. A missing authorization check is a vulnerability. An unauthorized payroll export is an incident outcome. Record what you observed at each stage. A public endpoint alone gives no evidence of compromise. Written authorization defines which assets, methods and records an assessment covers.

## Next Steps

Begin the hands-on work with [Footprinting and Reconnaissance](/ceh/footprinting-and-reconnaissance/). Build your defensive base with the [CompTIA Security+ Course](/security-plus-start/) and review [tips for passing certification exams](/articles/tips-and-tricks-for-passing-comptia-exams/). Return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
