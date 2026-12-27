# Website Review Roles and Evidence

Use [sos-website-review](../.agents/skills/sos-website-review/SKILL.md) to
choose independent reviewers or coordinate a site review across surfaces.
The [article reviewer matrix](../.agents/skills/sos-write-article/SKILL.md#reviewer-matrix)
lists the dedicated skill for each campaign or article reviewer.

## Assign the role

- Use [sos-fact-checker](../.agents/skills/sos-fact-checker/SKILL.md) for
  factual claims, [sos-source-provenance-review](../.agents/skills/sos-source-provenance-review/SKILL.md)
  for original sources and attribution, and
  [sos-reproducibility-review](../.agents/skills/sos-reproducibility-review/SKILL.md)
  for procedures, fixtures, and benchmark evidence.
- Use [sos-freshness-review](../.agents/skills/sos-freshness-review/SKILL.md)
  for a published-page freshness verdict and
  [sos-article-updater](../.agents/skills/sos-article-updater/SKILL.md) for a
  focused article refresh.
- Use [sos-beginner-reader](../.agents/skills/sos-beginner-reader/SKILL.md) for
  first-use comprehension, [sos-mid-level-reader](../.agents/skills/sos-mid-level-reader/SKILL.md)
  for practical utility, [sos-expert-reader](../.agents/skills/sos-expert-reader/SKILL.md)
  for depth and tradeoffs, and
  [sos-article-readability](../.agents/skills/sos-article-readability/SKILL.md)
  for prose structure and skimmability.
- Use [sos-opsec-review](../.agents/skills/sos-opsec-review/SKILL.md) for
  publication exposures and
  [sos-media-evidence-review](../.agents/skills/sos-media-evidence-review/SKILL.md)
  for source fidelity of screenshots, figures, charts, and accompanying text.
  Use [sos-security-safety-review](../.agents/skills/sos-security-safety-review/SKILL.md)
  when checking technical guidance for unsafe defaults or missing safeguards.
- Use [sos-search-intent-review](../.agents/skills/sos-search-intent-review/SKILL.md)
  for competing pages or query intent and
  [sos-seo-review](../.agents/skills/sos-seo-review/SKILL.md) for on-page search
  copy, links, metadata, and markup.
- Use [sos-course-review](../.agents/skills/sos-course-review/SKILL.md) for
  instruction and assessment alignment and
  [sos-blooms-taxonomy-review](../.agents/skills/sos-blooms-taxonomy-review/SKILL.md)
  for cognitive progression and activity fit.
- Use [sos-hugo-output-review](../.agents/skills/sos-hugo-output-review/SKILL.md)
  for rendered page behavior, [sos-accessibility-review](../.agents/skills/sos-accessibility-review/SKILL.md)
  for content and interaction accessibility, and
  [sos-translation-quality-review](../.agents/skills/sos-translation-quality-review/SKILL.md)
  for locale fluency and technical fidelity.
- Assign [sos-instruction-compliance-review](../.agents/skills/sos-instruction-compliance-review/SKILL.md)
  when the review relies on delegated work. Follow [rule 33](33-subagent-instruction-compliance.md)
  for evidence against each assigned instruction and stronger subagent remediation.

## Record review evidence

- Give reviewers the scoped source revision or public URL and observation time,
  affected files or routes, locale, acceptance criteria, and permitted evidence.
  Keep review jobs read-only unless explicitly assigned edits. Preserve model
  pins and send only authorized material through the approved delegation route.
- Report the role, revision, inspected scope, and verdict. Use `APPROVE` for
  completed checks with no required correction, `CHANGES REQUIRED` for observed
  issues requiring action, and `UNVERIFIED` when missing evidence prevents a
  verdict. Record unverified checks even when another finding requires changes.
- Give each finding a severity, impact, location, supporting evidence, and smallest
  correction. Redact sensitive values. Recheck affected roles when a revision
  changes their evidence. Keep publishing and deployment authorization separate.
