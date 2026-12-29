---
name: sos-write-article
description: "Write or revise sourced SimeonOnSecurity Hugo articles and guides, including Ahrefs-led article campaigns when requested. Use the dedicated course or writeup skill for those formats."
---

## Read first

Locate the repository root through `AGENTS.md`. Read `.clinerules/08-clinerules-maintenance.md`, then rules 03, 04, 05, 06, 09, and 11. Read rule 10 for media generation and rule 18 when translations are in scope. Read `sos-hugo-validation` when rendered output needs inspection, `sos-content-media` when media work is in scope, and `sos-build-browser-tool` when the article ships a browser utility. These files remain authoritative. This skill supplies the workflow, not a second style guide. All paths below are repository-relative.

The site is the Hugo repo at `~/Documents/GitHub/simeononsecurity.ch`. The GitHub profile
repo `~/Documents/GitHub/simeononsecurity` is profile README only: no `AGENTS.md`,
`.clinerules/`, or skills. When asked to read "the agents.md / .clinerules / skills for this
repo", use `simeononsecurity.ch`. A bare `@folder` attachment can point at the empty profile
repo, so confirm the folder carries the `content/` tree before treating it as the site.
`AGENTS.md`, `CLAUDE.md`, `CODEX.md`, and `GEMINI.md` are bootstrap pointers to
`.clinerules/` and `.agents/skills/`; keep them pointers, not copies.

When writing `tags` or `genre`, follow [rule 04](../../../.clinerules/04-article-front-matter-and-media.md#front-matter) for deploy-safe taxonomy values. Spell the language `C Sharp` in those fields.

## Topic ideation and research-led selection

1. Use [editorial portfolio](../sos-editorial-portfolio/SKILL.md#shortlist-new-articles)
   and [rule 30](../../../.clinerules/30-editorial-inventory-and-navigation.md#article-opportunity-research)
   to check audience fit and search intent before choosing a topic. For AI topics,
   include the local AI, effective AI, secure AI agents, and AI collaboration course hubs.
2. For a shortlist, give each candidate a title, slug, short description, and nearby
   site page. Recommend the first article to draft. For a requested series or master
   topic, give the lead article its own reader outcome and map each supporting article
   to a distinct task. Use rules 19 and 20 for a requested course treatment.
3. Use a year in a proposed title only when the topic depends on the date and the
   planned article supports the date. Verify the current date before claiming recency.
   Apply rules 03, 04, and 05 to proposed titles and descriptions.
4. When a candidate moves into drafting, carry its primary query, reader outcome,
   evidence sources, boundary with the closest site page, and planned original example
   into the brief and claim evidence matrix. Record what you ran and what you observed.
   Apply [rule 34](../../../.clinerules/34-article-review-workflows.md) when running the
   article review workflow.

For an open-ended brief, use [superpowers-brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md) when
comparing approaches. Use [ask-questions-if-underspecified](https://github.com/trailofbits/skills/blob/d5fe2e6a7896236c3102fd5477e833623ad70298/plugins/ask-questions-if-underspecified/skills/ask-questions-if-underspecified/SKILL.md) when a
material scope or authorization decision needs the user's answer. Resolve
routine editorial choices from the brief and repository rules.

For research-led drafts, use [content-research-writer](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/content-research-writer/SKILL.md) for source notes,
outline, and draft review. Use [seo-content-writer](https://github.com/skillsdirectory/awesome-ai-skills/blob/1e1a95f37d282ad28f86da1030be0d0d35d79d94/skills/seo-content-writer/SKILL.md) for reader search
intent and article structure, or [copywriting-expert](https://github.com/skillsdirectory/awesome-ai-skills/blob/1e1a95f37d282ad28f86da1030be0d0d35d79d94/skills/copywriting-expert/SKILL.md) for an in-scope
summary or call to action. Follow rules 03 and 05 for site voice. Use the
[external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill) to load the relevant companion.

## Execution modes and preflight

Classify the request before editing:

1. New article
2. Additive revision
3. Read-only article audit
4. Ahrefs-led campaign
5. Translation bundle
6. Article supported by video
7. Article with an interactive artifact
8. Benchmark or comparison article

Before delegation or editing, record the current commit, working-tree status, target paths, requested source-language count, configured languages, media scope, reviewer set, and commit or push authorization. Preserve unrelated changes. Assign disjoint paths to parallel agents. Keep research records, worklists, manifests, and reviewer reports outside committed article content.

## Workflow

Write and review the complete English article first. Verify its narrative,
claims, links, examples, and media references, then record the approved
`index.en.md` SHA-256. Start translations only after this revision is frozen.
If the English source changes, review and freeze the new revision before
syncing every affected locale. Follow [rule 18](../../../.clinerules/18-article-translations.md).

Use [article links](../sos-article-links/SKILL.md) for citation placement, destination checks, internal permalinks and fragment verification. Use [content media](../sos-content-media/SKILL.md) when adding, replacing, or auditing article images and [link previews](../sos-link-previews/SKILL.md) when checking the shared URL's preview.

1. Inspect nearby articles and search existing coverage before selecting a slug. Choose one main reader question, intended audience, goal, useful outcome, and primary search phrase. Keep the new page distinct from existing coverage. For comparisons, state the exact products, interfaces, workload, and evaluation date. Apply rule 03's CLI/GUI grouping boundaries.
2. Build a claim evidence matrix outside committed content. Record each material claim, source URL, source title or H1, source date or version, verification method, and status. Classify claims as measured result, external measurement, observed behavior, expected behavior, estimate, calculation, or recommendation. Recheck time-sensitive claims near completion.
3. Verify claims against current primary sources. Visit each new external link and read its actual topic, not only its HTTP status. Use available browsing tools when historical tool names in rule 06 are unavailable. Verify internal links against content files and explicit slugs. Treat redirects to error pages, soft 404s, login walls, and automated 403 responses as verification failures until an approved alternate method confirms the target.
4. Distinguish external measurements, personal testing, expected behavior, and recommendations. A supplied transcript is source material, not proof of its claims. Preserve failed attempts and qualify cached timings or partial tests. Do not imply hands-on testing unless it occurred.
5. For commands and configuration, verify the product version, operating system, permissions, inputs, expected output, failure behavior, and destructive side effects. Mark commands as tested or untested. Do not expose secrets, personal data, host identifiers, or private infrastructure details.
6. For benchmarks, record the model, weights, quantization, runtime, context length, prompt and decode conditions, warm or cold state, system RAM, actual prompt tokens, host configuration, and measurement date. Keep workload-specific results separate from universal rankings.
7. Write the page bundle and front matter using rule 04. Apply rule 03's reader-first article standard, cognitive-level guidance, emphasis layer, paragraph limits, table guidance, and visual-break checks. Use a specific front matter `title` for the H1 and page title, and a unique `description` that matches the finished article. Answer the main question near the start, organize H2 and H3 headings around the reader's task, use search terms naturally, and finish with a conclusion and useful next step. Add enough sourced evidence, steps, analysis, and examples to help the reader act without padding or a fixed total word count. Apply rule 05's prose review. For new articles, include `lastmod`. Preserve the original publication date when revising. Do not add author fields. Keep editorial workflow details out of reader-facing prose. Discuss AI normally when AI is the subject.
8. For revisions, create a preservation manifest covering headings, substantive sections, code fences, examples, images, figure references, tables, and links. Compare the complete revised page with the original. Any deletion requires an accuracy correction or explicit user instruction. Review the entire page after corrections so older examples and tables do not contradict the new text.
9. For requested YouTube embeds, use the named `id=` form and the per-instance privacy opt-in in rule 09. Keep a watch link, omit an unverified upload date, and confirm a rendered player exists. When supplied video supports an article, use the video as supporting material. Do not add a “reference video” section or frame the article as being about the video. Do not change the global privacy setting.
10. For interactive artifacts, keep the HTML and supporting files inside the relevant article bundle. Use the repository shortcode or embed pattern. Verify distinctive rendered markers, scripts, links, and user-facing fallback behavior.
11. Run the `sos-content-media` audit after finishing each article in a campaign, and whenever creating, replacing, or auditing images for a single article. Follow rules 10 and 11. Generate only missing or approved replacement media for the selected page. Inspect every generated image. Generated illustrations must not supply invented evidence. Run only one media generator process at a time across concurrent article work.
12. For a new article, run rule 10's full dry-run scan to identify pending media, then use a scoped dry run and scoped generation for the selected page. A site-wide write pass requires an explicit site-wide media request. If a site-wide run is authorized, record the worklist, success count, failure count, generated dimensions, visual inspection, and legacy warnings separately.
13. Review the complete article against rule 03's reader-first checklist. Confirm the title, H1, and description match the delivered answer, material claims have reliable support, evidence and opinion remain distinct, site links use descriptive text, and the article adds value beyond existing coverage. Recheck dates, figures, readability, stale details, and broken links before publishing. Validate YAML, front matter fields, local links, shortcode arguments, table width, prose restrictions, raw image usage, and image references for the selected files. Run targeted Hugo validation when useful. Inspect generated HTML, canonical metadata, Open Graph metadata, TOC anchors, image paths, figure output, video output, and interactive embeds. Verify the article's JSON-LD and HTML Microdata agree under [rule 22](../../../.clinerules/22-seo-metadata-and-structured-markup.md). A successful command exit status alone does not establish correct output.
14. Derive translation languages from `config/_default/config.toml`, not from existing filenames. Compare every translation against English for headings, tables, code, links, shortcode parameters, image paths, metadata, translated prose, and script usage. Translate connective prose around preserved product and organization names, including conjunctions before the final link in a list. Translate reader-facing comments and natural-language sample values in executable examples, including Azure CLI comments and human-readable description strings. Before moving a temporary translation into `content/articles/`, run `python3 tools/check_translation_english_leakage.py --fail-on-english-fallback <candidate-bundle>` against a temporary bundle containing its English source and locale candidates. Keep the locale file outside the article bundle if the command exits nonzero. Review every finding, translate confirmed reader-facing English, and document any retained fixed names, identifiers, or output. Rerun the checker with the same blocking flag on the in-tree article before peer review or commit, then review remaining findings manually. A locale filename or mostly translated body does not clear English in a heading, tag, label, caption, or example. Report coverage as a count. Translation QA does not establish a new English fact-check.

## Refresh a published article

Use [editorial portfolio](../sos-editorial-portfolio/SKILL.md) when deciding
which articles to refresh across a topic or locale.
Use [article updater](../sos-article-updater/SKILL.md) for a focused freshness
audit or update to a selected published article.

1. Record the current article URL, English source revision, and details in scope. Prioritize instructions, screenshots, links, claims, prices, and versions whose accuracy matters to the reader's task.
2. Verify changed details against current primary sources and the named product or version. Keep historical figures and examples with their original context when still useful. Recheck instructions against the target version and label any steps you did not run.
3. Keep the original publication date and public URL by default. Update `lastmod` under [rule 04](../../../.clinerules/04-article-front-matter-and-media.md) and check the rendered date under [rule 14](../../../.clinerules/14-xml-feed-and-sitemap-validation.md) when date output matters. If an approved move or consolidation gives the reader a replacement guide, record the old and new URLs and use [release validation](../sos-release-validation/SKILL.md) to verify the affected routes.
4. Identify translated passages and links affected by the English changes. Use [article translation](../sos-translate-articles/SKILL.md) for locales in scope. Report any affected locales still carrying superseded guidance.

## Benchmark reproducibility

- Record the baseline, candidate, workload, input or dataset revision, versions,
  configuration, and measured units. For repeated runs, record sample size and
  aggregation, and retain representative raw results outside the article.
- Verify units and calculations from source measurements. Match conditions in a
  head-to-head claim or identify the difference in the text. Keep local runs,
  external results, and estimates distinct. Use [charts](../sos-charts/SKILL.md)
  or [graphs](../sos-graphs/SKILL.md) for a requested visualization.

## Editorial review

- Plan the opening as one connected scenario. Write the actual reader question,
  answer immediately, and name the artifact or decision the reader will gain.
  For a practical guide, follow a worked example from realistic inputs through
  setup or choice, verification, and recovery. Include the completed output.
- Identify common dependencies, ownership boundaries, variants, and failures
  before calling a practical topic complete. Use a documented example or an
  explicitly fictional scenario of comparable scale to the reader's setting.
- Map diagrams to the specific steps or decisions they clarify. Compare the
  rendered body at desktop and phone widths before assigning the readability
  and practitioner passes. Send the exact page and viewport evidence under
  [website review](../sos-website-review/SKILL.md).
- Check the reader task, material claims, source dates, and unresolved assumptions
  against the final revision. Verify changed instructions and state which steps
  were exercised. Follow the article and link rules for factual or structural edits.
- Check that titles, summaries, figures, captions, and examples support the same
  claims. Use [rights and attribution](../sos-content-rights-and-attribution/SKILL.md)
  for reused material. Record outstanding factual, privacy, rights, or locale
  concerns against the relevant passage.

## Ahrefs-led article campaigns

Use this section only when the user requests an article batch or Ahrefs-led selection. Do not impose a batch size, Ahrefs dependency, six-agent review, or translation campaign on an ordinary article request.

1. Read the full `.clinerules/` folder and inspect the existing article catalog before selecting work. Confirm actual Ahrefs access. Record the report, date, location, filters, ranking URL, and source project for each candidate. Treat Ahrefs traffic as an estimate. Compare candidates with existing bundles and aliases, search intent, overlap, source availability, and the reader's task. Keep this selection record outside committed articles. Never claim Ahrefs evidence from a tool listing or inaccessible report.
2. Track the user's requested count as distinct source-language article bundles. Translations do not increase the count. Include both new and materially improved articles only after their content, media, translation, review, and validation pass. Use bounded batches with a parent-side filesystem audit after each batch. Do not treat a delegated completion message as repository evidence.
3. Use `deep-research` for each selected article. Use `pages:write-page` only for an actual Pages deliverable. Use `codex-security:vulnerability-writeup` only for a vulnerability writeup, subject to the repository's dedicated writeup skill. Read each applicable skill before use. Missing tools do not count as completed research.
4. For additive improvements, preserve all existing sections, images, code blocks, examples, and useful technical information. Correct errors in place and add missing detail. Compare the full revised article with the original before counting it. Do not disclose Ahrefs, AI-assisted writing, or production automation in published prose. This does not ban AI as an article subject or accurate source attribution.
5. When translations are requested or required for a selected bundle, apply rule 18 to every configured language. Preserve code, links, shortcodes, media references, and meaning. Audit all configured languages before marking the bundle complete.
6. Use the reviewer matrix below when the user requests independent agent reviews. Re-review changed text until every requested reviewer approves the final version. Run the final reviewer pass after translation, media, and rendering changes. Respect available agent slots and keep media generation serial.

## Reviewer subagent dispatch

Use [website review](../sos-website-review/SKILL.md) and [rule 32](../../../.clinerules/32-website-review.md)
when assigning independent reviews. For a campaign, substantial article,
explicit review request, or goal loop, dispatch the roles required by the
assignment and the matrix through the host's approved review workflow.

Assign one focused job per independent reviewer role. Give each reviewer the
same article snapshot, permitted evidence, applicable rules, precise role,
acceptance criteria, and read-only scope. Queue independent roles together
where capacity permits.

The coordinator integrates approved changes, records separate verdicts, checks
conflicts, verifies the resulting files, and reassigns affected roles for the
final version. Track unavailable reviews under rule 32. Editing requires an
explicit editing assignment.

## Reviewer matrix

### Default campaign reviewers

| Reviewer | Skill | Assignment |
|---|---|---|
| Beginner reader | [sos-beginner-reader](../sos-beginner-reader/SKILL.md) | First-use comprehension, prerequisites, and first successful action |
| SEO reviewer | [sos-seo-review](../sos-seo-review/SKILL.md) | Search-facing copy, metadata, links, canonicals, and markup |
| Fact checker | [sos-fact-checker](../sos-fact-checker/SKILL.md) | Material claims, supporting passages, versions, and measurements |
| Instructor | [sos-course-review](../sos-course-review/SKILL.md) | Instruction, examples, practice, and assessment alignment |
| Mid-level reader | [sos-mid-level-reader](../sos-mid-level-reader/SKILL.md) | Practical utility, validation, and common failure paths |
| Expert reader | [sos-expert-reader](../sos-expert-reader/SKILL.md) | Depth, assumptions, limits, and tradeoffs |

### Reviewer for delegated work

| Reviewer | Skill | Assignment |
|---|---|---|
| Instruction compliance reviewer | [sos-instruction-compliance-review](../sos-instruction-compliance-review/SKILL.md) | Check each applicable rule, assigned skill, and explicit instruction against job evidence. Dispatch a worker on a more capable model to correct or regenerate confirmed failures and verify the replacement. |

### Reviewers for most substantial articles

| Reviewer | Skill | Assignment |
|---|---|---|
| Source provenance reviewer | [sos-source-provenance-review](../sos-source-provenance-review/SKILL.md) | Original sources, attribution, methods, and transcript limitations |
| Reproducibility reviewer | [sos-reproducibility-review](../sos-reproducibility-review/SKILL.md) | Prerequisites, safe checks, expected and observed output, and benchmark conditions |
| Hugo output reviewer | [sos-hugo-output-review](../sos-hugo-output-review/SKILL.md) | Front matter, rendered markup, assets, anchors, embeds, and interactive output |

### Reviewers by article type

| Reviewer | Skill | Assignment |
|---|---|---|
| Accessibility reviewer | [sos-accessibility-review](../sos-accessibility-review/SKILL.md) | Headings, alternatives, labels, focus, reflow, and interaction |
| Security and safety reviewer | [sos-security-safety-review](../sos-security-safety-review/SKILL.md) | Unsafe defaults, risky operations, excessive permissions, and omitted safeguards |
| Media truth reviewer | [sos-media-evidence-review](../sos-media-evidence-review/SKILL.md) | Source fidelity, labels, captions, and unsupported visual claims |
| Translation quality reviewer | [sos-translation-quality-review](../sos-translation-quality-review/SKILL.md) | Locale fluency, technical meaning, preserved markup, and English fallback |
| Freshness reviewer | [sos-freshness-review](../sos-freshness-review/SKILL.md) | Changing versions, dates, prices, and behavior |
| Search intent reviewer | [sos-search-intent-review](../sos-search-intent-review/SKILL.md) | Query intent, overlap, title promises, aliases, and link placement |
| Readability and skimmability reviewer | [sos-article-readability](../sos-article-readability/SKILL.md) | Structure, emphasis, explanations, and scan quality |
| Bloom's taxonomy reviewer | [sos-blooms-taxonomy-review](../sos-blooms-taxonomy-review/SKILL.md) | Cognitive demand, progression, and activity fit |

Assign specific locales for translation review. For large campaigns, keep
search intent and on-page SEO as separate assignments. Use
[OPSEC review](../sos-opsec-review/SKILL.md) when the assignment includes
sensitive data exposure. Use [article updater](../sos-article-updater/SKILL.md)
when the assignment includes applying an approved freshness correction.

Use the verdict and evidence format in rule 32 for the final revision. Record
the status of any re-review and the exact scope it covered.

## Acceptance and finish

Before completion, classify every requested article and deliverable as verified, partial, blocked, or unverified. Do not hide failed research, media failures, translation gaps, reviewer holds, or render limitations behind a general success statement.

Check whether the task exposed a reusable failure mode, convention, user correction, tool behavior, or repeated workflow. Update the relevant `.clinerules/` file before committing when a new rule is warranted. Validate the skill and references after any skill change.

Report the article paths, source evidence, media status, translation coverage, reviewer verdicts, render checks, unresolved limitations, and validation performed. For batches, reconcile the requested count against finished source-language bundles. Commit only when requested, with each article and its assets together. Do not push or publish merely because the article is ready.

Use [SEO metadata](../sos-seo-metadata/SKILL.md) for structured data and [accessibility](../sos-accessibility/SKILL.md) for content barriers. Route shared template or Lighthouse findings through [web quality](../sos-web-quality/SKILL.md).
