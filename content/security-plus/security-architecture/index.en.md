---
title: "CompTIA Security+ (SY0-701): Security Architecture"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Design a segmented SY0-701 lab for a library export. Compare cloud duties, data states, firewall rules, and tested recovery evidence."
genre: ["CompTIA Security+ Course", "Security Architecture", "Cloud Security", "Data Protection", "Resilience", "Network Security", "CompTIA Certification", "Information Security", "Zero Trust", "Cybersecurity"]
tags: ["CompTIA Security+", "SY0-701", "security architecture", "cloud", "IaC", "serverless", "microservices", "segmentation", "data protection", "encryption", "high availability", "backups", "resilience", "recovery"]
cover: "/img/cover/comptia-security-plus-security-architecture-overview.webp"
coverAlt: "A digital illustration of various IT infrastructure architecture models, including cloud and on-premises systems, stylized servers, and icons for IoT and microservices, on a dark background."
coverCaption: "Master Security Architecture for the SY0-701 Exam"
---

[Click Here to Return To the CompTIA Security+ Course Page](/security-plus-start/)

**Security Architecture** is **18%** of the **CompTIA Security+ (SY0-701)** exam. This module covers how you design secure infrastructure, protect data across its states, and build systems that survive failure. *Architecture choices decide how resilient your environment stays under attack.*

You apply the concepts from Domain 1 to real designs here. You weigh trade-offs between cloud and on-premises, segment networks, encrypt data, and plan recovery before an incident forces your hand.

## Architecture Models

Each model shifts cost, control, and responsibility differently.

| Model | Strength | Trade-off |
|-------|----------|-----------|
| **On-premises** | More direct control of owned hardware | You operate and patch what you own or contract to manage |
| **Cloud** | Capacity and managed services depend on the offering | Responsibility and visibility vary by service model |
| **Hybrid** | Combines selected local and hosted services | Needs explicit identity, routing, and ownership boundaries |
| **Edge** | Processing near a user or device can reduce latency | Distributed devices need lifecycle and access controls |

You also design with **microservices**, **serverless**, and **Infrastructure as Code (IaC)**. *IaC lets you version and review infrastructure the same way you review code.* Embedded systems like **IoT**, **ICS/SCADA**, and **RTOS** may have constrained maintenance windows, so inventory and segment them according to their actual risk.

## Cloud Security and Shared Responsibility

Cloud duties vary by service model and contract. In a typical infrastructure service, the provider operates underlying facilities and hardware, while the customer manages data, identities, operating systems, and configuration. Managed services shift some tasks to the provider, but the customer still owns access and data decisions.

- **CASB** (Cloud Access Security Broker) enforces policy between users and cloud apps.
- **SASE** converges networking and security capabilities delivered as a service.
- A public storage bucket exposes data when access rules are wrong. Review configuration and test access before release.

Compare the major platforms in [AWS vs Azure vs Google Cloud Platform](/articles/aws-vs-azure-vs-google-cloud-platform/).

## Infrastructure Security

You reduce the attack surface with placement and segmentation.

- **Security zones** group systems by trust level (DMZ, internal, restricted).
- **VLANs** and **subnets** separate traffic at Layer 2 and Layer 3.
- **Zero Trust** removes implicit trust and verifies every request.
- **Network access control (NAC)** checks device health before granting access.

Firewalls come in several types:

| Firewall | Inspects |
|----------|----------|
| **Layer 4 (stateful)** | Ports and connection state |
| **NGFW** | Applications, users, and deep packets |
| **WAF** | Web application traffic (XSS, SQLi) |
| **UTM** | Many functions in one appliance |

Place an **IDS** to detect and an **IPS** to block. Use **DNSSEC** to authenticate DNS data. It does not encrypt queries. Study vendor designs in [Fortinet vs Cisco network security comparison](/articles/fortinet-vs-cisco-network-security-comparison/) and [pfSense vs Firewalla](/articles/pfsense-vs-firewalla-network-security-comparison/).

## Virtualization and Containerization

Virtual machines and containers share a host, so isolation matters.

- A **hypervisor** runs VMs, and **VM escape** is the worst-case breach.
- Containers share the host kernel, so a kernel flaw can spread.
- Scan images, sign them, and run with least privilege.

See [Docker vs VMs](/articles/docker-vs-vms/) for the practical differences.

## Protecting Data

You match the control to the **data state**.

| State | Risk | Control |
|-------|------|---------|
| **At rest** | Stolen disk or backup | Full-disk and database encryption |
| **In transit** | Network sniffing | TLS, IPSec, VPN |
| **In use** | Memory scraping | Access control, secure enclaves |

You also obscure data:

- **Encryption** makes data unreadable without a key.
- **Hashing** creates a one-way fingerprint for integrity.
- **Masking** hides part of a value (showing only the last four digits).
- **Tokenization** swaps data for a non-sensitive token.

## Resilience and Recovery

You design for failure before it happens.

- **Redundancy** removes single points of failure (RAID, dual power, NIC teaming).
- **Load balancing** spreads traffic across servers for uptime.
- **Replication** keeps live copies of data across sites.
- **High availability (HA)** keeps service running through clustering and failover.

Recovery sites trade speed for cost:

| Site | Recovery speed | Cost |
|------|----------------|------|
| **Hot** | Minutes | Highest |
| **Warm** | Hours | Medium |
| **Cold** | Days | Lowest |

Test backups with the **3-2-1 rule**: three copies, two media types, one offsite. A restore test shows whether the backup meets the recovery need.

## Practice: Draw and Test a Trust Boundary

Continue the Harbor Library case. The public catalog serves anonymous readers. Staff use a private records app and export member data. A cloud object store holds encrypted backups. Draw three zones: internet, staff, and restricted records. Mark the trust boundary and each permitted flow.

| Flow | Decision | Reason |
|------|----------|--------|
| Internet to public catalog on HTTPS | Allow | Readers need the catalog. |
| Internet to records database | Deny | No direct public access. |
| Staff app to records database on its required port | Allow for the app identity only | The app needs a narrow path. |
| Backup worker to object store | Allow for backup identity only | The worker needs write access. |
| Anonymous user to backup object | Deny | Backups contain restricted data. |

## Exam objective expansion: infrastructure placement and failure modes

When selecting or placing an appliance, state which traffic it sees and what happens if it fails. An inline IPS blocks traffic but creates an availability dependency. A passive IDS or network tap observes a copy and does not directly stop a flow. A proxy or jump server mediates access through a controlled point. A load balancer distributes requests and sometimes terminates TLS, depending on its design. A WAF focuses on web application requests. Record whether each control fails open or closed and weigh the security and availability consequences for that service.

For network access, 802.1X uses an authentication exchange at a controlled port. EAP carries the selected authentication method, and a RADIUS service commonly evaluates the request. Port security limits which device identities or addresses a switch port accepts. VPNs and tunnels protect remote paths, while TLS or IPsec protects the selected communication. SD-WAN manages policy across WAN paths, and SASE combines network and security services delivered through a provider. None of these terms alone proves that a specific flow is authorized. Add the source, destination, identity, protocol, and logging requirement to each important allow rule.

For recovery, distinguish a redundant component, a cluster, replication, and a tested backup. Redundancy removes a single component failure. A cluster coordinates service across nodes. Replication copies changes and also copies corruption or deletion. A backup provides a recoverable point only when retention, access separation, and restore testing support the required RPO and RTO. Test failover and restore separately, and record which service dependencies remain outside the recovery boundary. These distinctions expand the Harbor Library design above and align with the [SY0-701 objectives](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf).

### Test ownership and recovery goals (3.1 and 3.4)

Now write one misconfiguration to look for in an infrastructure change, such as a bucket policy which grants public read. Explain the review gate and a negative access test. Do not deploy a public bucket to practice. A rule diagram and a written test are enough.

Assign cloud responsibilities to the provider or library: physical data-center security belongs to the provider; library identities, data classification, bucket policy, and restore checks belong to the library. The exact split depends on the service model. Encrypt the export at rest and in transit. Document who controls keys and who is allowed to decrypt.

Choose a recovery target: restore member records within 8 hours with no more than 24 hours of lost changes. These are fictional RTO and RPO requirements. Create a daily backup schedule, an offsite copy, and a monthly test restore to an isolated location. Record start time, finish time, recovered timestamp, file count, access check, and failed steps. RAID and replication improve availability but can copy corruption or deletion. They do not replace a recoverable backup.

Pass when your diagram shows no public path to the records database, your matrix assigns six controls or duties to an owner, and your restore evidence would show whether both targets were met.

**Use the current scope checklist.** The [SY0-701 version 5.0 PDF](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf) lists the individual exam topics. The older Partner Resources link below opens the general catalog.

References: [CompTIA SY0-701 exam objectives](https://partners.comptia.org/docs/default-source/resources/comptia-security-sy0-701-exam-objectives-(4-0).pdf) and [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).

## Worked design and score key

```text
Internet -> public catalog
Internet -X-> records database
Staff PC -> staff app -> records database
Backup worker -> encrypted backup object
Anonymous user -X-> backup object
```

The arrows show permitted flows. `-X->` means the intended policy denies the path. A diagram alone does not prove a firewall or bucket rule works. A completed ownership matrix assigns the public-catalog rule to network operations, staff-app identity to IAM, database access to the records owner, backup-worker identity to IAM, object-store policy to the cloud owner, and restore tests to the backup owner.

Example negative test record: `2026-10-10 10:00 UTC`, synthetic anonymous request to backup object, expected `access denied`, observed `not run`, evidence `none`, owner Cloud lead. Do not replace `not run` with an invented HTTP status. A completed live lab must save the actual request and response with secrets removed.

Example recovery worksheet: latest healthy backup timestamp Friday 00:00, outage Saturday 00:00, isolated restore finishes Saturday 06:00. The 6-hour restore meets an 8-hour RTO, but the backup is 24 hours old, exactly at the 24-hour RPO limit. If the outage started Saturday 03:00 instead, the 27-hour gap would fail the RPO. A backup file count and one valid read after restore are needed before declaring success. These times are hypothetical and do not prove a real restore.

**Set the recovery endpoint before timing (3.4).** The six-hour result assumes the target ends when the isolated copy passes its checks. If the library requires staff access, time the first verified transaction. A successful checkout at 08:30 after a midnight outage misses the eight-hour target by 30 minutes, even though the files returned at 06:00. [NIST Cybersecurity Framework recovery outcomes](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)

Award one point each for separated trust zones, complete allow/deny rules, six assigned owners, clear positive and negative access tests, correct RTO/RPO arithmetic, and honest observed/unrun status. Pass at 6 of 6 for the synthetic design. Real operations also need an isolated restore and access evidence.

## Power continuity and filesystem recovery (objective 3.4)

An uninterruptible power supply (UPS) provides short-term battery power and orderly shutdown. A generator supplies longer-duration site power after transfer and startup, but it does not bridge every interruption by itself. Use both where the continuity plan and site design require them, and test the transfer path.

A snapshot captures a point-in-time view for rollback, subject to the platform's consistency and retention limits. Journaling records filesystem metadata operations to help recover a consistent filesystem after interruption. Journaling is not a backup, and a snapshot does not replace an independent recovery copy. After a power event, check the filesystem, application state, backup integrity, and service health before reopening access.

Secure Access Service Edge (SASE) combines network connectivity and security capabilities delivered as a service. SD-WAN steers traffic across multiple WAN links using centralized policy and path selection. SD-WAN can be a component in a SASE design, but it does not by itself provide the full set of SASE security services. Map identity, inspection, policy enforcement, and failure behavior to the service that provides each control.

### Check the power transfer margin (3.4)

A branch requires 30 seconds of battery reserve after its generator takes the load. At the tested load, the UPS provides 90 seconds of battery power. A fictional exercise log shows utility power lost at 14:00:00, the generator running at 14:00:42 and the transfer complete at 14:01:08. Does the branch pass?

**The branch misses its reserve target by 8 seconds.** The UPS carries the load through transfer for 68 seconds, leaving 22 seconds. Using the engine start time would give 48 seconds and a false pass. Ask facilities to review the delay and repeat the approved test at the same load. With 90 seconds available, transfer must finish within 60 seconds.

### Separate location restrictions from recovery design (objectives 3.3 and 3.4)

The library licenses a digital collection. The publisher’s **intellectual property** terms restrict where the library distributes copies. Geolocation estimates where a request originates. VPNs and mobile networks introduce uncertainty. Check geographic restrictions on replicas and backups separately from reader eligibility.

**Platform diversity** reduces shared failure risks when the systems use independent components, but adds maintenance work. In a **parallel processing test**, the recovery system processes a controlled copy of the same workload while production continues. Compare record totals, errors and completion times. Keep duplicate notifications and writes away from production.

## Compare Deployment and Failure Dependencies (3.1)

A centralized service gives the library one point to manage, but creates shared dependencies. A decentralized service gives branch offices more local autonomy at the cost of coordinating updates and records. An air-gapped network lacks a routine network path to other zones. Physical isolation removes the shared path. Logical segmentation restricts traffic on shared infrastructure. Software-defined networking (SDN) controls forwarding policy through software and leaves enforcement to the assigned devices.

Compare patch availability, maintenance staffing, power and compute before placing a workload. A real-time operating system (RTOS) prioritizes predictable scheduling for time-sensitive tasks. Embedded systems and industrial controllers often have longer support cycles and strict maintenance windows. If a patch is unavailable, document segmentation or other compensating controls and the eventual replacement plan.

For a hosted catalog, name the provider or contractor responsible for each layer. Compare service response, recovery, scaling and operating costs with the branch-hosted alternative. An insurance policy or supplier contract transfers part of the financial risk. The library still owns continuity decisions for its service.

## Identify Data Duties and Recovery Evidence (3.3 and 3.4)

Classify records by the impact of disclosure, modification or loss. Public catalog metadata is public. A restricted member export includes private records. A legal hold or sector rule can make particular information regulated. Trade secrets, licensed intellectual property and financial information have distinct access obligations. Apply the same analysis to human-readable documents and machine-readable data such as application event records.

**Classify the data in either format (3.3).** A CSV row containing a member ID and preferred contact method is readable as text and structured for software. A binary export of the same fields requires a reader or decoder. Both copies contain the same restricted data. Grant access by approved purpose and role. [NIST definition of machine-readable data](https://csrc.nist.gov/glossary/term/machine_readable)

| Recovery choice | Evidence to collect |
|---|---|
| Geographically dispersed copies | Map backup and recovery sites to their network, identity and power dependencies. Choose locations with independent failure risks and verify permitted data locations. |
| Onsite and offsite backups | Use onsite copies for fast recovery and an independent offsite copy for site loss. Review frequency against RPO. Check encryption and recovery key access in the restore exercise. |
| Alternate staff and supplier capacity | Record who restores service, which systems and facilities are available, and whether enough people and equipment remain to handle the expected workload. |
| Tabletop, simulation and failover test | A tabletop checks decisions and responsibilities. A simulation checks selected behaviors with staged inputs. A failover test measures whether the alternate service takes over and when users regain access. |

**Find the recovery bottleneck (3.4).** The restored service receives 60 returns an hour. Two staff members handle 24 each, the application handles 72 and the branch link supports 42. Every return needs all three stages. Staff capacity is 48, but the link limits throughput to 42. Starting from an empty queue, 18 returns accumulate each hour. A faster link alone leaves staff capacity 12 returns an hour below demand. [NIST contingency planning guide](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf)

## Review a Second Catalog Provider (3.1 to 3.4)

**Deployment effort.** A serverless catalog function shifts runtime maintenance to the provider. The library still manages code, dependencies and access. Splitting the catalog into microservices allows separate releases but adds service identities and communication paths. Compare setup time and recovery effort by counting the dependencies each deployment needs before a reader gets a result.

**Inspection depth.** A Layer 4 rule permits the catalog connection by address, port and protocol. A Layer 7 control with access to the application request distinguishes a search from an export. An active inline control operating in fail-closed mode stops traffic if inspection fails. Fail-open mode preserves connectivity while losing inspection. Place a passive sensor on a monitoring feed if the goal is observation alone.

**Classification.** Use the library's definitions. Staff mark a draft vendor contract confidential because the legal terms are sensitive. They mark a public emergency notice critical because patrons need timely access. Criticality describes operational impact even when everyone has permission to read the notice. Obfuscation makes details harder to interpret. Keep the source contract in a restricted zone with explicit read permissions.

**Data sovereignty.** Determine which jurisdictions govern storage and processing. Check where each provider stores replicas, performs support work and restores files. A location estimate for the reader answers a different question.

**Multi-cloud continuity.** Two cloud providers share a failure risk if both require the same unavailable identity service. During a tabletop exercise, assume staff lose access to both consoles. Identify an approved alternate sign-in path and assign someone to maintain a temporary circulation register. Reconcile the register when service returns. Record the time and staffing needed before choosing the second provider.

### Compare access paths and alternate sites (3.2 and 3.4)

**Remote administration.** A jump server gives authorized administrators a managed place to start a session. A proxy handles application requests on behalf of a client or service. For a branch connection, document which traffic the IPsec tunnel protects. For a remote catalog session, identify where TLS ends and who protects the next connection. Verify encryption explicitly before relying on a tunnel for confidentiality.

**Recovery readiness.** A cold site supplies basic facilities and needs equipment and data. A warm site has some systems ready but still needs preparation. A hot site maintains a working environment ready for rapid activation. Treat the times in the site table as examples. Test staffing, connectivity and data freshness against your recovery targets.

**Firewall choice.** Use a web application firewall to check catalog requests against web rules. Choose a next-generation firewall when the branch needs application-aware network policies. Unified threat management combines several functions, such as firewall and malware inspection, in one appliance. Check enabled features and throughput with inspection active before selecting a product.

## Next Steps

Operate this architecture securely in [Security Operations](/security-plus/security-operations/), and govern it through [Security Program Management and Oversight](/security-plus/security-program-management-oversight/). Review the basics in [General Security Concepts](/security-plus/general-security-concepts/), then return to the [CompTIA Security+ Course](/security-plus-start/).
