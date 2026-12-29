---
name: sos-instruction-compliance-review
description: "Audit whether delegated SimeonOnSecurity agents followed explicit instructions, applicable rules, and assigned skills. Use for evidence-based checks and remediation with a stronger model after a confirmed miss."
---

# Review subagent instruction compliance

Read [rule 33](../../../.clinerules/33-subagent-instruction-compliance.md) for evidence, verdicts and remediation. Use [website review](../sos-website-review/SKILL.md) when coordinating specialist reviews. For requested skill revision comparisons, load `eval` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification). Use fixed fixtures and verify outcomes through the approved delegation workflow.

1. Collect original job ID, actual model, dispatched brief, skill versions, applicable rules, user instructions, permitted actions and exact output or revision. Request missing evidence from the coordinator. Check truncated excerpts against the direct receipt before assigning a miss.
2. Split requirements into checkable items. Cite each source and expected behavior. Inspect the artifact for outputs and job trace or check results for required actions. Record observations and locations. Flag instructions missing from the brief.
3. Assign each item `FOLLOWED`, `MISSED`, `UNVERIFIED` or `NOT APPLICABLE`. A complete trace omitting a required render check proves a miss. An unavailable trace leaves the check unverified.
4. For a confirmed miss, dispatch a fresh worker on a more capable model under rule 33. Specify what to correct, repeat or regenerate and what evidence to return. Without dispatch access, give the coordinator a ready-to-submit brief and track the job ID after submission.
5. Inspect replacement actions and revised output. Add evidence for each resolved requirement. Keep unresolved or unevidenced checks open.

## Return the review

- Give original job ID, model, reviewed revision or artifact and overall verdict under [rule 32](../../../.clinerules/32-website-review.md).
- Include one row per requirement with source, expected behavior, observed evidence, status and any correction or missing evidence.
- For remediation, report replacement job ID, actual model, correction or regeneration scope and recheck result. Record dispatch blockers and outstanding findings.
