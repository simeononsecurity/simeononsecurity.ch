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
- Assemble source excerpts by material claim. Keep the primary URL, relevant
  version or date, and supporting passage together. Check the exact dispatch
  payload for each required passage before submission. If a route has a context
  limit, remove unrelated text or split the review into narrower questions.

## Practical article review notes

- Assign a readability reviewer and a practitioner reviewer for substantial
  practical guides. Assign media evidence review for diagrams used to explain
  an example. Metadata, source accuracy, and output checks cover distinct roles.
- In the readability notes, quote the opening question, its answer, and the
  specific reader payoff. Record how they connect and where the opening loses
  the reader. Inspect the rendered reading rhythm at desktop and phone widths.
  Identify the sections and viewport widths inspected. Apply [rule 03](03-content-writing-style.md)
  and [rule 11](11-inline-image-strategy.md).
- Check document overflow and scrollable code or table regions separately.
  For a reported no-scroll result, compare the affected element's `scrollWidth`
  and `clientWidth` at each viewport. Record local code scrolling separately
  when the document fits the viewport.
- In the practitioner notes, identify the worked example and walk through a
  specific input, decision, action, expected result, and failure response.
  Record the reader artifact or outcome produced. A list of mentioned controls
  is insufficient evidence of an actionable guide.
- For a backup and restore guide, check that each command identifies the host
  and runs at the correct step. Use a harmless failure fixture to confirm a
  failed checksum prevents extraction and a failed configuration check prevents
  startup. Verify fresh control sessions after the service starts on the active
  host. Check TLS from a client when the procedure uses HTTPS.
- Check operating scope and completeness. Name the real deployment conditions
  the example represents and any consequential ownership, dependency, scale,
  failure, or recovery case it leaves out. Check that the guide connects a
  small pilot to the larger design when both are part of the reader's task.
  For a branch example in a larger enterprise, trace shared services, local
  infrastructure, and a failed dependency across the routing and access
  boundaries. Check the diagrams against those same paths.
- In the figure notes, name the section, the action or relationship each
  diagram clarifies, and how its labels, paths, and branches match the example.
  Inspect label legibility at rendered article width. Flag missing visuals
  where a reader needs to trace a complex path or decision.
- Withhold approval if a material check fails. Use `UNVERIFIED` if the assigned
  evidence is missing. A passed word count, decoded asset, or valid HTML alone
  does not verify reader experience. The coordinator records these checks and
  requests re-review against the exact revised snapshot.
