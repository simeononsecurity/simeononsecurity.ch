---
title: "CEH v13: Denial-of-Service"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master denial-of-service for the EC-Council Certified Ethical Hacker (CEH v13) exam. Learn DoS vs DDoS, volumetric, protocol, and application attacks, amplification, botnets, and defenses."
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "denial-of-service", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/ceh-v13-denial-of-service-attacks-techniques-defense.webp"
coverAlt: "An illustration showing a network under cyber attack, with colorful data packets and abstract shapes representing botnets and amplification methods on a dark background."
coverCaption: "Master Denial-of-Service for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**Denial-of-Service** attacks disrupt availability in the **EC-Council CEH v13** course. This module covers DoS and DDoS techniques, attack categories, botnets, and the defenses that absorb them. *Run flooding tools only against isolated lab systems you own, never against live targets.*

A denial-of-service attack overwhelms a system so legitimate users lose access. It targets the **availability** pillar of the CIA triad rather than stealing data.

## DoS vs. DDoS

The difference is the number of sources.

| Attack | Sources | Harder to block |
|--------|---------|-----------------|
| **DoS** | One host | No |
| **DDoS** | Many hosts (a botnet) | Yes |

A **botnet** is a network of compromised devices a **command-and-control** server directs to flood a target at once.

## Attack Categories

You group attacks by the layer they hit.

- **Volumetric** attacks flood bandwidth (UDP floods, ICMP floods).
- **Protocol** attacks exhaust connection tables (SYN floods).
- **Application-layer** attacks exhaust server resources with valid-looking requests (HTTP floods).

**Amplification and reflection** make small requests produce huge responses. An attacker spoofs the victim's IP, queries open DNS or NTP servers, and those servers blast large replies at the victim.

## Read an availability incident

In a fictional outage, requests triple while inbound bandwidth stays below one quarter of capacity. The application reports a full worker pool and slow database calls. **Check the request queue and database latency** before buying more bandwidth. Expensive requests, an ordinary traffic surge, and a slow dependency all fit the symptoms.

If the upstream link instead reaches capacity before requests reach the application, involve your **transit provider**. *A count of source addresses alone does not establish a botnet. Shared gateways and reflected traffic complicate attribution.*

For this exercise, use the **fictional incident records** above. The unbounded traffic example below has no automatic stop condition. Leave the command unexecuted.

## Tools in the Lab

| Tool | Use |
|------|-----|
| **hping3** | Crafts custom flood packets |
| **LOIC / HOIC** | Simple flooding utilities |
| **Slowloris** | Holds many slow connections open |

```bash
# Lab-only SYN flood simulation against an isolated host
sudo hping3 -S --flood -p 80 10.0.0.5
```

## Defenses

You absorb and filter attack traffic with layered controls.

- **Rate limiting** caps requests per source.
- **Scrubbing centers** filter malicious traffic before it reaches you.
- **Anycast** spreads traffic across many data centers.
- **A CDN** absorbs volumetric load at the edge.

*Defense works best upstream, because a flood that fills your link cannot be stopped at your firewall.*

## Case study in distributed traffic and recovery

In this fictional **DDoS incident**, the transit provider confirms a distributed flood against a ticketing service. Inbound traffic reaches the circuit limit, and 40 of 100 independent checkout checks succeed. The application servers show spare capacity. The incident lead requests upstream filtering because the link fills before traffic reaches the servers.

After the provider activates **traffic scrubbing**, 99 of the next 100 checks succeed. The service target is 99% over a full hour. *The second sample meets the numerical threshold, but the team needs the complete hour and a review of legitimate requests blocked by the filter before declaring recovery.*

## Compare availability and demand records {#compare-availability-and-demand-records}

A fictional service reports increased inbound demand and failing transactions. At 11:10 UTC, measured request volume returns to its normal range. The service error rate remains elevated until 11:18, when the dependency owner's capacity record returns to normal.

**Worked decision.** Record the service impact until the transaction check recovers. Demand and transaction failure end at different times. Investigate dependency limits with the owner and compare the affected interval with service and provider records before assigning a cause. Confirm a successful representative transaction before closing the availability incident.

## Next Steps

Take over live sessions in [Session Hijacking](/ceh/session-hijacking/). Revisit human attacks in [Social Engineering](/ceh/social-engineering/). Return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
