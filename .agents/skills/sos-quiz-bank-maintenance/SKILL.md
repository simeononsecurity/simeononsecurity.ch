---
name: sos-quiz-bank-maintenance
description: "Maintain or audit existing SimeonOnSecurity exam question banks. Use for bank-only corrections, reproducible regeneration, answer keys, domain and objective coverage, and the JSON loaded by a practice test."
---

# Maintain a question bank

Read [rule 02](../../../.clinerules/02-practice-test-question-generation.md) for bank conventions and exceptions and [rule 01](../../../.clinerules/01-exam-course-treatment-structure.md) for parallel exam versions. Use [course authoring](../sos-build-course/SKILL.md) when the hub or lessons also change.

1. Identify the exam code, objective version, actual practice-test route, and selected layout. Trace the JSON used for browser requests and any structured-data input to [`static/quiz-dicts/`](../../../static/quiz-dicts/). Compare the bank's schema with its reader. Keep legacy bank formats and exam identities unless a migration is in scope.
2. Find the owning source and generator when available. Run reproducibility checks on separate temporary copies for a generated bank. Review order and scope of changes. For manually maintained banks or missing generators, record the available source and any reproducibility limit.
3. Check option keys, answer mapping, duplicate options or questions, and the reasoning against the applicable bank rules. Review changed items for one defensible answer and correct objective or domain assignment. Compare coverage with the official objectives for the named exam version. Flag changed row order or keys if downstream exports consume them.
4. Verify the selected layout fetches the intended bank. Use [Hugo validation](../sos-hugo-validation/SKILL.md) for affected layout output and a production-like preview when testing the quiz. Check correct and incorrect selections and explanations where supported. Exercise completion, restart, and load failure when the reader changes. Report checked counts, changed coverage, and any simulation limits.
