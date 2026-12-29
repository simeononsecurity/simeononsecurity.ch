---
name: sos-write-article
description: "Write or revise sourced SimeonOnSecurity Hugo articles and guides, including Ahrefs-led article campaigns when requested. Use the dedicated course or writeup skill for those formats."
---

## Read first

Use the Hugo site at `~/Documents/GitHub/simeononsecurity.ch` for repository instructions, rules and skills. Locate the root through `AGENTS.md`. Confirm the `content/` tree before trusting a bare `@folder`. The profile repo `~/Documents/GitHub/simeononsecurity` has only a README and lacks `AGENTS.md`, `.clinerules/` and skills.

All paths below start at `simeononsecurity.ch`. Keep `AGENTS.md`, `CLAUDE.md`, `CODEX.md` and `GEMINI.md` as pointers to `.clinerules/` and `.agents/skills/` without copying rules.

Read `.clinerules/08-clinerules-maintenance.md`, then rules 03, 04, 05, 06, 09 and 11. The rules and applicable skills govern this workflow.

- For media, read `sos-content-media`. For generation, also read rule 10.
- For translation, read [rule 18](../../../.clinerules/18-article-translations.md).
- For render inspection, read `sos-hugo-validation`.
- For bundled browser utilities, read `sos-build-browser-tool`.

## Topic ideation and research-led selection

Check audience fit and search intent with [editorial portfolio](../sos-editorial-portfolio/SKILL.md#shortlist-new-articles) and [rule 30](../../../.clinerules/30-editorial-inventory-and-navigation.md#article-opportunity-research) before choosing a topic. For AI, include the local AI, effective AI, secure AI agents and AI collaboration course hubs.

- Shortlists need a title, slug, short description and nearby site page per candidate. Recommend the first article to draft.
- For a requested series or master topic, give the lead its own reader outcome and each supporting article a distinct task. Use rules 19 and 20 for requested course treatments.
- Apply rules 03, 04 and 05 to proposed titles and descriptions. Use a title year only for a date-dependent topic with planned content supporting the date. Verify the current date before claiming recency.

Resolve routine choices from the brief and repository rules. Load applicable companions through the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill).

- For open-ended briefs, compare approaches with [superpowers-brainstorming](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md). Use [ask-questions-if-underspecified](https://github.com/trailofbits/skills/blob/d5fe2e6a7896236c3102fd5477e833623ad70298/plugins/ask-questions-if-underspecified/skills/ask-questions-if-underspecified/SKILL.md) when a material scope or authorization decision requires the user's answer.
- For research-led drafts, use [content-research-writer](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/content-research-writer/SKILL.md) for source notes, outline and draft review. Use [seo-content-writer](https://github.com/skillsdirectory/awesome-ai-skills/blob/1e1a95f37d282ad28f86da1030be0d0d35d79d94/skills/seo-content-writer/SKILL.md) for search intent and structure or [copywriting-expert](https://github.com/skillsdirectory/awesome-ai-skills/blob/1e1a95f37d282ad28f86da1030be0d0d35d79d94/skills/copywriting-expert/SKILL.md) for an in-scope summary or call to action. Follow rules 03 and 05 for site voice.

## Execution modes and preflight

Classify before editing. Choose new article, additive revision, read-only article audit, Ahrefs-led campaign, translation bundle, video-supported article, article with an interactive artifact or benchmark/comparison article.

Before delegation or edits, record commit, working-tree status, target paths, requested source-language count, configured languages, media scope, reviewers and commit or push authorization. Preserve unrelated changes. Give parallel agents disjoint paths. Keep research records, worklists, manifests and reviewer reports outside committed article content.

## Workflow

Write and review the complete English article first. Freeze the approved revision before translation.

### Scope and preservation

Search coverage and inspect nearby articles before choosing a slug. Define one main reader question, audience, goal, useful outcome and primary search phrase. Distinguish the page from existing coverage and follow rule 03's CLI/GUI grouping boundaries. For comparisons, specify exact products, interfaces, workload and evaluation date.

For revisions, inventory headings, substantive sections, code fences, examples, images, figure references, tables and links in a preservation manifest. Delete only for accuracy corrections or explicit user instructions. After corrections, compare the entire revision with the original and check older examples and tables for contradictions.

### Claims and links

Build a claim evidence matrix outside committed content. When drafting a candidate, carry the primary query, reader outcome, sources, boundary with the closest site page and planned original example into both brief and matrix. Record what you ran and observed.

- For each material claim, record source URL, title or H1, date or version, verification method and status. Classify as measured result, external measurement, observed behavior, expected behavior, estimate, calculation or recommendation.
- Verify claims against current primary sources. Treat supplied transcripts as source material and check their claims independently. Distinguish personal tests from external measurements, expectations and recommendations. Never imply tests you did not run. Preserve failed attempts and qualify cached timings or partial tests.
- For commands and configuration, verify product version, operating system, permissions, inputs, expected output, failure behavior and destructive side effects. Mark commands tested or untested. Exclude secrets, personal data, host identifiers and private infrastructure details.
- Use [article links](../sos-article-links/SKILL.md) for citation placement, destinations, internal permalinks and fragments. Verify internal links against files and explicit slugs. Visit each new external link and verify the actual topic beyond HTTP status. Use available browsing tools if rule 06 names unavailable historical tools.
- Treat error-page redirects, soft 404s, login walls and automated 403 responses as failures until an approved alternate method verifies the target.

### Page bundle and prose

Follow [rule 04](../../../.clinerules/04-article-front-matter-and-media.md#front-matter) for the bundle, front matter and deploy-safe taxonomy. Use a specific `title` for H1 and page title and a unique `description` matching the finished article. Include `lastmod` for new articles. Preserve original publication dates on revision. Never add author fields. Spell the language `C Sharp` in `tags` and `genre`.

Apply rule 03's reader-first standard, cognitive levels, emphasis, paragraph limits, table guidance and visual-break checks.

- Open with one connected scenario. State the actual reader question, answer immediately and name the artifact or decision the reader gains.
- For practical guides, use a documented or explicitly fictional example at the reader's scale. Follow realistic inputs through setup or choice, verification and recovery. Show the completed output. Cover common dependencies, ownership boundaries, variants and failures.
- Organize H2 and H3 headings around the task. Use search terms naturally. Supply enough sourced evidence, steps, analysis and examples to act without padding or a fixed word count. End with a conclusion and useful next step.
- Apply rule 05's prose review. Omit editorial workflow details. Discuss AI normally when AI is the subject.

### Embeds and media

- Use supplied video only as support. Never frame the article around the video or add a “reference video” section. For requested YouTube embeds, use named `id=` and rule 09's per-instance privacy opt-in. Keep a watch link, omit unverified upload dates and confirm a rendered player. Never change global privacy settings.
- Keep interactive HTML and supporting files in the article bundle. Use the repository shortcode or embed pattern. Verify distinctive rendered markers, scripts, links and user-facing fallback.
- Follow rules 10 and 11. Run the [content media](../sos-content-media/SKILL.md) audit whenever creating, replacing or auditing article images and after each campaign article. Use [link previews](../sos-link-previews/SKILL.md) for shared URL previews.
- For new articles, run rule 10's full dry-run scan for pending media, then a scoped dry run and scoped generation for the selected page.
- Across all article work, generate only missing media or approved replacements for the selected page. Run only one generator process at a time, even across concurrent articles. Inspect every generated image. Never invent evidence in illustrations.
- Site-wide writes require an explicit site-wide media request. For authorized site-wide runs, record worklist, success and failure counts, generated dimensions, visual inspection and legacy warnings separately.

### Source and render checks

- Validate selected files for YAML, front matter fields, local links, shortcode arguments, table width, prose restrictions, raw image usage and image references.
- Run targeted Hugo validation when useful. Even after a successful exit, inspect HTML, canonical and Open Graph metadata, TOC anchors, image paths, figures, videos and interactive embeds.
- Use [SEO metadata](../sos-seo-metadata/SKILL.md) for structured data. Verify JSON-LD and HTML Microdata agree under [rule 22](../../../.clinerules/22-seo-metadata-and-structured-markup.md). Use [accessibility](../sos-accessibility/SKILL.md) for content barriers and [web quality](../sos-web-quality/SKILL.md) for shared template or Lighthouse findings.

### Freeze English and verify translations

Complete Editorial review below. Verify English narrative, claims, links, examples and media references. Record the approved `index.en.md` SHA-256. If English changes, review and freeze the new revision before syncing every affected locale.

1. Under rule 18, derive languages from `config/_default/config.toml`, never existing filenames. Compare every translation with English for headings, tables, code, links, shortcode parameters, image paths, metadata, translated prose and script usage.
2. Translate connective prose around preserved product and organization names, including conjunctions before a list's final link. In executable examples, translate reader-facing comments and natural-language sample values, including Azure CLI comments and human-readable description strings.
3. Before moving a temporary translation into `content/articles/`, run `python3 tools/check_translation_english_leakage.py --fail-on-english-fallback <candidate-bundle>` on a temporary bundle with English source and locale candidates. On nonzero exit, keep the locale file outside the article bundle.
4. Review every finding. Translate confirmed reader-facing English. Document retained fixed names, identifiers or output. Before peer review or commit, rerun with the same blocking flag on the in-tree article. Manually review remaining findings.
5. Check headings, tags, labels, captions and examples for English even with a locale filename or mostly translated body. Report coverage as a count. Never count translation QA as a new English fact-check.

## Refresh a published article

Use [editorial portfolio](../sos-editorial-portfolio/SKILL.md) to select refreshes across a topic or locale and [article updater](../sos-article-updater/SKILL.md) for a selected article's freshness audit or update.

1. Record public URL, English source revision and scope. Prioritize instructions, screenshots, links, claims, prices and versions affecting the reader's task.
2. Verify changes against current primary sources and the named product or version. Keep useful historical figures and examples in context. Recheck instructions against the target version. Label untested steps.
3. Preserve publication date and public URL by default. Update `lastmod` under [rule 04](../../../.clinerules/04-article-front-matter-and-media.md). When date output matters, verify the rendered date under [rule 14](../../../.clinerules/14-xml-feed-and-sitemap-validation.md). For approved moves or consolidations providing a replacement guide, record old and new URLs and verify routes with [release validation](../sos-release-validation/SKILL.md).
4. Identify translated passages and links affected by English changes. Use [article translation](../sos-translate-articles/SKILL.md) for in-scope locales. Report locales still carrying superseded guidance.

## Benchmark reproducibility

- Record baseline, candidate, workload, input or dataset revision, versions, configuration, measured units and measurement date.
- Include model, weights, quantization, runtime, context length, prompt and decode conditions, warm or cold state, system RAM, actual prompt tokens and host configuration.
- For repeated runs, record sample size and aggregation. Retain representative raw results outside the article.
- Verify units and calculations from source measurements. Match head-to-head conditions or state differences in the text. Separate local runs, external results and estimates. Never turn workload-specific results into universal rankings.
- For requested visualizations, use [charts](../sos-charts/SKILL.md) or [graphs](../sos-graphs/SKILL.md).

## Editorial review

Apply rule 03's reader-first checklist to the complete article.

- Compare the final revision with the reader's task. Match title, H1 and description to the delivered answer. Align summaries, figures, captions and examples with the same claims. Confirm descriptive site links and value beyond existing coverage.
- Check reliable support for material claims, source dates and unresolved assumptions. Separate evidence from opinion. Follow article and link rules for factual or structural edits. Verify changed instructions and state which steps you tested.
- Map diagrams to specific steps or decisions. For reused material, apply [rights and attribution](../sos-content-rights-and-attribution/SKILL.md). Before assigning readability and practitioner passes, compare desktop and phone renders of the body. Send exact page and viewport evidence under [website review](../sos-website-review/SKILL.md).
- Recheck time-sensitive claims near completion. Before publication, recheck dates, figures, readability, stale details and broken links. Record unresolved factual, privacy, rights or locale concerns against the relevant passage.

## Ahrefs-led article campaigns

Apply only to requested article batches or Ahrefs-led selection. Never impose a batch size, Ahrefs dependency, six-agent review or translation campaign on an ordinary article.

1. Before selection, read all of `.clinerules/`, inspect the article catalog and confirm Ahrefs access. Never claim evidence from a tool listing or inaccessible report. Keep selection records outside committed articles.
   - Record report, date, location, filters, ranking URL and source project per candidate. Treat Ahrefs traffic as an estimate.
   - Compare candidates with existing bundles and aliases, intent, overlap, source availability and reader task.
2. Read each applicable skill before use. Use `deep-research` for every selected article. Reserve `pages:write-page` for Pages deliverables and `codex-security:vulnerability-writeup` for vulnerability writeups subject to the dedicated repository writeup skill. Missing tools never count as completed research.
3. For additive improvements, preserve all sections, images, code blocks, examples and useful technical information. Correct errors in place, add missing detail and compare the entire revision with the original before counting.
4. Never disclose Ahrefs, AI-assisted writing or production automation in published prose. AI topics and accurate attribution remain valid.
5. For requested or required translations, apply rule 18 to every configured language. Preserve code, links, shortcodes, media references and meaning. Audit all configured languages before marking the bundle complete.
6. For requested independent reviews, use the matrix below. Respect agent slots and keep media generation serial. Run the final pass after translation, media and rendering changes. Re-review changed text until every requested reviewer approves the final version.
7. Work in bounded batches. As coordinator, audit files on disk after each batch. Never accept delegated completion messages as repository evidence. Count distinct new or materially improved source-language bundles only after content, media, translation, review and validation pass. Exclude translations from the count.

## Reviewer subagent dispatch

For independent reviews, use [website review](../sos-website-review/SKILL.md) and [rule 32](../../../.clinerules/32-website-review.md). Apply [rule 34](../../../.clinerules/34-article-review-workflows.md) when running the article review workflow.

For campaigns, substantial articles, explicit review requests or goal loops, dispatch the roles required by the assignment and matrix through the host's approved review workflow.

- Assign one focused job per role. Supply the same article snapshot, permitted evidence, applicable rules, precise role, acceptance criteria and read-only scope. Editing requires an explicit editing assignment. Queue independent roles together as capacity permits.
- As coordinator, record separate verdicts, check conflicts, integrate approved changes and verify resulting files. Reassign affected roles for the final revision. Track unavailable reviews under rule 32.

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

1. Classify each requested article and deliverable as verified, partial, blocked or unverified. Report article paths, source evidence, media status, translation coverage, reviewer verdicts, render checks, validation and unresolved limitations. Name failed research, media failures, translation gaps, reviewer holds and render limits explicitly. For batches, reconcile requested count with finished source-language bundles.
2. Check for reusable failures, conventions, user corrections, tool behavior or repeated workflows. When a new rule is warranted, update the relevant `.clinerules/` file before committing. Validate the skill and references after any skill change.
3. Commit only when requested. Keep each article and its assets together. Article readiness alone never authorizes a push or publication.
