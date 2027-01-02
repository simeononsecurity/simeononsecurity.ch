---
title: "CEH v13: Encryption, TLS, PKI, and Incident Recovery"
date: 2025-01-01
toc: true
draft: false
description: "Study CEH v13 encryption and PKI. Verify TLS, signing, key replacement, and archive evidence in a CEH cryptographic incident exercise."
lastmod: 2027-01-02
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "cryptography and pki", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/ceh-v13-cryptography-pki-illustration.webp"
coverAlt: "An abstract illustration showing intertwined symmetric and asymmetric cryptography keys, with elements symbolizing hashing and digital signatures, set against a dark background."
coverCaption: "Master Cryptography and PKI for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**Cryptography and PKI** closes the **EC-Council CEH v13** course. This module covers encryption types, public key infrastructure, cryptographic attacks, the TLS handshake, and key management. *Use cracking tools only against hashes and traffic you are authorized to test, because weak crypto exposes real secrets.*

Cryptography protects confidentiality and integrity, but a weak algorithm or poor key handling undoes that protection. You learn how it works and where it breaks.

## Symmetric and Asymmetric Encryption

You divide encryption by how keys are used.

| Type | Key | Examples | Use case |
|------|-----|----------|----------|
| **Symmetric** | One shared key | AES, ChaCha20 | Bulk data encryption |
| **Public-key cryptography** | Public and private pair | RSA, elliptic-curve schemes | Key agreement or transport, signatures |

Many protocols combine public-key operations with symmetric encryption. In modern TLS, ephemeral (EC)DHE key agreement commonly derives a shared secret, then symmetric keys protect application traffic. RSA key transport exists in older TLS designs, but it is not the general model for current sessions.

### Check that failed authentication stops data processing {#verify-authenticated-decryption-failure}

Authenticated encryption with associated data (AEAD) protects the confidentiality and integrity of encrypted data. It also authenticates associated data, such as a record version, while leaving those fields readable. The compliant decryption interface returns verified plaintext or a failure result.

Two supplied test reports record authentication failure for a synthetic record. The first worker records a denial and neither returns data nor sends any record fields to processing. The second returns an error, but its audit record still contains the decrypted preview. Keep the second worker out of service until it discards unverified data. Retest both an approved record and a rejected record. Check the client response, logs, and downstream records for each decision.

[Authenticated decryption requirements in RFC 5116](https://www.rfc-editor.org/rfc/rfc5116#section-2.2)

## Hashing and Digital Signatures

A **cryptographic hash** maps input to a fixed-length digest. Preimage resistance makes recovery of an arbitrary input computationally difficult. An attacker still tries likely inputs, so an unkeyed hash alone is unsuitable for password storage.

- **SHA-256** and **SHA-3** are current secure hashes.
- **MD5** and **SHA-1** have practical collision attacks and are unsuitable for digital signatures or other collision-sensitive security uses. They still appear as nonsecurity checksums, where an attacker-resistant digest is not required.

A **digital signature** uses a private signing key to sign a message or its digest under a defined algorithm. The verifier uses the public key to check the signature. A valid signature supports message integrity and control of the signing key. It establishes a named signer's identity only when the verifier also trusts the key-to-identity binding, such as a validated certificate. ECDSA and EdDSA do not work by encrypting a hash.

You can generate and compare hashes with the [hash calculator](/hash-calculator/) or follow the [Linux hashing guide](/guides/how-to-get-hashes-of-files-on-linux/) and the [Windows hashing guide](/guides/how-to-get-hashes-of-files-in-windows/).

### Choose verification without sharing a signing secret {#choose-verification-without-a-signing-secret}

A release service and a deployment gateway share an HMAC key. A valid HMAC gives the gateway evidence of integrity and possession of the shared key. The internal audit team needs to verify release records independently. Its policy prohibits holding any key used to create release authenticators.

Use a digital signature for the audit record. Give the audit team an approved verification key and evidence linking it to the authorized release signer. Keep the private key with the signing service. The supplied verification report accepts the approved release and rejects a changed copy. Record the signer identifier, release revision, and both results.

[HMAC definition](https://www.rfc-editor.org/rfc/rfc2104#section-2) · [NIST digital signature standard](https://csrc.nist.gov/pubs/fips/186-5/final)

## Public Key Infrastructure

**PKI** ties a public key to a verified identity through trusted authorities.

| Component | Role |
|-----------|------|
| **CA** | Certificate authority that issues and signs certificates |
| **Digital certificate** | Binds a public key to an identity |
| **CRL / OCSP** | Reports revoked certificates |
| **RA** | Registration authority that verifies requests |

When trust in a key breaks, the CA revokes the certificate and publishes it through a CRL or OCSP.

## Cryptographic Attacks

Attackers target weak algorithms, short keys, and flawed implementations.

| Attack | Target |
|--------|--------|
| **Brute force** | Short or weak keys |
| **Birthday** | Hash collisions |
| **Padding oracle** | CBC-mode decryption flaws |
| **Side-channel** | Timing and power leakage |

You crack captured password hashes in a lab with **Hashcat** or **John the Ripper**.

Review a synthetic password-storage inventory for unique salts, an approved password-hashing scheme and an approved work factor. Check account recovery, rate limiting and compromised-credential screening separately. Record the configuration evidence and assign each gap to its owning service.

```bash
# Crack NTLM hashes with a wordlist
hashcat -m 1000 -a 0 hashes.txt rockyou.txt
```

## TLS and Key Management

The **TLS handshake** authenticates the server, agrees on a cipher, and derives session keys. Weak cipher suites and old protocol versions expose traffic to downgrade attacks.

- Disable **SSLv3**, **TLS 1.0**, and **TLS 1.1**.
- Enforce **forward secrecy** with ephemeral key exchange.
- Rotate keys and store them in a hardware security module.

Strong key management matters more than the algorithm, since a leaked key defeats any cipher. To build strong secrets, review [how to create strong passwords](/articles/how-to-create-strong-passwords/).

### Verify what a TLS 1.3 negotiation established {#verify-tls-13-negotiation-evidence}

The TLS 1.3 cipher suite `TLS_AES_128_GCM_SHA256` identifies AES-128-GCM for record protection and SHA-256 for the key-derivation function HKDF. Read the selected key exchange group, handshake signature scheme, and certificate validation result from separate fields. A signature scheme using the P-256 curve identifies a signing choice. It leaves the key exchange group unspecified. [RFC 8446, Appendix B.4](https://www.rfc-editor.org/rfc/rfc8446.html#appendix-B.4) defines which choices the cipher suite represents.

A service policy requires a full, certificate-authenticated TLS 1.3 handshake, the approved AES-GCM suite, and X25519 for key exchange. The policy permits the `ecdsa_secp256r1_sha256` handshake signature scheme. Review records from three paths of the same service.

| Service path | Supplied record | Decision |
|---|---|---|
| Primary | Fresh handshake reports `TLS_AES_128_GCM_SHA256`, X25519, and `ecdsa_secp256r1_sha256`. The client validates the certificate chain and service name. | The observed connection meets the policy. |
| Standby | Fresh handshake uses the same suite and signature scheme. Certificate validation passes. The selected key exchange group is `secp256r1`. | The standby fails the X25519 requirement. Record its own result and ask the service owner to correct the effective configuration. |
| Recovery | The saved listener profile lists the correct suite and group. No fresh client result is available. | Leave recovery unverified. Request a full handshake from the approved client on this path. |

**Evidence for closure.** On each supported path, retain the protocol version, selected suite, selected key exchange group, handshake signature scheme, service name validation, and test time. Keep configuration and observed handshake records distinct. Repeat the check after a failover or listener change that affects the policy.

## Choose protection for a traveling employee

A traveler carries a laptop and emails a confidential attachment. **Full-disk encryption** protects stored files on a powered-off device while the keys remain protected. Once the user unlocks the disk, applications running with the user’s permissions still have access to readable files.

**Transport Layer Security (TLS)** protects individual mail connections. For message confidentiality through intermediate mail systems, use an approved end-to-end option such as S/MIME encryption with a verified recipient certificate. *Signing alone provides integrity and evidence about the signer while leaving the message readable.*

### Check an S/MIME recipient certificate {#check-an-smime-recipient-certificate}

A case worker needs to send a synthetic attachment to an approved review mailbox. Two directory entries show the same team display name. Both certificate chains validate under the organization’s trust policy.

The first certificate identifies the approved mailbox. Its key usage permits signing only. The second permits S/MIME encryption, but the verified mailbox binding belongs to a different team. Hold the message. Ask the directory owner for a currently valid certificate that binds the approved mailbox to a key permitted for encryption under the mail policy.

**Retest and record.** Send a synthetic attachment after the directory owner corrects the entry. Record the approved mailbox, certificate serial number, and key-usage decision. Verify that the approved recipient opens the attachment and the account outside the recipient set cannot. Keep the synthetic test result with the delivery approval.

[S/MIME certificate handling and key usage](https://www.rfc-editor.org/rfc/rfc8550.html#section-4.4.2)

## Choose the tool for the evidence

A certificate inspection tool such as OpenSSL shows the subject identities, issuer, validity and permitted key use. A TLS client records the presented chain and negotiated protocol for one connection. A digest tool compares file contents with a trusted reference digest. Matching digests support an integrity check. Verify the approval and origin of the reference separately before trusting the file.

**Check the service identity after renewal.** An internal client requests `billing.example`. The presented certificate chains to the approved issuer and is within its validity dates. Its subject alternative names list only `reports.example`. The check fails for the requested service identity. Record the expected name and presented names, then ask the service owner to install the approved billing certificate and repeat the validation with the same client trust policy.

**Prove retirement after a key rotation.** In a recovery exercise, the primary TLS terminator serves the replacement certificate. The standby still presents the certificate associated with the retired private key. Mark the rotation incomplete until the standby uses the approved replacement too. Record the presented certificate identifiers, validated service name and result at each termination point. Test the approved failover path and check revocation status according to the issuer's process and your client's trust policy.

## Respond to a cryptographic advisory {#respond-to-a-cryptographic-advisory}

Cryptanalysis examines whether cryptographic protection holds under stated assumptions. As a defender, read the resulting advisory for the **affected use, configuration, and cutoff date**. Match those facts to your inventory. Record whether the advisory addresses an algorithm, an implementation, or a specific key. Each calls for different remediation. [NIST key management guidance](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) describes key inventories, compromise, and lifecycle responsibilities.

### Choose the evidence required to close a cryptographic finding {#choose-cryptographic-closure-evidence}

A remediation ticket says **updated**. Ask which protection changed and which evidence supports closing the finding. Match that evidence to the scope in the published advisory or confirmed incident record.

| Reported condition | Record to verify before closure |
|---|---|
| A profile is retired for new signatures | The effective signing policy and a fresh verification result for a new artifact from every approved signing path. Track any archival exception separately. |
| A cryptographic implementation needs a vendor fix | The running build, package origin, and the result of the vendor’s approved verification check on each affected service path. |
| A specific signing key is confirmed compromised | The affected key identifier, removal of its authorization for new releases, and a passing release under the replacement key. Use separate evidence to assess historical releases. |

**Practice.** An advisory names a fixed library build. The ticket shows a new signing certificate, and the service inventory lists the fixed package. The running process version is unknown. Keep the finding open and ask for the running build and the approved verification result. A certificate renewal establishes a different change.

### Verify key replacement after a generator fix {#verify-key-replacement-after-a-generator-fix}

Debian's 2008 OpenSSL advisory calls for a **package update** and **replacement of keys generated by affected packages**. The advisory also gives a separate rule for DSA keys used on affected systems. Follow the vendor's scope when applying a key inventory to an advisory. This historical case uses fictional TLS service records. [Debian Security Advisory DSA-1571-1](https://www.debian.org/security/2008/dsa-1571)

An incident team has identified an affected TLS key. Its inventory records a **public-key fingerprint**, a digest of the certificate's public key information, as `KEY-A`. A certificate serial number identifies a certificate issued by a particular issuer. The issuer assigns a new serial when it reissues a certificate, even if the request uses the same key. Review the service evidence.

| Service path | Supplied record | Decision |
|---|---|---|
| Primary | Updated package. Newly generated `KEY-B` is tied to the approved generation record. A fresh client connection sees `KEY-B` and validates the certificate and service name. | Verify use of the replacement key on this path. |
| Partner endpoint | Runs an unaffected platform. The newly issued certificate has a new serial and still presents `KEY-A`, imported before the incident. | Keep the key replacement finding open. Ask the partner to replace the imported key and retest the endpoint. |
| Recovery | The saved image records a fixed package. The recovery bundle retains a certificate issued for `KEY-A`. No fresh client result identifies the key in service. | Hold recovery approval until the rehearsal verifies use of an approved replacement key. |

**Close the incident by path.** Retain the package and key generation records, observed key fingerprints, and fresh client results. Record the revocation of certificates bound to `KEY-A` through the issuer's process. Verify the supported clients reject those certificates under the incident policy and still accept the current service. Test recovery from the retained image before returning the path to service.

### Assess earlier TLS sessions after key compromise {#assess-earlier-tls-sessions-after-key-compromise}

**Forward secrecy** protects earlier session keys from a later compromise of long-term authentication keys when the handshake uses fresh ephemeral key agreement and the session keys have been erased. In certificate-authenticated TLS 1.3, the server certificate key authenticates the handshake. Track that key separately from the traffic secrets for each connection. Check the records for resumed handshakes and early data separately. [RFC 8446, Appendix E.1](https://www.rfc-editor.org/rfc/rfc8446.html#appendix-E.1)

A fictional incident identifies possible exposure of a server's **long-term certificate key** beginning at 11:00 UTC. The owner replaces the key and revokes its certificate. Review three connection records from before 11:00 UTC to determine what the exposure review still needs.

| Connection record | Supplied evidence | Disposition |
|---|---|---|
| Customer API | A completed, certificate-authenticated TLS 1.3 handshake used fresh ephemeral keys. The service record confirms erasure of the session secrets. The affected material inventory lists the certificate key only. | Record that the later certificate-key exposure gives no evidence of compromise of this earlier session. |
| Diagnostic endpoint | A supplied internal record identifies retained traffic secrets for this connection. The incident record has yet to establish who accessed the diagnostic artifact. | Investigate the artifact separately. Record possible session exposure pending access and retention evidence. |
| Recovery endpoint | The inventory records `TLS enabled`. The available record gives neither the negotiated mode nor any evidence about session secrets. | Keep historical exposure unverified. Request the negotiation and secret-handling evidence for the recovery path. |

**Close two records independently.** Verify that current clients and recovery paths use the replacement key. For historical exposure, retain the time window, affected secret types, negotiation and erasure evidence, and disposition for each set of sessions. Revisit any finding when new evidence changes the time window or affected materials.

### Track a temporary mitigation through failover {#track-temporary-cryptographic-mitigation}

A fictional **vendor advisory** lists verifier build `V7.1` as affected and `V7.2` as fixed. While the standby awaits an update, the change owner approves keeping its affected verifier out of service until 20:00 UTC. At 19:50 UTC, the primary reports a running `V7.2` build and passes the vendor’s verification check. The standby reports `V7.1`. Its isolation is verified, but a recovery runbook still lists the standby as an approved failover target.

**Record both decisions.** The primary meets the closure requirements. The standby has a verified temporary mitigation and an open remediation record. Ask the recovery owner to correct the runbook before relying on it. If the approval expires while remediation is pending, keep the standby out of service and escalate to the change owner for a new decision.

**Retest before restoring failover.** Require the running fixed build, a passing vendor verification result, and a passing rehearsal on the approved failover path. Retain the advisory revision, mitigation owner, expiry and rehearsal result. [NIST guidance on enterprise patch management](https://csrc.nist.gov/pubs/sp/800/40/r4/final)

### Reconcile a revised advisory with local policy {#reconcile-advisory-and-local-policy}

A fictional advisory initially lists every `R7` verifier. Revision 2 restricts the affected builds to `R7.0` and `R7.1`. Your organization separately prohibits its legacy verification profile on every build. The primary service reports a running `R7.2` build from the approved vendor package and an effective policy with the legacy profile still enabled. The recovery image lists only `R7`, with no running build or policy record.

**Write two decisions for each path.** For the primary, record the advisory as outside scope based on the verified build and revised affected range. Keep the local policy finding open. For recovery, record both decisions as unverified. The image label misses the minor version and the policy loaded at startup.

**Evidence for closure.** Keep the advisory revision, running build, package origin, and effective policy with each decision. After the approved policy change, confirm normal verification succeeds and the disabled profile stays unavailable on both paths. Record the recovery results after a rehearsal. Update the advisory disposition separately if the rehearsal identifies an affected build.

### Apply NIST guidance to a signing transition {#apply-nist-signature-transition-guidance}

Read the guidance for the operation under review. Section 9 of [NIST SP 800-131A Rev. 2](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) restricts SHA-1 for generating new digital signatures to uses expressly allowed by NIST protocol-specific guidance. The table treats verifying existing SHA-1 signatures as legacy use. NIST's [December 2022 transition announcement](https://www.nist.gov/news-events/news/2022/12/nist-transitioning-away-sha-1-all-applications) sets December 31, 2030 as the planned end of applying new protection with SHA-1 across applications. Use the signing rule for new signatures today. Evaluate historical verification under the policy for the retained records.

A release team's policy follows the Rev. 2 signing rule. No protocol-specific exception applies. A separate records policy permits verification of approved historical artifacts in an isolated archive. Review three records before approving the transition.

| Record | Evidence and decision |
|---|---|
| New installer | Its manifest's SHA-256 file checksum matches. The independent signature report identifies SHA-1 in the signature. Keep the release blocked. The file checksum and signature checks measure different things. |
| Replacement signing job | Its configuration lists an approved signing profile. The release reviewer has yet to receive a signed candidate or its verification result. Keep the new path unverified and request the signed artifact and the independent report. |
| Retained release | The archive inventory identifies an approved historical artifact and the archive verifier accepts its existing signature. Record the legacy verification under the archive policy. A new release still requires its own current approval. |

**Evidence to close.** Record the guidance revision, policy, tested release path, artifact identifier, verifier's algorithm result, and release decision. Recheck every path permitted to publish, including recovery. Track archive verification and access separately from signing and release approval.

### Worked case with supplied records

A fictional issuer ends new signature generation under profile `SIGN-1` at 18:00 UTC. Your policy permits an archive to verify earlier signatures under a documented legacy exception. The issuer reports no affected private keys. The release manager approves profile `SIGN-2` for new signatures.

| Record | Observed result | Decision |
|---|---|---|
| Primary signer, 18:10 UTC | A new release carries a valid signature under `SIGN-2`. | Record a pass for this signing path. Save the signer ID and the verifier's policy result. |
| Standby signer, 18:12 UTC | A new release still uses `SIGN-1`. Its certificate was renewed before the test. | Hold release from the standby. Renewal left the prohibited profile in use. |
| Archive verifier, 18:15 UTC | An older artifact has trusted evidence of signing before cutoff and passes the archival exception. | Retain verification for this artifact under the documented exception. |
| Archive verifier, 18:16 UTC | A second artifact verifies under `SIGN-1` but lacks trusted evidence of its signing time. | Leave the exception unverified. A valid signature alone does not establish when the artifact was signed. |

**Close the change after a failover retest.** The signing owner updates the standby and records a new signature under `SIGN-2` from each path. The verification owner confirms the normal release policy accepts both results and rejects a new `SIGN-1` signature, using the supplied records. Retest the archive separately with one eligible record and one without evidence of signing time. Keep the advisory version and each result with the release decision.

### Verify the cryptographic library in service {#verify-running-crypto-patch}

A fictional vendor advisory reports incorrect certificate expiration checks in library build `LIB-A` and identifies `LIB-B` as fixed. Each service path uses an approved cipher suite. Compare the inventory with the running service records and decide which path still needs remediation.

| Path | Supplied record | Decision |
|---|---|---|
| Primary | The current worker's startup record identifies `LIB-B`. The client accepts the approved certificate and rejects an expired certificate. | Record the primary as verified against the advisory. |
| Standby | The package inventory lists `LIB-B`. The active worker started before installation and its startup record identifies `LIB-A`. | Record the standby as affected. Withhold failover approval until the standby runs the fixed build and passes the same client checks. |
| Recovery worker | The deployment receipt lists `LIB-B`. No current worker record or client result is available. | Leave recovery unverified. Request both records before signing off. |

Attach the advisory revision, the running build from each worker, and the two client results to the change record. Use the same client policy on every path. In the supplied checks, both certificates share the approved issuer and expected service name. Require an expiration error for the expired certificate. [NIST guidance on patch verification](https://csrc.nist.gov/pubs/sp/800/40/r4/final)

### Match advisory conditions to deployed profiles {#match-advisory-conditions-to-deployed-profiles}

A fictional advisory applies to release family `V7` when the service uses its legacy import verifier. A service inventory groups three deployments under `V7`. The advisory also supplies the revision of the policy that disables the legacy verifier on affected releases.

**Current records.** The primary service reports the approved policy revision. Its audit log records that the legacy import option is unavailable. The standby reports the same application release, but its effective policy still enables the legacy verifier. The recovery image lists `V7` without identifying the policy that it loads on startup.

**Disposition.** Record the primary configuration as outside the affected condition at the time checked. Treat the standby as affected and withhold fallback approval. Leave recovery under investigation until its effective policy is observed. Ask the service owner to apply the approved policy and verify that approved imports still succeed and the disabled option stays unavailable after restart on each applicable path.

**Evidence to retain.** Track the advisory revision, deployed release and policy revision, tested path, service response, and timestamp. Carry forward an exception only for the configuration supported by the evidence.

### Verify approved cryptographic mode after an update {#verify-approved-cryptographic-mode}

A vendor's advisory calls for a **fixed cryptographic module**. The deployment also requires the service to operate in the approved mode documented for its validated module. Treat the advisory fix and the deployment requirement as two separate decisions. Match the module version and operational environment to the validation record and its security policy. [NIST CMVP validated modules](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules)

**Compare the startup and request records.** The primary runs the fixed build. Its startup report identifies the listed module, operational environment, and approved mode. The request record shows the approved-service indicator specified in the policy for the operation. A compatibility worker has the same fixed package but uses a different module for the same operation. The recovery image lists the fixed package and has no startup or request record.

**Decide by path.** The primary satisfies both checks for the operation reviewed. The compatibility worker's package record supports the update, but its request record fails the approved-mode check. Keep its validation open until the service owner routes the operation through the approved module and verifies the result. Leave recovery unverified. After an approved change, check the module and its effective mode after restart and on each recovery path. Record which operation and runtime evidence support each decision.

### Verify the cryptographic fix after a worker replacement {#verify-cryptographic-fix-after-a-worker-replacement}

A fictional advisory requires build `C-24` and the effective mitigation policy `P-8` on signing workers. The change ticket says the fixes passed at 09:00 UTC. At 09:20, the service adds a worker and replaces another. The routing pool reports healthy. Decide which workers the ticket covers now.

| Active worker instance at 09:20 | Supplied record |
|---|---|
| `worker-a / A17` | Its 08:55 startup record lists `C-24` and `P-8`. A 09:00 verification request to instance `A17` passed. |
| `worker-b / B12` | The 09:00 pass belongs to the retired instance `B11`. Instance `B12` reports `C-24` without an effective policy record. |
| `worker-c / C03` | The launch template specifies `C-24` and `P-8`. No startup record or verification request identifies `C03`. |

**Worked decision.** The ticket verifies `A17` for the supplied check. Leave `B12` and `C03` unverified. A worker name, a launch template, and an aggregate health status do not establish which instance ran a verification request. Ask the service owner for each current instance's running build, effective policy, and verification result tied to that instance. Apply the approved containment policy while those records are missing.

**Check the next replacement.** Run the same verification on a replacement before the owner admits it to the signing pool. Reconcile the pool's current instance list with the verification records. Keep the instance ID, policy revision, tested operation, result, and time with the advisory ticket.

### Verify retirement of a client trust anchor {#verify-retirement-of-a-client-trust-anchor}

A fictional enterprise advisory retires `ROOT-OLD` for live service connections. The service now presents a certificate that chains only to the approved `ROOT-NEW`. The client policy requires accepting the approved chain and rejecting one that chains only to the retired root. The approved test records hold the service name, validity dates, and other validation conditions constant. A trust anchor is an input to path validation. An application might use a different trust store from the host. [RFC 5280, section 6.1.1](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1)

| Client path | Supplied record | Decision |
|---|---|---|
| Managed desktop | A fresh connection accepts the new chain and rejects the old chain with a trust error. | Verify this client path against the retirement policy. |
| Scheduled import worker | The host inventory lists only the new root. Fresh connections from the running worker accept both chains. | Keep the worker finding open. Ask the owner for the trust store the worker actually loaded. |
| Recovery client | A deployment receipt lists the revised trust bundle. No connection has been tested from the recovered client. | Leave this path unverified until the recovery rehearsal produces both results. |

**Close by client path.** Save the application build, loaded trust bundle version, validated service name, and outcomes for both fresh connections. After the approved change, check the worker and recovery client under their own operating identities. A service certificate refresh and a client trust-store correction require separate evidence.

### Verify an advisory fix backported by a distributor {#verify-a-backported-cryptographic-fix}

A fictional upstream advisory lists release `7.4` as fixed. The distributor's advisory lists package `7.2-r9` as fixed for its supported release because the distributor backported the correction. An inventory rule flags every upstream version below `7.4`. Review the distributor advisory, package origin, and running build for each path before deciding which report to close.

| Path | Supplied record | Decision |
|---|---|---|
| Managed service | The running worker comes from the distributor's signed `7.2-r9` package for the supported release. The service passes the vendor's verification check. | Close the finding for this path. Record which distributor advisory and exact package support the decision. |
| Bundled service | The application reports upstream `7.2`. Its bundled library comes from the application vendor, whose advisory lists no fix for this build. | Keep the finding open. Ask the application owner for the vendor's approved update and repeat the service verification on the updated build. |
| Recovery image | The image manifest lists `7.2-r9`, with no publisher or running service evidence. | Leave this path unverified. Confirm publisher and release family, then verify the running component after a recovery rehearsal. |

**Close by path.** Attach the advisory revision, package origin, deployed release, running build, and check result. A distributor's backport applies to its identified package and release. [NIST SP 800-40 Rev. 4 on enterprise patch management](https://csrc.nist.gov/pubs/sp/800/40/r4/final) · [Red Hat guidance on security backports](https://access.redhat.com/security/updates/backporting)

### Verify archive recovery after an encryption migration {#verify-archive-recovery-after-encryption-migration}

A fictional advisory ends new encryption under profile `ARCHIVE-1`. The archive owner approves `ARCHIVE-2` for new writes. Policy allows authorized recovery of retained legacy records until the archive owner verifies migration. The team reports three results. Decide whether to retire the legacy recovery path.

| Check | Supplied record | Decision |
|---|---|---|
| New write | The current writer records `ARCHIVE-2` and a synthetic record restores under the approved recovery policy. | Record a pass for new writes and the tested restore. |
| Migrated archive | The job reports 120 successful items. The approved pre-migration inventory contains 121 record IDs. | Compare the expected and migrated IDs. Keep migration open until the missing record is reconciled. |
| Recovery rehearsal | The primary restored a sample from the migrated archive. The standby reports an unavailable key when restoring a retained snapshot. | Hold retirement. Ask the recovery owner to verify the standby's approved key access and repeat the restore. |

**Evidence for retirement.** Reconcile each retained record against the migration inventory. Restore representative records on the primary and standby using approved identities. Confirm the restored samples match the trusted pre-migration inventory and that test access is logged. Record which snapshots and recovery paths passed. Remove legacy recovery access only after the remaining retention obligations are satisfied and the archive owner approves retirement.

### Renew archived integrity evidence before its cutoff {#renew-archived-integrity-evidence}

An **archive timestamp** provides evidence that data existed at a particular time. When the evidence record needs renewal, identify which part of the proof the advisory affects. **Timestamp renewal** covers the previous timestamp. **Hash-tree renewal** covers the archived data and earlier timestamps. Apply the appropriate renewal while the previous proof still meets your policy. [RFC 4998, Section 5](https://www.rfc-editor.org/rfc/rfc4998.html#section-5)

A records policy retires an archive hash algorithm at 18:00 UTC. A separate time-stamping certificate reaches its policy cutoff at the same time. Review the supplied records and choose the renewal or escalation for each.

| Supplied record | Decision |
|---|---|
| At 15:00, the original object and its earlier evidence are available and verify. The archive uses the hash algorithm scheduled for retirement. | Complete hash-tree renewal before cutoff. Verify the renewed proof against the archived object and the older timestamps. |
| At 15:10, the object and its proof verify, and the archive hash algorithm remains approved. The current timestamp is the part affected by the certificate cutoff. | Complete timestamp renewal before cutoff and verify that the new timestamp covers the prior timestamp. |
| At 21:00, the archive holds one copy and a new approved digest. The earlier evidence passed its cutoff without renewal. No independent intake record is available. | Record the new baseline with its collection time. Keep the earlier integrity claim unverified and look for independently retained, contemporaneous evidence. |

**Self-check.** A migration report counts all three new records as complete. Mark the first two as verified only after the recorded renewal passes validation. Record the third as a new baseline with missing historical assurance. Save the object identifier, affected component, policy cutoff, renewal time, verifier result, and disposition. Reconcile this record with the archive inventory before closing the advisory.

### Verify releases after a signing key compromise {#verify-release-after-signing-key-compromise}

The release team confirms that the software signing key `KEY-A` may have been exposed from 12:00 UTC. The certificate is revoked at 13:15 UTC. The incident policy stops all new installs under `KEY-A` and authorizes `KEY-B` for independently reviewed builds. A separate archive policy permits historical verification only when trusted evidence places the exact signature before the possible exposure window.

| Path or record | Supplied evidence | Disposition |
|---|---|---|
| Managed installer | The effective policy rejects `KEY-A` and accepts a reviewed release signed by `KEY-B`. | Record both outcomes for this path. |
| Offline recovery installer | The recovery image still accepts a signature under `KEY-A`. | Keep that image out of service until the verifier policy is updated and retested. |
| Archive package A | A trusted timestamp bound to the exact signature places it at 11:30 UTC. | Evaluate it under the archive exception. The timestamp establishes timing. Approval to install is a separate policy decision. |
| Archive package B | The signature verifies, and the package lists 11:30 UTC as its build time. There is no trusted timing evidence for the signature. | Keep historical trust unverified. A build label supplied by the package does not establish when the signature existed. |

**Decision.** Leave release recovery open while any supported install path accepts `KEY-A`. Ask the distribution owner to update the recovery medium through an approved channel. Test an independently reviewed build signed by `KEY-B` and a supplied artifact signed by `KEY-A` on each supported path. Record the signer ID, effective verifier policy, and outcome on each path. Keep historical verification separate from the decision to authorize a new install.

[NIST SP 800-57 Part 1 Rev. 5, section 7.5 on compromised keys](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [RFC 3161, section 2.1 on trusted timestamps](https://www.rfc-editor.org/rfc/rfc3161.html#section-2.1)

### Verify revocation and active sessions after a key compromise {#verify-revocation-and-active-sessions}

A fictional incident confirms exposure of one client authentication private key. The issuer revokes the associated certificate at 14:02 UTC. The gateway rejects a fresh connection with the revoked certificate at 14:04. At 14:06, the application accepts a request under a session issued to the same client before revocation. An approved replacement client signs in at 14:07. Which observations support closing the incident?

**Disposition.** Record the issuer, certificate serial, and gateway decision for the fresh connection. Leave containment open because the existing application session still authorizes requests. Ask the application owner to end sessions tied to the affected client identity. Repeat three checks before closing: deny a fresh connection with the revoked certificate, deny a request from the old session, and accept a new request from the approved client. Keep a timestamp and result for each check.

[RFC 5280 certificate revocation list profile](https://www.rfc-editor.org/rfc/rfc5280.html#section-5)

### Verify fresh certificate status after revocation {#verify-fresh-certificate-status}

An Online Certificate Status Protocol (OCSP) response reports certificate status at `thisUpdate`. When present, `nextUpdate` gives the time by which newer status information should be available. `producedAt` records when the responder signed the response. A recent signature time does not establish recent status information. Before accepting a response, verify its certificate identity, signature, responder authorization, and freshness.

A fictitious issuer revokes a client certificate at 10:00 UTC. At 10:06 UTC, incident responders receive three saved records. The incident policy requires fresh status for the affected certificate on every gateway.

| Supplied gateway record | What the record supports |
|---|---|
| Primary rejects the affected certificate. A response signed by an authorized responder identifies the correct issuer and serial, reports `revoked`, and has `thisUpdate` at 10:02 and `nextUpdate` at 10:12. | The status is current at the check time. The gateway's rejection confirms the expected outcome on this path. |
| Standby log shows `good` with `thisUpdate` at 09:45 and `nextUpdate` at 10:05. The response was signed at 10:04. | The status is stale at 10:06. Keep standby verification open and obtain current status plus a fresh decision from this gateway. |
| Recovery gateway rejected a certificate with the same serial from a different issuer. | The record identifies a different certificate. Retest the affected certificate on the approved recovery path. |

**Evidence for closure.** Record issuer and serial, the verifier's check time, the response validity window, and the actual decision on each gateway. Confirm that the approved replacement certificate still works. If current status is unavailable, follow the incident policy and keep the affected path's verification open.

[OCSP response acceptance requirements](https://www.rfc-editor.org/rfc/rfc6960.html#section-3.2)

### Verify disk recovery after key rotation {#verify-disk-recovery-after-rotation}

Disk encryption protects data on a powered-off device. An approved recovery process must also work if the normal unlock path fails. Keep a recovery credential in an approved store with restricted retrieval and audit logging.

Two supplied records describe one managed laptop after recovery credential rotation. The endpoint reports encryption enabled and lists the active recovery credential identifier as `RK-18`. The recovery store shows only `RK-17` for the same device. A normal boot succeeds. An approved recovery rehearsal has yet to take place.

**Release decision.** Keep recovery readiness open. Ask the device owner to reconcile the device and active credential identifiers with the recovery store. Retest on the approved rehearsal device. Confirm that the authorized custodian can retrieve the current credential and recover the protected volume, and that an account without the recovery role is denied retrieval.

**Evidence to retain.** Record the device identifier, credential identifier, approval, test conditions, and both outcomes. Keep the recovery credential itself out of the ticket, terminal transcript, and screenshots.

## Cryptographic incident closeout exercise {#cryptographic-incident-closeout-exercise}

A release service, its standby, and a records archive share one change ticket. The advisory requires running **verifier B2** with its legacy profile disabled. The incident policy also withdraws **KEY-A** from new releases and approves **KEY-B**. The archive's older integrity proof reached its policy cutoff at 18:00 UTC. Review the supplied records before approving the ticket.

| Record | Supplied evidence |
|---|---|
| Primary release verifier, 19:10 UTC | The active worker reports B2 and the approved policy revision. It accepts a reviewed release signed by KEY-B. The test record confirms the legacy profile is disabled and a supplied artifact signed by KEY-A is rejected under the new-release policy. |
| Standby release verifier, 19:14 UTC | The installed package is B2. The current worker's running build and policy revision are absent. A fresh verification request accepts a supplied artifact signed by KEY-A for a new release. |
| Records archive, 21:00 UTC | The archive job reports a new approved digest. The file's older proof reached its cutoff before renewal, and the archive owner has no independently verified earlier copy or intake record. |

**Your task.** Write four entries for the change ticket. Give each entry a disposition, the evidence supporting it, the owner of the next check, and the result needed for closure. Record the standby's software and key decisions separately. Then decide whether to restore standby release authority.

### Check your closeout decisions

| Entry | Defensible disposition | Closure or follow-up evidence |
|---|---|---|
| Primary | Verify the primary for the tested operation at 19:10. | Retain the running build, effective policy, and both release results with the worker identity. |
| Standby software and profile | Keep patch verification open. The package record does not identify the running verifier or the loaded policy. | The service owner supplies the running B2 build, disabled legacy profile, and passing approved verification after restart. |
| Standby key policy | Record a failed control and withhold standby release authority. The fresh verifier result still accepts KEY-A for a new release. | The release owner shows that this path accepts an approved KEY-B release and rejects the supplied old-key artifact. Reconcile this result with the standby software check before approval. |
| Archive integrity | Retain the new digest as a baseline from 21:00. Leave the earlier integrity claim unverified. | The archive owner supplies independently preserved evidence that links the retained bytes to the earlier record. Track the result under the archive policy separately from release authorization. |

**Pass condition.** Your four entries distinguish a verified control, an unverified software update, a failed key control, and unresolved historical integrity. Hold standby release authority until both standby checks pass. Use the [running-library check](#verify-running-crypto-patch), [key replacement case](#verify-release-after-signing-key-compromise), and [archive evidence renewal case](#renew-archived-integrity-evidence) to review any missed distinction.

## Next Steps

You have now covered all 20 CEH v13 modules. Review the previous module on [Cloud Computing Threats](/ceh/cloud-computing-threats/), practice hashing with the [hash calculator](/hash-calculator/), and test your readiness with the [EC-Council CEH Practice Test](/ceh-practice-test/). Explore more learning paths in [Courses and Playbooks](/courses-and-playbooks/) and return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
