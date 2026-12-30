---
name: sos-website-review
description: "Route and coordinate independent SimeonOnSecurity website reviews. Use when assigning reviewer roles, auditing a site surface, or reconciling multiple reviews against one revision."
---

# Coordinate website reviews

Read [rule 32](../../../.clinerules/32-website-review.md) for role scope, verdicts and revision handling. Select named article reviewers' dedicated skills from the [reviewer matrix](../sos-write-article/SKILL.md#reviewer-matrix).

## Run a named article workflow

For a requested named preset, model-backed article review or review-and-revise loop, run the [article workflow](../../workflows/article-review.yaml) under [rule 34](../../../.clinerules/34-article-review-workflows.md).

1. For batches, prepare sources and render evidence in parallel. Before each article, compare live route capacity and queue age with the runner's wall-clock limit. Allow time for instruction audits and goal checks. Size review groups to approved capacity.
2. Start the runner with the committed policy and candidate. Process actions through approved host review tools. Resume from the runner's state path.
3. Before accepting a verdict, load each assigned skill, apply evidence checks and compare dispatched excerpts with each material claim under rule 32.
4. For expired runs, keep original state and collect terminal receipts by job ID. Use receipts to target remaining reviews on the current revision.

For figure reviews, attach a transcription of the delivered labels and credit,
the actual image width, and the visible caption at the review viewport. For
instruction audits, preflight the exact payload against the profile limit in
rule 34. Reference repeated article excerpts while preserving full check values.

## Coordinate other site reviews

Record the surface, revision or public observation time, routes or files, locale, expected behavior and edit scope. Assign only perspectives requested by the user or owning workflow. Match skills to claims or behavior.

| Review concern | Role or skill |
|---|---|
| Delegated work followed explicit instructions, skills, and rules | [Instruction compliance](../sos-instruction-compliance-review/SKILL.md) |
| Material claims, source trail, or stale guidance | [Fact checker](../sos-fact-checker/SKILL.md), [source provenance](../sos-source-provenance-review/SKILL.md), or [freshness](../sos-freshness-review/SKILL.md) |
| Reader perspective or prose structure | [Beginner](../sos-beginner-reader/SKILL.md), [mid-level](../sos-mid-level-reader/SKILL.md), [expert](../sos-expert-reader/SKILL.md), or [article readability](../sos-article-readability/SKILL.md) |
| Procedure, benchmark, visual evidence, or sensitive publication details | [Reproducibility](../sos-reproducibility-review/SKILL.md), [media evidence](../sos-media-evidence-review/SKILL.md), or [OPSEC](../sos-opsec-review/SKILL.md) |
| Safe defaults, risky operations, or missing safeguards | [Security and safety](../sos-security-safety-review/SKILL.md) |
| Learning progression or practical assessments | [Instructor](../sos-course-review/SKILL.md), [Bloom's taxonomy](../sos-blooms-taxonomy-review/SKILL.md), [lab validation](../sos-course-lab-validation/SKILL.md), or [quiz bank maintenance](../sos-quiz-bank-maintenance/SKILL.md) |
| Query intent, competing pages, or search markup | [Search intent](../sos-search-intent-review/SKILL.md) or [SEO review](../sos-seo-review/SKILL.md) |
| Links, homepage or course listings, or shared previews | [Article links](../sos-article-links/SKILL.md), [editorial navigation](../sos-editorial-navigation/SKILL.md), or [link previews](../sos-link-previews/SKILL.md) |
| Crawl policy, XML feeds, or provider indexing | [Crawler policy](../sos-crawler-policy/SKILL.md), [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md), or [search indexing operations](../sos-search-indexing-operations/SKILL.md) |
| Translated prose, shared interface text, or visitor interactions | [Translation quality](../sos-translation-quality-review/SKILL.md), [site localization](../sos-site-localization/SKILL.md), [accessibility review](../sos-accessibility-review/SKILL.md), or [form delivery](../sos-form-delivery/SKILL.md) |
| Hugo output, assets, browser regressions, or public deployment | [Hugo output review](../sos-hugo-output-review/SKILL.md), [web quality](../sos-web-quality/SKILL.md), [public file delivery](../sos-public-file-delivery/SKILL.md), or [release validation](../sos-release-validation/SKILL.md) |
| Tool behavior, offline state, or event counts | [Browser tools](../sos-build-browser-tool/SKILL.md), [PWA validation](../sos-pwa-validation/SKILL.md), or [analytics measurement](../sos-analytics-measurement/SKILL.md) |
| Build triggers, dependency changes, or failed rollouts | [Site CI maintenance](../sos-site-ci-maintenance/SKILL.md), [dependency upgrades](../sos-dependency-upgrades/SKILL.md), or [site incident recovery](../sos-site-incident-recovery/SKILL.md) |
| Agent entry points, provider requests, rights, or security contact routes | [Agent discovery](../sos-agent-discovery/SKILL.md), [WebMCP](../sos-webmcp/SKILL.md), [third-party integrations](../sos-third-party-integrations/SKILL.md), [rights and attribution](../sos-content-rights-and-attribution/SKILL.md), or [disclosure maintenance](../sos-disclosure-maintenance/SKILL.md) |

For explicitly requested prose lint, load `from-guide` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification). Derive checks from rule 03 and validate on representative English prose.

## Reviewer brief

Assign each independent reviewer one role with permitted evidence. Use the approved host workflow and preserve any requested model pin.

```text
Review as [one role] using [skill and applicable rule].
Scope: [revision or observed URL, routes or files, locale].
Allowed evidence: [source excerpts, artifacts, and permitted checks].
Mode: [read-only or explicitly assigned edits].
Acceptance: [specific checks for this role].
Practical guide evidence: [opening quotes, rendered widths and sections,
  worked example inputs and outcomes, or figure comparison, as applicable].
Return: verdict, inspected scope, and findings with severity, impact, location,
evidence, smallest correction, and any unverified checks.
```

- For reviews relying on delegated work, give the instruction compliance reviewer the original brief, applicable rules and skills, job evidence and exact output. For confirmed misses, follow [rule 33](../../../.clinerules/33-subagent-instruction-compliance.md) to dispatch and verify a stronger replacement. Submit as coordinator if the reviewer lacks dispatch access.
- For substantial practical guides, assign separate readability and practitioner passes. Assign media evidence review for worked diagrams. Include the full opening, desktop and phone renders and role-specific worked example or figure evidence. Before closing, check reports for the actual question, answer, reader payoff, observed rendered density and a walkthrough of specific inputs and outcomes.

Verify findings against the assigned snapshot. Resolve overlaps by evidence and rerun affected reviews after edits. Return coverage, verdicts, findings and unverified checks under rule 32.
