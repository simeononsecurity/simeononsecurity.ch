---
title: "CompTIA SecurityX (CAS-005): Security Engineering"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecurityX engineering, IAM, endpoint hardening, and automation. Verify which authorization policy is active on each claims worker."
genre: ["CompTIA SecurityX Course", "Security Engineering", "Cryptography", "Hardware Security", "Endpoint Security", "OT Security", "Automation", "CASP+", "Enterprise Security", "Cybersecurity"]
tags: ["CompTIA SecurityX", "CASP+", "CAS-005", "security engineering", "IAM", "SAML", "Kerberos", "PAM", "EDR", "XDR", "SELinux", "TPM", "HSM", "Secure Boot", "measured boot", "OT", "ICS", "SCADA", "embedded systems", "post-quantum cryptography", "ML-KEM", "homomorphic encryption", "forward secrecy", "PBKDF2", "SOAR", "SCAP", "OVAL", "XCCDF", "tokenization", "code signing"]
cover: "/img/cover/comptia-securityx-cas-005-security-engineering.webp"
coverAlt: "A digital illustration showing interconnected servers and endpoints in a futuristic security environment, with glowing circuits and cryptographic elements against a dark background."
coverCaption: "Master Security Engineering for the CAS-005 Exam"
---

[Click Here to Return To the CompTIA SecurityX Course Page](/casp-plus-start/)

**Security Engineering** is **31%** of the **CompTIA SecurityX (CAS-005)** exam — the single heaviest domain. This module covers how you implement, configure, and troubleshoot the controls an architect designed. *Build deep hands-on familiarity with cryptography, hardware roots of trust, and IAM troubleshooting, because this domain rewards depth over breadth.*

Engineering is where designs meet reality. You configure identity systems, harden endpoints, root trust in hardware, secure industrial systems, automate at scale, and match the right cryptographic primitive to each job. Expect performance-based questions here — CompTIA will ask you to read output, diagnose failures, and recommend fixes.

## Troubleshooting IAM Components

You diagnose identity failures across a wide variety of protocols. Understanding the common failure mode for each is more useful on the exam than memorizing every field.

| Component | Role | Most common failure |
|-----------|------|---------------------|
| **SAML 2.0** | Web SSO via signed XML assertions | Clock skew between IdP and SP; misconfigured ACS URL |
| **OpenID Connect** | OAuth-based authentication layer | Invalid redirect URI; mismatched nonce |
| **OAuth 2.0** | Delegated authorization | Scope misconfiguration; token leakage via referrer head |
| **MFA / TOTP** | Second factor using time-based codes | Clock drift beyond the leeway window |
| **Kerberos** | Ticket-based authentication on Windows/AD | Clock skew over 5 minutes breaks TGT requests |
| **PAM** | Privileged access management and credential vaulting | Vault misconfiguration; broken session brokering |
| **802.1X** | Port-based network access control | RADIUS certificate mismatch; supplicant configuration error |
| **LDAP / AD** | Directory services | Replication failure; improper ACLs on OUs |

*Kerberos and SAML both break when system clocks drift. On the exam, when MFA or SSO is failing, check time synchronization before anything else.*

**Diagnose by scope (3.1).** A single application rejects assertions after a certificate rollover while other applications still accept sign-ins. Compare the signing certificate with the service provider's trusted metadata and check the intended audience. For time errors across several services, compare clocks against the configured tolerance. The five-minute example depends on policy.

### Trace a failed service sign-in (3.1)

A reporting job fails after a key rotation. The operator still signs in successfully. Identify the **subject** in each log entry. The human user starts the job, a process runs on a registered device and a service identity requests the report. Each faces a separate access decision.

1. Check the credential version and expiry recorded for the service. Compare the rotation time with the last successful job. Keep secret values out of the ticket.
2. Check the **trust policy** for permission to assume the cloud role. Then check the role’s permissions and resource policy for the requested operation.
3. If only interactive access fails, review user-to-device binding, geographic location, time restrictions and device posture in the conditional access log.

After a planned rotation, verify all intended consumers have moved to the replacement. Revoke the retired credential and schedule deletion under the retention policy. For suspected exposure, follow the incident plan for immediate revocation.

### Privileged Access Management in Depth

**PAM** platforms protect administrative accounts through:

- **Credential vaulting** — stores privileged passwords and rotates them automatically.
- **Just-in-time (JIT) access** — grants elevated rights only for the duration of an approved task, then revokes them.
- **Session recording** — captures full privileged sessions for audit and forensic review.
- **Dual control** — requires a second approver before releasing a high-value credential.

PAM is the architectural answer when the threat model includes insider threat and credential theft.

## Endpoint and Server Security

You harden the hosts where attackers land after initial access.

| Control | What it does | Stops |
|---------|-------------|-------|
| **EDR** | Records endpoint telemetry; responds to threats autonomously or with analyst guidance | Post-exploitation activity |
| **XDR** | Extends EDR across endpoints, network, cloud, and email into one correlated view | Cross-vector attacks |
| **MDR** | Managed EDR/XDR operated by a third party on your behalf | Gap when internal SOC capacity is limited |
| **Application control** | Restricts execution according to approved policy | Unapproved binaries, subject to policy gaps and misuse of approved tools |
| **HIPS/HIDS** | Monitors host activity for attack signatures or anomalies | Known exploit patterns |
| **MDM** | Enforces policy on mobile devices: encryption, PIN, remote wipe | Lost or stolen device data exposure |
| **SELinux** | Applies mandatory access control labels on Linux | Process breakout, privilege escalation |

*EDR, XDR, and MDR are frequently tested as a progression. EDR is the tool. XDR extends visibility. MDR is EDR operated by a service provider.*

**MDR describes a service (3.2).** A provider might monitor endpoint, identity and cloud events together. Ask which sources the provider receives, which actions require approval and who responds after hours. Check an example investigation against the contracted response time.

### Limit a support technician’s privileges (3.2)

A technician needs one approved printer installer and regularly opens customer links. Use **endpoint privilege management** to elevate only the approved installer for the maintenance window. Use **browser isolation** to run untrusted web content away from the workstation. Apply separate download restrictions and anti-malware checks to files crossing back.

Compare the host-based firewall policy with the configuration management baseline. Confirm the installer runs with the intended rights, the browser keeps standard privileges and both decisions reach the event log. An intrusion detection alert records a finding. Verify the prevention action separately.

### Linux Host Hardening

On Linux, you apply defense-in-depth at the kernel and process level:

- **SELinux** enforces MAC policies so a compromised nginx process cannot read `/etc/shadow`.
- **AppArmor** provides a simpler MAC alternative using path-based profiles.
- **seccomp** restricts which system calls a process may make, shrinking the kernel attack surface.
- **auditd** logs security-relevant events to a tamper-resistant log stream.

## Threat-Actor TTPs

You identify attacker behavior by mapping it to MITRE ATT&CK, the framework covered in [Governance, Risk, and Compliance](/casp-plus/governance-risk-compliance/).

| TTP Category | What attackers do | Key indicators |
|-------------|------------------|---------------|
| **Initial access** | Phishing, exploit public-facing app, valid accounts | Unusual login times, new source IPs |
| **Execution** | PowerShell, cmd, scripting engines, WMI | Encoded commands, unusual parent processes |
| **Persistence** | Scheduled tasks, registry run keys, new services | Unexpected scheduled tasks, new admin accounts |
| **Privilege escalation** | Token manipulation, UAC bypass, sudo abuse | Processes running in unexpected security contexts |
| **Credential dumping** | LSASS memory dump, SAM database, DCSync | Mimikatz signatures, unusual LSASS access |
| **Lateral movement** | Pass-the-hash, PsExec, RDP, SMB shares | Unusual inter-host connections, SMB traffic |
| **Defense evasion** | Log clearing, timestomping, process injection | Missing log entries, process hollow detection |
| **Exfiltration** | DNS tunneling, HTTPS to unusual destinations | Large outbound transfers, long DNS queries |

*Credential dumping and lateral movement are the two TTPs most central to ransomware and APT intrusions. Know how to detect them in SIEM data.*

## Network Infrastructure Security

You troubleshoot and harden the protocols that keep traffic authentic and confidential.

| Technology | Protects | Troubleshooting tip |
|-----------|----------|---------------------|
| **DNSSEC** | DNS data origin authentication and integrity | Ask a trusted validating resolver over a protected path and check its validation result |
| **SPF** | Authorizes sending IPs for a domain | Too many DNS lookups (>10) cause permerror |
| **DKIM** | Signs email messages cryptographically | Key rotation must sync with DNS TTL |
| **DMARC** | Instructs receivers on SPF/DKIM failures | Start with `p=none` to observe, then enforce |
| **TLS 1.3** | Traffic confidentiality and integrity | Watch for weak cipher suites and expired certificates |
| **HSTS** | Forces HTTPS; prevents downgrade | Preload list requires minimum 1-year max-age |

**Interpret the checks (3.3).** `dig +dnssec` requests DNSSEC records. Their presence leaves validation unproven. For SPF, count evaluated DNS-dependent mechanisms and modifiers across the policy, including evaluated `include` and `redirect` terms. Exceeding ten of those terms returns `permerror`. [BIND DNSSEC guide](https://bind9.readthedocs.io/en/stable/dnssec-guide.html) and [SPF evaluation limits](https://www.rfc-editor.org/rfc/rfc7208#section-4.6.4)

```bash
# Check a domain's email authentication records during troubleshooting
dig +short TXT example.com | grep "v=spf"
dig +short TXT _dmarc.example.com
dig +short TXT selector1._domainkey.example.com
```

**Read DNS and email results separately (3.3).** Asking for DNSSEC records alone leaves validation unproven. Check the result from a trusted validating resolver over a protected path. For email, an SPF pass for a mail provider's unrelated domain leaves the visible sender unverified. DMARC passes when at least one successful SPF or DKIM identity aligns with the visible From domain.

**Compare two resolver records (3.3).** A lab DNS response contains signature records. The record lacks a validation outcome. A report from the approved validating resolver marks the same answer set as authenticated. Use the second record as evidence of validation after checking its source, protected transport and query time. Preserve both records and investigate if the two reports concern different names, answer sets or time windows.

### Narrow a network fault after a change (3.3)

A branch loses access to a service after a network update. Compare a working branch with the affected branch at the same time. Look for **configuration drift** between the approved change and the deployed settings.

| Observation | Evidence to compare |
|---|---|
| Several devices on one switch lose access to their gateway | Port state, assigned VLAN and recent switching changes |
| The gateway responds but a remote subnet fails | Forward and return routes, expected route origin, VPN tunnel status and access control list (ACL) counters |
| Only the encrypted session fails | The TLS alert, supported protocol and cipher overlap, certificate name, trust chain and validity dates |
| A service slows during a traffic surge | Link utilization, session limits and worker queues. Resource exhaustion alone gives no proof of a distributed denial of service (DDoS). |

For an unexpected IPS block, compare the rule revision with a known legitimate transaction. For a missed IDS alert, confirm sensor placement, traffic visibility and rule coverage before changing thresholds. A sensor outside the path leaves a **visibility gap**.

For a cipher mismatch, compare the approved suites on both peers. If no approved suite overlaps, update the incompatible endpoint. For secure email, a valid domain signature leaves the individual sender’s S/MIME certificate status unresolved.

If a secondary DNS server alone returns old records, compare zone serial numbers and authorized zone transfer logs. Check for an approved policy response or stale data before concluding DNS poisoning.

### Network Attack Techniques

You recognize attacks against infrastructure protocols:

- **BGP hijacking** redirects internet traffic by announcing more specific prefixes. Mitigation: RPKI route origin validation.
- **ARP poisoning** poisons the Layer 2 cache to intercept traffic on a local segment. Mitigation: dynamic ARP inspection on switches.
- **DNS spoofing** injects false DNS records. Mitigation: DNSSEC validation.
- **SSL stripping** downgrades HTTPS to HTTP. Mitigation: HSTS with preloading.

## Hardware Security Technologies

You root trust in hardware because software-only attestation can be subverted by software.

| Technology | Role | Key detail |
|-----------|------|------------|
| **TPM 2.0** | Protects keys and records boot measurements | Extraction resistance depends on hardware design and attack conditions. It is not an absolute guarantee. |
| **HSM** | Hardware appliance or service for protected cryptographic operations | Some products hold FIPS 140-2 or 140-3 validation. Verify the specific model and certificate. |
| **vTPM** | Software-emulated TPM for virtual machines | Provides measured boot in virtualized environments |
| **Secure Boot** | Firmware validates approved boot-component signatures before executing | Reduces some bootkit paths when configured and maintained correctly |
| **Measured Boot** | Records each boot stage hash into TPM PCR registers | Enables remote attestation of boot integrity |
| **Self-encrypting drive (SED)** | Encrypts data at drive firmware level using AES | Decrypt key protected by authentication credential |

*PCRs record measurements. A key sealed to selected PCR values is released only when the configured policy matches. The selected measurements and recovery policy determine what a boot change triggers. Verify the actual BitLocker protector configuration instead of assuming every boot change blocks access.*

### Hardware Root of Trust

The chain of trust starts at hardware and extends to firmware, bootloader, OS, and application:

1. Firmware (UEFI) verifies the bootloader signature (Secure Boot).
2. Bootloader measures itself and components into TPM PCR registers (Measured Boot).
3. The platform records selected boot measurements. An OS or verifier compares them with an approved reference when configured to do so.
4. Remote attestation gives a verifier signed measurements to evaluate against policy. It does not prove an uncompromised device by itself.

A broken link at any stage breaks the chain. This is why a compromised BIOS is so catastrophic.

### Investigate a tamper alert (3.4)

A cabinet sensor reports an opening outside the maintenance window. **Shimming** involves placing an intermediary between components. Compare the equipment inventory and seal records with authorized maintenance work. Preserve the alert and refer unexplained changes to the hardware team. A firmware measurement alone leaves peripheral changes unresolved.

A security coprocessor handles selected security operations separately from the main processor. CPU security extensions also support protected memory regions. For virtual hardware, include the hypervisor and virtual device state in the trust assessment. For storage, distinguish host-based encryption in the operating system from drive-managed encryption. Verify lock status and recovery custody before returning equipment to service.

## Specialized and Legacy Systems

You secure systems that cannot run conventional endpoint agents.

### OT, SCADA, and ICS Security

Operational technology controls physical processes in manufacturing, utilities, and transportation. These systems were designed for availability and determinism, not security.

| OT Component | Role | Security challenge |
|-------------|------|-------------------|
| **PLC** | Executes control logic for machinery | No authentication; proprietary protocols |
| **HMI** | Operator interface to SCADA | Often Windows XP-era, unpatched |
| **Historian** | Logs process data | Bridges OT and IT networks |
| **RTU** | Remote terminal unit in field devices | Low bandwidth, no encryption |

The **Purdue Model** (ICS reference architecture) organizes OT into five levels: field devices, control, supervisory, manufacturing operations, and enterprise IT. You enforce network segmentation between levels and monitor passively with OT-aware sensors. For a critical look at fundamental weaknesses in this space, read [why OT/ICS/PLC cybersecurity is fundamentally broken](/articles/ot-ics-plc-cybersecurity-fundamentally-broken/).

**Verify device capabilities (3.5).** The table describes possible legacy constraints. Check the model, firmware, configured protocol and vendor support record before assuming a controller lacks authentication or a remote unit sends cleartext. Ask operations to approve any restriction affecting process visibility or safety.

### IoT and Embedded Systems

Treat the limitations below as risks to verify for each model. Check who has permission to install updates and whether the device supports disabling unused network interfaces. [NISTIR 8259A](https://nvlpubs.nist.gov/nistpubs/ir/2020/NIST.IR.8259A.pdf) lists both capabilities.

- **IoT devices** vary in default configuration, update support and endpoint telemetry. Verify each model, restrict its permitted network paths and monitor traffic from its segment.
- **SoC and embedded systems** have constrained resources. Secure the network perimeter around them and apply firmware signing.

**Separate telemetry from device-state evidence (3.5).** A room sensor sends readings every minute, but its last configuration report predates a scheduled update. Record the readings as current telemetry and the configuration as unverified. Ask for a dated post-update device report and compare its installed revision with the approved revision. Check endpoint detection coverage separately. [NIST IoT cybersecurity state awareness catalog](https://pages.nist.gov/IoT-Device-Cybersecurity-Requirement-Catalogs/technical/state/)

### Assess a wireless sensor fleet (3.5)

A hospital receives temperature readings over a radio frequency (RF) link from obsolete sensors. A missing reading and a safe temperature require different responses. Monitor the age of each reading, radio quality and gateway availability. Require a local alarm and an approved manual check during a loss of visibility.

Aggregate readings by room for trend analysis and limit access to device-level history if room assignments reveal patient information. For an unsupported sensor, document the compensating controls, replacement owner and date. A financial branch or defense facility also needs a review of applicable recordkeeping or radio restrictions before adopting the same design.

## Automation to Secure the Enterprise

Manual processes cannot scale. You automate repeatable security tasks.

| Tool / Framework | Use case |
|-----------------|---------|
| **PowerShell** | Windows automation, AD management, incident response scripts |
| **Bash / Python** | Log analysis, API calls, orchestration |
| **IaC (Terraform, Ansible)** | Version-controlled, repeatable infrastructure deployments |
| **SOAR** | Orchestrates playbooks; reduces analyst time per alert |
| **SCAP** | Framework for expressing security configurations and compliance checks |
| **OVAL** | Machine-readable vulnerability and configuration definitions |
| **XCCDF** | Checklist format for expressing security guidance |

For a hands-on introduction to infrastructure automation, see [Ansible for Beginners](/articles/ansible-for-beginners/).

### SOAR in the Security Operations Workflow

**SOAR** platforms automate the first response to common alert types — phishing, brute force, malware — by running predefined playbooks: isolate the endpoint, reset the credential, capture forensic data, and create a ticket. An analyst reviews the output rather than performing each step manually. The result is faster containment and consistent evidence collection.

**Set an exception path (3.6).** Automatic isolation of an engineering workstation might interrupt plant supervision. Require the playbook to check asset class, hand unknown assets to the duty analyst and record the reason. Replay a synthetic duplicate alert and confirm one response ticket with no duplicate action.

### Reconcile scheduled and event-driven patching (3.6)

A signed webhook announces a package update. A nightly **cron** job checks for missed notices. Both routes use the same asset and update identifiers so a retry reuses the existing work item. Verify the source, validate the JSON event against its schema and compare the affected product and version with inventory.

- **Playbook.** Use the vulnerability identifier (CVE), severity score (CVSS), service impact and maintenance policy to select an approval path.
- **Runbook.** Validate the YAML deployment settings, stage a patched container image and check service health. If the compliance tool requires an XML checklist, validate the exported checklist against its own schema. Use a scoped cloud software development kit (SDK) to record the deployment result.
- **Verification.** Recheck the deployed image and compare the follow-up scan report with the initial finding. On a health failure, halt rollout and restore the approved version under the recovery plan.

If generative AI drafts code or documentation, exclude secrets and require human review. Test malformed events and duplicate notices in isolation before enabling automated patching.

## Advanced Cryptography

### Core Concepts

| Concept | What it does | Exam shorthand |
|---------|-------------|----------------|
| **Symmetric** | One key for encryption and decryption; fast for bulk data | AES-256, ChaCha20 |
| **Asymmetric** | Key pair; solves key distribution and digital signatures | RSA, ECDSA, Ed25519 |
| **Hashing** | One-way; produces a fixed-length digest for integrity | SHA-256, SHA-3 |
| **HMAC** | Keyed hash; adds authentication to a message digest | Used in TLS, API auth |
| **Forward secrecy** | Ephemeral keys so a stolen long-term key cannot decrypt past sessions | ECDHE in TLS 1.3 |
| **Key stretching** | Iterative hashing to slow brute force on passwords | PBKDF2, bcrypt, Argon2 |
| **Homomorphic encryption** | Compute on encrypted data without decrypting | Privacy-preserving analytics |

**Compare two protection goals (3.7).** Authenticated encryption with associated data (AEAD) protects the message contents and detects changes to associated fields such as a visible record identifier. Mutual authentication lets both peers verify one another. Check the authenticated sender’s business permissions separately.

Measure throughput, latency and power use on the intended hardware with the approved protection settings. Check whether hardware acceleration reduces processing costs for the selected operations. For a constrained sensor, compare approved lightweight cryptography options against the same confidentiality and integrity requirements.

### Post-Quantum Cryptography

Quantum computers running Shor's algorithm can break RSA, ECC, and Diffie-Hellman. NIST finalized the first post-quantum standards in 2024:

| Algorithm | Type | Replaces |
|-----------|------|---------|
| **ML-KEM** (CRYSTALS-Kyber) | Key encapsulation / key exchange | ECDH, RSA key exchange |
| **ML-DSA** (CRYSTALS-Dilithium) | Digital signatures | ECDSA, RSA signatures |
| **SLH-DSA** (SPHINCS+) | Hash-based signatures; no lattice dependency | ECDSA (conservative backup) |

*The CAS-005 exam tests awareness of post-quantum migration, not implementation details. Know that ML-KEM and ML-DSA are the primary NIST PQC standards and that "harvest now, decrypt later" is the threat that makes migration urgent.*

### Cryptographic Use Cases

| Use case | Best approach | Why |
|---------|--------------|-----|
| **Bulk data encryption** | AES-256-GCM | Fast, authenticated encryption |
| **Key transport** | RSA-OAEP or ML-KEM | Asymmetric; keeps the key secret |
| **Digital signatures** | ECDSA or ML-DSA | Non-repudiation and integrity |
| **Password storage** | Argon2id | Memory-hard; resists GPU cracking |
| **Sensitive data in database** | Tokenization | Replaces a sensitive value with a surrogate. Check who holds any lookup or reversal capability. |
| **Software distribution** | Code signing (Authenticode, GPG) | Checks integrity and the signing key. Validate signer identity and key control separately. |
| **Long-term data confidentiality** | Post-quantum hybrid | Combine classical + PQC during migration period |

The **tokenization** row describes a randomly assigned lookup token. A payment processor might instead derive a token from the card number using a cryptographic function. For a reversible design, identify who controls the lookup table or the key needed to recover the number. [PCI SSC Tokenization Product Security Guidelines](https://www.pcisecuritystandards.org/documents/Tokenization_Product_Security_Guidelines.pdf)

**Distinguish key establishment from signing (3.7 and 3.8).** A key encapsulation mechanism establishes a shared secret for use by a protocol. The sender does not supply an arbitrary file key for ML-KEM to transport. For a signed firmware update, verify the approved signing identity, artifact integrity and permitted version before installation. Signing alone leaves the package contents visible.

### Choose protection for a medical record (3.8)

| Requirement | Design decision |
|---|---|
| **Secure email** | Use Secure/Multipurpose Internet Mail Extensions (S/MIME) to sign or encrypt the message as required. An encrypted tunnel protects traffic between tunnel endpoints. The stored message needs separate protection. |
| **Passwordless authentication** | Use a registered authenticator to prove control of a credential. For certificate-based device authentication, validate the issuing authority and permitted key use. |
| **Data in use** | Restrict processing to approved workloads and isolate sensitive computations. Encryption at rest leaves data exposed to authorized applications during ordinary processing. |
| **Audit history** | Keep sensitive records outside an immutable ledger. A blockchain entry preserves a history under its trust assumptions. Check retention duties and the accuracy of source entries separately. |

**Key custody affects recovery.** Centralized key management simplifies policy enforcement and auditing. Decentralized custody gives sites more local control and requires separate recovery arrangements. Before relying on cryptographic erase for data sanitization, verify encryption coverage and account for every usable copy of the relevant keys, including backups and escrow.

**Check the release copy.** Serialization converts a record into a transferable representation. Obfuscation makes interpretation harder. Neither establishes anonymity. If a team retains a token lookup table, treat the dataset as linkable and assess reidentification risk before release.

A **one-time pad** requires truly random secret material as long as the message, delivered securely and used once. For routine record exchange, the distribution burden alone makes this approach impractical.

### Side-Channel Attacks

Side-channel attacks derive secrets from physical observations rather than breaking math:

- **Timing attacks** measure execution time to infer key bits.
- **Power analysis** monitors power consumption during cryptographic operations.
- **Cache-timing attacks** exploit CPU cache behavior (Spectre, Meltdown class).

Mitigations include constant-time implementations and hardware-isolated execution environments.

## Engineering Exam Tips

- Kerberos and SAML both fail on clock skew. Check NTP synchronization before deeper troubleshooting.
- TPM stores keys; HSM performs high-volume operations. Know which is appropriate for each scenario.
- Post-quantum: ML-KEM for key exchange, ML-DSA for signatures.
- Application control restricts which programs run. Test policy gaps and approved tools that attackers could misuse. Allowlisting alone does not stop living-off-the-land attacks.
- SELinux provides MAC; it confines processes even after compromise.
- Forward secrecy (ECDHE) prevents session decryption even if the server private key is later stolen.

## Compare advanced privacy-preserving key designs (objective 3.7)

Envelope encryption wraps a data-encryption key with a key-encryption key. The data key protects the data, while the wrapping key protects the data key. Key splitting divides custody or control so one person or system does not hold the complete secret. Secure multiparty computation lets parties calculate a defined result from private inputs without revealing each input to every participant. These mechanisms address different problems and do not replace access policy, key rotation, or implementation review.

## Distinguish hardware security functions and compliance formats (3.4 and 3.6)

A TPM protects keys and measurements and supports platform attestation. A secure enclave isolates selected code and data within a processor-protected environment. Measured boot records measurements so a verifier can evaluate startup state. Recovery functions restore an approved state after a failure or compromise. These capabilities are related but not interchangeable.

Configuration and automation examples use different formats and triggers. TOML is a configuration data format. Scheduled jobs run at defined times or intervals. Webhooks trigger from an event delivered to a receiver. CPE identifies a product or platform for vulnerability matching. XCCDF expresses security checklists and benchmarks. Validate the specific format and identifier against the consuming tool.

### Distinguish WPA3-Personal and WPA3-Enterprise

WPA3-Personal uses SAE for password-authenticated access. WPA3-Enterprise uses 802.1X with EAP and an authentication server. A need for centralized per-user authentication points to Enterprise. A shared small-office passphrase points to Personal. Check client and access point support before selecting a mode.

### Distinguish network symptoms from physical interference (3.3 and 3.4)

**Observability** uses telemetry to explain system behavior. If a service name resolves to a controlled destination, compare resolver logs with the DNS policy and change record. **DNS sinkholing** deliberately redirects selected queries to a controlled endpoint. An approved sinkhole response helps distinguish policy enforcement from an outage.

**Electromagnetic interference (EMI)** from nearby machinery might coincide with repeated copper link errors. An **electromagnetic pulse (EMP)** is a short burst of electromagnetic energy with potential effects across multiple devices. Compare event timing, affected equipment and facility records. Link errors alone do not establish the cause.

## Approve a facilities maintenance session (objectives 3.1, 3.4 and 3.5)

**Identity.** Proof the technician’s identity before enrolling an authenticator. A biometric check might unlock a registered credential. Conditional access also evaluates signals such as device health and location. A familiar network location alone gives weak evidence of identity.

**Hardware.** Self-healing hardware might restore firmware from a protected recovery image after an integrity failure. Check the recovery record and resulting version. Restrict USB devices to approved maintenance equipment. A device presenting as a keyboard poses a different risk from removable storage.

**Environment.** A heating, ventilation and air conditioning (HVAC) controller might integrate processing and communications on a system on chip (SoC). Confirm vendor support and safe operating limits with facilities staff. If the controller lacks endpoint security software, restrict management paths and monitor the gateway.

## Locate the Failure Before Changing Access (3.1 to 3.3)

For a newly issued technician credential, separate identity proofing, authentication and authorization. A biometric prompt might unlock the credential. An access policy determines the permitted data and actions. Verify the approved token audience and scope in the identity record, and check the resource and trust policy separately. A device using IEEE 802.1X needs a permitted identity and an accepted network access decision before it reaches its assigned segment.

An access failure might come from VLAN placement, a missing route, a tunnel policy, a packet inspection rule or a service permission. Compare records from both ends of the connection and trace one permitted synthetic request. For network IDS or IPS monitoring, distinguish a missing rule from a rule that fired on a benign event. For DNS and mail, check authorized services, resolver settings and sender authentication records before changing network protections.

## Protect a Specialized Service Through Change (3.4 to 3.6)

A medical or industrial device may have an approved configuration and a limited patch window. A government-operated service may have stricter authorization or data handling requirements. Trace environmental and operational dependencies before initiating repairs. Ask the site owner which safeguards and operations are separately authorized. Where a system does not support a required update, document compensating controls, monitoring sources and a supported replacement path.

For a firmware or hardware integrity alert, compare the system's Secure Boot and attestation evidence with the approved baseline and the maintenance record. Treat a security coprocessor as a particular capability, such as protecting keys or measuring startup. Verify which operations it performs and where the evidence is recorded.

Map cron or scheduler triggers, webhooks and cloud SDK or API actions to the runbook. Test the approval and error path with a harmless fixture. Identify the automation identity, supported service version, retry behavior, backup owner and permitted changes. A code assistant can draft a configuration. Have a reviewer verify syntax, permissions and rollback before use.

## Choose Data Protection and Key Custody (3.7 and 3.8)

Compare supported encryption at rest, in transit and during processing. A managed key service controls access and audit for stored records. An encrypted tunnel protects a particular connection. A protected processing boundary limits cleartext access while data is in use. For certificates, inspect the trusted signer and permitted key use. For software provenance, tie the signed artifact to the approved builder, source and release policy.

Centralized key management gives one service responsibility for access and logs. A distributed design assigns keys or trust across multiple systems and needs a recovery and ownership plan for each boundary. For cryptographic erase, verify that the keys protecting every recoverable copy were retired under the approved procedure. Masking and obfuscation reduce visibility but serve a different purpose. Check whether supposedly anonymous data remains linkable through a lookup table or other retained fields.

For the transition to approved post-quantum protections, inventory protocol and library support across both endpoints. Measure handshake or processing impact with an approved configuration, and verify interoperability and monitoring before rolling out widely.

### Review the lifetime of a privileged credential (3.1)

A password, API key, certificate, and access token have different owners, scope and expiration rules. For a certificate rollover, check which parties need the new trust chain and whether the old private key remains in use. For an access token, check the intended service, permissions and expiry without recording the token value in the ticket.

Use privileged identity management to expire a time-bound administrator role. Verify the effective permission and its audit event after the role ends. Check any remaining privileged sessions or tokens separately against the service’s revocation policy.

### Decide whether an endpoint control saw or stopped an action (3.2)

A test report records an unexpected process start on an endpoint. Check whether the endpoint policy allowed it, blocked it or never received the event. Compare process and application control records with the installed policy and reporting status. An alert identifying possible code injection or defense evasion warrants review of the affected process and missing telemetry. Use the authorized detection exercise records to distinguish the scheduled test from unexplained activity.

### Reconcile endpoint policy with observed state (3.1 and 3.2)

A device presents an expired attestation at sign-in. Request fresh evidence before granting the restricted session. For an endpoint policy investigation, compare the active firewall profile, rule direction and approved service. Check whether SELinux ran in enforcing or permissive mode. A logged denial in permissive mode does not establish a block.

Keep a downloaded file on hold until the approved anti-malware service returns a current disposition. Check the device’s last management check-in before closing a remote action. A queued mobile device management command differs from an acknowledged outcome. Forward necessary decision records to protected storage with separate retention and access controls.

### Choose the response with the operations owner (3.5 and 3.6)

An industrial control system (ICS) governs physical processes. Supervisory control and data acquisition (SCADA) provides supervisory monitoring and control across equipment. At a water utility, confirm local alarms and manual monitoring before touching a remote connection. In transportation, test service fallback with the operator before a maintenance window. In manufacturing, schedule replacement around an approved line stop and validate interlocks before returning a controller to service. Check the IoT model and supported firmware before assuming what management or endpoint protections are available.

Use PowerShell to collect authorized Windows inventory, Bash to run an approved scheduled local check, or Python to validate structured event fields and generate a report. Review the infrastructure plan for unintended resource changes before applying any deployment.

### Describe what a signature or token proves (3.8)

A verified signature supports integrity and authentication under the key and trust policy. A non-repudiation claim also depends on evidence of signer identity, key control, the signed content and relevant timestamps. A random vault token is one replacement-identifier design. Check whether the implementation retains a lookup link and who holds permission to reverse it.

### Verify the protocol and the supported control path (3.1 and 3.3)

The outline uses the term **OpenID**. OpenID Connect adds an identity layer to OAuth 2.0 and uses ID tokens. Legacy OpenID 2.0 uses a different protocol. Record which protocol each application and provider supports before attributing a sign-in failure to an expired credential. [OpenID Foundation protocol comparison](https://openid.net/developers/how-connect-works/)

For SPF, the limit of ten evaluated DNS-dependent terms includes terms evaluated recursively. The limit covers `include`, `a`, `mx`, `ptr`, `exists` and `redirect`. Counting raw DNS packets gives a different result. An evaluator returns `permerror` when the term limit is exceeded. [RFC 7208, section 4.6.4](https://www.rfc-editor.org/rfc/rfc7208#section-4.6.4)

If two peers fail after a software update with the same approved protocol, certificate and policy settings, verify both versions against a supported reference configuration. Compare the negotiation errors and release records to distinguish a changed implementation from a policy mismatch. Preserve current security settings during the check.

For a failed permitted transaction, match the observed source, destination and direction with the applicable access control list, rule order and counters. Check the return path separately. If a link saturates, compare traffic source distribution, the expected demand window and upstream provider telemetry. Distributed denial of service and ordinary demand both require evidence beyond high utilization.

### Triage a memory integrity alert (3.4)

An integrity alert and repeated corrected memory errors point to different evidence sources. Compare the alert time with hardware error records, the approved software and firmware baseline, and recent physical maintenance. Refer unexplained changes for containment and investigation. A clean boot measurement alone does not establish that runtime memory is intact.

## Verify the claims policy rollout (3.1 and 3.6) {#verify-claims-policy-rollout}

Investigate the [staging discrepancy](/casp-plus/security-architecture/#test-claims-degraded-mode). The policy rollout job reports two successful submissions. Its status counts delivery to a worker's queue. The release checklist requires both workers to report active policy P2 and to keep an approval pending when a current authorization decision is unavailable.

| Worker | Queued | Active policy from service read-back | Supplied transaction record |
|---|---|---|---|
| A | P2 | P2 | C31 remained pending without a current decision. |
| B | P2 | P1 | C32 became approved without a current decision. |

**Worked decision.** Stop rollout promotion. One of two workers reports active P2. Worker B's queue accepted the rollout message, and the worker still reports P1. Preserve the service and rollout records. Have the deployment owner diagnose the activation failure before choosing a supported retry or rollback under the approved change plan.

Define automation success as **active revision plus expected behavior on every required worker**. A retry should verify the intended revision against the current target before applying anything. After activation, verify both workers keep an undecided claim pending and still accept an authorized claim with a healthy policy service. Record each worker's active revision and results. Send the original and corrected evidence to [the operations check](/casp-plus/security-operations/#verify-claims-alert-delivery).

## Next Steps

With controls engineered, move to [Security Operations](/casp-plus/security-operations/) to learn how to monitor, hunt, and respond to threats against these systems. Review [Security Architecture](/casp-plus/security-architecture/) for the design context behind the engineering choices. Return to the [CompTIA SecurityX Course](/casp-plus-start/) and test your readiness with the [CompTIA SecurityX Practice Test](/casp-plus-practice-test/).
