---
name: sos-reproducibility-review
description: "Review SimeonOnSecurity procedures and benchmarks for reproducible evidence. Use for supported versions, inputs, expected outcomes, safe local checks, and measurement comparisons."
---

# Review reproducibility

Read [rule 32](../../../.clinerules/32-website-review.md) for role evidence and [rule 06](../../../.clinerules/06-link-verification.md) for research and benchmark sources.

1. Record the procedure or benchmark claim, revision, prerequisites, versions, inputs, expected output, and environment assumptions. Trace commands and parameters to the supplied source.
2. Compare the stated result with actual evidence. Run only authorized, non-destructive checks using safe fixtures with no live credentials or services. Keep exploit and attack execution outside the review. Label checks based on source inspection separately from observed runs.
3. For benchmarks, compare workload, sample count, units, aggregation, and material differences between environments. Use [fact checker](../sos-fact-checker/SKILL.md) for source claims and [course lab validation](../sos-course-lab-validation/SKILL.md) for bundled lab execution.
4. Report expected and observed behavior, evidence, and missing prerequisites. Propose the smallest correction to the procedure or measurement claim.
