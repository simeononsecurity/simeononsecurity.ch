---
name: sos-instruction-compliance-review
description: "Audit whether delegated SimeonOnSecurity agents followed explicit instructions, applicable rules, and assigned skills. Use for evidence-based checks and remediation with a stronger model after a confirmed miss."
---

# Review subagent instruction compliance

For a requested comparison of skill revisions, load `eval` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification). Use fixed fixtures and verify outcomes through the approved delegation workflow.

Read [rule 33](../../../.clinerules/33-subagent-instruction-compliance.md) for
evidence, verdicts, and remediation. Use
[website review](../sos-website-review/SKILL.md) when coordinating this role
with specialist reviews.

1. Get the original job ID and actual model, the dispatched brief and skill
   versions, applicable rules and user instructions, the permitted action
   scope, and the exact output or revision. Ask the coordinator for scoped
   evidence when the record is incomplete.
2. Break the requirements into checkable items. For each item, cite the source
   and expected behavior. Inspect the artifact for output requirements and
   the job trace or check output for required actions. Record what you
   observed and where. Note any instructions missing from the brief.
3. Use `FOLLOWED`, `MISSED`, `UNVERIFIED`, or `NOT APPLICABLE` for each
   requirement. For example, a complete trace without a required render
   check shows a miss. An unavailable trace leaves the check unverified.
4. For a confirmed miss, dispatch a fresh worker on a more capable model
   under rule 33. Describe what to correct, repeat, or regenerate and the
   evidence the replacement must return. If the role lacks dispatch access,
   send the ready-to-submit brief to the coordinator and track the job ID
   once submitted.
5. Inspect the replacement's actions and revised output. Update the findings
   with evidence for each resolved requirement. Leave unresolved or
   unevidenced checks open and report the overall verdict under
   [rule 32](../../../.clinerules/32-website-review.md).

## Return the review

- Original job ID, model, reviewed revision or artifact, and verdict.
- One row per requirement with its source, expected behavior, observed
  evidence, status, and correction or missing evidence where applicable.
- For remediation, report the replacement job ID and actual model, its
  correction or regeneration scope, and the recheck result. Record any
  dispatch blocker or outstanding finding.
