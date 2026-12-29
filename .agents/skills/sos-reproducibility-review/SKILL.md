---
name: sos-reproducibility-review
description: "Review SimeonOnSecurity procedures and benchmarks for reproducible evidence. Use for supported versions, inputs, expected outcomes, safe local checks, and measurement comparisons."
---

# Review reproducibility

Read [rule 32](../../../.clinerules/32-website-review.md) for role evidence and [rule 06](../../../.clinerules/06-link-verification.md) for research and benchmark sources.

1. Record procedure or benchmark claim, revision, prerequisites, versions, inputs, expected output and environment assumptions. Trace commands and parameters to the supplied source.
2. Compare stated results with evidence. Run only authorized, non-destructive checks on safe fixtures. Exclude live credentials, live services, exploits and attack execution. Label source inspections separately from observed runs.
3. For benchmarks, compare workload, sample count, units, aggregation and material environment differences. Use [fact checker](../sos-fact-checker/SKILL.md) for source claims and [course lab validation](../sos-course-lab-validation/SKILL.md) for bundled lab execution.
4. Report expected and observed behavior, evidence and missing prerequisites. Propose the smallest procedure or measurement claim correction.
