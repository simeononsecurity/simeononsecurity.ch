# Subagent Instruction Compliance

Assign the [instruction compliance reviewer](../.agents/skills/sos-instruction-compliance-review/SKILL.md)
for website reviews relying on delegated work or user-requested subagent audits.
Keep the reviewer independent of the job under review. Cover both production
and reviewer jobs in scope.

## Verify the original assignment

**Reconstruct the brief**

- Use the exact job brief, applicable rule and skill revisions and user guidance
  received. Apply precedence and approved scope changes.
- Record each requirement separately, including procedures, evidence, tool
  and model constraints and prohibited actions. Explain superseded or
  out-of-scope requirements. Identify higher-priority instructions where applicable.
- Record instructions missing from the original brief or skill delivery as
  assignment gaps. Identify the responsible handoff. If evidence confirms an
  omitted required action, correct the brief and dispatch remediation.

**Check direct evidence**

- Tie observations to original job ID and exact output or revision. Use authorized
  artifacts, diffs, job metadata, tool history and check results. Skill attachment
  proves assignment only. Verify required steps and completion claims independently.
- Preserve full check values, original scoped instructions and evidence for each
  checklist row in the approved audit excerpt. For apparent cutoffs, compare
  the excerpt with the direct receipt before attributing a miss to the worker.

**Classify each requirement**

- Mark `FOLLOWED`, `MISSED`, `UNVERIFIED` or `NOT APPLICABLE`.
- `MISSED` requires evidence of deviation or an omission in a complete record.
  Use `UNVERIFIED` when the record cannot establish compliance. Report and seek
  missing evidence before resolving the verdict.
- Apply [rule 32](32-website-review.md) to the overall verdict.

## Dispatch a stronger replacement

**After a confirmed miss**

- Withhold approval. Start a fresh subagent job through the host's approved
  review backend. Select a model with stronger demonstrated capability for the failed work
  than the original job's actual model. Use live grants, route advice and task
  evidence under the [delegation workflow](../AGENTS.md). Keep pins role-specific.
- For bounded work, assign a targeted correction or repeat the omitted action.
  Regenerate the affected deliverable if the missed procedure undermines the
  result's basis. Preserve verified work outside scope.
- Before dispatch, coordinate overlapping findings. Supply applicable original
  requirements, exact missed steps, authorized inputs, scope and evidence
  needed for acceptance. Reuse the remediation request ID on retries.

**Access and escalation**

- Preserve original permission, privacy and budget limits. Without dispatch
  access, hand the corrective brief to the coordinator for immediate submission.
  Without a suitable authorized and available stronger route, record the
  blocker and leave the verdict open.
- Track the replacement to completion. Record both job IDs, actual models,
  correction scope and revised output. Escalate failed replacements to the
  coordinator with remaining evidence gaps or violations.

**Before approval**

Verify the replacement followed missed instructions. Recheck requirements
affected by corrections. Request affected specialist reviews on the revised
snapshot. The coordinator verifies and integrates the result.
