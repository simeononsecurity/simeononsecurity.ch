---
title: "Post-Quantum Cryptography vs. RSA: What to Migrate and What Still Blocks Deployment"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Compare post-quantum cryptography with RSA and ECC, measure TLS and signature size costs, and plan deployment around FIPS 140-3 and vendor limits."
genre: ["Cryptography", "Cybersecurity"]
tags: ["post-quantum cryptography", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "cryptographic migration"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Editorial illustration of a ring and a lattice of connected points beside a semiconductor package"
coverCaption: ""
---

**Post-quantum cryptography (PQC)** replaces public-key algorithms whose underlying math a sufficiently capable quantum computer would defeat. The security improvement comes from changing the hard problem. RSA relies on the difficulty of factoring a large integer. **ML-KEM**, the NIST standard for post-quantum key establishment, relies on a lattice problem with no known practical attack at its standardized parameters. Modern symmetric encryption such as AES serves a different purpose and remains part of the design. [NIST overview of post-quantum cryptography](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [NIST transition roadmap](https://csrc.nist.gov/pubs/ir/8547/final)

Start with **connections carrying information worth stealing now and decrypting later**. Upgrade key establishment on every relevant network leg, then move authentication and signing along their own paths. Standards and software support already exist for some deployments. The gap appears when an application hides the setting, one peer cannot negotiate the group, or the required **FIPS 140-3 module** lacks an approved service for the operation.

## Key takeaways

- **RSA and elliptic curves share a quantum weakness.** Larger RSA keys increase classical security margins but leave the factoring problem in place. Shor's algorithm also applies to the discrete logarithm problems behind common Diffie-Hellman and elliptic-curve schemes.
- **A secure connection has multiple cryptographic jobs.** A TLS connection might use hybrid ML-KEM key establishment, an RSA or ECDSA certificate, and AES-GCM for data in transit. Each choice answers a different security question.
- **FIPS 203 and FIPS 140-3 answer different questions.** The first defines ML-KEM. The second covers validation requirements for a specific cryptographic module. Confirm the approved operation in the exact version, platform, and mode under consideration.
- **Use negotiation evidence.** A browser, load balancer, VPN, application, or server supporting PQC in a release note tells you little about a session until you check both endpoints and the selected algorithm.
- **Protect long-lived trust now.** Confidential records are a near-term priority because captures persist. Firmware, certificate roots, and artifact signing also need early planning because changing the verification keys takes time.

## What makes post-quantum cryptography stronger than RSA?

### The hard problem changes

RSA uses a modulus formed by multiplying large primes. Classical computers lack a practical general method for factoring a properly generated RSA modulus at recommended sizes. A **cryptanalytically relevant quantum computer**, sometimes abbreviated CRQC, would have enough reliable quantum resources to run Shor's algorithm against real cryptographic parameters. Shor's algorithm solves integer factoring and discrete logarithms in polynomial time on the relevant quantum model. [NIST IR 8547, quantum-vulnerable algorithms](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Moving from RSA-2048 to **RSA-3072** improves the classical margin. NIST's key-management guidance associates those modulus sizes with about 112 and 128 bits of classical security strength, respectively. Neither change replaces the factoring assumption. **ECDH, ECDSA, and EdDSA** use elliptic curves with much smaller public keys, but Shor's algorithm also applies to their underlying discrete logarithm problem. [NIST key-management guidance](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** changes the underlying problem to Module Learning With Errors. A useful way to read the name is to picture a large collection of structured equations with small errors added. Recovering the hidden information from the public data requires solving a different problem from factoring RSA or computing an elliptic-curve discrete logarithm. **ML-DSA** also draws on structured lattices, with a different cryptographic job. **SLH-DSA** builds signatures from hash functions and supplies an approved signing alternative from a different mathematical family. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### Why AES remains in the stack

**AES** protects bulk data using a secret key shared by both parties. Grover's algorithm offers a theoretical quadratic speedup for unstructured key search under an idealized model. Real costs depend on the quantum resources needed for the search, including circuit depth and error correction. [NIST AES standard](https://csrc.nist.gov/pubs/fips/197/final) · [NIST transition roadmap](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

For long-lived sensitive data, choose a **symmetric profile** with an appropriate margin and follow your applicable policy. Check **how each AES key is exchanged or wrapped** before treating a system as quantum-resistant.

| Cryptographic job | Current example | Post-quantum migration |
|---|---|---|
| **Establish session keys** | ECDHE, classic DH, or RSA key transport in older systems | Use a reviewed protocol supporting ML-KEM or hybrid key establishment |
| **Prove identity or origin** | RSA-PSS, ECDSA, or EdDSA signatures | Plan compatible ML-DSA or SLH-DSA signing and verification |
| **Encrypt traffic or files** | AES with a suitable mode, such as AES-GCM for TLS | Keep suitable symmetric encryption and protect how its keys are established and stored |

*Threat model first. Identify the public-key operation protecting the data or trust decision before choosing a replacement.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagram showing key establishment and identity verification as separate operations before AES protects the application data" >}}

## Why migrate before a quantum computer is ready?

### Harvest now, decrypt later

A third party who records encrypted exchanges today gets **a copy of the ciphertext and public handshake data**. If the parties used only traditional public-key key establishment, a future quantum attack against a recorded handshake would put the underlying traffic at risk. Even ephemeral ECDHE, which provides forward secrecy against later compromise of a long-term signing key, still depends on the security of the ephemeral exchange recorded on the wire. A supported **post-quantum hybrid handshake** addresses this particular exposure on the leg where both peers negotiate one. [NIST transition roadmap](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Illustrative example:** A research organization transfers examination results and supporting records in 2026. The records stay sensitive for **15 years**, through 2041. If contracting, replacement, updates, and rollout testing take **four years**, deployment finishes in 2030.

Compare **data confidentiality lifetime plus migration lead time** with the uncertain time until a practical attack. Lengthy procurement and long-lived data both make an earlier start more valuable. [NIST IR 8547, migration timing](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Data or asset | Question to ask first |
|---|---|
| **Patient or research records** | How long would a recorded transfer still reveal sensitive information? |
| **Backups and exports** | Which public-key mechanism protects the stored AES data keys, and who holds older copies? |
| **Firmware and boot trust** | How long will deployed devices accept the current signing root, and how will they learn a new one? |
| **Short-lived public content** | Which session carries credentials or authenticated administration traffic alongside the public material? |

### Signatures have a different deadline

A **signing key** protects integrity and origin. Once an attacker has a practical way to recover or emulate the private signing operation from the public key, a vulnerable verifier might accept a fraudulent firmware image or certificate. Devices which will stay deployed for a decade need a practical path to install new verification algorithms and trust anchors. Current firmware signing deserves attention even where the firmware contains no private data. [NIST transition roadmap](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [NSA post-quantum resource hub](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Worked example:** A fleet verifies firmware using a key fixed in its first-stage bootloader. Installing a new signer on the build server changes the next signature, but the fleet still needs a compatible verifier and trust anchor. Design and test **the verifier update before turning off the old signer**. Keep signed recovery packages and verify downgrade behavior, including what happens if a device misses several update cycles.

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## The NIST standards and what each one replaces

**FIPS 203** specifies ML-KEM, a module-lattice-based **key-encapsulation mechanism**. One side uses a peer's public encapsulation key to create a ciphertext and a shared secret. The peer recovers the same secret with its private decapsulation key. An authenticated protocol then derives traffic keys from the shared material and uses symmetric encryption for the application data. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, recommendations for KEMs](https://csrc.nist.gov/pubs/sp/800/227/final)

| ML-KEM parameter set | Encapsulation key | Ciphertext |
|---|---:|---:|
| **ML-KEM-512** | 800 bytes | 768 bytes |
| **ML-KEM-768** | 1,184 bytes | 1,088 bytes |
| **ML-KEM-1024** | 1,568 bytes | 1,568 bytes |

*All three sets output a 32-byte shared secret. NIST recommends ML-KEM-768 as the general default in IR 8547. Follow the named profile when a contract or governing policy requires a different set.* [FIPS 203, Table 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** specifies ML-DSA for signatures. A signer uses a private key and publishes a signature. A verifier uses the public key to check the signed bytes. **FIPS 205** specifies SLH-DSA, which offers hash-based diversity with larger signatures. Choose by policy, signature size, signing and verification performance, trust model, and implementation availability. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| ML-DSA parameter set | Public key | Signature |
|---|---:|---:|
| **ML-DSA-44** | 1,312 bytes | 2,420 bytes |
| **ML-DSA-65** | 1,952 bytes | 3,309 bytes |
| **ML-DSA-87** | 2,592 bytes | 4,627 bytes |

*These sizes cover raw keys and signatures. Certificates and protocol encodings add more bytes.* [FIPS 204, Table 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, ML-DSA certificate identifiers](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, SLH-DSA certificate identifiers](https://www.rfc-editor.org/rfc/rfc9909.html)

**Algorithm diversity** matters because a new result on structured lattices might affect more than one deployed algorithm family member. NIST selected **HQC**, a code-based KEM, for standardization as a future alternative to ML-KEM. An announcement of selection is a step toward a standard. For production procurement, use the published standards and validated options your policy permits. [NIST HQC selection](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## Hybrid TLS, SSH, VPNs, and certificate support

### What hybrid TLS protects

**RFC 10024** defines three hybrid key agreement groups for TLS 1.3. The commonly deployed `X25519MLKEM768` combines X25519 ephemeral Diffie-Hellman with ML-KEM-768. TLS incorporates both secrets using the construction described in RFC 9954. The intended protection survives a failure of one component provided the other remains secure and the protocol and implementation meet their assumptions. A hybrid fallback policy still needs testing. A connection which selects only X25519 lacks the ML-KEM contribution. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, hybrid terminology](https://www.rfc-editor.org/rfc/rfc9794.html)

**Key establishment and authentication negotiate separately.** A service using an RSA-based certificate still gets the benefit of hybrid key establishment against a passive recording of the session. A classical handshake signature or certificate chain still matters when assessing a future attacker who interacts with the connection or impersonates a server. Track the negotiated group, handshake signature, and certificate chain as separate fields. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Chart comparing 32-byte X25519 shares with X25519MLKEM768 shares of 1,216 bytes for clients and 1,120 bytes for servers" >}}

| TLS key exchange group | Client share | Server share |
|---|---:|---:|
| **X25519** | 32 bytes | 32 bytes |
| **X25519MLKEM768** | 1,216 bytes | 1,120 bytes |
| **SecP256r1MLKEM768** | 1,249 bytes | 1,153 bytes |
| **SecP384r1MLKEM1024** | 1,665 bytes | 1,665 bytes |

*The comparison uses raw key-share payload lengths.* The X25519 hybrid adds **1,184 client bytes** and **1,088 server bytes** relative to the single X25519 share. Extensions, additional offered shares, certificate chains, and transport headers add other costs. [TLS 1.3 key share encoding](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, hybrid share sizes](https://www.rfc-editor.org/rfc/rfc10024.html)

### Where deployment breaks

**Connection size and latency** need separate measurements. A larger ClientHello sometimes spans multiple TCP segments. With QUIC, hello size interacts with UDP datagram sizing and the server's amplification limit before address validation. Older proxies or inspection devices might mishandle larger messages or unfamiliar groups. Measure **success rate, negotiated group, handshake latency, retries, and CPU** on ordinary links and constrained ones. A larger share alone tells you neither the round-trip cost nor the sustained throughput. [QUIC transport, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS for QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Test **full and resumed sessions** separately, and include 0-RTT if your service accepts early data. Early data uses keys derived from the preshared key before the server contributes a fresh share. A full handshake with a hybrid group tells you which exchange protected the full handshake. Check the resumption mode separately when assigning coverage. [TLS 1.3, full handshake, resumption, and 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**OpenSSL 3.5** introduced ML-KEM, ML-DSA, and SLH-DSA support and changed its default TLS behavior to prefer hybrid groups. OpenSSL release notes describe offering both `X25519MLKEM768` and `X25519` by default. An application might bundle its own library, pin the group list, load a different provider, or terminate connections at a proxy. Verify the running service's result for representative connections. [OpenSSL 3.5 release notes](https://www.openssl-library.org/news/openssl-3.5-notes/) · [OpenSSL supported groups documentation](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**Browser support is only half of a TLS deployment.** Chrome 131 moved from the draft Kyber hybrid to the final ML-KEM variant with a different TLS group identifier. On December 3, 2026, Mozilla reported post-quantum protection on **52% of Firefox-initiated TLS handshakes** and identified limited server adoption as a constraint. Measure the percentage of sessions negotiating hybrid key establishment on your own service. [Chrome's ML-KEM transition](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Mozilla's post-quantum rollout update](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**OpenSSH 9.9** added `mlkem768x25519-sha256`, and **10.0** made the scheme the default choice. Both peers still need a compatible configuration. OpenSSH **10.1** warns by default if the selected key exchange lacks post-quantum protection. [OpenSSH post-quantum support](https://www.openssh.org/pq.html) · [RFC 10042, Informational specification for hybrid SSH key exchange](https://www.rfc-editor.org/rfc/rfc10042.html)

Check **SSH host and user authentication** separately. OpenSSH 10.6 enabled the hybrid `ssh-mldsa44-ed25519` signature algorithm, and 10.6p2 enabled its use as an allowed CA signature algorithm. Updating key exchange alone preserves the existing host and user trust configuration. [OpenSSH 10.6 and 10.6p2 release notes](https://www.openssh.org/releasenotes.html#10.6p2)

**VPN deployments** require separate checks for the exact protocol and peers. IKEv2 has a framework for multiple key exchanges and another extension for mixing a post-quantum preshared key. Those RFCs describe protocol capabilities. The gateway, client, provisioning, selected algorithms, hardware offload, and platform-specific cryptographic module determine which options your VPN offers. [RFC 9370, multiple IKEv2 key exchanges](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, IKEv2 post-quantum preshared keys](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="The NSA Just Issued an Urgent Warning About Encryption…" enable="true" >}}

### One secure-looking endpoint might hide a classical hop

**Example:** A benefits portal negotiates hybrid TLS from a browser to a CDN edge. The CDN terminates the browser connection and then opens a new connection to the portal's origin. A recording of an edge-to-origin session using only classical ECDHE remains vulnerable to later decryption if an attacker gains the required quantum capabilities. Check the edge and origin settings, then include database traffic, backups, and other downstream paths as needed. [Cloudflare's origin TLS settings](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagram showing separate browser-to-edge and edge-to-origin TLS sessions, with only the first negotiating hybrid key establishment" >}}

### Certificate support needs its own migration

**X.509 algorithm identifiers** let software encode and recognize a certificate's algorithm. RFC 9881 defines identifiers for ML-DSA, RFC 9909 covers SLH-DSA, and RFC 9935 covers ML-KEM keys used for key encapsulation. A published identifier is one piece. Issuance policies, trust stores, CA tooling, relying parties, revocation checking, test infrastructure, and clients on old operating systems set the actual deployment envelope. Demonstrate enrollment, renewal, revocation, and recovery across the real fleet before requiring a new certificate profile. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Why FIPS 140-3 validation takes longer than software support

**FIPS 203 became final in August 2024.** Library support, a module validation certificate covering the implementation, and product support in an approved configuration are separate milestones. If policy requires all three, the deployment date follows the last of them. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Evidence | What the evidence tells you |
|---|---|
| **FIPS 203, 204, or 205** | The algorithm and parameter sets NIST standardized |
| **Cryptographic Algorithm Validation Program (CAVP)** | The tested algorithm implementation conforms to the applicable requirements |
| **CMVP module certificate** | A defined cryptographic module met FIPS 140 requirements under documented conditions |
| **Vendor configuration guide and runtime evidence** | Your product release links to the module and performs the required operation in the approved configuration |

**Module boundaries** explain much of the difference. A lab examines a specific module, including aspects such as roles, services, sensitive security parameter management, self-tests, and the operational environment. The Cryptographic Module Validation Program reviews the lab submission. A certificate might carry a caveat, cover only certain versions, or list a service the consuming application never invokes. The module's **Security Policy** gives the deployment conditions, and the vendor's integration documentation should explain how the product meets them. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [CMVP management manual](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**The hybrid group identifier matters in approved mode.** RFC 10024 places the ML-KEM shared secret first in `X25519MLKEM768`. For `SecP256r1MLKEM768` and `SecP384r1MLKEM1024`, the ECDHE secret comes first. The approved hybrid derivation described in the RFC requires a certified implementation for the first scheme. Check the module's security policy and any additional requirements your organization places on both components. [RFC 10024, Section 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### What the public dates show

**OpenSSL 3.5** shipped PQC support in April 2025. NIST's **OpenSSL FIPS Provider 3.5.9 certificate #5586** lists an initial validation date of **November 13, 2026**, with approved ML-KEM, ML-DSA, and SLH-DSA services. Roughly 19 months separate the initial library release and this module certificate. Attributing the interval requires separate evidence for vendor development, lab testing, and how long the submission spent in CMVP review. [OpenSSL 3.5 release announcement](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [CMVP certificate #5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Module security policy](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

The **Sansec HSM Cryptographic Module, certificate #5503**, shows an initial validation date of **August 25, 2026** and lists approved operations for those three algorithm families. The procurement problem is finding a validated module covering the **exact operation, integration, and environment** your product needs. For example, an approved signing operation in an HSM still needs a compatible certificate authority and sufficient application support. [CMVP certificate #5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

NIST used a **time-limited interim validation program** for qualifying older submissions, with a two-year certificate sunset and a defined follow-up process. Its original submission cutoff was before January 1, 2024, and its notification cutoff was before October 1, 2024. A new PQC module in 2026 needs a current route under applicable CMVP rules. Ask vendors for the actual certificate or status, expected scope, and target platform. [CMVP programmatic transitions](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Modules in process](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagram connecting an algorithm standard, tested implementation, module certificate, product integration, and negotiated production connection" >}}

### What to ask a vendor before buying

1. **Identify the exact build.** Request the product build, cryptographic module version, certificate number, and platforms covered by the security policy.
2. **Verify the specific service.** Ask which approved operations cover ML-KEM encapsulation and decapsulation, key establishment in your chosen hybrid group, or signing and verification.
3. **Request runtime proof.** Ask how to check the approved mode and the negotiated group. Check both endpoints and any intervening TLS terminator.
4. **Review the caveats.** Confirm relevant restrictions on entropy sources, external keys, parameter sets, approved operating environments, and updates.
5. **Plan for delays.** If the required combination is still in process, track a procurement or deployment dependency. Use a compliant configuration in production, and stage compatibility tests where your policy permits.

**Example:** A regulated customer requests FIPS 140-3 for a gateway. The vendor shows a certificate for a different module build and a screenshot of hybrid negotiation on a test build. Ask for the certificate and security policy for the **production build supplied to the customer**, and verify the actual hybrid service in approved mode.

## What government deadlines mean in December 2026

**Final NIST IR 8547** schedules deprecation of specified quantum-vulnerable signature and key-establishment schemes after **2030**, and disallowance under NIST standards and guidelines after **2035**. The report lists earlier targets for higher-priority federal systems. Treat these dates as planning dates and standard transitions. They do not predict when a quantum attack becomes practical. [Final NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**Executive Order 14412 and OMB M-26-15** set a tighter U.S. federal migration track. The executive order sets December 31, **2030** for post-quantum key establishment and December 31, **2031** for post-quantum digital signatures on federal high-value assets and high-impact systems. The OMB memorandum implements the migration for its covered systems and excludes national security systems from its scope. Check which authority applies before using any date in an acquisition or remediation plan. [Executive Order 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

Section 6 of the order also directs NIST to **revise CMVP processes to accelerate validation** within 180 days of June 22, 2026. A directive to speed up validation leaves the project dependency in place until the needed module certificate and product configuration are available. [Executive Order 14412, Section 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

**National Security Systems** follow applicable NSA and CNSS guidance, including CNSA 2.0 for covered uses. On **December 2, 2026**, NSA urged NSS owners, operators, and vendors to accelerate migration immediately. The guidance highlights cryptographic inventories, TLS and trust dependencies, procurement, validated products, and support for future algorithm changes. Other organizations should determine dates from their contracts, regulations, and data lifetime. [NSA December 2026 advisory](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [NSA PQC resource hub](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Tech giants, NSA issue urgent encryption warning" enable="true" >}}

## What the recent research means for wider security

**Cryptanalytic research changes estimates of attack feasibility.** The UK NCSC assessed recent theoretical quantum research into a problem relevant to lattice-based PQC. NCSC found no practical threat to standardized **ML-KEM or ML-DSA** from those results and kept its migration advice. Look for the affected parameters, computing model, realistic resource requirements, and deployed primitives when assessing the operational impact of a new result. [UK NCSC statement](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research) · [UK NCSC migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines)

**Security depends on inventory across organizational boundaries.** A business transaction might pass through browsers, managed gateways, third-party SaaS, and storage. Browser releases, managed services, and network appliances ship on separate schedules. Record the owner and evidence at each boundary, and put renewal and replacement milestones into supplier contracts.

**Algorithm agility needs an operational definition.** A configurable algorithm list helps when a new primitive appears. The fleet still needs the capacity, libraries, trust anchors, monitoring, and recovery process to move safely. Treat agility as **demonstrated ability to test, deploy, measure, and roll back a new approved profile**. Keep old algorithms available only where policy permits and document the sunset for exceptions. A feature flag without deployment evidence is a weak readiness signal. [NIST transition roadmap](https://csrc.nist.gov/pubs/ir/8547/final) · [NSA PQC resource hub](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Concentration creates urgency without requiring a rushed replacement.** Hybrid key establishment helps reduce exposure to a surprise weakness, and independent mathematical approaches such as hash-based signatures give defenders more choices where policy and product constraints permit. Changing several trust dependencies at once increases outage risk. Migrate by validated network path and verification chain, keeping accountability for each exception. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="Bank Encryption is Not Broken! - Computerphile" enable="true" >}}

## A deployment plan with measurable checks

### 1. Inventory cryptographic decisions

Record **each supported endpoint, client, protocol, crypto library, certificate chain, signer, key store, module boundary, and data lifetime**. Include tasks outside interactive traffic, such as batch exports, service accounts, offline backups, device onboarding, and disaster recovery. Identify who decides which cryptographic profile each path uses. Collect an initial baseline before changing defaults. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [OMB M-26-15 inventory and migration guidance](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Pilot hybrid confidentiality on a controlled path

Pick one service with **long-lived sensitive traffic and endpoints you control**. Observe whether a representative client and server negotiate the expected group, then check every TLS leg. Add a legacy client, a constrained link, and an intermediary to the same test. Record the group, success rate, p95 handshake time, failures, and recovery behavior. Label what was measured and under which software versions. Test the approved configuration separately when required. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Test trust and signing separately

List the **signers and verifiers** for certificates, software, firmware, boot, package repositories, and internally signed records. Test new signatures in a staging environment across every intended verifier, including older hardware and offline recovery tools. Establish a transition plan for keys, trust anchors, and historical signed objects. For stateful hash-based signatures, follow the applicable state-management requirements or use an approved alternative suited to the workflow. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Set an exit plan for unsupported software

For each dependency lacking support, track **owner, vendor milestone, policy impact, affected data, and replacement date**. Give each exception an expiry and a measurable reason for closure. A hard-coded cryptographic boundary in a product with years left in service is a procurement priority.

| Migration check | Evidence worth collecting |
|---|---|
| **Interoperability** | Test results showing the selected group or signature on each required peer pair |
| **Performance** | Before-and-after connection success, p95 latency, retries, CPU, and relevant transport behavior |
| **Compliance** | Exact active certificate, security policy, service, operating environment, and approved-mode result |
| **Trust continuity** | Verified enrollment, renewal, revocation, firmware recovery, and rollback behavior |
| **Legacy exceptions** | Named owner, permitted fallback profile, scope, and retirement date |

**The next step:** Pick the network path carrying your longest-lived sensitive data. Find the active key-establishment group on each leg. If the path remains classical, find out whether the first blocker is a peer, a product setting, a protocol, or a validation requirement. Put signing and trust-anchor migration on a parallel schedule. Both plans need evidence from the running system before you close them.

For background on the hardware and computing model, read the [quantum computing and cybersecurity overview](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## References

### NIST standards, validation, and migration policy

- [FIPS 203, ML-KEM key encapsulation](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, ML-DSA digital signatures](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, SLH-DSA digital signatures](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, security requirements for cryptographic modules](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, recommendations for key-encapsulation mechanisms](https://csrc.nist.gov/pubs/sp/800/227/final)
- [Final NIST IR 8547, transition to post-quantum cryptography standards](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CMVP validated module search](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, securing the nation against advanced cryptographic attacks](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, execution of the migration to post-quantum cryptography](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Internet standards

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, hybrid key exchange in TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, post-quantum and traditional hybrid TLS groups](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, ML-KEM and traditional hybrid SSH key exchange](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA in X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA in X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM in X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Further viewing

- [Did AI Just Crack Encryption?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Tech giants, NSA issue URGENT encryption warning: 'DO NOT IGNORE THIS'](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [The NSA Just Issued an Urgent Warning About Encryption…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [Bank Encryption is Not Broken! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
