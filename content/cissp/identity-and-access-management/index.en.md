---
title: "ISC2 CISSP: Identity and Access Management (IAM)"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master Identity and Access Management for the ISC2 CISSP exam. Learn physical and logical access control, authentication strategy, federation, authorization models, and the identity lifecycle."
genre: ["ISC2 CISSP Course", "Identity Management", "Access Control", "Authentication", "Federation", "ISC2 Certification", "Information Security", "RBAC", "MFA", "Cybersecurity"]
tags: ["ISC2 CISSP", "CISSP", "identity and access management", "IAM", "authentication", "MFA", "SSO", "federation", "RBAC", "MAC", "DAC", "ABAC", "provisioning", "access control"]
cover: "/img/cover/isc2-cissp-identity-access-management-illustration.webp"
coverAlt: "An illustration showing interconnected devices and systems representing identity and access management, with user authentication interfaces and multi-factor authentication symbols on a dark background."
coverCaption: "Master Identity and Access Management for the CISSP Exam"
---

[Click Here to Return To the ISC2 CISSP Course Page](/cissp-start/)

**Identity and Access Management** is **13%** in the April 2024 CISSP outline and **13.6%** in the April 2027 outline. This module covers how you prove who someone is and control what they can reach across the full identity lifecycle. *Access control models are a frequent exam topic, so know each one's differences and who sets the permissions.*

**Exam date.** The 13% weight above follows the April 15, 2024 outline. The outline effective April 15, 2027 assigns **13.6%** to this domain.

Access control answers three questions for every request: who are you, what are you allowed to do, and is this attempt accountable. Get identity wrong and every other control fails, because an attacker with valid credentials walks through your defenses unchallenged.

## Identity and Access Concepts

You separate four distinct steps. The exam tests whether you can tell them apart.

| Step | Question answered | Example |
|------|-------------------|---------|
| **Identification** | Who do you claim to be? | Entering a username |
| **Authentication** | Can you prove it? | Entering a password and an OTP |
| **Authorization** | What are you allowed to do? | Read a file but not delete it |
| **Accountability** | Who did what? | Audit logs tie actions to a user |

You control both **physical access** to facilities, devices, and media, and **logical access** to systems, applications, and data. Strong identity covers people, devices, and services alike.

## Authentication Strategy

You authenticate using one or more **factors**. Combining factors from different categories gives **multi-factor authentication (MFA)**.

| Factor | Category | Examples |
|--------|----------|----------|
| **Something you know** | Knowledge | Password, PIN, security question |
| **Something you have** | Possession | Hardware token, smartphone, smart card |
| **Something you are** | Inherence | Fingerprint, face, iris |
| **Somewhere you are** | Location | GPS, network location |

True **MFA** combines categories. A password plus a PIN is *not* MFA because both are knowledge factors. A password plus a hardware token is MFA.

**Passwordless** authentication removes the weakest factor, the password, and uses possession and inherence instead. **FIDO2** and **passkeys** use public-key cryptography so no shared secret can be phished or stolen from a server. For traditional passwords, follow strong practices covered in [how to create strong passwords](/articles/how-to-create-strong-passwords/).

**Check how the passkey verifies the user.** The credential demonstrates control of the enrolled key. A local PIN supplies a knowledge check. A fingerprint supplies an inherence check. Verify the relying party’s user-verification policy before counting the factors.

Biometric systems are rated by two error types. The **False Acceptance Rate (FAR)** measures impostors let in. The **False Rejection Rate (FRR)** measures valid users turned away. The **Crossover Error Rate (CER)**, where FAR equals FRR, measures overall accuracy, and a lower CER is better.

**Count independent factors (5.2).** Treat network location as a risk signal. A password from the office still supplies only one authentication factor. A passkey with required local user verification pairs possession of the authenticator with a PIN or biometric. Check the verification requirement before counting factors. Review identity proofing during enrollment and recovery as well.

## Federated Identity

**Federation** lets one set of credentials work across organizations and services.

- **Single Sign-On (SSO)** lets a user authenticate once and reach many systems without logging in again.
- **Federated Identity Management (FIM)** extends that trust across organizational boundaries.

| Protocol | Use |
|----------|-----|
| **SAML** | XML-based federation for enterprise web SSO |
| **OAuth 2.0** | Delegated authorization, granting apps limited access |
| **OpenID Connect** | Authentication layer built on OAuth 2.0 |
| **Kerberos** | Ticket-based authentication on internal networks |

*SSO is a convenience and a risk: one compromised credential reaches everything, so you pair it with strong MFA.*

## Authorization Mechanisms

**Authorization models** decide who sets permissions and how the system enforces them. This is the most tested concept in the domain.

| Model | Who decides access | Best for |
|-------|--------------------|----------|
| **DAC** (Discretionary) | The data owner | Flexible business environments |
| **MAC** (Mandatory) | The system, via labels and clearances | Military and classified data |
| **RBAC** (Role-Based) | Roles assigned to job functions | Most enterprises |
| **Rule-Based** | Global rules, like firewall ACLs | Network and time-based access |
| **ABAC** (Attribute-Based) | Attributes of user, resource, and context | Dynamic, fine-grained access |
| **Risk-Based** | Real-time risk score | Adaptive authentication |

**DAC** lets owners share their own resources, which is flexible but prone to mistakes. **MAC** enforces labels the user cannot override, which is rigid but strong. **RBAC** scales well because you manage roles, not individuals. **ABAC** is the most granular, evaluating attributes like department, device, time, and location at request time.

## Identity and Access Provisioning Lifecycle

You manage identity from hire to retire so access always matches the current role.

1. **Provisioning** grants access when a user joins, ideally automated from an HR system.
2. **Role transitions** adjust access when a user changes jobs. *Access creep* happens when you add new access but never remove the old, so you review at each move.
3. **Deprovisioning** removes all access the moment a user leaves. A forgotten account is a standing door for an attacker.
4. **Access reviews** periodically recertify that each user still needs their access.

Watch for **privilege escalation**, where a user gains rights beyond their role. *Vertical* escalation moves from a normal user to admin. *Horizontal* escalation moves to another user's access at the same level. Least privilege and regular reviews shrink this risk.

### What happens to an existing session after a transfer?

An employee signs in through a trusted identity provider, then loses the finance role. **Federation (5.3)** establishes which identity claims the application accepts. The application still controls invoice access.

A **policy decision point (5.4)** evaluates the current role and resource. The **policy enforcement point** blocks or permits the export. For an urgent removal, revoke applicable sessions and check both an existing session and a fresh sign-in. Record any delay from cached decisions or token lifetime. Review physical badges, delegated service access and temporary privileges separately (5.1 and 5.5).

## Authentication Systems

You implement authentication across three environments and keep them consistent.

- **On-premises** systems use directory services like Active Directory with Kerberos and LDAP.
- **Cloud** systems use identity providers like Entra ID, Okta, or Google with SAML and OIDC.
- **Hybrid** systems sync identities between on-prem and cloud so users get one consistent identity everywhere.

A centralized identity provider with MFA and conditional access reduces the attack surface across all three.

## Govern password vaults and privileged shell access (5.2 and 5.5)

A password vault centralizes privileged secrets, access approvals, rotation, and auditing. Assign named owners, separate duties, restrict retrieval, and test emergency access. Avoid shared untracked credentials.

On Unix-like systems, `sudo` delegates selected commands under policy. Use named identities, narrowly scoped rules, command and session logging where supported, and periodic review. Root access should remain attributable to an accountable person and ticket or task.

## Enroll a partner technician (5.1 through 5.6)

A hospital grants a technician remote support access. During **registration**, record the sponsor and requested role. During **identity proofing**, verify the applicant against trusted evidence. Bind an authenticator to the verified account, then require a successful sign-in before granting access.

The partner’s on-premises identity provider authenticates the technician. The hospital’s cloud application checks the trusted issuer, intended audience and validity period before mapping the partner group to a local support role. A separate facilities approval governs entry to the equipment room.

Apply **authentication, authorization and accounting (AAA)** to the support session. Verify identity, limit actions to the assigned equipment and record the actor, action, result and time. At expiry, check a denied sign-in to the support application and review any service identities the technician managed.

### Separate enrollment from elevation (5.2 and 5.5)

**Just-in-time (JIT) provisioning** creates a local account at the first qualifying federated sign-in. **JIT privileged access** grants an approved role for a limited period. A technician with an existing support account receives maintenance rights for 30 minutes. At expiry, verify the technician still sees routine status information. Confirm the application denies privileged changes even from an open session.

*Who owns the nightly diagnostics job after the technician leaves?* Give the **service account** a named owner and only the permissions the job needs. Inventory dependent jobs before rotating credentials. Confirm the next scheduled run succeeds and retire unused accounts after checking dependencies.

## Verify passkey enrollment (April 2027 objective 5.2) {#verify-passkey-enrollment-april-2027-objective-56}

**Fast Identity Online (FIDO)** standards support passwordless sign-in with passkeys. A local PIN or biometric check unlocks the authenticator when user verification is required. The portal receives a signed response with a verification flag. The platform and authenticator handle the local PIN or biometric check.

WebAuthn lets a relying party register and verify a public-key credential scoped to that relying party. A passkey is a credential used through this sign-in mechanism. Verify enrollment under the intended account and check the relying party, user-verification policy and recovery mechanism before permitting access. [W3C Web Authentication specification](https://www.w3.org/TR/webauthn-3/)

**Decision check.** An employee successfully enrolls a passkey for a test portal, but the help desk still offers a weaker recovery path for the production account. Verify separate production enrollment and review the help desk identity check. Record a successful sign-in and an approved recovery test.

## Test a technician’s access under the April 2027 outline

- **Protect the identity (5.1).** A technician’s permission to view equipment status gives no authority to create another identity or reset a colleague’s authenticator. Review who holds those rights and revoke them when the assignment ends.
- **Compare access decisions (5.4).** Rule-based access control (RuBAC) enforces a fixed maintenance window. Risk-Adaptable Access Control (RAdAC) weighs operational need against current security risk. For a device with an overdue security check, policy might defer routine work but permit supervised, read-only diagnostics during a patient safety incident.
- **Review privileges (5.5).** Apply the principle of least privilege (PoLP) to administrator groups. Compare approved membership periods with audit records of privileged actions. Review system and service accounts against their current duties and owners, even when no employee signs in.

*Does a successful sign-in prove the application enforces the support role?* **Test authentication and authorization separately (5.6).** In a test account, sign in with the enrolled passkey. Verify access to assigned equipment status and a denial for an unrelated billing record. Match both results to the account, requested resource and time in the audit log.

### Reconcile an access decision with the result

**April 2024 and April 2027.** Both outlines cover authorization mechanisms in **5.4**. April 2024 calls **5.6** authentication systems. April 2027 explicitly includes authorization in **5.6** and names **Risk-Adaptable Access Control (RAdAC)** in **5.4**.

A dispatcher signs in successfully during a storm exercise. A fixed rule prohibits downloads on shared terminals. The emergency policy weighs rescue urgency against device risk and permits supervised viewing of a synthetic route list. The download restriction still applies.

| Request | Policy decision point | Observed result at the application |
|---|---|---|
| A, supervised view | Permit | Route list appears |
| B, download | Deny | A file containing the routes reaches the terminal |

*Does the application pass?* **No.** The risk decision permits viewing only. The policy decision for B was correct, but the enforcement point failed to stop delivery. Hold the release. Match both request IDs to the decision and delivery logs. After correction, repeat both requests and require a working view with no file delivered for B.

## Next Steps

With identity controlled, continue to [Security Assessment and Testing](/cissp/security-assessment-and-testing/) to verify access controls work, then [Security Operations](/cissp/security-operations/) to run them day to day. Review the network controls in [Communication and Network Security](/cissp/communication-and-network-security/) and return to the [ISC2 CISSP Course](/cissp-start/).
