# Website Review Roles and Evidence

Use [sos-website-review](../.agents/skills/sos-website-review/SKILL.md) to choose
independent reviewers or coordinate a site review across surfaces. The
[article reviewer matrix](../.agents/skills/sos-write-article/SKILL.md#reviewer-matrix)
maps campaign and article roles to dedicated skills.

## Assign the role

| Review scope | Skill |
|---|---|
| Factual claims | [sos-fact-checker](../.agents/skills/sos-fact-checker/SKILL.md) |
| Original sources and attribution | [sos-source-provenance-review](../.agents/skills/sos-source-provenance-review/SKILL.md) |
| Procedures, fixtures and benchmark evidence | [sos-reproducibility-review](../.agents/skills/sos-reproducibility-review/SKILL.md) |
| Published-page freshness verdict | [sos-freshness-review](../.agents/skills/sos-freshness-review/SKILL.md) |
| Focused article refresh | [sos-article-updater](../.agents/skills/sos-article-updater/SKILL.md) |
| First-use comprehension | [sos-beginner-reader](../.agents/skills/sos-beginner-reader/SKILL.md) |
| Practical utility | [sos-mid-level-reader](../.agents/skills/sos-mid-level-reader/SKILL.md) |
| Depth and tradeoffs | [sos-expert-reader](../.agents/skills/sos-expert-reader/SKILL.md) |
| Prose structure and skimmability | [sos-article-readability](../.agents/skills/sos-article-readability/SKILL.md) |
| Publication exposures | [sos-opsec-review](../.agents/skills/sos-opsec-review/SKILL.md) |
| Source fidelity of screenshots, figures, charts and accompanying text | [sos-media-evidence-review](../.agents/skills/sos-media-evidence-review/SKILL.md) |
| Unsafe defaults or missing safeguards in technical guidance | [sos-security-safety-review](../.agents/skills/sos-security-safety-review/SKILL.md) |
| Competing pages or query intent | [sos-search-intent-review](../.agents/skills/sos-search-intent-review/SKILL.md) |
| On-page search copy, links, metadata and markup | [sos-seo-review](../.agents/skills/sos-seo-review/SKILL.md) |
| Instruction and assessment alignment | [sos-course-review](../.agents/skills/sos-course-review/SKILL.md) |
| Cognitive progression and activity fit | [sos-blooms-taxonomy-review](../.agents/skills/sos-blooms-taxonomy-review/SKILL.md) |
| Rendered page behavior | [sos-hugo-output-review](../.agents/skills/sos-hugo-output-review/SKILL.md) |
| Content and interaction accessibility | [sos-accessibility-review](../.agents/skills/sos-accessibility-review/SKILL.md) |
| Locale fluency and technical fidelity | [sos-translation-quality-review](../.agents/skills/sos-translation-quality-review/SKILL.md) |

For reviews relying on delegated work, assign
[sos-instruction-compliance-review](../.agents/skills/sos-instruction-compliance-review/SKILL.md).
Follow [rule 33](33-subagent-instruction-compliance.md) for per-instruction
evidence and stronger subagent remediation.

## Record review evidence

**Before dispatch**

- Supply scoped source revision or public URL and observation time, affected
  files or routes, locale, acceptance criteria and permitted evidence.
  Keep reviews read-only unless explicitly assigning edits. Preserve model
  pins. Send only authorized material via the approved delegation route.
- Group excerpts by material claim, pairing primary URL, relevant version or
  date and supporting passage. Check each required passage in the exact payload
  before submission. For context limits, trim unrelated text or split the review into narrower questions.

**Report**

- Record role, revision, inspected scope and verdict. Use `APPROVE` for completed
  checks needing no correction, `CHANGES REQUIRED` for observed issues requiring
  action and `UNVERIFIED` when missing evidence prevents judgment. Record unverified
  checks even alongside required changes.
- Give severity, impact, location, supporting evidence and smallest correction
  per finding. Redact sensitive values. Recheck roles whose evidence changes
  with revisions. Keep publishing and deployment authorization separate.

## Practical article review notes

Assign readability and practitioner reviewers for substantial practical guides.
Assign media evidence review for diagrams explaining examples. Assign distinct roles for metadata,
source accuracy and output checks.

**Readability notes**

- Quote the opening question, answer and specific reader payoff. Explain their
  connection and where the opening loses readers. Inspect rendered reading rhythm
  on desktop and phone. Name sections and viewport widths. Apply
  [rule 03](03-content-writing-style.md) and [rule 11](11-inline-image-strategy.md).
- Check document overflow separately from scrollable code and tables. For any
  reported no-scroll result, compare the affected element's `scrollWidth` and
  `clientWidth` at each viewport. Record local code scrolling separately when
  the document fits the viewport.

**Practitioner notes**

- Name the worked example. Trace a specific input, decision, action, expected
  result and failure response. Record the reader's artifact or outcome. A control
  list alone fails to demonstrate practical use.
- For backup and restore, check each command names its host and runs at the
  right step. Use a harmless failure fixture. Confirm checksum failure blocks
  extraction and a failed configuration check blocks startup. Verify fresh control
  sessions after service startup on the active host. For HTTPS, test TLS from a client.
- Name real deployment conditions and consequential gaps in ownership,
  dependencies, scale, failure or recovery. Check the connection between small
  pilot and larger design when readers need both. For an enterprise branch,
  trace shared services, local infrastructure and a failed dependency across
  routing and access boundaries. Compare diagrams with those paths.

**Figure notes and sign-off**

- For each diagram, identify section, action or relationship clarified and
  how labels, paths and branches match the example. Inspect label legibility at
  rendered article width. Flag missing visuals for complex paths or decisions
  readers need to trace.
- Withhold approval after any material failure. Use `UNVERIFIED` for missing
  assigned evidence. Word counts, decoded assets or valid HTML alone never
  verify reader experience. The coordinator records checks and requests
  re-review against the exact revised snapshot.
