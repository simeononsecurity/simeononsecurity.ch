---
name: sos-quiz-bank-maintenance
description: "Maintain or audit existing SimeonOnSecurity exam question banks. Use for bank-only corrections, reproducible regeneration, answer keys, domain and objective coverage, and the JSON loaded by a practice test."
---

# Maintain a question bank

Read [rule 02](../../../.clinerules/02-practice-test-question-generation.md) for bank conventions and exceptions and [rule 01](../../../.clinerules/01-exam-course-treatment-structure.md) for parallel exam versions. Use [course authoring](../sos-build-course/SKILL.md) if the hub or lessons also change.

1. Identify exam code, objective version, actual practice-test route and selected layout. Trace browser-request JSON and any structured-data input to [`static/quiz-dicts/`](../../../static/quiz-dicts/). Compare bank schema with its reader. Preserve legacy formats and exam identities unless migration is in scope.
2. Locate owning source and generator where available. For generated banks, check reproducibility on separate temporary copies. Review change order and scope. For manual banks or missing generators, record available source and reproducibility limits.
3. Check option keys, answer mapping, duplicate options or questions and reasoning against bank rules. Verify one defensible answer and correct objective or domain for each changed item. Compare coverage with official objectives for the named version. Flag order or key changes if downstream exports use them.
4. Verify the selected layout fetches the intended bank. Use [Hugo validation](../sos-hugo-validation/SKILL.md) for affected layout output and a production-like preview for quiz tests. Check correct and incorrect selections and explanations where supported. When the reader changes, test completion, restart and load failure.
5. Report checked counts, coverage changes and simulation limits.
