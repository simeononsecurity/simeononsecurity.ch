---
title: "ISC2 CISSP: Asset Security"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master Asset Security for the ISC2 CISSP exam. Learn information classification, data roles, the data lifecycle, asset retention, data security controls, and data protection methods."
genre: ["ISC2 CISSP Course", "Asset Security", "Data Classification", "Data Protection", "Data Lifecycle", "ISC2 Certification", "Information Security", "Data Governance", "Privacy", "Cybersecurity"]
tags: ["ISC2 CISSP", "CISSP", "asset security", "data classification", "data roles", "data lifecycle", "data remanence", "data destruction", "DRM", "DLP", "CASB", "data states", "retention"]
cover: "/img/cover/isc2-cissp-asset-security-data-management.webp"
coverAlt: "An illustration showing various digital assets such as servers and cloud icons connected by secure pathways, all on a dark background. Vibrant colors of blue, green, and cyan enhance the image."
coverCaption: "Master Asset Security for the CISSP Exam"
---

[Click Here to Return To the ISC2 CISSP Course Page](/cissp-start/)

**Asset Security** is **10%** in the April 2024 CISSP outline and **12%** in the April 2027 outline. This module covers how you classify, handle, and protect information and assets across their full lifecycle. *You cannot protect what you have not classified. Classification drives every control that follows.*

**Exam date.** The 10% weight above follows the April 15, 2024 outline. The outline effective April 15, 2027 assigns **12%** to this domain.

## Information and Asset Classification

You **classify** information and assets by their value and sensitivity. Classification decides how much protection each asset needs, so you spend money where it matters.

| Sector | Example labels (high to low) |
|--------|------------------------------|
| Government | Top Secret, Secret, Confidential, Unclassified |
| Commercial | Confidential, Private, Sensitive, Public |

For more on who sets these labels, read [who designates whether information is classified](/articles/who-designates-whether-information-is-classified/). You then set **handling requirements** so each label has clear rules for marking, storage, transport, and sharing.

## Data Roles

You manage **data roles** so accountability is clear. The exam tests these distinctions hard:

| Role | Responsibility |
|------|----------------|
| **Data owner** | Senior person accountable for the data, sets classification |
| **Data controller** | Decides why and how data is processed |
| **Data custodian** | Implements and maintains controls day to day |
| **Data processor** | Processes data on behalf of the controller |
| **Data user** | Uses the data to do their job |

The **owner** is accountable and senior. The **custodian** does the hands-on protection.

## The Data Lifecycle and Retention

You provision assets securely and manage the **data lifecycle** from creation to destruction. You set **asset retention** based on legal and business need, including **End of Life (EOL)** and **End of Support** dates, after which a system no longer gets patches and becomes a risk.

You also address **data remanence**, the residual data left on media after deletion. Standard file deletion does not remove data, so you use proper **destruction** methods.

| Method | How it works | Reuse media? |
|--------|--------------|--------------|
| **Clear** | Use a media-appropriate method to protect against simple recovery | Often, after verification |
| **Purge** | Use a media-appropriate method, such as a validated cryptographic erase or supported device command, for stronger recovery resistance | Sometimes, after verification |
| **Destroy** | Physically damage media to the required standard | No |

**Cryptographic erase** depends on encryption covering the target data, suitable key management, and destruction of all relevant keys or key copies. Verify the method and validate the result under [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final). Degaussing does not work for every medium, including flash storage.

## Data Security Controls

You determine controls based on the **data state**. Each state needs different protection.

| State | Protection |
|-------|------------|
| **At rest** | Full-disk or file encryption |
| **In transit** | TLS, IPSec, VPN |
| **In use** | Access controls, memory protection |

You apply **scoping** (selecting which controls apply) and **tailoring** (adjusting them to fit your environment) so a control baseline fits your real systems.

### Select a handling standard (2.2 and 2.6)

Suppose your **records standard** requires encryption and permits email, but a benefits contract requires a dedicated portal for enrollment files. Both requirements apply. Choose the approved portal with encryption, restrict recipients and retain delivery receipts. If the portal fails, use the agreed contingency process or escalate the delay.

*An encrypted attachment meets the encryption requirement. Which evidence proves use of the required channel?* Match the **portal receipt** to the transfer record, recipient and file identifier.

## Data Protection Methods

You apply specific technologies to enforce protection:

| Method | Purpose |
|--------|---------|
| **DRM** | Digital Rights Management controls how content is used and copied |
| **DLP** | Data Loss Prevention blocks sensitive data from leaving the org |
| **CASB** | Cloud Access Security Broker enforces policy between users and cloud services |

## Retire a payroll archive without losing required records

A storage appliance reaches **end of support** three years before the payroll retention period ends. *Which deadline governs the records, and which governs the device?*

- **Inventory and handling (2.1 to 2.3).** Record the appliance, backup copies and data exports separately. The owner classifies the records and sets handling rules. The custodian provisions restricted replacement storage and records its location.
- **Retention (2.4 and 2.5).** Migrate the records, reconcile counts and verify a sample restore before retiring the appliance. Preserve records under a legal hold even after their normal disposal date. Record the hold authority and review date.
- **Control selection (2.6).** Tailor the baseline to the archive. Encrypt transfers, restrict decryption to authorized roles and log exports. Verify an authorized retrieval and a denied request. Keep the migration evidence separate from the media sanitization record.

## Verify support milestones for end-of-life assets (2.5)

End-of-sale, end-of-maintenance, end-of-support, and end-of-life dates can differ. Verify each milestone against the vendor's current lifecycle notice and contract. Some vendors offer paid extended support or security updates after a standard date. Record the exact coverage and period instead of assuming every update stops on the first lifecycle milestone.

## Inventory a new benefits service (2.1 through 2.4 and 2.6)

A benefits enrollment kiosk is a **tangible asset**. Its software license and employee records are **intangible assets**. Record an owner, location, classification and handling rule for each. A public-facing kiosk still handles confidential records.

The employee is the **data subject**. A benefits clerk who reads the record is a **data user**. At collection, document the purpose of each field and omit unnecessary details. Trace where each copy goes, including exports and backups. Assign responsibility for correcting an inaccurate address in downstream systems.

Scope the applicable privacy and security requirements before selecting a control baseline. If the kiosk stores no records locally, verify the claim against caches, logs and print queues. Document the evidence for tailoring local storage controls and retain protection for the live session.

## Review cloud-native asset evidence (April 2027 objective 2.6)

A new payroll service runs in two cloud accounts. The Cloud-Native Application Protection Platform (CNAPP) reports only the first account. Record which assets the tool sees, which controls it checks and when the findings were collected. Compare the connected account list and asset counts with the authoritative cloud inventory.

**Decision check.** One covered account has zero high-risk findings and the other account is disconnected. Record the disconnected account as an evidence gap. Confirm data classification, required controls and the assigned owner before closing the review.

## Handle paper and electronic benefits forms (April 2027 objectives 2.2, 2.4 and 2.5)

*A clerk prints a form from the encrypted benefits portal. Which protections follow the copy?* The classification still applies. Portal permissions and encryption stop protecting the information on paper.

- **Physical handling.** Collect the printout promptly, store the form in a locked cabinet and record who accepts delivery. Check the retention schedule and any legal hold before using approved confidential shredding.
- **Digital handling.** Restrict portal access by role. Verify encryption in transit and at rest, including stored exports.

The **data management policy** sets collection limits, correction duties, retention periods and destruction rules for both copies. The **asset management policy** assigns responsibility for inventory, reassignment, support and retirement of the kiosk and printer. Retain the printer while the office needs the device and support meets policy. Before retirement, check for stored jobs and record the disposition of the storage media.

## Next Steps

With assets classified and protected, move to [Security Architecture and Engineering](/cissp/security-architecture-and-engineering/) to design secure systems, then [Communication and Network Security](/cissp/communication-and-network-security/). Revisit [Security and Risk Management](/cissp/security-and-risk-management/) for the governance behind classification, and return to the [ISC2 CISSP Course](/cissp-start/) for the full path.
