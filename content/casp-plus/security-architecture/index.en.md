---
title: "CompTIA SecurityX (CAS-005): Security Architecture"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Study SecurityX architecture, secure delivery, Zero Trust, and PKI. Test access controls and degraded operation in a claims-service cutover."
genre: ["CompTIA SecurityX Course", "Security Architecture", "Zero Trust", "Cloud Security", "Secure SDLC", "Identity Management", "PKI", "CASP+", "Enterprise Security", "Cybersecurity"]
tags: ["CompTIA SecurityX", "CASP+", "CAS-005", "security architecture", "resilient systems", "SAST", "DAST", "IAST", "RASP", "SBoM", "Zero Trust", "microsegmentation", "SASE", "SD-WAN", "CASB", "container security", "PKI", "OCSP stapling", "DLP", "DMZ", "federation", "SCIM", "ABAC", "DevSecOps", "supply chain", "privacy by design"]
cover: "/img/cover/comptia-securityx-security-architecture-design.webp"
coverAlt: "A digital illustration of a modern security architecture featuring interconnected components like firewalls, VPNs, and API gateways on a dark background with vibrant colors."
coverCaption: "Master Security Architecture for the CAS-005 Exam"
---

[Click Here to Return To the CompTIA SecurityX Course Page](/casp-plus-start/)

**Security Architecture** is **27%** of the **CompTIA SecurityX (CAS-005)** exam, the second-heaviest domain and the one that shapes all others. This domain covers how you design systems that stay available, resist attack, and recover quickly. *At 27% and feeding directly into Security Engineering, spend solid time on Zero Trust, cloud architecture, and secure SDLC here.*

An architect makes trade-offs leadership can accept. You balance security against cost, performance, and usability, then place each control where it provides the most value. If Governance sets the risk appetite, Architecture decides how to satisfy it.

## Designing Resilient Systems

### Network Security Component Placement

You place controls where traffic flows so each inspects the traffic it is designed to handle.

| Component | Best placement | Role |
|-----------|---------------|------|
| **Firewall** | Network boundary and segment boundaries | Filters traffic by rule; stateful or stateless |
| **IPS** | Inline on critical paths | Detects and blocks attacks in real time |
| **IDS** | Tap or SPAN port | Detects and alerts without disrupting flow |
| **WAF** | In front of web and API servers | Inspects HTTP requests and applies configured application-layer rules |
| **VPN** | At the edge for remote and site-to-site | Encrypts traffic over untrusted networks |
| **NAC** | At access layer switches and wireless APs | Checks device health before granting network access |
| **API gateway** | In front of microservices | Enforces auth, rate limits, and input validation |
| **CDN** | At the global edge | Caches content; absorbs volumetric DDoS |
| **Proxy / web proxy** | Between users and internet | Inspects and filters outbound web traffic |

**WAF coverage depends on the enabled rules.** A rule for a common injection pattern gives no guarantee of full OWASP Top 10 coverage. Check which requests the [web application firewall](https://owasp.org/www-community/Web_Application_Firewall) inspects and which rules enforce a block.

**Check the observation point (2.1).** A network tap copies traffic from one link. A collector receives logs or flows from configured sources. An authorized vulnerability scanner assesses systems within its approved scope. A tap upstream of TLS termination sees encrypted application data. Use gateway and application logs to establish which account requested a record and whether the service allowed access. A web application firewall (WAF) alone offers no assurance of record-level authorization.

### Network Topology Patterns

The layout of your network defines what attackers can reach after compromising one component.

- A **DMZ** (demilitarized zone) isolates public-facing services from internal assets through separate network zones and access rules. One or more firewalls might enforce the boundaries. A DMZ breach still requires response because permitted paths, credentials, and misconfigurations might expose internal systems.
- A **screened subnet** uses a firewall or other filtering devices to separate outside, DMZ, and inside networks. Assess rule quality, independent failure modes, monitoring, and operational capacity before comparing designs.
- **Air-gapped networks** have no direct electronic connection to untrusted networks. Some high-assurance environments use them, subject to mission and system requirements. Removable media and maintenance paths still need controls.
- **VLANs** separate Layer 2 broadcast domains. Limit lateral movement with routing policy, ACLs, or firewalls between zones.

### Availability and Integrity Design

A single point of failure ends availability. You engineer it out through redundancy.

- **Load balancing** distributes traffic across servers and supports rolling deploys. A shared balancer still needs its own recovery or redundancy.
- **Active-active clustering** runs multiple nodes simultaneously and shares load. Check capacity under failure and how nodes coordinate state.
- **Active-passive clustering** keeps standby nodes for failover. Measure the switch time and check whether the standby holds current state.
- **Recoverability** requires tested backups and runbooks. Untested backups are assumptions, not assets.
- **Interoperability** uses open standards so heterogeneous components integrate without re-architecture.
- **Vertical scaling** adds RAM or CPU to one server. Fast but limited.
- **Horizontal scaling** adds service instances. Stateless workers may share traffic through a load balancer. Stateful services need a design for placement, consistency and recovery.

*Compare both designs against the same outage, capacity and consistency targets. Include shared dependencies and recovery effort in the cost estimate.*

### Decide which state survives failover (2.1)

A clerk saves an order on one application node. The next request reaches another node. **Session persistence** routes repeat visits to the original node while available. A node failure still loses a draft held only in its memory.

For a non-persistent worker, save the draft in a durable shared store before acknowledging the save. Stateful services also support horizontal scaling through replication or partitioning. Check consistency and recovery behavior. *After failover, the clerk should see one acknowledged order with the correct total.* Include the load balancer and shared store in the failure exercise.

**Check capacity per partition (2.1).** Each of two stateful partitions has a capacity of 300 records per second. Every second, fixed routing sends 350 records to one partition and 200 to the other. The total load of 550 fits the combined nominal capacity of 600. With empty queues and no drops, the busy partition accumulates 6,000 records in two minutes. Verify load distribution and queue recovery at each partition before accepting the design. [NIST SP 800-53 Rev. 5, CP-2(2)](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

## Security Throughout the Systems Life Cycle

### Application Security Testing in the Pipeline

You shift security left so defects are corrected when they cost the least to fix.

| Tool/Practice | Stage | What it examines |
|--------------|-------|-----------------|
| **SAST** (Static Analysis) | Pre-commit, CI | Source code before execution; finds injection, hardcoded creds |
| **DAST** (Dynamic Analysis) | Staging | Running app from outside; simulates external attacker |
| **IAST** (Interactive) | QA testing | Agent inside a running app during test execution |
| **RASP** (Runtime Protection) | Production | Intercepts and blocks attacks inside the running process |
| **SCA** (Software Composition Analysis) | CI/CD | Third-party libraries for known CVEs |

The **CI/CD pipeline** itself is a high-value attack target because it has build and deploy authority. You protect it by requiring signed commits, limiting access to secrets, enforcing branch protection, and scanning pipeline configurations.

You generate an **SBOM** (Software Bill of Materials) for every release so you can quickly identify and patch when a transitive dependency has a new CVE.

### Verify a two-person approval rule (2.2)

A payment service must reject self-approval. A **formal method** such as model checking evaluates whether any allowed sequence in a specified model violates this rule. The result depends on the model. Compare the deployed service with the same requirement.

| Check | Expected evidence |
|---|---|
| **Unit test** | The policy function rejects matching requester and approver identities. |
| **Integration test** | The identity service and payment application agree on the person behind each account. |
| **Regression test** | A prior defect involving two aliases for one person stays fixed after each release. |
| **Canary release** | A small approved group receives the change first. Pause expansion on any self-approval or excessive rejection of valid payments. |

Require an automated retest after fixes. If legitimate approvals stall, review identity matching and the user prompts before relaxing separation of duties. For hardware-backed approvals, verify the certification scope against the deployed device model, firmware and operating mode.

### Supply Chain and Hardware Assurance

You verify software and hardware integrity across the supply chain.

- **Signed software** uses a trusted signing key and signature verification to check integrity and the signer identity. Validate who controls the key before treating the signer as the software source.
- **Hardware attestation** compares measured state against an approved baseline. TPM measurements alone do not establish that every hardware component is genuine.
- **End-of-life planning** schedules hardware replacement before vendor support ends, removing unpatched risk.
- **Secure boot process** validates firmware and bootloader signatures before executing them.

## Zero Trust Architecture

**Zero Trust** removes implicit trust based on network location. You verify every request using identity, device posture, and context. The principle is: *never trust, always verify*.

| Zero Trust Component | What it does |
|--------------------|-------------|
| **Segmentation** | Divides the network into zones with separate policies |
| **Microsegmentation** | Isolates individual workloads with per-workload policies, limiting lateral movement |
| **SASE** | Combines SD-WAN and security services (CASB, SWG, ZTNA) in the cloud |
| **SD-WAN** | Routes traffic intelligently across links with built-in security policy |
| **ZTNA** | Replaces VPN with identity-based, per-session access to specific applications |

In Zero Trust, **subject-object relationships** define which identities (subjects) may perform which actions on which resources (objects). Access is granted at the smallest possible scope for the shortest necessary time.

### Policy Decision and Enforcement Points

Zero Trust frameworks separate two roles:

- **Policy Decision Point (PDP)** evaluates access requests against policy.
- **Policy Enforcement Point (PEP)** enforces the decision close to the resource.

An attacker who compromises a workload in a Zero Trust environment can only reach what that workload's identity is permitted to reach — not the entire flat network.

### Set a data perimeter for remote work (2.6)

An always-on VPN keeps a managed device on a designated network path. **Continuous authorization** also checks whether the device still meets policy and whether the requester still holds the necessary role. Require current device attestation, validate the API audience and restrict exports to approved storage destinations.

**Deperimeterization** shifts enforcement closer to the resource as work moves beyond the office. Software-defined networking separates control decisions from packet forwarding. Use those controls to isolate the reporting service in a secure zone. If a device falls out of compliance during a session, deny the next restricted export even while the tunnel stays connected.

## Cloud Security Architecture

You design cloud capabilities consistent with the **shared responsibility model**: the cloud provider secures the physical infrastructure and managed services; you secure the configuration, data, and access.

| Cloud Security Control | Purpose |
|-----------------------|---------|
| **CASB** | Cloud Access Security Broker — applies policy between users and cloud apps |
| **Shadow IT detection** | Discovers unsanctioned cloud services employees adopt without approval |
| **CSPM** | Cloud Security Posture Management — finds misconfigurations like open S3 buckets |
| **Container security** | Scans images, limits privileges, applies network policies between pods |
| **Serverless security** | Focuses on code, input validation, and IAM because the OS is abstracted away |
| **CWPP** | Cloud Workload Protection Platform — protects VMs, containers, and functions at runtime |

For a direct cloud provider comparison, see [AWS vs Azure vs Google Cloud](/articles/aws-vs-azure-vs-google-cloud-platform/).

### Multi-Cloud and Hybrid Design

Multi-cloud introduces sprawl and inconsistent identity. You address it by:

- Federating identity so users authenticate once and reach all clouds.
- Maintaining a consistent network security policy across providers using infrastructure as code.
- Centralizing logging and monitoring so you have one view of events across environments.

### Assign cloud control ownership (2.5)

A company moves invoice processing to a managed container service. Use **Terraform** to describe the network and storage resources and **Ansible** to apply approved settings to customer-managed hosts. Review the proposed changes before deployment. Compare provider-included licenses with customer-managed entitlements before scaling. For customer-managed encryption keys, assign owners for rotation, recovery access and incident response. For provider-managed keys, check the service’s recovery commitments.

| Control | Example and verification |
|---|---|
| **Proactive** | Review package updates, orchestration permissions and the private connection from the office before adoption. Trace the expected request path. |
| **Preventive** | Reject public storage policies. Require each serverless function to use its own scoped identity. Enforce API authorization and rate limiting on the customer path. |
| **Detective** | Compare deployed storage permissions with the approved plan. Correlate API logs and object reads to distinguish possible exposure from confirmed disclosure. |

A private connection still needs access checks. If a scheduled function reads invoices successfully but staff requests fail, compare the two identities and their authorization decisions before changing network policy.

## Access, Authentication, and Authorization

### Identity Federation and SSO

You design identity so employees authenticate once and access all systems.

- **Federation** extends trust across organizational boundaries using SAML assertions or OIDC tokens. A healthcare provider can federate with a partner lab without sharing passwords.
- **SSO** lets participating apps reuse authentication from a trusted identity provider. Each relying party checks its intended assertion or token.
- **SCIM** (System for Cross-domain Identity Management) automates account and group updates across connected systems. Verify session revocation and check systems outside the connector's scope.

**Measure revocation (2.4).** Treat removal within minutes as a target. A SCIM acknowledgment records a provisioning result. Verify when each application denies a new sign-in and when existing sessions lose access. Record both times. [SCIM user schema](https://www.rfc-editor.org/rfc/rfc7643#section-4.1.1) and [NIST session requirements](https://pages.nist.gov/800-63-4/sp800-63b.html)

**Check each relying party (2.4).** Single sign-on reuses an authenticated session. Each application should validate the issuer and its own intended audience. Provisioning schedules, connector errors and existing application sessions affect removal time. After a role change, compare directory state, downstream entitlements and a request from an existing session.

For example, payroll and benefits use separate [OpenID Connect clients](https://openid.net/specs/openid-connect-core-1_0.html). If an ID token lists only payroll in its audience (`aud`), benefits must reject the token even when both applications trust the same identity provider.

**Record three offboarding results (2.4).** The directory disables a user at 09:00. A connector confirms the payroll account update at 09:02, a new sign-in is denied at 09:03, and an existing browser session still reads a payslip at 09:07. Record the connector update and new sign-in denial as confirmed. Mark revocation of the existing session as failed. Ask the application owner to revoke the session and confirm a subsequent request is denied.

### Reconcile physical and logical access (2.4)

An employee uses self-provisioning to request laboratory access. The **identity provider** authenticates the employee. The **service provider** checks the resulting assertion and grants only approved application permissions. Issue a door badge and a client authentication certificate through separate workflows. A server certificate identifies the service to its clients.

Use **rule-based access control** to deny entry outside approved shifts. Add conditional access for device health on the reporting application. During an access attestation, ask the lab owner to review both the badge list and application grants. If a transfer ends lab duties, revoke both forms of access and verify the outcomes in separate audit logs.

### Authorization Models

| Model | How it assigns access | Best for |
|-------|----------------------|---------|
| **RBAC** | Roles assigned to users; permissions assigned to roles | Stable, well-defined job functions |
| **ABAC** | Policy rules evaluate attributes of user, resource, and environment | Fine-grained, context-sensitive access |
| **MAC** | System enforces labels; users cannot override | Classified environments |
| **DAC** | Resource owner grants access | Sharing within a team |

*ABAC is the most flexible model. It can incorporate time of day, device posture, and data classification into a single access decision. The exam may present a scenario where coarse RBAC is insufficient and ABAC is the correct answer.*

**Attest effective access (2.4).** A reviewer's direct role grants read access and an inherited group grants approval. The service combines the grants, while policy assigns review and approval to different people. Hold the attestation. Trace group membership, correct the excess grant and verify read still succeeds and approval is denied. [NIST SP 800-53 Rev. 5, AC-2 and AC-5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)

### PKI Architecture

You design a certificate hierarchy that balances security with operational manageability.

- A **root CA** sits offline and signs only intermediate CA certificates. Keeping it offline protects the root key.
- **Intermediate CAs** issue end-entity certificates and can be revoked without replacing the root.
- **Certificate revocation** uses CRL (Certificate Revocation List) or OCSP (Online Certificate Status Protocol).
- **OCSP stapling** lets a web server attach a signed, pre-fetched OCSP response to the TLS handshake, eliminating the delay of a client making its own revocation check.

```bash
# Check OCSP stapling on a live server
openssl s_client -connect example.com:443 -status -servername example.com </dev/null 2>/dev/null \
  | grep -A 5 "OCSP"
```

## Data Security Design

You protect data by classifying it and controlling where it goes.

| Classification Level | Typical Label | Controls Required |
|---------------------|--------------|-------------------|
| **Public** | Unrestricted | Basic integrity |
| **Internal** | Company use only | Access control, encryption in transit |
| **Confidential** | Need-to-know only | Strong access control, encryption at rest and in transit |
| **Restricted** | Regulated or top-secret | MFA, detailed audit logging, DLP |

- **Data labeling** tags data at creation or classification so controls apply automatically as data moves.
- **DLP** (Data Loss Prevention) monitors data in use, in motion, and at rest, blocking transfers that violate policy.
- **IRM / DRM** (Information Rights Management) enforces access policy inside documents regardless of where they travel.
- **Third-party data sharing** requires contractual controls and technical enforcement such as API-level inspection.

### Measure a hybrid data control (2.3)

A legacy billing server sends invoices to a partner through a cloud gateway. Restrict the server to required services, disable unused components and assign an owner to unresolved vulnerabilities. These hardening steps reduce the attack surface. Place a sensor at the handoff and send gateway decisions to centralized logging. Alert on missing sensor reports and compare the gateway’s view with partner receipts.

Run data discovery on a test share and label synthetic invoices **Restricted**. Check the stored copy and the exported copy. If the gateway blocks 18 of 20 prohibited transfers, the observed block rate is **90%**. Trace the two misses for lost tags or uncovered routes. Repeat with permitted files to measure false blocks separately.

### Privacy by Design

You integrate privacy into system design from the start.

- **Data minimization** — collect only what you need.
- **Purpose limitation** — use data only for stated purposes.
- **Storage limitation** — delete data when the purpose is fulfilled.
- **Privacy-Enhancing Technologies (PETs)** include differential privacy, homomorphic encryption, and tokenization.

## Architecture Exam Tips

- DMZ questions: compare trust boundaries and effective rules. Two firewalls do not guarantee better security if both share mistakes or fail open.
- Zero Trust vs. perimeter: the exam often presents a scenario where VPN and perimeter tools are insufficient. ZTNA and microsegmentation are the correct answers.
- Active-active vs. active-passive: choose active-active for performance, active-passive for simplicity.
- RBAC vs. ABAC: when coarse role assignment fails, ABAC provides the fine-grained control.
- OCSP stapling is the performance-friendly revocation check method — it appears on the exam regularly.

## Decide whether a second region improves availability

Two regions each handle **600 requests per second**. Normal demand totals 900. On loss of one region, the survivor falls short by 300 requests per second. *A successful health check leaves this capacity gap unresolved.*

| CAS-005 decision | Evidence to request |
|---|---|
| **2.1 Resilience** | Demonstrate the survivor handles peak demand or define which lower-priority work waits. Include shared dependencies such as name resolution and identity. |
| **2.2 Lifecycle** | Put the capacity target and rollback trigger in requirements. Repeat the failure exercise after major releases. |
| **2.3 Control placement** | Trace the secondary ingress path through inspection and authorization. Compare both regions' effective rules. |
| **2.5 Cloud design** | Verify regional quotas, permitted data locations and access to replicated keys and backups before directing traffic to the standby. |
| **2.6 Zero trust** | During a policy service outage, deny new privileged requests without a valid decision. Define explicit expiry and revocation rules for any cached decisions. |

## Compare proxy paths, testing, certificates, and data remanence

A forward proxy mediates client requests to external services. A reverse proxy sits in front of servers and routes or filters inbound requests. A CASB may operate through API integrations, a proxy path, or both. API mode can inspect data stored in a cloud service; proxy mode can enforce policy on traffic in transit. Confirm which mode is deployed and which activity it observes.

Linting checks source or configuration for patterns and structural issues. Regression testing checks that changes preserve expected behavior. Neither substitutes for the other. In PKI, a registration authority (RA) verifies identity or request details under the certificate authority's policy. Certificate templates and usage extensions specify permitted key purposes and issuance conditions. Review them as part of the trust path.

Data remanence is residual information left after ordinary deletion or reformatting. Define a media-specific sanitization and verification process for data-bearing systems and cloud resources. A CASB finding or delete request does not by itself prove every retained copy is sanitized.

### Specify when a session needs another check (objectives 2.2 and 2.6)

A **functional requirement** states what the service does. For example, require fresh authentication before approving a payment from a newly enrolled device. A **nonfunctional requirement** states a measurable quality target. For example, return 95% of policy decisions within two seconds at the expected peak load.

For context-based reauthentication, compare a routine request from an enrolled device with a sensitive request after a device change. Verify the second request waits for the required check. If the identity service is unavailable, keep the payment pending.

## Verify the Control at Its Point of Enforcement (2.1 to 2.3)

Write a check for each kind of requirement. The approval service **must reject** a requester approving their own transaction. That is a functional requirement. The service **must return** a policy decision within the agreed latency under a stated load. That is a nonfunctional requirement. A formal property describes the rule precisely enough to check, while pipeline tests and post-deployment evidence show what the implementation does. Rerun the denied and accepted cases after every policy change.

Place a network tap where it observes the permitted flow between a collector and the legacy service. Give the collector an independent source identifier. Check whether it sees the relevant path during failover. If the cloud route changes without moving the sensor, the missing signal might indicate an observation gap. Compare observations with logs and the approved topology before changing rules.

Classify information according to its business and legal requirements. Apply a tag that retains the label through approved storage and partner integration. Assess whether the enforced control covers the intended path, whether sensors report, and whether responses happen inside the agreed time. Review detection metrics alongside false blocks and unobserved transfers.

## Trace Identity and Authority Through Cloud Services (2.4 to 2.6)

A certificate authority issues the credential, with a registration authority validating the request under the issuance policy. In a TLS deployment, check the certificate type, subject alternative name, extended key usage and trust chain. Record issuance, renewal and revocation as lifecycle events. For staff and contractors, record both badge and system access and reconcile active credentials with approved access after a transfer.

An API-based cloud security control inspects configuration or events through approved service interfaces. A proxy-based control enforces policy on traffic which passes through the proxy. Use both views when a hosted application has browser use and workload-to-workload access. Check package and image versions against running containers after an orchestration update. Verify which controls the provider owns and which depend on customer identity, service configuration and logging.

For a data perimeter, define the subject, object, operation and allowed context. Inventory the requesting asset and confirm its device posture under current policy. Check the service's API integration with an allowed transaction and a denied synthetic transaction. Keep the enforcement event and application response in the same verification record.

### Compare an approval rule with the checkout experience (2.2)

A payment service requires independent approval. Compare repeated sign-in prompts with a single confirmation displaying the payment amount, recipient and requester. Preserve the separation rule in both designs. Measure legitimate completion rates and the frequency of mistaken approvals before adopting a workflow.

Apply coding standards and linting to the policy code. Keep the unit, integration and regression results as separate release evidence. When a vulnerability or missed test escapes a release, add a check for the observed failure and verify the check rejects the affected build before testing the replacement.

### Check a certificate template before issuance (2.4)

Restrict enrollment by approved role and record permitted subjects, extensions, key use and validity in the certificate template. Test whether a lab device receives only a client authentication certificate and whether the reporting service rejects a credential with the wrong issuing chain or key usage. Check renewal too. A working first enrollment leaves automated renewal untested.

### Check the controls behind a second deployment (2.1, 2.3 and 2.5)

Two regions depend on one load balancer. Test the loss of that shared component as well as a region outage. A replacement must support the upstream services’ configured protocol versions and health checks. Verify the supported combinations before counting either region as independently recoverable.

Compare authenticated scan results with the approved inventory. A scan that reached 18 of 20 systems leaves two systems unverified. Document exclusions and verify whether a scan credential failure explains the gap. If proxy or identity logs show a previously unknown hosted tenant, compare the tenant with the approved service inventory and confirm ownership before changing access.

Record the approved container image digest from the delivery pipeline. Compare it with the requested revision and the images running across the orchestrator’s replicas. Pause expansion if some replicas report an unapproved digest. For an unsupported component awaiting replacement, name the retirement owner and restrict permitted connections until the replacement passes the same checks.

## Test two cloud policy paths

**Cloud access security broker (2.5).** A project team requires a cloud service to reject external sharing of restricted files before any guest receives permission. In a test tenant, the team uses synthetic files and a test guest. The broker inspects browser traffic through a proxy and checks stored permissions through a scheduled API integration.

| Test | Service audit record | Broker evidence |
|---|---|---|
| Browser shares a restricted file | No guest permission created | Proxy blocked the request |
| Scheduled job shares a restricted file | Guest permission active from 09:02 until 09:10 | API check found and removed permission at 09:10 |
| Browser shares an approved public file | Guest permission created | Proxy permitted the request |

*Does the design meet the requirement?* **No.** The proxy enforced the browser rule. The API check corrected the scheduled job’s grant after **eight minutes of exposure**. The permission record alone leaves actual guest access unknown. Review file access logs separately.

Require the cloud service to reject restricted grants from the job at creation. Repeat all three tests. Expect no guest grant for either restricted file and a working share for the public file.

## Test degraded mode for claims (2.1 and 2.2) {#test-claims-degraded-mode}

During the [claims migration](/casp-plus/governance-risk-compliance/#set-claims-cutover-limits), the status page may stay available when the approval policy service is unavailable. The release plan sets two independent requirements. Authorized status lookups must succeed on at least 99% of attempts during a controlled outage trial. The application must keep approvals pending whenever a current authorization decision is unavailable.

| Supplied staging test | Result |
|---|---|
| Status lookups during the policy-service outage | 118 of 120 replies met the status check. |
| Authorized approval with the policy service healthy | A new approved claim appeared in the authoritative claim ledger. |
| Approval without a current decision, request C31 | The screen showed pending and the claim ledger recorded pending. |
| Approval without a current decision, request C32 | The screen showed pending and the claim ledger recorded approved. |

**Worked decision.** Hold the release. The availability result is **98.33%**. The sample needs at least **119 successful lookups** to meet 99%. C32 fails the independent authorization requirement because the business record says approved. Compare both the screen and ledger for every retest. Check a permitted approval with a healthy policy service, pending results while the dependency is unavailable, and a return to normal operation after recovery. Keep the 25-minute read-only limit in the change plan.

Trace the failed result to the [effective policy on each worker](/casp-plus/security-engineering/#verify-claims-policy-rollout).

## Next Steps

With the architecture designed, move to [Security Engineering](/casp-plus/security-engineering/) to implement these controls. Then cover [Security Operations](/casp-plus/security-operations/) to run them. Return to [Governance, Risk, and Compliance](/casp-plus/governance-risk-compliance/) for the business context that drives architecture decisions, and to the [CompTIA SecurityX Course](/casp-plus-start/) for the full domain overview.
