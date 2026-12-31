---
title: "ISC2 CISSP: Security Architecture and Engineering"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master Security Architecture and Engineering for the ISC2 CISSP exam. Learn secure design principles, security models, cryptographic solutions, cryptanalytic attacks, and physical security."
genre: ["ISC2 CISSP Course", "Security Architecture", "Security Engineering", "Cryptography", "Physical Security", "ISC2 Certification", "Information Security", "Security Models", "Zero Trust", "Cybersecurity"]
tags: ["ISC2 CISSP", "CISSP", "security architecture", "secure design", "Bell-LaPadula", "Biba", "TPM", "cryptography", "PKI", "cryptanalytic attacks", "physical security", "defense in depth", "zero trust"]
cover: "/img/cover/isc2-cissp-security-architecture-engineering.webp"
coverAlt: "An illustration of a secure data center featuring server racks, security cameras, and digital locks, layered with vibrant colors representing different security measures and technologies."
coverCaption: "Master Security Architecture and Engineering for the CISSP Exam"
---

[Click Here to Return To the ISC2 CISSP Course Page](/cissp-start/)

**Security Architecture and Engineering** is **13%** in the April 2024 CISSP outline and **12.8%** in the April 2027 outline. This module covers how you design systems that stay secure by default, the formal models that prove a design works, and the cryptography that protects data everywhere. *Cryptography questions appear across the whole exam, so build a solid mental model here and the rest of the test gets easier.*

A secure system is engineered, not bolted on. You decide the trust boundaries, the controls, and the failure behavior before the first line of code or the first server rack. This domain rewards understanding why a control exists more than memorizing the control itself.

The opening weight follows the April 2024 outline. For exams from **April 15, 2027**, [ISC2 assigns 12.8% to Domain 3](https://edge.sitecorecloud.io/internationf173-xmc4e73-prodbc0f-9660/media/Project/ISC2/Main/Media/documents/exam-outlines/2027/EXAMS-CISSP-Exam-Outline-English-RB-Revised-1016-ENU-2.pdf). The factory review below includes the 2027 additions.

## Secure Design Principles

**Secure design principles** are the rules you apply to every architecture decision. They keep a system safe even when one control fails.

- **Threat modeling** maps what you are protecting, who wants it, and how they could get it before you build. **STRIDE** and **PASTA** are common methods.
- **Least privilege** gives each user, process, and service only the access it needs to do its job, and nothing more.
- **Defense in depth** stacks independent controls so a single failure does not breach the system. A firewall, network segmentation, host hardening, and encryption all guard the same asset.
- **Secure defaults** ship a system locked down. The user opts in to risk rather than opting out of it.
- **Fail securely** means a crash or error denies access rather than granting it. A failed authentication check defaults to "deny."
- **Zero trust** removes implicit trust based on network location. You verify every request with identity, device posture, and context. The model summary is *never trust, always verify*.
- **Privacy by design** builds data protection into the system from the start, including data minimization and purpose limitation.

The difference between **fail-secure** and **fail-safe** is an exam favorite. *Fail-secure* protects data and denies access on failure. *Fail-safe* protects people and may unlock doors during a fire. You choose based on whether life safety or asset protection comes first.

## Security Models

**Security models** are formal rules that define how a system enforces a security policy. The exam tests whether you know which property each model protects.

| Model | Protects | Core rules |
|-------|----------|-----------|
| **Bell-LaPadula** | Confidentiality | No read up, no write down (the "no read up, no write down" rule) |
| **Biba** | Integrity | No read down, no write up |
| **Clark-Wilson** | Integrity | Enforces well-formed transactions and separation of duties |
| **Brewer-Nash (Chinese Wall)** | Conflict of interest | Access changes dynamically to prevent conflicts |

Remember **Bell-LaPadula** with "no write down" (the *Star Property*) protects secrets from leaking to lower levels. **Biba** flips it: "no write up" stops low-integrity data from corrupting trusted data. The **Star Model** notation (the * property) shows up in both, so read the question to see whether it asks about confidentiality or integrity.

### Check a transfer against two labels

**April 2024 and April 2027, objective 3.2.** A reporting process has a **confidential** sensitivity label and a **low** integrity label. Public ranks below confidential. The process must satisfy both Bell-LaPadula and strict Biba. Assume ordinary access permissions allow each write.

*Where should the process save a draft?* Check the destination against each label separately.

| Destination | Confidentiality check | Integrity check | Decision |
|---|---|---|---|
| Public, low integrity | Write down | Same level | Deny under the Bell-LaPadula star property |
| Confidential, high integrity | Same level | Write up | Deny under strict Biba |
| Confidential, low integrity | Same level | Same level | Allow the draft |

**Retest.** Raising the public destination to confidential resolves the disclosure concern. Raising its integrity label as well would block the write again. Changing a destination label gives the draft no additional assurance.

## Security Capabilities of Information Systems

Hardware and firmware enforce security the operating system alone cannot.

- **Memory protection** separates process address spaces and restricts access. It reduces accidental and unauthorized cross-process reads, but a kernel exploit, privileged process, or implementation flaw might bypass it. **ASLR** and the **NX bit** add separate exploit mitigations.
- **Trusted Platform Module (TPM)** is a hardware chip that stores cryptographic keys, measures boot integrity, and supports full-disk encryption like **BitLocker**.
- **Hardware Security Module (HSM)** is a dedicated appliance for generating, storing, and using keys at scale.
- **Trusted execution environments** run sensitive code in an isolated processor region.

## Select controls for an edge monitoring system

A factory needs local alarms even during a cloud outage. *Keep the safety function independent of the reporting service.*

| Design decision | Why the boundary matters |
|---|---|
| **Design principles (3.1 to 3.3)** | Keep alarm logic small. Separate the person who proposes a threshold from the approver. If identity checks fail, deny remote changes while preserving the approved local safety response. |
| **Platform trust (3.4)** | Use boot measurements to inform device admission. A valid startup measurement leaves runtime behavior and sensor accuracy unverified. |
| **Distributed workloads (3.5)** | Give the embedded collector a write-only telemetry role. Isolate the ingestion API, queue and database. Bound retries so a disconnected site avoids exhausting local storage. |
| **Shared responsibility (3.5)** | For a managed function, identify who patches the runtime and who owns application dependencies, permissions and event validation. Compare those duties with an operator-managed virtual machine. |
| **Facility and lifecycle (3.8 to 3.10)** | Protect wiring and evidence storage separately. Verify local alarms during an approved outage exercise. At retirement, revoke the collector identity and reconcile buffered records. |

## Cryptographic Solutions

You select **cryptographic solutions** based on what you protect and the data state. Cryptography provides confidentiality, integrity, authentication, and non-repudiation.

The **cryptographic lifecycle** governs a key from creation to destruction: generation, distribution, storage, use, rotation, revocation, and destruction. Weak key management defeats strong algorithms.

| Type | How it works | Example algorithms | Best for |
|------|--------------|--------------------|----------|
| **Symmetric** | One shared key encrypts and decrypts | AES, ChaCha20 | Bulk data encryption, speed |
| **Asymmetric** | Public/private key pair | RSA, ECC | Key exchange, digital signatures |
| **Elliptic curve (ECC)** | Asymmetric with smaller keys | ECDSA, ECDH | Mobile and IoT, strong security per bit |
| **Hashing** | Fixed-length cryptographic digest | SHA-256, SHA-3 | Integrity checks and signature inputs. Password storage needs a purpose-built password KDF such as Argon2id, scrypt, or PBKDF2. |

**Symmetric** encryption protects bulk traffic after both parties establish keys. Public-key cryptography helps authenticate peers and establish a shared secret. Modern TLS commonly uses ephemeral (EC)DHE key agreement to derive session keys, then symmetric authenticated encryption protects application data. Certificate validation links the server key to the intended identity.

**Quantum** computing threatens current asymmetric algorithms. *Post-quantum cryptography* like the NIST-selected **ML-KEM** (Kyber) resists quantum attacks, so plan migration now for long-lived secrets.

**Public Key Infrastructure (PKI)** ties a public key to a verified identity using **digital certificates** signed by a **Certificate Authority (CA)**.

```bash
# Generate a private key and a certificate signing request with OpenSSL
openssl req -newkey rsa:4096 -keyout private.key -out request.csr

# Inspect a certificate to verify issuer, subject, and validity dates
openssl x509 -in certificate.crt -text -noout
```

A relying party trusts a certificate by following the **chain of trust** up to a trusted **root CA**. Revoked certificates appear in a **Certificate Revocation List (CRL)** or are checked in real time with **OCSP**.

### Match a method to a requirement (3.6)

A factory distributes signed firmware to remote controllers. The controller checks the **digital signature** with the approved public verification key and confirms the update targets the correct device model. A valid signature supports integrity and origin. For confidentiality, protect the firmware separately. Record the signing key’s owner, rotation schedule and replacement plan.

**Quantum key distribution (QKD)** uses a quantum channel and an authenticated classical channel to establish shared key material. **Post-quantum cryptography** uses algorithms on conventional computers. *A request for firmware authenticity calls for signature verification. Key distribution alone leaves the update’s origin unverified.*

## Cryptanalytic Attacks

**Cryptanalytic attacks** try to break encryption or the systems around it. The exam tests recognition of each by its description.

| Attack | Method |
|--------|--------|
| **Brute force** | Try every possible key until one works |
| **Ciphertext only** | Attacker has only encrypted data and looks for patterns |
| **Known plaintext** | Attacker has matching plaintext and ciphertext pairs |
| **Chosen plaintext** | Attacker encrypts chosen data to study the output |
| **Side-channel** | Measure power, timing, or emissions to recover keys |
| **Fault injection** | Induce hardware errors to expose secrets |
| **Timing** | Measure how long operations take to infer key bits |
| **Man-in-the-middle (MITM)** | Intercept and relay traffic between two parties |
| **Pass the hash** | Reuse a captured password hash without cracking it |
| **Ransomware** | Malware and extortion threat, not a cryptanalytic attack |

Defenses include strong key lengths against **brute force**, constant-time operations against **timing** attacks, certificate pinning against **MITM**, and offline backups against **ransomware**.

## Site and Facility Security

You apply security principles to physical design because an attacker with physical access often wins.

- **Wiring closets** and **server rooms** need locked doors, access logging, and limited entry.
- **Media storage** facilities control temperature, humidity, and access to backup tapes and drives.
- **Fire prevention** uses detection, suppression, and the right agent. Server rooms use clean-agent or gas suppression rather than water to protect equipment.
- **Fire protection** uses detection and suppression selected for the room, equipment, local code, and approved facility design. Server rooms might use clean-agent or gas systems, pre-action sprinklers, water-based systems, or a designed combination.
- **Power redundancy** uses UPS systems for short outages and generators for long ones.
- **HVAC** keeps equipment within safe operating ranges.

**Crime Prevention Through Environmental Design (CPTED)** uses layout, lighting, and natural surveillance to deter intruders before they reach a door.

### Separate work areas from hazards (3.8 and 3.9)

In a **site survey**, trace the path from the loading dock to the equipment room. Keep deliveries outside restricted work areas and separate visitor routes from evidence storage. Compare flood exposure with human-caused hazards such as construction near buried utility lines. *If both utility feeds run through one trench, one excavation threatens both.*

## Information System Lifecycle

You manage systems from cradle to grave so security stays current.

1. **Requirements analysis** defines security needs alongside business needs.
2. **Design and development** build controls in from the start.
3. **Testing and acquisition** validate the controls work.
4. **Operations and maintenance** patch, monitor, and reassess.
5. **Disposal** sanitizes media and decommissions hardware securely.

Secure disposal closes the loop with [Asset Security](/cissp/asset-security/), where data remanence and destruction are covered in depth.

## Compare isolation boundaries and cloud responsibility (3.5)

A virtual machine runs a guest operating system with a hypervisor boundary. A container shares the host kernel and isolates processes and resources with operating-system mechanisms. Containers usually start faster and use fewer resources, while a VM provides a separate guest kernel. Neither boundary replaces least privilege and patching.

In IaaS, the provider manages the underlying cloud facility and hardware, while the customer manages guest systems and configured workloads. In PaaS, the provider also manages more of the runtime platform. In SaaS, the provider operates the application, while the customer still manages identities, data, configuration, and client access. Verify the service-specific responsibility matrix.

### Trace a reading across systems (3.5)

A maintenance **client** displays temperatures from an industrial control system (ICS). Keep the display read-only. The **server** checks each operator’s site assignment, and the **database** limits the reporting account to approved views. Give each Internet of Things (IoT) sensor a separate identity so a retired sensor loses access without interrupting the others.

*What happens if the reporting server loses contact with a sensor?* Show the **last update time** and mark stale readings. A frozen display showing a normal temperature gives the operator false reassurance.

## Verify the security capability you depend on (3.7)

**Objective guide.** The platform checks below address objectives **3.3 and 3.4**. For **3.7**, distinguish an identity incident from a failure of encryption. If monitoring flags unusual Kerberos ticket use, compare the account, device and service records with approved activity. Preserve the logs and escalate unexplained use through incident response.

A design claim needs an observable capability and an acceptance check. For protected startup, inventory the platform's TPM or firmware trust anchor, approved boot measurements, Secure Boot policy, and attestation verifier. For process isolation, check that memory protection, privilege boundaries, and virtualization settings match the workload's requirements. For key custody, confirm the HSM or enclave keeps the private key inside its approved boundary and that only the named service identity can request signing. Capture a successful authorized use, a rejected unauthorized request, and the relevant audit event. A device name or enabled setting alone does not prove the control is operating.

### Recognize cryptographic design and implementation risks (3.7)

| Exam term | Defensive design review |
|---|---|
| Frequency analysis | Treat a historical cipher with recurring output patterns as unsuitable for protecting modern application data. Record legacy dependencies and migrate sensitive records through an approved encryption library. |
| Chosen-ciphertext resistance | Check that the selected encryption scheme and library handle untrusted encrypted inputs according to their documented security requirements. Use authenticated encryption and validate supported error handling with the library's approved interface. |
| Implementation attacks | An approved algorithm still relies on correct software, hardware and configuration. Verify library version, secure defaults, key custody and update ownership. Use ordinary interoperability checks and established implementation assurance for deployed components. |

For unusual Kerberos activity, compare the account, device, destination service and ticket audit events with the expected role and maintenance records. Verify that remediation and any required credential changes reach the affected identity systems.

### Match fire suppression to the approved facility design

Server rooms do not have one universally correct suppression method. Clean agents and other gas systems, pre-action sprinklers, and water-based systems each have design limits. Follow local code, fire authority requirements, equipment compatibility, and the facility's approved engineering plan. Do not disable an installed sprinkler or assume a clean agent excludes water suppression.

## Review the design of a monitoring service (3.1, 3.4, 3.5 and 3.8 through 3.10)

Keep the collector small. Separate approval of alarm thresholds from deployment rights. A secure access service edge (SASE) design combines networking and security functions for distributed users. Keep local safety alarms independent of the remote access service.

- **Compute boundaries.** A trusted platform module might use a discrete chip or firmware. Check the implementation against the hardware assurance requirement. Give each microservice a distinct identity and each serverless function only the event sources and actions required. On a shared high-performance computing cluster, isolate job data and clear temporary storage between tenants.
- **Facility boundaries.** Restrict intermediate distribution facilities and evidence storage to separately authorized roles. Trace redundant power and cooling feeds to their sources. Two feeds sharing one flood-prone utility room still have a common failure point.
- **Acceptance.** Verification checks the integrated system against its specified alarm delay. Validation asks whether operators receive enough warning to respond safely. Obtain operator acceptance before deployment and assign an owner for maintenance.

### Test integration before handover (3.10)

A temperature sensor sends readings in Celsius. The alarm service expects Fahrenheit. Both components pass their own tests. An **integration test** sends a known reading across the interface and checks the value shown to the operator. For example, 40 °C should display as 104 °F.

*If the display reads 40 °F, stop the transition.* Agree on units at the interface, correct the conversion and repeat the **acceptance check** with the operators before handover.

## Review a factory upgrade for April 2027 (3.1 and 3.5)

The factory plans to replace its reporting service. Use a **well-architected framework** to review security, reliability and operating cost together. A cheaper design depends on a single cloud connection. Reject the design if losing the link also silences local alarms.

| Requirement | Evidence to request |
|---|---|
| **Separation of duties** | One engineer proposes a change and a different person approves the proposal. |
| **Rotation of duties** | Qualified reviewers alternate on a schedule. Check who reviewed each period. |
| **Two-person integrity** | Two authorized people must participate together in a protected action. Alternating single reviewers across shifts leaves each person acting alone. |
| **Privacy-enhancing technology** | Replace operator names in analytics with pseudonyms. Restrict access to the identity mapping because the records remain linkable. |

**Operational technology (OT)** monitors or controls physical processes. An autonomous controller makes decisions without waiting for an operator. Define its permitted actions, safe response to stale readings and conditions for human intervention. If the reporting service runs on a **function as a service (FaaS)** platform, keep the local safety decision independent of the cloud function.

**Supply chain risk** extends to the replacement controller. Confirm the supplier, approved software release, update owner and support period before acceptance. For a proposed **quantum computing** service, classify the job inputs and results. Determine where the provider stores each copy and who has access before approving any production data.

### Check the approval record after handover (3.6, 3.9 and 3.10)

A firmware publisher distributes a public verification key through a certificate. Verify the trusted issuer, intended signer and permitted key use. Restrict signing rights to the release service. For a disputed release, retain the signed artifact, approval record and evidence of key custody. A valid signature alone leaves the approver’s authority unresolved.

For a wiring change, the **intermediate distribution frame (IDF)** connects local cabling to the building backbone. Compare the technician’s approved work area with the closet entry log. Permission to service the IDF leaves access to the evidence room outside the work order.

**Continuous security review** repeats the acceptance checks as dependencies change. After a supplier update, compare the deployed version and access grants with the approved record. Repeat the temperature conversion check and assign any discrepancy to an owner before accepting the change.

### Additional risk labels in the April 2027 outline (3.7)

The outline adds **zero-day attacks** and **artificial intelligence threats**. The AI examples include adversarial AI, model poisoning and deepfakes. An unexpected prediction, an unauthorized change to training data and a fabricated approval recording raise different questions about reliability, data integrity and identity. None alone establishes a failure of encryption.

### Decide what a security alert establishes (3.7)

- **Adversary-in-the-middle (MITM).** A client reports a certificate name mismatch after a migration. Stop the connection and verify the approved service name and presented certificate with the service owner. A mismatch leaves the cause open. [TLS service identity requirements](https://www.rfc-editor.org/rfc/rfc9525#section-6.6)
- **Pass-the-hash alert.** An administrator's account appears on an unfamiliar workstation. Compare the source device, sign-in time and destination service with the approved support record. Preserve unexplained events for incident response. An unfamiliar sign-in alone falls short of proving credential misuse. [Microsoft identity alert investigation](https://learn.microsoft.com/defender-for-identity/investigate-security-alerts)
- **Ransomware readiness.** The backup job succeeded. Before marking recovery ready, restore an offline copy in a clean environment and compare the restored records with the expected inventory. Record which critical services the exercise restored. [CISA ransomware guide](https://www.cisa.gov/stopransomware/ransomware-guide)
- **Zero-day alert.** A supplier reports attacks involving a previously unknown flaw. Check which installed releases the notice covers. If a fix is pending, assign an owner to review the supplier's temporary safeguards and verify the permanent update when available. [NIST enterprise patch management](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-40r4.pdf)
- **AI threats.** Pause automated decisions when unexpected results affect safety. Compare training changes with the approved dataset history before attributing a cause. Verify a recorded payment request through a known contact before approval. [NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) and [FTC voice cloning guidance](https://consumer.ftc.gov/consumer-alerts/2023/03/scammers-use-ai-enhance-their-family-emergency-schemes)

## Check independence in the continuity approval roster (3.1) {#check-independence-in-continuity-roster}

The [grant-intake continuity exercise](/cissp-start/#grant-intake-continuity-exercise) requires two distinct authorized reviewers to approve the same submission revision before issuing a final decision. The roster rotates trained reviewers across shifts. At 09:43 UTC, the approval record lists two role names, both backed by the same individual following a staffing reassignment.

**Decision.** Hold the final decision. The roster supports rotation of duties. The approval record still has only one independent reviewer. Assign a second authorized person and verify that the two identities approved the same submission revision under the current roles. The April 2027 outline explicitly lists both rotation of duties and two-person integrity under objective 3.1.

## Next Steps

With secure design and cryptography mastered, continue to [Communication and Network Security](/cissp/communication-and-network-security/) to apply these principles to networks, then [Identity and Access Management](/cissp/identity-and-access-management/) to control who reaches your systems. Ground this domain in [Security and Risk Management](/cissp/security-and-risk-management/) and return to the [ISC2 CISSP Course](/cissp-start/). Review [tips for passing certification exams](/articles/tips-and-tricks-for-passing-comptia-exams/) before test day.
