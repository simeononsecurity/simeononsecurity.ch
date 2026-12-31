---
title: "CompTIA SecOT+ (SOT-001): OT Threat Intelligence"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecOT+ SOT-001 threat intelligence. Compare sources and decide what to share with an industry group."
genre: ["CompTIA SecOT+ Course", "OT Threat Intelligence", "MITRE ATT&CK for ICS", "ICS Malware", "Stuxnet", "Threat Actors", "Cyber Kill Chain", "Operational Technology", "SOT-001", "Cybersecurity"]
tags: ["CompTIA SecOT+", "SOT-001", "threat intelligence", "MITRE ATT&CK for ICS", "ICS Cyber Kill Chain", "Diamond Model", "Stuxnet", "TRISIS", "Industroyer", "BlackEnergy", "FrostyGoop", "Colonial Pipeline", "advanced persistent threat", "indicator of compromise", "STIX", "ISAC", "IT to OT pivot"]
cover: "/img/cover/comptia-secot-plus-ot-threat-intelligence.webp"
coverAlt: "A dark control room with glowing screens showing threat intelligence data. A cybersecurity analyst is focused on the screens, surrounded by colorful graphs and icons representing various attack techniques."
coverCaption: "Understand the Adversaries Targeting OT"
---

**CompTIA launched SecOT+ SOT-001 on December 8, 2026.** This lesson follows domain 3 of the published version 2.1 exam objectives.

Use the [CompTIA SecOT+ page](https://www.comptia.org/en-us/certifications/secot/) for current exam details. The exercises help you practice OT decisions. They do not establish exam readiness.


[Click Here to Return To the CompTIA SecOT+ Course Page](/secot-plus-start/)

**OT Threat Intelligence** accounts for **14%** of the SecOT+ (SOT-001) exam. This domain teaches you who attacks OT, how they operate, and how you turn raw information into intelligence that drives defense. *Real OT attacks are rare but consequential, so you study the landmark cases closely because they define the techniques you must detect.*

Threat intelligence is the difference between guarding everything equally and guarding what an actual adversary is likely to target. You map your defenses to known behavior, not to imagination.

## Intelligence Disciplines

Intelligence is gathered from distinct sources, each with its own discipline.

| Discipline | Source |
|------------|--------|
| **HUMINT** | Human sources and people |
| **SIGINT** | Intercepted communications and signals |
| **MASINT** | Technical sensor measurements and signatures |
| **OSINT** | Publicly available open sources |
| **IMINT** | Photographs and other imagery |

**Source check**. During an outage, an operator interview supplies human intelligence. An authorized radio report concerns signals. A measured vibration signature supports technical analysis. A public utility notice supplies open-source context, while an inspection photograph provides imagery. Record when each observation occurred before comparing reports.

## Analysis Models

You structure analysis with proven models so findings are consistent and shareable.

- The **Diamond Model** links adversary, capability, infrastructure, and victim for a single intrusion.
- The **intelligence life cycle** repeats planning, collection, processing, analysis, and dissemination.
- **MITRE ATT&CK for ICS** catalogs adversary tactics and techniques against industrial control systems.
- The **ICS Cyber Kill Chain** describes the two stages of an attack against industrial control systems, the intrusion stage and the attack development and execution stage.

*MITRE ATT&CK for ICS is the OT-specific companion to the enterprise ATT&CK matrix. Learn it as your shared language for describing OT attacker behavior.*

## Landmark OT Threats

The exam splits real incidents into two groups. **Direct** threats were built to attack OT and ICS. **Indirect** threats hit IT or supply chains but still disrupted physical operations.

These **direct** incidents targeted control systems on purpose.

**Evidence limit for BlackEnergy 2 and BlackEnergy 3 (3.2)**. Read the BlackEnergy entry below as a campaign association. [CISA’s assessment of the 2015 Ukrainian power outages](https://www.cisa.gov/news-events/ics-alerts/ir-alert-h-16-056-01) attributes the outages to intrusions but leaves the malware’s role unresolved. Finding a malware family on a network does not establish which component caused a physical effect.

The March 2016 E-ISAC and SANS analysis identified BlackEnergy 3 at each affected distributor and assessed a likely role in initial access. The report attributed the outages to the attackers’ actions and identified no role for BlackEnergy 2. [E-ISAC and SANS analysis, pages 5–6 and 15](https://nsarchive.gwu.edu/sites/default/files/documents/3891751/SANS-and-Electricity-Information-Sharing-and.pdf)

| Direct Threat | What It Did |
|---------------|-------------|
| **Stuxnet** | Physically damaged Iranian centrifuges by manipulating PLCs |
| **TRISIS (Triton)** | Targeted a safety instrumented system to disable safety functions |
| **BlackEnergy 2/3** | BlackEnergy 3 was present at the three Ukrainian distributors in the 2015 outage investigation. The E-ISAC and SANS report found no role for BlackEnergy 2. |
| **Industroyer** | Manipulated electric grid substation equipment directly |
| **FrostyGoop** | Targeted OT controllers over the Modbus protocol |

*TRISIS stands out as the first known malware to target a safety instrumented system. Attacking the last safety barrier turns a cyber event into a potential physical disaster.*

These **indirect** incidents disrupted operations without directly compromising the control logic.

| Indirect Threat | What It Did |
|-----------------|-------------|
| **Colonial Pipeline** | A ransomware incident on IT that forced a precautionary pipeline shutdown |
| **SolarWinds** | A supply chain compromise of a widely used management platform |
| **Maersk (NotPetya)** | Wiper malware that crippled global shipping and logistics |
| **AcidRain** | Wiper malware that bricked satellite modems and disrupted communications |
| **2024 CrowdStrike outage** | A faulty software update that caused widespread operational disruption |
| **Collins Aerospace / RTX** | A supply chain incident affecting aviation systems |

*The lesson of the indirect cases is that you do not need malware on a PLC to halt a process. An IT outage, a vendor compromise, or a precautionary shutdown can stop operations just as effectively.*

**Compare the dependencies (3.2)**. Dragos reports [two days without heating during the FrostyGoop incident](https://www.dragos.com/blog/protect-against-frostygoop-ics-malware-targeting-operational-technology). Ask how operators would verify process conditions independently of a display. For the [SolarWinds Orion supply chain compromise](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a), identify services dependent on a trusted management product. For the [Collins Aerospace baggage and check-in outage](https://www.bbc.com/news/articles/c62ldxyj431o), identify how an airport would maintain passenger service during a supplier outage.

**Apply the other cases**. Use Stuxnet to ask how staff would compare a display with independent measurements. Use Industroyer to review who verifies substation status. For Maersk, identify logistics records needed during a business system outage. For the 2024 CrowdStrike outage, check how a staged update and a tested recovery process would limit interruption.

## Threat Actors

You profile the adversary to anticipate their behavior and motivation.

| Actor | Motivation |
|-------|------------|
| **Nation-state / APT** | Strategic disruption, sabotage, and espionage with deep resources |
| **Hacktivist** | Political or social causes |
| **Cybercriminal** | Financial gain through extortion and ransomware |
| **Insider (intentional)** | Deliberate misuse of authorized access |
| **Insider (unintentional)** | Accidental harm from error or negligence |

An **advanced persistent threat (APT)** is a stealthy, long-term, well-resourced intruder, usually a nation-state, that pursues **espionage** or sabotage over months or years.

**Espionage** seeks protected information, such as a production formula. **Extortion** uses a threat to demand payment or another concession. A single incident might involve both motives. Preserve evidence of access and demands separately.

## Threat Vectors

OT attackers reach their target through vectors you must recognize and close.

- **Remote access** abuse through third-party or internal connections.
- **Removable media** carrying malware on USB drives into air-gapped OT.
- **Social engineering** including **phishing** email and **vishing** voice calls.
- **Account compromise** using stolen or weak credentials.
- **Supply chain** tampering, including malicious **firmware**.
- **Lateral movement** between systems after initial access.
- An **IT-to-OT pivot** crossing from the IT network into the OT network, the classic path into a plant.
- **Unauthorized devices** connected to the OT network without approval.
- **Misconfigurations** that leave services exposed.
- **Vulnerability exploitation** against unpatched OT systems.
- **On-path attacks** that intercept and alter traffic between two systems.
- **QR code** lures that redirect a victim to a malicious destination.
- **Cell-based attacks** such as **SIM swapping** and a **rogue base station** that impersonates a cellular tower.

**Cellular identity (3.3)**. SIM swapping transfers a subscriber’s number to another SIM without permission. A rogue base station impersonates cellular infrastructure. If a support worker loses service during an unexpected account recovery, verify identity through a separate approved contact and escalate the discrepancy before restoring access.

**Remote access review**. Match an internal user’s session to current job duties. Match a third-party user’s session to a named sponsor, approved work order and expiry. Treat an unexpected request by email (phishing) or voice (vishing) as a possible attempt to manipulate staff. Verify the request through an established contact before approval.

**Distinguish two findings.** A firmware package with uncertain origin raises a supply chain concern. A genuine release with a known flaw raises a different question about possible exploitation. Quarantine an unverified package for review. For a known flaw, check the vendor advisory and compensating controls. An affected version alone does not establish misuse.

## Indicators and Intelligence Sharing

You exchange intelligence in standard formats and through trusted channels. An **indicator of compromise (IOC)** is an observable artifact that suggests a breach.

Common IOCs include the following.

- **File hashes** of known malicious files.
- **IP addresses** and **malicious domains** used by attackers.
- **Usernames** and **email addresses** tied to an actor.
- **Registry modifications**, **abnormal processes**, and **unusual log entries**.
- **Suspicious sessions** and connections that deviate from the baseline.

You describe an actor's broader behavior with their **tactics, techniques, and procedures (TTPs)**, which are harder to change than a single IOC. You share all of this through standard tooling.

| Tool | Role |
|------|------|
| **YARA** | A rule format for identifying and classifying malware |
| **STIX** | A standard format for sharing structured threat intelligence |
| **Threat intelligence platform** | Software that aggregates, enriches, and operationalizes intelligence |
| **ISAC** | An Information Sharing and Analysis Center for a sector |
| **Threat intelligence feed** | A stream of current threat data and indicators |

You draw from many sources. **Third-party private feeds**, **OEM** vendor advisories, **volunteer** and **bug bounty** reporting, and even **social media** all feed analysis. **ISACs** and **government** advisories provide trusted, sector-specific intelligence.

## Final SOT-001 objective expansion: intelligence for defense

Connect a threat feed to the decision it supports. Record source, collection time, confidence, relevance to the specific OT environment, and indicator expiration or review criteria. An indicator of compromise is a lead to validate against local telemetry, not a verdict by itself. Compare observed behavior with relevant tactics, techniques, and procedures in OT-focused frameworks. Share only information approved for the receiving ISAC or partner, and keep operationally sensitive process details out of broad distribution.

Use the [final CompTIA SecOT+ objectives](https://www.comptia.org/en-us/certifications/secot/) as the current checklist.

**Source confidence** depends on evidence. A bug bounty report describes a finding submitted under a disclosure program. An original equipment manufacturer (OEM) advisory identifies affected products and supported remedies. An ISAC adds sector observations. Preserve source dates and sharing restrictions when combining reports.

**Review a proposed sector notice (3.4).** A manufacturer publishes an advisory for release B. A members-only ISAC bulletin adds two incident reports. Its terms prohibit redistribution outside the group. A partner outside the ISAC asks for the advisory and an incident count. Which details belong in the reply?

**Use the public advisory.** Cite the manufacturer and release B. Omit the restricted count and case details. Record the source, intended audience and sharing limit for each claim. Request permission from the ISAC before using its reports outside the group.

**Government advisories** provide public assessments and recommended actions. Check the issuing agency, revision date and affected products. A regional warning gives background for review. Local records establish whether the same behavior occurred at your site.

### Evaluate an advisory against a shift record (3.1 and 3.4)

A **volunteer report** on social media names a suspicious domain. A private feed repeats the post. An equipment manufacturer confirms a related software issue in one release. Your inventory lists a different release, but a workstation log shows a query for the domain. Should you declare a confirmed compromise?

1. **Check independence.** The post and feed share one source. Record the original time and confidence in the threat intelligence platform. Compare the manufacturer’s scope with government and sector advisories.
2. **Check local evidence.** Validate the installed release, then match the query time with session, process and change records. A query alone proves neither a successful connection nor execution.
3. **Choose a format.** Use STIX to exchange approved indicators and relationships. A YARA match on a stored file supplies a separate observation for analyst review.
4. **Report the decision.** Record an unresolved lead. Assign an owner to check the session against approved work, set a review time and escalate corroborated unusual behavior under the incident plan.

*The inventory mismatch weakens the product-specific explanation. The unexpected query still warrants review.*

### Check related indicators before escalating

- **File hash**. A match links a file to a reported sample. Check file origin and endpoint records for evidence of execution.

- **IP address**. A shared service might host unrelated customers. Compare the observed address with the requested domain and time.

- **Username and email address**. A displayed sender name is weak evidence. Compare the message with the account directory and sign-in records. A shared mailbox leaves the individual sender uncertain.

- **Registry modification**. Compare the changed setting and time with the approved installation record. Investigate an unexplained change alongside abnormal processes and unusual log entries, such as a service starting outside its maintenance window.

## Match a supplier advisory to the affected revision (3.4) {#match-supplier-advisory-to-revision}

In the [recovery tabletop](/secot-plus-start/#return-to-service-tabletop), a fictional equipment manufacturer advisory ties a known reporting interruption to gateway firmware E4. The operating asset record shows firmware E5 on the affected gateway. The spare's firmware field is blank in the 09:25 inventory.

**Decision.** Record the advisory with its revision and the two asset records. The operating asset falls outside the stated E4 scope. The spare stays unassessed until its revision is confirmed. Focus the site investigation on its own event and recovery evidence. Keep the cause of the interruption open while collecting corroboration.

## Next Steps

With the adversary understood, continue to [OT Cybersecurity Architecture, Design, and Engineering](/secot-plus/ot-cybersecurity-architecture-design-engineering/) to build defenses against these threats. Return anytime to the [CompTIA SecOT+ Course](/secot-plus-start/).
