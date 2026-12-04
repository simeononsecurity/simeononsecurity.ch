---
title: "What If RSA Were Broken Today?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "See what a practical RSA break would expose, which TLS sessions would retain confidentiality, and how to recover certificates, tokens, and signing systems."
genre: ["Cryptography", "Incident Response"]
tags: ["RSA", "cryptographic key compromise", "TLS", "forward secrecy", "PKI", "code signing", "crypto agility"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "A fractured ceramic component on a dark circuit board with blue and amber traces."
coverCaption: ""
---

If someone demonstrated a reliable, affordable way to recover RSA private keys from ordinary public keys, two things would need immediate attention. **Recorded data protected by RSA key transport might become readable. Systems relying on RSA signatures might accept forged identities, tokens, or updates.** Prior TLS sessions using ephemeral Diffie-Hellman would retain confidentiality against RSA key recovery alone, assuming the exchange remains secure and the session secrets stayed private. [RFC 10015, legacy TLS key transport](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

This is a hypothetical incident. In its December 3, 2026 assessment, Germany’s BSI found no immediate, widespread threat to normally deployed cryptography based on the information available. The response below assumes an independently verified method for recovering RSA private keys at a cost relevant to the affected systems. For background on how a quantum computer might reach this point, read the [post-quantum migration guide](/articles/post-quantum-cryptography-rsa-migration/). [BSI’s December 2026 assessment](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## What would count as an RSA break?

The first decision is **which keys and operations the result compromises**. An RSA public key contains the modulus. Factoring a properly generated modulus at practical cost would let someone reconstruct its private-key capability, which affects both RSA encryption and RSA signatures for the covered key sizes. A flaw in a library’s handling of one encryption mode has a narrower scope. A leak of one private key points to the systems sharing the key and any trust it delegates. [RFC 8017, RSA encryption and signatures](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 Part 1, key compromise](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Reported result | What to establish before acting | First response |
|---|---|---|
| One private key exposed | Where the same key and its trust are reused | Replace the key and remove affected trust |
| Library or padding flaw | Which versions, operations, and configurations expose the flaw | Patch, disable the affected mode, and assess key exposure |
| Practical RSA private-key recovery | Which key sizes and ordinary key distributions are affected, with what cost per key | Plan to remove affected RSA dependencies across products |

An hour per key would still matter for a certificate authority, a token issuer, or an update signer. One trusted key might cover thousands of systems. The same cost has a different effect on independently generated keys spread across unrelated services. Ask for the **resources per key, failure rate, and evidence of independent reproduction** before treating one demonstration as a measure of large-scale exposure. Changing the padding or hash would leave a recovered RSA private key compromised. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST key-management guidance](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Which past traffic would become readable?

### RSA key transport in older TLS

In legacy TLS with a `TLS_RSA_*` key exchange, the client encrypts the premaster secret under the server’s RSA public key. If someone recorded the complete handshake and encrypted traffic, later RSA private-key recovery would expose the material used to derive the traffic keys. The data cipher might have been AES-256. The weakness comes from the way the session acquired the AES key. **Replacing the server certificate today would leave earlier captures exposed.** RFC 10015 deprecates RSA key transport in TLS 1.2 and DTLS 1.2. [RFC 10015, RSA key transport](https://www.rfc-editor.org/rfc/rfc10015.html)

### Ephemeral Diffie-Hellman with RSA authentication

In a TLS 1.2 `ECDHE_RSA` connection, ephemeral elliptic-curve Diffie-Hellman establishes the shared secret and RSA authenticates the exchange. TLS 1.3 also supports RSA signatures for authentication, while its full public-key handshakes use separate key establishment. Recovering the RSA signing key alone would leave the past ephemeral secret unavailable from the recording. **Future connections face impersonation risk if clients still trust the compromised authentication.** An attacker would also need a way to present an impersonated endpoint to those clients. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, authentication and forward secrecy](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Two TLS paths. RSA key transport exposes recorded traffic after server key recovery. Ephemeral Diffie-Hellman keeps past traffic protected from RSA-only key recovery while future RSA-authenticated sessions face impersonation." caption="Compare key establishment and authentication for each recorded connection." >}}

This distinction applies to an **RSA-only break**. A quantum system able to run Shor’s algorithm at sufficient scale would also threaten the discrete logarithms used by traditional Diffie-Hellman and elliptic curves. Evaluate resumed sessions and early data separately from full handshakes because they have different key-establishment properties. A session using hybrid ML-KEM key establishment has a different confidentiality dependency, while its certificate chain and handshake signatures still need their own assessment. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, resumption and early data](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, hybrid TLS groups](https://www.rfc-editor.org/rfc/rfc10024.html)

### Encrypted email, backups, and exports

Stored data has a similar split. An encrypted archive often stores AES ciphertext alongside a copy of the data key wrapped for each recipient. **A recovered RSA recipient key would put every accessible older copy wrapped for that key at risk.** Inspect the envelope or key-management records for the actual wrapping algorithm. S/MIME and CMS support multiple mechanisms, so the file format alone does not establish exposure. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM in CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

If a third party already holds the old wrapped key and ciphertext, rewrapping your own copy leaves theirs available to decrypt. For data you control, use fresh data keys under a supported wrapping mechanism and re-encrypt where existing data keys might have been exposed. Apply your retention requirements to archives, immutable backups, and preserved incident evidence. [NIST SP 800-57 Part 1, key recovery and compromise](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Which identities would stop being trustworthy?

### Websites and certificate authorities

Start with the **full certificate path**. An RSA leaf key authenticates a specific site or set of names. A compromised CA key has a wider effect because clients trust certificates issued under the CA’s authority, subject to the applicable name and policy constraints. A leaf certificate with an elliptic-curve public key might still rely on an RSA intermediate or trust anchor. Check every issuer key and the handshake signature the client accepts. [RFC 5280, certification path validation](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, certificate authentication](https://www.rfc-editor.org/rfc/rfc9846.html)

One compromised leaf typically calls for rekeying, revocation, and reissuance. **An algorithm-wide break would also need coordinated changes in what clients and trust stores accept.** A new certificate using affected RSA would recreate the dependency. If the compromised CA remains trusted, replacing a legitimate website certificate by itself leaves clients able to accept another otherwise valid certificate issued under that CA. Coordinate CA and trust-store action, test the replacement path from the actual client fleet, and account for systems with pinned keys. [CA/Browser Forum TLS Baseline Requirements](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="A client trusts an RSA root and an RSA intermediate. The intermediate signs an ECDSA leaf certificate, leaving the connection dependent on RSA at the issuer level." caption="The public-key algorithm on the leaf is one dependency. Check the issuer keys and the trust anchor too." >}}

### API tokens and administrative access

An API accepting `RS256` trusts RSA signatures over token claims. If the issuer’s private key were recoverable, a forged token might pass signature verification at services still trusting the corresponding public key. **A short token lifetime limits a stolen token’s validity.** A recovered key still produces signatures on fresh tokens while services accept it. Identify every service accepting the issuer, stop accepting the affected signing key and algorithm as appropriate, and check signing keys cached by API gateways and applications. [RFC 7518, JOSE algorithms](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, JWT best practices](https://www.rfc-editor.org/rfc/rfc8725.html)

SSH also separates host and user authentication from the transport key exchange. `rsa-sha2-256` and `rsa-sha2-512` use RSA keys with stronger hash functions than the old `ssh-rsa` signature scheme. An RSA key recovery would affect those signatures too. Check trusted server host keys, user keys, and SSH certificate authorities before declaring an environment clear. Establish a verified way for clients to learn replacement host keys. [RFC 8332, RSA signatures in SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, SSH key exchange](https://www.rfc-editor.org/rfc/rfc9142.html)

### Software, firmware, and long-lived signatures

Software updates depend on the keys clients recognize. If a device trusts an affected RSA signing root, installing a new signer on the build server changes the next release but leaves the device’s verification policy as it was. Plan **how installed verifiers receive a new trust anchor and reject old signatures** before relying on the replacement. If every authorized key for a trust transition is compromised, recovery might need an independent distribution or provisioning channel. [The Update Framework specification, root keys and recovery](https://theupdateframework.github.io/specification/latest/)

For an older release, preserve known-good artifacts, hashes, signed metadata, and independent records. A timestamp helps only if its own trust chain and the evidence of the time remain reliable. Check where the timestamp came from and which validation policy governs historical signatures. [RFC 3161, timestamp protocol](https://www.rfc-editor.org/rfc/rfc3161.html) · [NIST key-management guidance](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## What should responders do first?

### 1. Confirm the scope and preserve evidence

Treat the first report as an incident lead. Find the affected operation, key-size range, required resources, demonstration, and independent assessment. Track what the organization has confirmed separately from unresolved questions. Preserve **handshake metadata, certificate chains, signing key identifiers, trust-store versions, known-good artifacts, and relevant logs**. Keep restricted evidence under your incident-handling policy. You need historical evidence to judge confidentiality exposure and current configurations to judge impersonation risk. [NIST SP 800-61 Rev. 3, incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Order work by trust and confidentiality exposure

| Dependency | Evidence to collect | First containment action |
|---|---|---|
| RSA CA or signing authority | Trusted path, verifiers, and delegated keys | Coordinate revocation or distrust and establish a verified replacement |
| RSA token signer | Issuer and verifier key IDs, accepted algorithms, key distribution | Stop accepting the affected signer and restore a verified signing path |
| Legacy RSA TLS key transport | Negotiated sessions per network leg and affected historical key IDs | Remove RSA key transport and assess retained traffic exposure |
| RSA-wrapped data key | Ciphertext copies, recipient keys, and retention | Protect accessible copies and rotate exposed encryption material |
| Firmware or package signing | Device trust anchors, update policy, and recovery mechanism | Verify a safe trust transition before resuming the affected update path |

Priorities depend on **which trust reaches the most systems and which confidentiality loss is hardest to reverse**. An identity provider with a hybrid TLS exchange still needs an assessment of its token signing keys. Give an old gateway early attention if the data it carried remains sensitive for years. Record the owner and evidence required to close each action. [NIST SP 800-57 Part 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST guidance on crypto agility](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Replace trust and test the result across real paths

Choose replacements based on the confirmed failure. If a classical result affects RSA and independent analysis supports elliptic-curve algorithms, an existing elliptic-curve option might provide near-term containment for an application with compatible peers. If the threat also reaches discrete logarithms, plan post-quantum key establishment and authentication for each protocol. **ML-KEM and ML-DSA serve different jobs.** Confirm the supported groups, certificate chain, approved cryptographic module and service where required, and recovery path before enforcing a replacement. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Test both success and failure. Verify the replacement works on expected clients, old keys fail, rotation reaches cached verifiers, and unsupported clients receive a controlled failure. Test the browser-to-edge leg and the edge-to-origin leg separately. After updating, record the configured policy alongside the algorithm each tested client or service negotiated or accepted. [NIST guidance on crypto agility](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## A worked incident scenario

A company discovers three RSA dependencies in its benefits service. The customer-facing site has a TLS 1.3 RSA certificate and used ephemeral ECDHE in the full sessions under review. An older gateway accepted static RSA transport for a partner feed. The same company’s API gateways accept tokens from an RSA issuer. Assume a practical RSA-only key recovery has been confirmed and no session secrets have leaked.

1. **Identity responders** replace the token signer and remove the old key from every verifier. They test rejection with an internally held test token signed under the retired key in a controlled environment.
2. **Web responders** replace affected certificate trust and verify the resulting chains and handshake algorithms on supported clients. The recorded ECDHE sessions stay outside the RSA-only historical decryption assessment.
3. **Data responders** identify the periods and keys used by the legacy partner feed. They disable the old exchange and assess which previously recorded transfers would expose sensitive data.

All three dependencies involve RSA, yet the evidence needed to close them differs. One team verifies **issuer key rejection**, another verifies the **live authentication path**, and the third records **historical exposure**. Keep those conclusions separate in the incident record. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## What this means for you

If you use an affected service, follow its verified advisory and apply browser, operating system, and application updates from trusted distribution channels. If the service confirms credential exposure, change the affected credentials through its verified recovery process. If there are conflicting messages about an urgent security update, get to the vendor or service through a known route before acting.

If you operate a service, pick one critical transaction and write down **every key that establishes secrecy, authenticates the connection, signs the identity, or verifies a software update**. Record who controls each verifier and how it learns a replacement. Test the change while you have a trusted update path. The most useful preparation is evidence your system will accept the new trust and reject the old one. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST guidance on crypto agility](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## References

- [RFC 8017, RSA cryptography specifications](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, deprecation of obsolete TLS 1.2 and DTLS 1.2 key exchanges](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, internet X.509 certificate and CRL profile](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 Part 1 Rev. 5, key management](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, incident response recommendations](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, post-quantum transition guidance](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, considerations for achieving crypto agility](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
