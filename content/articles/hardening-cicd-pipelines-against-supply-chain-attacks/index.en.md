---
title: "Hardening CI/CD Pipelines Against Supply Chain Attacks"
date: 2026-12-27
lastmod: 2026-12-27
toc: true
draft: false
description: "Harden CI/CD pipelines with scoped credentials, dependency scanning, isolated runners, and verified release artifacts."
genre: ["Cybersecurity", "DevOps", "Software Development"]
tags: ["CI/CD security", "software supply chain", "secrets management", "dependency scanning", "GitHub Actions", "artifact provenance"]
cover: "/img/cover/hardening-cicd-pipelines.webp"
coverAlt: "An illustration of a software package on a conveyor between a cyan scanner and an amber release gate."
coverCaption: ""
---

Start with one repository. **Keep production credentials out of pull request jobs, block newly introduced vulnerable dependencies, and deploy the exact artifact you verified.** Together, these controls limit what unreviewed code, a compromised dependency, or a modified build output reaches.

This guide assumes you maintain an existing **continuous integration and delivery (CI/CD)** pipeline and have an owner who manages repository rules and staging access. The controls apply across CI platforms. The worked examples use GitHub Actions, npm, and an AWS staging role. For background on how these stages fit together, see [the benefits of CI/CD](/articles/the-benefits-of-ci-cd/).

## Separate pull requests, builds, and deployments

List every **workflow trigger, runner, credential, cache, and artifact handoff** for the repository. Record each stage's identity and its write access. Focus first on jobs with both contributor code and access to production or shared runners.

| Stage | Allowed access | Output |
|---|---|---|
| **Pull request checks** | Repository read access as needed. No deployment credentials or production network access. | Test and scan results |
| **Build from the protected branch** | Read approved build inputs and publish to a restricted artifact repository. | Artifact digest, scan results, and provenance |
| **Deployment** | Read the approved artifact and deploy to one environment with a scoped identity. | Deployment record with the digest and source commit |

Use the **`pull_request` event** to run proposed code in GitHub Actions. Set minimum **`permissions`** for each job and keep repository write access and deploy secrets out of pull request checks. Reserve **`pull_request_target`** for metadata tasks such as labeling. Keep pull request code, untrusted job outputs, and untrusted caches out of privileged jobs. Use isolated, disposable runners, and keep self-hosted release runners off untrusted workloads. See [GitHub's Actions security guidance](https://docs.github.com/en/actions/reference/security/secure-use).

Require reviews of **workflow files, deployment scripts, and dependency inputs**, including build scripts and lockfiles. On GitHub, assign code owners to these paths and require code-owner approval through a branch rule. Require your security checks before merge and review who has bypass permission. Include the **`CODEOWNERS`** file in the protected paths. See [GitHub's code owner rules](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners).

## Replace stored deployment keys with short-lived credentials

Use **OpenID Connect (OIDC)** to let the deployment job exchange an identity token for a short-lived cloud credential. Grant token issuance only to the deployment job and give the cloud role only the permissions needed for the target environment. Use separate roles for staging and production.

### Wire a staging job to a scoped role

1. **On GitHub**, create a `staging` environment and restrict deployments to the protected release branch. Use required reviewers and prevent self-review where your plan and repository visibility support those controls. See [GitHub's environment protection rules](https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments).
2. **In AWS IAM**, configure the GitHub OIDC provider and [create a staging role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-idp_oidc.html). Set the trust statement's **`Condition`** using the following example for GitHub's name-based subject format and the official AWS credentials action in the standard AWS partition.

   ```json
   {
     "StringEquals": {
       "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
       "token.actions.githubusercontent.com:sub": "repo:YOUR-ORG/YOUR-REPO:environment:staging"
     }
   }
   ```

   In the full trust statement, set **`Effect`** to `Allow`, use the OIDC provider's Amazon Resource Name (ARN) as the federated principal, and set **`Action`** to `sts:AssumeRoleWithWebIdentity`.

   Replace the owner and repository placeholders. Match the job's **single subject** using the configured format, including owner and repository IDs if your repository uses immutable subject claims. GitHub evaluates the branch restriction through the environment rules from step 1. See [GitHub's AWS federation setup](https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-aws).

3. **In the deployment workflow**, set `environment: staging` and grant `id-token: write` on the staging job. Use the reviewed AWS credentials action pinned to a full commit SHA to assume the role. Keep build steps and unreviewed code out of the job. Give sibling jobs no OIDC permission unless they need their own scoped identity. See [GitHub's OIDC permissions reference](https://docs.github.com/en/actions/reference/security/oidc).
4. **Verify the staging role** in a disposable setup. Run the approved deployment and confirm the audit log records the staging role. Run an authorized check from a disallowed ref and confirm the environment rule stops the job. Use a test workflow in a second repository you control to confirm AWS denies role assumption for a nonmatching subject.

Before production, confirm **branch restrictions and approval** apply to every path to the deployment role. If your plan lacks those controls, keep the production role in a separate release system with equivalent controls. Inventory the old key's consumers and verify they have migrated before revocation.

### Manage the secrets you still need

Store credentials for systems without federation in a **managed secret store**. Use one identity per workload and environment. Scope credential retrieval to the step needing access. Restrict its lifetime and permissions, and assign an owner and rotation schedule. Keep secrets out of shell tracing, logs, artifacts, and caches. Treat log masking as a backup control.

Enable **secret scanning** across repository history and **push protection** for supported secret types where available. Route alerts to a named owner. If a credential leaks, revoke the exposed value or disable the affected access path first. Issue a replacement, verify its consumers, and inspect credential use and relevant build and registry logs. Preserve incident evidence and restrict access to exposed logs and artifacts before cleanup. See [GitHub secret scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning) and [push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection).

## Pin build inputs and scan dependencies

Inventory your current **direct and transitive dependencies**, meaning packages you declare and packages they bring in. Generate missing lockfiles, review package sources and existing findings, and assign owners to the backlog. Commit the reviewed lockfiles before enabling the merge check.

Use your package manager's **frozen install mode**. For an npm project, run the following in a disposable CI checkout with a committed **`package-lock.json`**.

```bash
npm ci
```

Keep the npm version and dependency-tree settings consistent with lockfile creation. **`npm ci`** exits with an error when the dependency declarations and lockfile disagree. See the [npm ci reference](https://docs.npmjs.com/cli/v11/commands/npm-ci).

Pin **third-party CI actions** to reviewed full commit SHAs from their upstream repositories. Check nested actions for mutable references. Pin base images and build containers by digest. Set explicit toolchain versions and verify checksums for standalone downloads against trusted release metadata. Enforce approved registries and namespace mappings for private packages. Review approved sources and exact versions at each update.

### Use a merge check and a release check

| When | Scan scope | Action |
|---|---|---|
| **Every pull request** | Changes to dependencies in supported manifests and lockfiles | Block newly introduced high or critical findings under your policy |
| **Every release build** | Resolved dependencies and the shipped artifact, including OS packages in images | Stop promotion if the scan fails or reports a policy violation |
| **On a schedule** | Default branch dependencies and deployed artifact digests | Open remediation work for newly published advisories |

The **pull request check** limits new exposure. The **release check** covers what you ship, including dependencies pulled in during a build. Generate a **software bill of materials (SBOM)**, an inventory of components, for the shipped artifact and store the inventory with the artifact digest. Check your scanner's coverage with one direct dependency, one transitive dependency, and one package in the final image where applicable. Review action, registry, and package ownership changes even when advisory scans are clean.

### Add a GitHub Actions dependency gate

On GitHub.com, use **dependency review** in a public repository or an eligible private repository with GitHub Code Security or GitHub Advanced Security. Enable the **dependency graph** and confirm your manifests and lockfiles appear in the graph. If the feature is unavailable on your plan or misses your package format, require a check from a scanner with coverage for your ecosystem. See [GitHub dependency review](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependency-review).

In a disposable repository with GitHub Actions enabled and access to dependency review, save the following as **`.github/workflows/dependency-review.yml`**.

```yaml
name: Dependency policy
on: pull_request
permissions:
  contents: read
jobs:
  dependency-review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/dependency-review-action@REPLACE_WITH_REVIEWED_FULL_COMMIT_SHA
        with:
          fail-on-severity: high
```

Replace **`REPLACE_WITH_REVIEWED_FULL_COMMIT_SHA`** with the 40-character commit SHA of a reviewed upstream release. Confirm the SHA belongs to the release commit in the [dependency review action repository](https://github.com/actions/dependency-review-action). This inline example uses the **dependency comparison API** and needs no checkout. A repository-local configuration file would require the file to be present in the workspace.

Run the check on a clean pull request and on a **manifest-only test fixture** with a known advisory in a supported ecosystem. The fixture should introduce a high or critical finding relative to the base branch. Skip builds and installs in the fixture repository. Expect the clean request to pass and the fixture request to report the intended package and version as a failure.

Treat a **scanner error or missing scan** as a failed check. For a `403` response, check access to the dependency graph, token permissions, and API limits before interpreting the result. Require the check on the protected branch after both fixture outcomes match expectations.

Give exceptions a **package, version, advisory ID, owner, reason, and expiry**. Record any temporary control and the fix date. Keep approval outside the pull request author's control and recheck exceptions before expiry.

## Verify the artifact before deploying

Build once from reviewed source on an **isolated runner**. Publish the artifact to a restricted registry and record its **digest**, a fingerprint of its contents. Attach the scan result, SBOM, and signed **build provenance**, an attestation recording where and how the artifact was built. Generate provenance in the trusted build system. Promote the same digest from staging to production so the approved and deployed bytes match.

Before granting production deployment access, check the **attestation signature, artifact digest, and identity of the builder** against a release policy. Require the expected source repository and approved workflow or builder, plus the expected source revision. Reject missing attestations and mismatches. Pin the deployment input by digest so the approved artifact stays fixed after verification. Keep the vulnerability checks in place. Provenance records the build origin and does not establish whether the contents are safe. See [SLSA's artifact verification guidance](https://slsa.dev/spec/v1.2/verifying-artifacts).

In staging, confirm a verified test artifact passes your policy and a **test artifact without provenance** stops before deployment. Record the approved digest, source commit, scan decisions, and deployment outcome. Keep a previously verified digest for rollback. If you suspect a build compromise, pause promotion, isolate the affected runner or identity, and identify every environment running the suspect digest before resuming releases.

## Roll out the controls on one repository

1. **Set boundaries.** Document job permissions and runner access. Verify a pull request job has no production identity.
2. **Move credentials.** Configure federation in staging and verify the accepted and denied paths before retiring static keys.
3. **Require scans.** Validate the dependency merge check with safe fixtures. Gate releases on a scan of the final artifact and assign an owner for scheduled findings.
4. **Verify promotion.** Record the artifact digest, enforce provenance verification, and test a rollback by digest in staging.

Keep the **pipeline run, scan result, cloud audit event, and deployed digest** as evidence. Expand the controls to the next repository once the owners of the first pipeline have verified each result.
