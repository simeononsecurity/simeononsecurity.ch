---
title: "ISC2 CISSP: Software Development Security"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master Software Development Security for the ISC2 CISSP exam. Learn the secure SDLC, maturity models, security controls in development, assessing software security, and secure coding standards."
genre: ["ISC2 CISSP Course", "Software Development Security", "Secure SDLC", "DevSecOps", "Application Security", "ISC2 Certification", "Information Security", "Secure Coding", "CI/CD", "Cybersecurity"]
tags: ["ISC2 CISSP", "CISSP", "software development security", "SDLC", "DevSecOps", "CMM", "SAMM", "secure coding", "API security", "SAST", "DAST", "SCA", "IAST", "CI/CD", "code repositories"]
cover: "/img/cover/isc2-cissp-software-development-security-sdlc.webp"
coverAlt: "An illustration showing the software development lifecycle with stages like planning, coding, testing, and deployment, featuring vibrant colors and security elements against a dark background."
coverCaption: "Master Software Development Security for the CISSP Exam"
---

[Click Here to Return To the ISC2 CISSP Course Page](/cissp-start/)

**Software Development Security** is **10%** in the April 2024 CISSP outline and **11.2%** in the April 2027 outline. This module covers building security into software and judging the safety of code you buy or borrow. *Security is cheapest when designed into the development process from the start, so the exam rewards "shift left" thinking.*

The **10%** weight follows the April 2024 outline. For exams starting April 15, 2027, use **11.2%** and the [updated CISSP study guide](/cissp-start/#prepare-for-the-april-2027-cissp-outline).

Most breaches trace back to a software flaw someone could have caught earlier. A bug found in design costs little to fix. The same bug found in production costs a hundred times more and may already be exploited. This domain teaches you to find flaws early and keep them out.

**Treat the opening comparison as illustrative.** Incident prevalence and repair costs depend on the dataset, system and release. Measure stage of detection, rework and production impact before using a cost ratio in a business case.

## The Secure Software Development Life Cycle

The **SDLC** is the process you follow from idea to retirement. You add security to every phase rather than testing at the end.

| Phase | Security activity |
|-------|-------------------|
| **Requirements** | Define security and privacy requirements |
| **Design** | Threat model the architecture |
| **Development** | Apply secure coding standards |
| **Testing** | Run SAST, DAST, and security tests |
| **Deployment** | Harden the configuration |
| **Maintenance** | Patch and monitor |

You apply this within a development methodology:

- **Waterfall** moves through phases in sequence. It is predictable but slow to change.
- **Agile** delivers small increments in short sprints with constant feedback.
- **DevOps** unites development and operations to ship faster with automation.
- **DevSecOps** builds security into DevOps so every commit is tested for flaws. *Security becomes everyone's job, not a final gate.*
- **Scaled Agile Framework (SAFe)** coordinates Agile across large organizations.

## Maturity Models

You measure how mature your development process is so you can improve it deliberately.

| Model | Focus |
|-------|-------|
| **CMM** (Capability Maturity Model) | Overall process maturity, from initial to optimizing |
| **SAMM** (Software Assurance Maturity Model) | Security practices across the SDLC |

For current **CMMI** maturity terminology, levels 1 through 5 are **Initial**, **Managed**, **Defined**, **Quantitatively Managed**, and **Optimizing**. Older CMM material uses different labels. Keep the model and version attached to any maturity claim. [CMMI's level definitions](https://dev.cmmiinstitute.com/learning/appraisals/levels) and [OWASP SAMM](https://owasp.org/projects/samm) describe different assessment systems.

## Security Controls in Development Ecosystems

You secure the tools and environment, not just the code.

- **Programming languages** carry different risks. Memory-unsafe languages like C allow buffer overflows, while managed languages reduce that class of bug.
- **Libraries and dependencies** can introduce vulnerabilities you did not write. You track and update them.
- **CI/CD pipelines** automate build, test, and deploy. You secure the pipeline because it has access to everything.
- **Code repositories** hold your source. You protect them with access control, branch protection, and secret scanning, as compared in [best code repositories](/articles/best-code-repositories-comparison/).
- **Configuration management** keeps environments consistent and auditable.

```bash
# Scan project dependencies for known vulnerabilities
npm audit

# Prevent secrets from entering a repository with a pre-commit scan
git secrets --scan
```

### Audit a runtime change (8.1 through 8.3)

**Continuous integration** builds and tests merged changes. **Continuous delivery** keeps a tested release ready for deployment. A manual production approval fits this model. Continuous deployment automates release when the required checks pass.

A team upgrades the invoice worker’s **runtime** without changing application code. Record the old and new runtime versions, reviewer, build identifier and deployment time. Run the existing invoice authorization tests against the new runtime and compare error logs with the prior release.

*Which evidence shows the approved runtime reached production?* Match the **running artifact** to the approved build record, including the runtime version. If production still uses the old version, investigate the deployment before closing the change.

## Assessing Software Security Effectiveness

You test software with several methods because each finds different flaws.

| Method | What it does | When it runs |
|--------|--------------|--------------|
| **SAST** | Static analysis of source code | Before running, in the pipeline |
| **DAST** | Dynamic testing of a running app | At runtime, black-box |
| **SCA** | Software composition analysis of dependencies | Continuously |
| **IAST** | Interactive analysis from inside a running app | During testing |

**SAST** finds some flaws early but produces false positives. **DAST** observes the paths exercised during testing. **SCA** flags known issues in identified dependencies. Combine the methods with code review, architecture review, and focused tests. No combination guarantees full coverage.

### Match application tests to a release

**April 2024 and April 2027, objective 8.2.** A release gate requires static analysis of the approved source and a running test of the export feature. The brief says a reporting user must receive a sample export and an unassigned user must receive a denial with no export. Both requests use fictional records in an approved test environment.

| Evidence | Target and scope |
|---|---|
| **Static report** | No high-severity findings in the approved source revision |
| **Dynamic report** | No findings on the current release candidate. The run covered the sign-in page only. |
| **Export test** | Both expected outcomes passed on the previous release candidate |

**Keep the release gate open.** Static analysis and sign-in testing cover different parts of the requirement. The export result belongs to an earlier build. Repeat both export checks on the current candidate. Record the build identity, test role, decision and export result. Report which paths passed and which paths still lack evidence.

## Assessing Acquired Software

Most organizations buy more software than they build, so you assess what you acquire.

| Source | Risk to assess |
|--------|----------------|
| **COTS** (Commercial off-the-shelf) | Vendor patching, hidden flaws, support lifecycle |
| **Open source** | Maintenance health, license terms, known CVEs |
| **Third-party** | Contractual security obligations and audits |
| **Managed/cloud services** | Shared responsibility and provider controls |

Request a **software bill of materials (SBOM)** to improve visibility into declared components and dependencies. An SBOM might omit build tools, dynamically loaded code, or components outside its stated scope. Check its format, generation method, date, and completeness before using it for supply chain risk decisions. See [Security and Risk Management](/cissp/security-and-risk-management/).

## Secure Coding Guidelines

You apply standards so developers avoid common mistakes.

- **Input validation** rejects malformed input that drives injection attacks.
- **Context-appropriate output encoding** reduces XSS when data enters HTML, attributes, JavaScript, CSS, or URLs. Use the correct encoder for each output context.
- **Parameterized queries** protect values in supported SQL positions. Validate dynamic identifiers and query structure separately.
- **Error handling** fails securely without leaking internal detail.
- **API security** authenticates every call, enforces rate limits, and validates all input, since APIs expose business logic directly.

The **OWASP Top 10** lists the most critical web application risks and is the baseline every developer should know. Pair secure coding with the testing from [Security Assessment and Testing](/cissp/security-assessment-and-testing/) to confirm the controls hold.

## Decide whether to release a new export feature

A team adds invoice exports to a hosted application. The dependency review passes, but the integration tests use only one customer account. *Which requirement still lacks evidence?*

**Tenant isolation (8.1 and 8.5)** requires the server to check access to each requested invoice. Define two synthetic customers. Expect a permitted export for the owner and a denial with no invoice contents for the other customer. Apply the same rule to background jobs and download links.

**Release evidence (8.2 and 8.3)** should connect the reviewed change, build identity, test results and deployed artifact. Preserve the access decision in the audit trail without logging invoice contents. A dependency scan alone gives no evidence about customer isolation.

**Acquired software (8.4)** adds another decision if a vendor generates the files. Check its storage location, deletion terms, support window and incident notification commitments. Delay release if the supplier lacks a required control and no authorized risk decision exists.

## Add team and IDE controls to the development lifecycle (8.1 and 8.2)

An integrated product team brings development, operations, security, testing, product, and business owners into lifecycle decisions. Record who approves architecture, exceptions, release gates, and production risk. Security review must include the people who own deployment and incident response.

Treat the IDE as part of the development toolchain. Approve extensions by publisher, permissions, update source, and data handling. Restrict unreviewed extensions in managed workspaces. Test a new extension with a non-sensitive repository and check where source, prompts, and diagnostics are sent before approving broader use.

## Assign responsibility for a hosted export worker (8.2 through 8.5)

A vendor offers three ways to run an invoice export. Under **IaaS**, your team generally maintains the guest operating system and application. Under **PaaS**, the provider manages the platform while your team maintains application code and dependencies. Under **SaaS**, review tenant settings, integrations and data access. Check the agreement for each boundary and identify who supplies patch evidence.

Treat **software-defined security** rules as versioned code. For example, a policy permits the worker to write only to its assigned storage location. Require peer review and test an allowed write and a denied write with fictional records before release. Record the policy revision, decision and deployment identity. If the runtime policy differs from the reviewed version, pause the rollout and reconcile the difference.

## Check secure development evidence (April 2027 objective 8.1) {#check-secure-development-evidence-april-2027-objective-85}

The Secure Software Development Framework (SSDF) organizes secure development practices across the lifecycle. A software bill of materials (SBOM) lists declared components and their relationships for a specific artifact or release. Check both the development process and the evidence attached to the build. [NIST Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final)

**Decision check.** A release has an SBOM from the previous build. Confirm which artifact the record describes, regenerate or reconcile it for the intended build, and check the project’s required review and release approvals. An inventory alone gives no evidence that the required development practices ran.

**Shift left** by defining the invoice owner’s access rule before implementation. During design review, specify the expected result for an authorized customer and a different customer. Run both checks in continuous integration and repeat them against the release candidate. Measure rework on your own releases before adopting a cost multiplier.

## Review a hosted function (April 2027 objectives 8.2 and 8.4)

A supplier offers the invoice worker as **function as a service (FaaS)**. An event starts the function on a provider-managed platform. Before approval, check the contract for runtime patch duties and identify who maintains the function code, dependencies, trigger permissions and access to invoice storage.

| Supplier claim | Follow-up question |
|---|---|
| The code uses **object-oriented** design. | Which language and runtime enforce memory safety? Objects organize state and behavior. **Memory safety** concerns access within valid bounds and object lifetimes, including any native libraries. |
| The supplier lists open-source components in an **SBOM**. | Did **software composition analysis (SCA)** cover the versions in the deployed function? Compare the findings with the release inventory, review accepted exceptions and assign follow-up owners. |

**Decision check.** The platform team confirms a runtime update, but the supplier has no record of the library versions bundled with the function. Keep the dependency review open. Request the inventory and assessment for the deployed build before accepting the supplier’s claim.

## Next Steps

You have now covered all eight CISSP domains. Test your readiness with the [ISC2 CISSP Practice Test](/cissp-practice-test/), review weak areas across [Security and Risk Management](/cissp/security-and-risk-management/) through [Security Operations](/cissp/security-operations/), and return to the [ISC2 CISSP Course](/cissp-start/). For more certification paths, visit [Courses and Playbooks](/courses-and-playbooks/) and read [tips for passing certification exams](/articles/tips-and-tricks-for-passing-comptia-exams/).
