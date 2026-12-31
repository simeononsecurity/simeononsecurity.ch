---
title: "Cloud IAM Lesson 5: Zero Trust Policy"
date: 2026-10-10
lastmod: 2026-10-10
toc: true
draft: false
description: "Turn zero trust principles into explicit cloud access decisions using identity, resource, device, workload, context, policy enforcement, and telemetry."
genre: ["Cloud Security", "Zero Trust", "Identity and Access Management"]
tags: ["zero trust architecture", "NIST SP 800-207", "conditional access", "identity policy", "cloud authorization", "continuous verification"]
cover: "/img/cover/cloud-zero-trust-policy.webp"
coverAlt: "A cloud access request evaluated by identity, device, resource, context, and telemetry policy."
coverCaption: "Evaluate each request against resource-focused policy."
---

[Return to the Cloud IAM and Zero Trust Lab Course](/cloud-iam-zero-trust-course-start/)

**Zero trust removes implicit trust from location, ownership, and prior access.** Policy evaluates a subject, resource, action, and current context before granting a session or request.

## Build the Decision

```text
Subject: Who or which workload requests access?
Credential: How was identity established?
Device or runtime: What executes the request?
Resource: Which exact asset receives access?
Action: Which operation is requested?
Context: Time, location, risk, environment, ticket, or branch
Policy decision: Allow, block, step up, narrow, or require approval
Enforcement point: Where is the decision applied?
Telemetry: Which event records decision and use?
Revocation: Which signal ends access?
```

This record links architecture to an observable decision.

## Apply Seven Tenets

| NIST-aligned idea | Cloud IAM action |
|---|---|
| **Treat resources individually** | Scope grants to the target application, project, vault, or data store |
| **Secure communication** | Require approved encrypted endpoints and authenticated service paths |
| **Per-session access** | Issue short sessions rather than standing credentials |
| **Dynamic policy** | Evaluate identity, resource, device, workload, risk, and context |
| **Monitor asset state** | Feed device and workload health into policy where supported |
| **Authenticate and authorize before access** | Separate identity proof from resource permission |
| **Collect evidence** | Record policy decision, session issuance, action, denial, and revocation |

Zero trust does not mean a prompt before every API call. **Policy enforcement should match resource sensitivity and current risk.**

## Design a Payroll Policy

```text
Subject: payroll-report-build workload
Credential: OIDC token from protected production environment
Runtime: approved hosted runner image
Resource: payroll-report storage
Action: read one input prefix and write one report prefix
Context: protected branch, approved environment, sixty-minute session
Decision: allow exact object actions, deny policy administration
Enforcement: cloud token exchange and storage policy
Telemetry: token exchange, object access, denied action, policy change
Revocation: remove trust subject or disable environment
```

Add a separate policy for human reviewers. Do not reuse the workload identity for people.

### Decide whether the build needs to publish

The earlier **reader** exercise stops at the input store. This design adds a **publisher** duty. Ask the report owner to confirm who saves the finished report. If a separate service publishes the result, keep the build read-only and assign the output grant to the publisher.

For an approved combined role, pair an expected write to the designated output prefix with an expected denial for a write to the input prefix. A successful input read leaves both write decisions unverified. Keep these cases separate from the four checks below.

## Test Policy Behavior

Build four tests:

1. **Expected allow:** approved workload reads the input prefix.
2. **Expected deny:** same workload tries to change IAM policy.
3. **Context failure:** unprotected branch requests a token.
4. **Revocation:** removed subject fails token exchange.

For each test, save request context, decision, audit event, and cleanup state.

> **Expected Result:** required work succeeds, policy administration fails, unapproved context fails, and revoked trust stops new sessions.

### Verify an existing session against a revocation deadline

The payroll owner requires the build to stop receiving new sessions when trust changes. The owner also gives the identity team five minutes to end the existing session. Use the fictional records below to score each requirement separately. All times are UTC.

| Time | Enforcement point | Recorded event |
|---|---|---|
| 09:00 | Token service | Issues session `S1` with a 10:00 expiry |
| 09:14 | Storage | Allows `S1` to read the payroll input |
| 09:15 | Trust policy | Removes the build subject |
| 09:16 | Token service | Denies a fresh exchange for the removed subject |
| 09:16 | Storage | Allows `S1` to read the same input |
| 10:01 | Storage | Rejects `S1` as expired |

**Did the team meet the 09:20 deadline?** The fresh exchange failed as expected. Storage still accepted the earlier session at 09:16, inside the grace period. The expiry event at 10:01 leaves the 09:20 result **unknown**. A denial after scheduled expiry gives no timing evidence for early revocation.

**Compare two possible follow-ups.** In the first record, the identity service confirms invalidation of `S1` at 09:19 and storage rejects the same read at 09:20 because the session is invalid. Record a pass for this session. In the second record, storage allows the same read at 09:21. Record a missed deadline and refer the active session to the identity owner.

Save the session identifier, enforcement point, decision time and reason in your worksheet. A denial for a different object might reflect an unrelated permission boundary. The Lesson 6 simulator removes a local read grant. Keep live session invalidation marked `not run` on the offline path.

## Troubleshooting

| Problem | Fix |
|---|---|
| **Policy trusts a network range alone** | Add verified identity, device or workload, resource, and action conditions |
| **A deny blocks emergency work** | Use a separately governed recovery path with monitoring and expiry |
| **Health signals are unavailable** | Apply stronger session and resource limits, then record the visibility gap |
| **Revocation leaves active sessions** | Account for token lifetime and use provider session revocation where supported |

## Verify Your Work

- [ ] Decision record names subject, resource, action, and context
- [ ] Human and workload policies are separate
- [ ] Enforcement points are named
- [ ] Four behavior tests exist
- [ ] Audit evidence covers allow, deny, and revocation
- [ ] Network location is not the only trust signal

**Primary references, checked 2026-10-10:** [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) and [NIST SP 800-207A](https://csrc.nist.gov/pubs/sp/800/207/A/final).

## Next Steps

Continue to [Lesson 6: Disposable Cloud Lab](/cloud-iam-zero-trust-course/06-disposable-cloud-lab/). Create, test, remove, and verify one narrow identity path.
