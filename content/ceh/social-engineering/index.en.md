---
title: "CEH v13: Social Engineering"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master social engineering for the EC-Council Certified Ethical Hacker (CEH v13) exam. Learn phishing, vishing, smishing, pretexting, impersonation, GoPhish, and awareness defenses."
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "social engineering", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/ceh-v13-social-engineering-attacks.webp"
coverAlt: "An illustration showing a hacker at a computer with visual symbols of phishing emails and phone calls, surrounded by silhouettes of individuals representing social engineering vulnerabilities."
coverCaption: "Master Social Engineering for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**Social Engineering** targets people rather than systems in the **EC-Council CEH v13** course. This module covers the psychology of manipulation, common attack vectors, and the awareness defenses that reduce human risk. *All social engineering testing requires explicit written scope and rules of engagement.*

People are the easiest path past strong technical controls. Social engineering exploits trust, fear, urgency, and the wish to be helpful.

## Why It Works

Attackers exploit predictable human triggers.

- **Authority** makes people obey a perceived boss or official.
- **Urgency** rushes a victim past careful thought.
- **Scarcity** pressures action before an offer ends.
- **Trust and familiarity** lower a target's guard.

## Attack Vectors

| Vector | Channel |
|--------|---------|
| **Phishing** | Mass deceptive email |
| **Spear phishing** | Targeted email to one person |
| **Whaling** | Targets executives |
| **Vishing** | Voice calls |
| **Smishing** | SMS text messages |
| **Pretexting** | A fabricated backstory |

Physical techniques include **tailgating** (following someone through a door), **baiting** (a dropped malicious USB), and **impersonation** of staff or vendors.

## Phishing Simulations

You test user awareness with controlled campaigns. A framework like **GoPhish** sends tracked emails and measures who clicks, who submits credentials, and who reports the message.

```text
1. Build a template that mimics a real sender
2. Import a scoped target list
3. Launch and track opens, clicks, and submissions
4. Report metrics and deliver targeted training
```

*A campaign measures behavior, so design it to teach, not to shame.*

## Defenses

You lower human-factor risk with layered controls.

- **Security awareness training** teaches staff to spot and report attacks.
- **Email filtering** and **DMARC** block spoofed senders.
- **MFA** limits damage when credentials are phished, building on [strong password practices](/articles/how-to-create-strong-passwords/).
- **Verification procedures** confirm requests for money or access through a second channel.

## Verify a payment change independently

A supplier requests a new bank account through an established mailbox. The message passes **DMARC**, which checks domain alignment with an authenticated mail source. A compromised mailbox or a dishonest insider still presents a risk. A lookalike domain might also pass its own checks.

Call the supplier using the number already on file and require a second person to approve the change. **Record the verification outcome** without collecting account secrets. *In a training exercise, use simulated details and measure time to report. Never collect real passwords.*

## Respond to identity theft and profile impersonation

Preserve the impersonating profile URL, timestamps, messages, and screenshots with context. Report through the platform's independent official channel and notify affected account owners using a known contact method. Secure recovery email and phone accounts, revoke unrecognized sessions, and warn contacts without repeating private information. A platform report is not proof the account was removed; track the outcome and escalate through the approved path.

## Investigate a trusted account without assuming intent

An employee’s account exports records outside their assigned duties. Compare the approved role, session history, managed device logs and recent work requests. An insider incident might involve intentional misuse, accidental disclosure, or an external party using a trusted account. Limit affected access through the incident process and give the assigned investigator the evidence needed to distinguish these possibilities.

## Review a reported request to change a sign-in factor {#review-a-factor-change-request}

A service desk ticket attributes a request for a new sign-in factor to a supervisor. The sender display name matches the directory, and a call note says the request was urgent. The account audit has no factor change in the stated time window.

**Worked decision.** Preserve the request and compare it with the approved identity verification procedure. Contact the account holder through the existing directory channel. Record the request separately from confirmed account changes. Ask the identity owner to check the full affected period for successful enrollment and retain the verification result.

## Next Steps

Move into network disruption attacks in [Denial-of-Service](/ceh/denial-of-service/). Revisit traffic interception in [Sniffing](/ceh/sniffing/). Return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
