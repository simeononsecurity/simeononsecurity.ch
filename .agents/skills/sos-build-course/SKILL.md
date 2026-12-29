---
name: sos-build-course
description: "Create or extend SimeonOnSecurity courses and deterministic practice-test banks. Route certification treatments separately from the AI collaboration implementation course."
---

## Read first

Read `.clinerules/08-clinerules-maintenance.md` and shared content rules 03–06 from the repository root. Choose by course, never by keyword.

- For certifications or practice tests, read rules 01 and 02. Inspect SecOT+ or SecAI+ as a working reference.
- For AI collaboration implementation, read rule 17. Exclude certification weights and quiz banks.
- For Practical AI Workflow Course, read rule 19. Align the beginner lab with connected or study tracks.
- For other non-certification courses, follow rule 20, shared writing rules, and existing structure. Never assume the certification four-piece treatment applies.

## Certification workflow

1. Verify current official objectives, domain labels, weights, and exam code. Follow rule 01 for domain pages, start page, quiz page/layout/bank, and both listings. Limit scoped updates to affected pieces and necessary links.
2. Clone a working quiz layout. Replace every dictionary reference and analytics label. Check for old exam strings.
3. Use rule 02's seeded generator, in-domain distractors, schema, and per-domain minimum. Beyond parsing JSON, check answer keys, four distinct options, reproducibility across two runs, domain totals, and plausible unique mappings. Use [quiz bank maintenance](../sos-quiz-bank-maintenance/SKILL.md) for bank-only edits, coverage, or test/JSON mismatches.
4. Use [editorial navigation](../sos-editorial-navigation/SKILL.md) for listings or promotions. Verify both listing edits on disk and every hub, domain, and practice-test link. Generate missing media with `sos-content-media`.
5. Scope builds under rule 08. Distinguish template rendering from live quiz behavior because local and production activation differ.

## Implementation course workflow

- Review the hub, affected lessons, lab sources, and answer keys together. Preserve the shared scenario. Give each lesson a distinct worked artifact and completion check. Resolve contradictions across prose, tables, exercises, and solutions. Separate expected and observed results.
- Follow rule 17's exact boundaries and course-wide output checks. For lab edits, rebuild the archive without caches. Test source and fresh extraction. Run changed examples in the extraction. Local unit tests do not establish tenant permissions. Use [course lab validation](../sos-course-lab-validation/SKILL.md) for distributed fixtures and the offline learner path.
- For requested handouts or editable lesson decks, use [PDFs](../sos-pdfs/SKILL.md) or [PowerPoints](../sos-powerpoints/SKILL.md) respectively.

## Finish

- Use [course review](../sos-course-review/SKILL.md) for independent instructor or assessment review, [web quality](../sos-web-quality/SKILL.md) for shared course templates and browser audits, [accessibility](../sos-accessibility/SKILL.md) for learner flows, and [SEO metadata](../sos-seo-metadata/SKILL.md) for course structured data.
- Report changed components, question counts or lab checks, link and media validation, and actual render scope. Exclude generated site output and temporary builds from commits. Include maintained source banks and intended downloads when requested.
