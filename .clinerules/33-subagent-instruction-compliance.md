# Subagent Instruction Compliance

Use the [instruction compliance reviewer](../.agents/skills/sos-instruction-compliance-review/SKILL.md)
when a website review relies on delegated work or the user requests an audit of
a subagent. Assign a reviewer independent of the job under review. Cover both
production and reviewer jobs in scope.

## Verify the original assignment

- Use the exact job brief, applicable rule and skill revisions, and any user
  guidance the job received. Apply instruction precedence and approved scope
  changes. Record each requirement separately, including required procedures,
  evidence, tool and model constraints, and prohibited actions. Explain any
  requirement superseded by a higher-priority instruction or outside the job's
  scope. Record instructions omitted from the original brief or skill delivery
  as assignment gaps and identify the responsible handoff. If the record shows
  a required action went undone, correct the brief and dispatch remediation.
- Tie observations to the original job ID and exact output or revision. Use
  authorized artifacts, diffs, job metadata, tool history, and check results.
  A skill attachment proves assignment. Verify its required steps separately.
  Treat completion messages as claims to check against direct evidence.
- Preserve complete check values in the approved audit excerpt. Include the
  original scoped instructions and the evidence needed for each checklist row.
  If the audit sees a cutoff, compare the excerpt with the direct receipt
  before assigning a miss to the worker.
- Mark each requirement `FOLLOWED`, `MISSED`, `UNVERIFIED`, or `NOT APPLICABLE`.
  `MISSED` requires evidence of a deviation or an omission in a complete
  record. `UNVERIFIED` means the available record cannot establish compliance.
  Report the missing evidence and seek it before resolving the verdict. Apply
  [rule 32](32-website-review.md) to the overall verdict.

## Dispatch a stronger replacement

- For a confirmed miss, withhold approval and start a fresh subagent job
  through the host's approved review backend. Select a model with stronger demonstrated
  capability for the failed work than the original job's actual model. Use
  the live grants, route advice, and task evidence under the [delegation
  workflow](../AGENTS.md). Keep model pins scoped to their assigned roles.
- Assign a targeted correction or repeat the omitted action when the affected
  work has a known boundary. Regenerate the affected deliverable when the
  missed procedure undermines the basis of the result. Give the new worker
  the applicable original requirements, exact missed steps, authorized
  inputs, scope, and evidence needed for acceptance. Preserve verified work
  outside the affected scope. Coordinate overlapping findings before dispatch
  and reuse the remediation request ID on retries.
- If the reviewer lacks dispatch access, hand the corrective brief to the
  coordinator for immediate submission. If no suitable stronger route is
  authorized or available, record the blocker and keep the verdict open.
  Follow the original permission, privacy, and budget limits. Escalate a failed
  replacement to the coordinator with the remaining evidence gap or violation.
- Track the replacement job to completion. Record the original and
  replacement job IDs, actual models, correction scope, and revised output.
  Verify the replacement followed the missed instructions. Recheck any
  requirements affected by the correction and request affected specialist
  reviews on the revised snapshot before approval. The coordinator verifies
  and integrates the result.
