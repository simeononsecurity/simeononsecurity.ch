---
title: "CompTIA Security+ (SY0-701): General Security Concepts"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Learn SY0-701 security controls, identity, change review, cryptography, and PKI through a local evidence and control-selection exercise."
genre: ["CompTIA Security+ Course", "Security Fundamentals", "Cryptography", "PKI", "Zero Trust", "Access Control", "CompTIA Certification", "Information Security", "Security Controls", "Cybersecurity"]
tags: ["CompTIA Security+", "SY0-701", "security controls", "CIA triad", "non-repudiation", "AAA", "Zero Trust", "cryptography", "PKI", "encryption", "hashing", "digital signatures", "certificates", "change management"]
cover: "/img/cover/comptia-security-plus-general-security-concepts.webp"
coverAlt: "A digital security operations center with a large interface showing security concepts like CIA triad, surrounded by abstract representations of security controls and cryptographic elements."
coverCaption: "Master General Security Concepts for the SY0-701 Exam"
---

[Click Here to Return To the CompTIA Security+ Course Page](/security-plus-start/)

**General Security Concepts** is **12%** of the **CompTIA Security+ SY0-701** exam. This module covers security controls, core principles, change management, cryptography, PKI, and Zero Trust. *These fundamentals appear throughout the exam, so build a solid base here.*

Every other domain builds on these ideas. You classify controls, protect the three pillars of security, verify identity, and encrypt data. This module gives you the vocabulary and the mental models the rest of the course assumes.

## Security Controls

You classify controls by category and by function.

| Category | Example |
|----------|---------|
| **Technical** | Firewall, encryption, MFA |
| **Managerial** | Policies, risk assessments |
| **Operational** | Security training, guards |
| **Physical** | Locks, fences, cameras |

Controls also have a **function**:

| Function | Purpose |
|----------|---------|
| **Preventive** | Aims to prevent or reduce the likelihood of an event (firewall) |
| **Detective** | Identifies an event (IDS) |
| **Corrective** | Fixes after an event (backup restore) |
| **Deterrent** | Discourages an attacker (warning sign) |
| **Compensating** | An alternative used in place of a required baseline control when it gives comparable protection |
| **Directive** | Guides behavior (policy) |

### Classify the temporary entry check (1.1)

The library requires a badge reader to admit only authorized staff to the records room. During repairs, a sign says “Show your badge to the guard.” A second notice warns of disciplinary action for unauthorized entry. A guard checks each photo badge against the current access list and refuses entry on a mismatch. Which measure replaces the reader?

The approved exception requires continuous coverage during opening hours. The shift log shows an unlocked door and no guard from 11:50 to noon. Does the replacement meet the requirement?

The first sign gives staff a **directive**. The warning serves as a **deterrent** by discouraging violations. The guard performs an **operational** control with a **preventive** function. Only the guard checks authorization before entry.

**Reject the arrangement as a compensating control.** The ten-minute gap leaves entry unchecked. Arrange approved relief during breaks and verify coverage in the next shift log before accepting the replacement.

## Fundamental Security Concepts

You protect the **CIA triad**:

- **Confidentiality** keeps data secret from unauthorized access.
- **Integrity** guards against unauthorized modification or destruction.
- **Availability** keeps data and systems accessible.

**Non-repudiation** uses evidence such as digital signatures to support a claim about who approved an action. The claim also depends on a trusted binding between the signer and key, key control, and reliable records. **AAA** is the access trio:

| Term | Meaning |
|------|---------|
| **Authentication** | Prove who you are |
| **Authorization** | What you are allowed to do |
| **Accounting** | Record what you did |

**Zero Trust** assumes no implicit trust. It splits into a **control plane** (policy decisions) and a **data plane** (policy enforcement), and verifies every request.

## Change Management

You control change so security and uptime stay intact.

- **Approval process** routes changes through a change board.
- **Impact analysis** assesses what a change could break.
- **Backout plans** restore the prior state if a change fails.
- **Maintenance windows** schedule change for low-impact times.
- **Version control** tracks configuration and code over time.

Unreviewed changes create avoidable availability and security risk.

## Cryptographic Solutions

You protect data with the right cryptographic tool.

| Tool | Provides |
|------|----------|
| **Symmetric encryption (AES)** | Fast confidentiality, one shared key |
| **Asymmetric encryption (RSA, ECC)** | Key exchange, two keys |
| **Hashing (SHA-256)** | Integrity, one-way fingerprint |
| **Digital signature** | Integrity and evidence of control of a signing key. Named identity depends on trusted key binding. |
| **HMAC** | Integrity with a shared key |

**Salting** adds random data to a hash to defeat rainbow tables. **Key stretching** slows brute force. A **TPM** and **HSM** store keys in hardware. Learn the practical side in [how to get hashes of files on Linux](/guides/how-to-get-hashes-of-files-on-linux/).

## Public Key Infrastructure (PKI)

You manage trust with certificates.

- A **Certificate Authority (CA)** issues and signs certificates.
- A **Registration Authority (RA)** verifies identity before issuance.
- A **Certificate Revocation List (CRL)** and **OCSP** report revoked certificates.
- **Key escrow** stores keys for recovery.

| Certificate type | Use |
|------------------|-----|
| **Wildcard** | A common `*.example.com` certificate covers one label, such as `app.example.com`, but not `example.com` or `deep.app.example.com` |
| **SAN** | Multiple specific domains |
| **Root** | Top of the trust chain |
| **Self-signed** | Signed by its own key. Trust depends on explicit verification and installation, regardless of use location. |

## Authentication and Access

You verify identity with multiple factors.

**MFA** combines independent factor types, usually something you **know**, **have**, or **are**. Location and behavior can add signals, but do not automatically count as an independent factor. **SSO** lets one login reach many apps, often with **federation** through SAML or OpenID Connect. Strong, unique passwords remain the baseline, covered in [how to create strong passwords](/articles/how-to-create-strong-passwords/).

## Practice: Protect a Library Export

Use this fictional case throughout the course. Harbor Library exports a member list each Friday. An employee places `members.csv` on a shared laptop. A contractor needs the final count but not names. The laptop is sometimes offline. Do not use real member data.

1. Copy these two lines into a local file named `members.csv`: `id,name` and `101,Example Person`. Compute its SHA-256 digest with `shasum -a 256 members.csv` on macOS, `sha256sum members.csv` on Linux, or `Get-FileHash .\members.csv -Algorithm SHA256` in PowerShell. Change one character and hash again. Record both digests. A different digest detects a change; it does not identify the editor or encrypt the file.
2. Write a control matrix with one preventive, detective, and corrective control. Example: restrict the export folder by role, alert on unexpected reads, and restore a tested clean copy. State each control's category and function. One control might serve multiple functions.
3. Choose what to send the contractor. Send a count-only report through an approved channel. Do not send the named export. Explain why encryption alone would not remove the contractor's unnecessary access.
4. Draft a change record for changing that folder's access rule. Include owner, reason, expected users, approval, test, rollback, and evidence. Test an authorized read and a denied read with synthetic accounts if you have a disposable lab. Otherwise mark the tests unrun.
5. For a signed report, distinguish the file hash from a digital signature. A signature supports integrity and control of the signing key. Attribution to a named person depends on identity proofing, key custody, and trusted records. For a certificate, check name, validity, chain, and revocation status. A `*.example.com` wildcard generally covers `app.example.com`, not `deep.app.example.com`.

Your evidence is two hash results, a three-row control matrix, a change record, and a brief access decision. Pass when you explain why hashing, signing, encryption, and authorization solve different problems without claiming that a hash proves authorship.

## Exam objective expansion: control scope and cryptographic choices

Physical controls include fencing, lighting, guards, access badges, video surveillance, and vestibules that admit one authorized person at a time. Sensors detect conditions such as infrared heat, pressure, microwave motion, or ultrasonic motion. A honeypot or honeynet draws attention to a monitored decoy system. A honeyfile or honeytoken is a decoy data item or credential. Treat an alert as evidence to investigate, not proof of an attacker, because an approved test or misconfiguration also touches a decoy.

Zero Trust separates policy decisions from enforcement. The policy engine evaluates identity, device, resource, and context. A policy administrator turns the decision into an instruction. A policy enforcement point applies the decision on the data path. Adaptive identity responds to changing risk signals. The goal is to reduce implicit trust and limit the scope of access, not to assume every request is malicious.

Choose cryptography by purpose and data layer. Full-disk encryption protects a powered-off device, while file, volume, database, record, and transport encryption protect different boundaries. Symmetric encryption handles bulk data efficiently. Asymmetric keys support key establishment and signatures. A TPM or secure enclave protects keys on a device. An HSM or key-management system supports centrally governed key operations. Key escrow supports recovery but creates a sensitive recovery path that needs authorization and audit.

For certificates, distinguish a self-signed certificate from a publicly trusted one by how the relying party establishes trust, not by whether the server is public or private. Check the subject names, validity period, chain, root of trust, and revocation status. A CSR requests issuance and does not itself prove a certificate is trusted. Use tokenization or masking when reducing exposure is more appropriate than encrypting the original value. These choices supplement the control matrix above. Compare each choice with the exact terms in the [SY0-701 objective list](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf).

**Use the current scope checklist.** The [SY0-701 version 5.0 PDF](https://assets.ctfassets.net/82ripq7fjls2/6TYWUym0Nudqa8nGEnegjG/0f9b974d3b1837fe85ab8e6553f4d623/CompTIA-Security-Plus-SY0-701-Exam-Objectives.pdf) lists the individual exam topics. The older Partner Resources link below opens the general catalog.

Reference: [CompTIA SY0-701 exam objectives](https://partners.comptia.org/docs/default-source/resources/comptia-security-sy0-701-exam-objectives-(4-0).pdf) and [NIST digital identity guidelines](https://pages.nist.gov/800-63-4/).

## Worked checkpoint and score key

The exercise file has an exact answer if you create it with `python3 -c 'from pathlib import Path; Path("members.csv").write_bytes(b"id,name\n101,Example Person\n")'`. Its SHA-256 is `fdb1b48e72ca3af8cc562c6cca3632f7f5abd9152a4f9ee896bd4a3745130d74`. Change `Person` to `Pers0n` without changing any other byte and the digest is `f06ed90fbb846882df38e4502dedf78055ad23f4339d2ce3cd99589a893ef153`. A macOS or Linux hash command prints the digest and filename. PowerShell `Get-FileHash` prints a row with `SHA256`, the digest, and a path. Editor-added line endings or a final blank line change the digest, so inspect the bytes if your answer differs.

| Control | Category | Function | Owner | Test |
|---------|----------|----------|-------|------|
| Folder role rule allows records staff only | Technical | Preventive | Records lead | Staff read succeeds; contractor read denied |
| Export read alert | Technical | Detective | Security analyst | Synthetic unexpected read raises an alert |
| Isolated backup restore | Operational | Corrective | Backup owner | Recovered file matches expected digest |

Example change record: `CHG-04`, owner Records lead, scope export folder, reason contractor receives count only, approval Library IT lead, test staff allowed and contractor denied, rollback restore previous rule, evidence screenshot and timestamp. These are proposed tests, not observed results. Use disposable synthetic accounts `staff-test` and `contractor-test` if you run them. Do not claim a denial passed without a saved response.

Award one point each for distinct digests, correct control categories and functions, least-privilege decision, complete change and rollback record, and honest test state. Pass at 5 of 5. A hash mismatch requires a byte-level recheck before you move on.

## Identify physical barriers and deception controls (objective 1.2)

Bollards limit vehicle access to a protected area. A honeypot is a decoy system or service, a honeynet is a controlled network of decoys, a honeyfile is a monitored decoy document, and a honeytoken is a fake credential or data item designed to reveal misuse. Route alerts from deception controls to an owner and preserve the source record. A decoy does not replace access control or monitoring.

## Distinguish obfuscation and distributed records (objective 1.4)

Steganography hides information inside another file or medium, such as text encoded in an image. Blockchain is a linked ledger structure where changes are difficult to alter without detection under the system's consensus and key assumptions. A distributed ledger is shared across participants and need not use a blockchain. Neither term by itself proves privacy, accuracy, or decentralization.

### Distinguish public and permissioned ledgers

A public or open distributed ledger permits broad participation under its protocol rules. A permissioned ledger restricts participation, validation, or read access to approved identities. Both distribute records across participants, but governance, identity, consensus, and visibility differ. Do not assume every blockchain is publicly readable or open to anonymous validators.

### Plan service interruption for the library change (objective 1.3)

For change `CHG-04`, identify which application reads the export permissions and whether a service restart interrupts active downloads. If a restart is necessary, agree on a downtime window, notify affected users and specify who decides to roll back.

Update the data flow diagram to show where the contractor receives the count. If the sharing rule changed, submit the policy revision for approval. Update the export procedure with the permitted destination and the access checks. Keep the approved versions with the change record.

## Trace a Request Through Zero Trust (1.2)

For staff, authenticate the person and check the role granted by the library. For a backup job, authenticate the workload through its assigned service identity and grant access to the intended backup location. An authorization model determines which claims or roles permit the requested resource. Accounting records the identity, request, decision and outcome.

The policy engine evaluates identity, resource labels and current device or session signals. The policy administrator coordinates the decision with the enforcement point. The enforcement point in the data plane allows, monitors or closes the subject's connection to the resource according to policy. For adaptive identity, a lost compliance signal triggers reevaluation. To reduce threat scope, grant access to the records export alone and avoid broad trust based on the staff network or a previously approved login.

**Gap analysis:** If the requirement says all member exports need a named account, compare the export workflow with the access records. A shared account is a gap. Assign remediation to the records service owner and verify named access events before closing the finding.

## Plan the Test Evidence for a Change (1.3)

The change owner keeps the approved plan, expected outcomes and observed test results. Ask stakeholders which scheduled exports or integrations must pause during the change. A service restart affects that service's connections. An application restart might leave related services running, although dependent tasks could still fail. Run the existing standard operating procedure against a synthetic export before changing permissions. Keep older client versions in the dependency inventory and include them in the maintenance plan when they remain supported.

**Match the test to the version (1.3).** Suppose a later synthetic `CHG-04` test record shows a staff read allowed and a contractor read denied under folder rule version 7. Version 8 changes the rule. Hold approval for version 8 and mark both checks unrun for that candidate. Repeat them with the synthetic accounts and record the rule version, tester, time and result. The version 7 record still describes the earlier candidate. [NIST configuration change guidance](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf)

Use an allow list for the two approved export destinations. Use a deny list for known prohibited destinations when other paths remain legitimate. Test an authorized transfer and one denied transfer with synthetic data. Record which dependencies and user activities need a restart, a pause or an exception.

## Select the Encryption Boundary and Client Trust (1.4)

A partition is a region of a disk. A logical volume is a storage unit which might span several devices. Full-disk, partition and volume encryption protect a locked storage boundary. File encryption travels with the file. Database storage encryption protects its underlying files. Record encryption applies to selected records or fields. Protect network communication separately using an approved transport protocol and key exchange. Choose the supported algorithm and key size together according to the policy and verify both ends before changing configurations.

For a public catalog, select a third-party CA trusted by the intended clients. For managed devices, a private CA requires distributing its root through the approved device configuration. A certificate signing request carries the requested identity and public key for CA review. Retain the private key in its authorized keystore. Test certificate status from a supported client using the certificate revocation list or Online Certificate Status Protocol (OCSP) used by the deployment.

## Check the Library's Trust Boundaries (1.2 to 1.4)

**Implicit trust zone.** A gateway checks staff identity once, then every service behind the gateway accepts the connection without another decision. Those services form an implicit trust zone. Put the records export behind its own enforcement point and require a records role even for staff already using the catalog.

**Legacy dependency.** An older reporting application reads the export during maintenance. Restrict new export jobs before the restart. Confirm the last job finished, then compare the next report with a synthetic reference count. If the count differs, pause delivery and follow the approved backout plan.

**Certificate request.** Have the approved key service generate a key pair and sign the certificate signing request with the private key. Submit the request with the public key and requested names to the CA. Keep the private key inside the service. Check the issued names against the approved catalog names before activation.

**Display and storage.** Masking hides part of a member number on screen. Tokenization replaces the number with a substitute value in the reporting system. Restrict access to the mapping service separately. Neither choice gives a contractor a reason to receive identifiers when a count meets the request.

### Choose sensors for an entrance (1.2)

**Sensor choice.** A pressure mat detects weight at the threshold. A passive infrared sensor detects changes in heat patterns. Microwave and ultrasonic motion sensors detect movement through changes in reflected radio waves and sound waves, respectively. Compare each alert with badge records and video. A delivery cart triggers a pressure mat without identifying the person pushing the cart.

## Next Steps

Continue with [Threats, Vulnerabilities, and Mitigations](/security-plus/threats-vulnerabilities-mitigations/) and [Security Architecture](/security-plus/security-architecture/). Operationalize these concepts in [Security Operations](/security-plus/security-operations/). Return to the [CompTIA Security+ Course](/security-plus-start/) and review [tips for passing CompTIA exams](/articles/tips-and-tricks-for-passing-comptia-exams/).
