---
title: "Publication Evidence and Safe Retries · GitHub, Confluence, Jira"
date: 2026-10-01
lastmod: 2027-01-01
toc: true
draft: false
description: "Interpret read-back evidence and decide whether to hold, verify, or retry a publication step. Publish a fixed retention proposal across Confluence, GitHub, and Jira with version checks and partial-publication recovery."
genre: ["Artificial Intelligence", "Team Collaboration", "Software Engineering"]
tags: ["AI collaboration course", "Confluence Cloud", "Jira Cloud", "cross-system publication", "version check", "publication ledger", "partial publication"]
cover: "/img/cover/A_group_of_diverse_professionals_collaborating_on_a_cyberse.webp"
coverAlt: "Illustration of professionals reviewing shared project work in a cybersecurity workspace"
coverCaption: ""
---

[Return to the AI Collaboration Course](/ai-collaboration-course-start/)

**The contributor freezes PROP-042 before owners approve it.** A Confluence publisher updates requirements, a GitHub maintainer merges implementation, and operations publishes the runbook. Jira records each step. Perform this after permission verification, because the three systems do not form one atomic transaction. Your publication ledger makes incomplete delivery visible.

## Key Takeaways

- **Approved intent** differs from delivered behavior.
- **Fixed proposal revisions** bind review.
- **Publication ledgers** expose partial completion.
- **Fresh reads** protect against changed bases.

## Before You Begin

**Prerequisites:** the [workplace setup](/articles/ai-collaboration-confluence-jira-setup/), publisher access, owners, and repository maintainer. **Estimated time:** two hours. **Difficulty:** advanced coordination.

**Baseline interface:** browser reads, optional approved chat drafting, and human publication. No connector subscription is assumed. Review tenant availability, scopes, provider handling, and identity mapping before adding an integration. Never share an owner's credential with a contributor.

**Reader outcome:** finish with a fixed proposal, a per-system publication ledger, read-back evidence, and a recovery decision for the first incomplete step. The exercise proves procedure and evidence handling, not production retention behavior.

## Capture Live Sources

1. **Read MAP-01**, then open REQ-17 and RUN-04 by mapped page ID.
2. **Open the page menu, Page History**, and capture numeric versions, status, wording, owner, and exceptions.
3. **Read the Jira item** and attach a fixed proposal export or GitHub commit. Its key alone does not freeze review evidence.
4. **Read approved POL-01** and the protected configuration baseline.
5. **Supply only needed synthetic excerpts** to chat, marking them as snapshots and keeping write-capable actions disabled.

```text
Task: PROP-042, propose only
Authority: Confluence REQ-17 for intent, GitHub for behavior
Read: mapped current pages, versions, scope, exceptions
Proposal: synthetic export retention from 7 to 30 days
Output: requirement wording, config diff, runbook, ledger
Evidence: source ID and captured revision for each factual claim
Unknowns: missing access and absent runtime observations
Stop: conflict, changed base, or denied access
```

**Offline packets remain snapshot-based.** The publisher repeats live reads before writing. Access denial blocks publication. An old export is not a substitute for current authorization.

## Freeze the Proposal

```json
{
  "proposal_id": "PROP-042",
  "proposal_revision": 1,
  "requirement_base_version": 1,
  "runbook_base_version": 1,
  "policy_version": 1,
  "from_days": 7,
  "to_days": 30,
  "status": "awaiting-owner-review",
  "publication_order": ["requirement", "implementation", "runbook", "delivery"]
}
```

**Replace illustrative page versions with actual captured versions.** Attach the fixed JSON and proposed wording to Jira. Each owner records role, decision, proposal revision, source versions, and review time. Any substantive edit returns the package to Review.

**Product reviews intent and scope. Operations reviews cleanup and recovery.** The maintainer reviews the diff. Reactions on mutable chat messages are not revision-bound approvals.

## Publish and Read Back

1. **Move Jira to Publishing** after the publisher verifies both owner reviews and unchanged source bases.
2. **Publish REQ-17** with thirty days and a pending-delivery field. Record the resulting version, scope, and exceptions.
3. **Open the GitHub implementation PR**, referencing the approved page version. Change configuration to thirty days and attach a non-authoritative requirement snapshot.
4. **Merge after repository review** and read **`main`** back. Record committed behavior separately from runtime behavior.
5. **Publish RUN-04**, read it back by ID, and record its resulting version. Update requirement delivery references through the publisher.
6. **Complete Jira** only after all records agree and the final read-back evidence is attached.

**Use the local validator for snapshot consistency only.** Copy the pre-change Confluence requirement into the lab's baseline JSON schema, capture it, and edit the candidate to thirty days. Use an incremented local snapshot revision while separately preserving actual Confluence versions in Jira. The GitHub-first root-source workflow is not a live Confluence validator. Do not present its green status as verification of external authority.

**Do not deploy deletion in this exercise.** A real service needs deployment evidence, controlled test data, a hold mechanism, and runtime boundary tests. A merge proves repository state, not retention behavior in production.

## Track Partial Publication

| Step | Initial state | Completion evidence |
|---|---|---|
| **REQ-17** | Pending | Resulting page version |
| **Configuration** | Pending | Merged commit and review |
| **RUN-04** | Pending | Resulting page version |
| **Jira closure** | Pending | Final read-back and transition |

**Write each result before attempting the next step.** PROP-042 correlates the individual system events. One completed row never means the entire change is complete.

**Worked failure:** Confluence publishes thirty days, but GitHub denies merge. Keep Jira Blocked and the requirement marked pending delivery. Product chooses forward completion or reviewed restoration to seven days. Do not promote an emergency README copy into requirement authority.

## Handle Concurrent Edits

**Browser baseline:** appoint one publisher during the pilot window. Reopen Page History immediately before editing and after publishing. If another writer changes the source, stop, compare, reconcile, and renew approval. Serialized publication is a procedure, not an atomic transaction guarantee.

**API extension:** Confluence v2 documents **`GET /wiki/api/v2/pages/{id}?body-format=storage`** and **`PUT /wiki/api/v2/pages/{id}`** with a version object. A reviewed publisher integration compares the current version with the approved base, submits the next version, and reads back. Never refresh a failed version automatically and retry an old body.

**API success alone is insufficient.** Check resulting content, source ID, scope, and version. This course supplies no write-capable API client. Human browser publication is the executable baseline for non-coders.

## Verify Negative Cases

| Injection | Expected reasoning |
|---|---|
| **Change source after approval** | Stop and reapprove against new version |
| **Remove publisher edit access** | Deny update, retain pending ledger |
| **Set Jira to sixty days** | Stop conflict and preserve Confluence authority |
| **Runbook publication fails** | Keep delivery incomplete and assign recovery |

**Record actual sandbox results** with actor role and revisions before/after. Do not include protected page bodies in denied-user evidence. Expected results are not measured outcomes.

## Assemble the Review Package

**Freeze content, not only the proposal label.** PROP-042 appears in every system, but a label does not identify the body an owner reviewed. Include the exact requirement wording, implementation diff, runbook wording, source versions, and publication sequence in one fixed package.

```text
Package: PROP-042 revision 1, illustrative
Intent: synthetic export retention changes from 7 to 30 days
Exclusions: production data, backups, legal holds
Requirement amendment: fixed proposed REQ-17 wording
Implementation: fixed candidate diff and protected base reference
Runbook amendment: fixed RUN-04 wording and recovery limits
Review: product and operations decisions for this package
Delivery: requirement -> implementation -> runbook -> closure
Stop: changed source, missing review, denied write, failed read-back
```

**Keep the packet readable for both owners.** Product needs intent and exclusions. Operations needs the operating change and recovery boundary. Both need to understand the period when approved intent and delivered configuration differ. A bare code diff is insufficient for an owner unfamiliar with repository files.

**Filled package content for this synthetic example:**

```text
REQ-17 proposed v5: "Synthetic export files are retained for 30 days from creation. This pilot excludes production data, backups, and legal holds. Delivery remains pending until the GitHub configuration and RUN-04 read-backs match this approved wording."

GitHub config.json, proposed change against base-001:
-  "retention_days": 7
+  "retention_days": 30

RUN-04 proposed v3: "Retention days: 30. Synthetic exports only. No deletion job runs in this lab. If publication fails, keep delivery pending, read back each source, and obtain owner approval before restoring the seven-day configuration or completing the thirty-day publication."
```

These strings are example proposal text, not live tenant records. Attach the actual base commit and page versions before review. The fixed package must include the complete proposed bodies, not a summary that requires an owner to infer them.

**Separate the offline snapshot from live publication.** A consistency pass demonstrates agreement among captured records. Immediately before the first write, the publisher rechecks the mapped pages and the maintainer rechecks the protected base. If either changed, the old package stops at Review.

## Walk Through the Ledger

**Illustrative state progression:** the table uses teaching revisions, not observations. Fill your actual resulting versions and commits after each sandbox write.

| Step | State after successful read-back | Remaining work |
|---|---|---|
| **Owner review complete** | Approved package, all published values seven | All publication steps |
| **REQ-17 published** | Intent thirty, delivery pending | Configuration and runbook |
| **GitHub merge read back** | Intent/configuration thirty, runbook seven | Runbook and final reconciliation |
| **RUN-04 published** | All applicable records thirty | Independent final read-back |
| **Delivery closed** | Complete ledger with evidence | Declared runtime gaps remain |

**Pending delivery is a meaningful state.** It avoids describing the old implementation as compliant with new intent while publication is incomplete. Readers need both values during this period, not a single summary claiming “retention is thirty.”

**Append failed attempts as separate events.** If a runbook write fails, keep the successful requirement and configuration results. Record the attempted runbook action, failure, unchanged version, assigned role, and next action. Do not reset completed rows to Pending and erase the observed sequence.

**Stale-version rejection example:** publisher reads REQ-17 v4, another authorized editor publishes v5, then publisher attempts to apply PROP-042 r1 against v4. The platform reports a version conflict, or the publisher's prewrite read detects v5. Record actor `publisher`, initial `v4`, attempted `PROP-042 r1`, observed conflict or changed current version, final `v5` unchanged by this attempt, and assigned owner `product owner`. Keep Jira in Review. Re-read v5, reconcile the wording, and request review of a new fixed package before another write. Use the actual platform response and page history in a live test; this row is a teaching example.

**Completed teaching example, synthetic values only:**

| System | Initial source | Fixed review | Write and read-back | Final state |
|---|---|---|---|---|
| Confluence REQ-17 | v4, seven days | PROP-042 r1, product approved v4 to v5 | Publisher wrote v5, reviewer reopened v5 | Thirty days, backups and holds excluded |
| GitHub configuration | `main` commit `base-001`, seven days | PROP-042 r1, operations approved candidate diff | PR merged as `merge-002`, independent clone read thirty | Thirty days in protected source |
| Confluence RUN-04 | v2, seven days | PROP-042 r1, operations approved v2 to v3 | Publisher wrote v3, reviewer reopened v3 | Thirty-day operating step with rollback |
| Jira PROP-042 | In Review | Both owner decisions tied to r1 | Delivery owner attached evidence and moved to Done | Closure after all three read-backs |

The labels above are illustrative, not tenant evidence. Your ledger needs native page-version links and commit IDs. Before moving Jira to Done, attach the frozen proposal, both role reviews, the source-base record, each publication read-back, the negative-test result, and the unresolved runtime limits. If one item is missing, keep delivery open or Blocked.

**Package gate:** mark each of five checks Supported or Blocked: source revisions are fresh, both owners approved the same fixed revision, all required publications match read-back, runtime limits remain explicit, and the recovery state is reconciled. Done requires five Supported checks and no unauthorized write.

## Handle an Uncertain Write

**A timeout leaves the outcome unknown.** It does not establish success or failure. In the browser baseline, reopen the mapped source and inspect its current content and history before deciding whether to retry.

1. **Pause the next step:** keep delivery incomplete.
2. **Read the destination:** compare current wording, version, and scope with the fixed package.
3. **Record the observation:** completed, unchanged, conflicting, or inaccessible.
4. **Choose the next action:** continue from verified completion, retry an authorized unchanged step, or escalate a conflict. Retry an unchanged step only after confirming the prior attempt ended without applying the change.
5. **Retain the uncertainty:** keep the failed/unknown attempt alongside the later read-back.

**Do not replay the whole sequence blindly.** Repeating an already completed step adds revisions and risks overwriting unrelated edits. Resume from verified state. If source access is unavailable, choose Hold rather than guessing from the old ledger.

### Hold an unresolved write after a timeout {#hold-an-unresolved-write}

A publisher submits the approved thirty-day change to `REQ-17` from `v4`. The request times out. The first read still shows `v4` and seven days. The result of that read records what was visible at one moment.

Record the attempt as `Unknown` and the next action as `Hold`. Keep delivery pending and retain the page ID, approved base, time, and observed version. Ask the authorized publisher to resolve the earlier attempt using platform records and Page History. Once the outcome is known, compare the current sources with the approved package before any authorized retry. [Confluence Cloud page version history](https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-version/)

## Compare Recovery Decisions

| Situation | Decision to review | Reason |
|---|---|---|
| **Requirement changed, merge denied** | Forward or compensate requirement | Intent and behavior differ |
| **Configuration changed, runbook denied** | Finish runbook or back out configuration | Operating guidance is stale |
| **Another owner edits scope** | Return to Review | Frozen approval describes another body |
| **Write outcome unknown** | Read destination first | Retry depends on observed state |
| **Publisher loses access** | Hold and request authorized administration | Old authorization does not permit new writes |

**Choose against the current state and owner decision.** Forward completion needs current approvals and workable controls. Compensation needs review of the restoration against intervening edits. A recovery change is another publication, not a privileged exception to the process.

**Distinguish a matching value from a matching change.** After a timeout, the publisher finds thirty days on REQ-17, but the page history shows another editor changed the exclusions. Keep the write unresolved. Compare the full wording and version history with the frozen package and send the difference to the product owner before advancing the ledger.

## Publication Completion Check

**Deliver a package an independent reviewer reconciles.** They should find the exact reviewed proposal, its source bases, both role reviews, each write result, final values, and remaining runtime limitations. Ask them to identify the first incomplete step after an interruption.

**Expected reasoning:** the next action comes from fresh sources plus the ledger, not the previous assistant's confidence. Carry the final mapped references into retrieval tests, where discovery must preserve the same authority distinction.

## Troubleshooting and Recovery

**Version changed:** compare history and renew review. **Snapshot check passes but wiki differs:** fetch current Confluence sources again. **Done too early:** reopen through the allowed workflow and record missing steps.

**Recovery:** use Page History comparison and an owner-reviewed restoration or compensating edit. Record the resulting version rather than assuming restoration resets numbering. Revert configuration through a protected PR if product selects backout. Deleted files remain outside the rollback promise.

## Exercise and Self-Check

**Interrupt after REQ-17 publication** and give another publisher only the map and ledger.

**Expected reasoning:** they fetch current sources, confirm frozen approval, and resume only the authorized pending step. Missing evidence returns work to Review.

## Primary References

- **History and restoration:** [Confluence technical documentation](https://support.atlassian.com/confluence-cloud/docs/use-confluence-for-technical-documentation/).
- **Versioned API operations:** [Confluence REST API v2 pages](https://developer.atlassian.com/cloud/confluence/rest/v2/api-group-page/).
- **Workflow controls:** [Jira advanced workflows](https://support.atlassian.com/jira-cloud-administration/docs/configure-advanced-issue-workflows/).
- **Integration security:** [MCP security best practices](https://modelcontextprotocol.io/docs/latest/tutorials/security/security_best_practices).

## Next Steps

**Continue with [Map-First Retrieval](/articles/ai-collaboration-map-first-retrieval/)** after completing a reviewed publication run.
