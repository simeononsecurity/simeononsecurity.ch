# Agent Instructions

This repository's canonical agent instructions live in `./.clinerules/`.

Before planning, editing, running commands, or committing changes:

1. Read `./.clinerules/08-clinerules-maintenance.md`.
2. Read every rule file relevant to the task.
3. Select any matching repository skills below and read their `SKILL.md` files.
4. Follow the repository conventions in those rules over generic defaults.
5. Update the relevant `.clinerules/` file when a task reveals a reusable project rule.

The `.clinerules/` directory is the source of truth. This file is the repository-wide
bootstrap and skill-routing entry point. Keep tool-specific instruction files pointed
at the same directory.

## Repository basics

- Use absolute paths when referring to files in agent reports.
- Inspect existing code and content before editing.
- Preserve unrelated working-tree changes.
- Validate edited files before completing a task.
- Do not commit secrets, personal data, host identifiers, IP addresses, ports, or generated output.

## Repository workflow

Skills live in `.agents/skills/` and provide repeatable workflows over the canonical
rules. Load only the skills relevant to the request. Read referenced rules before
acting; a skill does not replace `.clinerules/` or expand the user's authorization.
If the tool does not discover repository skills automatically, open the linked
`SKILL.md` directly and follow it as project instructions.

Start with the task's skill in the [repository skills index](#repository-skills)
or the relevant [Cline rule](#cline-rules). Follow companion links when their
stated trigger applies. For an illustrated article, combine
[article writing](.agents/skills/sos-write-article/SKILL.md) with
[content media](.agents/skills/sos-content-media/SKILL.md). Add
[Hugo validation](.agents/skills/sos-hugo-validation/SKILL.md) when inspecting
output or changing shared rendering. Use the
[course](.agents/skills/sos-build-course/SKILL.md) or
[writeup](.agents/skills/sos-write-writeup/SKILL.md) skill for those formats.
For a text-only correction, use the targeted checks in
[rule 08](.clinerules/08-clinerules-maintenance.md). Keep one shared copy of each
repository skill and index.

For web accessibility work on content or interaction flows, use
[sos-accessibility](.agents/skills/sos-accessibility/SKILL.md) and
[Cline rule 25](.clinerules/25-web-accessibility.md).

For WebMCP form annotations, input schemas, or registered browser tools, use
[sos-webmcp](.agents/skills/sos-webmcp/SKILL.md) and
[Cline rule 26](.clinerules/26-webmcp.md).

For Lighthouse and cross-category web standards audits, use
[sos-web-quality](.agents/skills/sos-web-quality/SKILL.md) and
[Cline rule 27](.clinerules/27-web-quality-and-lighthouse.md). Follow
[sos-seo-metadata](.agents/skills/sos-seo-metadata/SKILL.md) and
[Cline rule 22](.clinerules/22-seo-metadata-and-structured-markup.md) for
Google Rich Results findings and UTC article metadata.

When available in Codex or OpenCode, use `claude-seo`, `seo-audit`, `seo-page`,
or the matching `seo-*` specialist for supplemental SEO checks. Start with
the repository skills and rules above for site-specific decisions. Use
`deep-research` for multi-source investigations and cited synthesis. Follow
the active workspace's research tool rules and verify primary sources.

Use the [external agent skill catalog](docs/external-agent-skills.md) for
supplemental research, writing, review, and release-note work. Each entry names
the installed skill and links directly to the pinned upstream instructions.
Follow [rule 08](.clinerules/08-clinerules-maintenance.md#external-skill-references)
when loading or fetching an external skill.

For independent reviewer assignments, use
[sos-website-review](.agents/skills/sos-website-review/SKILL.md) and
[Cline rule 32](.clinerules/32-website-review.md). The
[article reviewer matrix](.agents/skills/sos-write-article/SKILL.md#reviewer-matrix)
lists the skill for each role.

Keep temporary renders, logs, caches, and validation reports out of commits. Intended
source artwork and downloadable course artifacts follow their specific clinerules.

## Index maintenance

The indexes below come from skill front matter and Cline rule headings. After
adding, renaming, or removing a skill or rule, or changing its indexed text, run
`python3 tools/update_agent_index.py` from the repository root with PyYAML from
`tools/requirements.txt` available. CI checks the result with `--check`. Keep the
source change and regenerated index together. Follow
[rule 08](.clinerules/08-clinerules-maintenance.md) for rule and companion skill
links.

<!-- BEGIN GENERATED AGENT INDEX -->

## Repository Skills

| Skill | When to use it |
|---|---|
| [sos-accessibility](.agents/skills/sos-accessibility/SKILL.md) | Audit and improve SimeonOnSecurity web accessibility for people using keyboards or assistive technology and for browser agents using the accessibility tree. Use for accessible content, controls, navigation, forms, and task flows. |
| [sos-accessibility-review](.agents/skills/sos-accessibility-review/SKILL.md) | Run an independent accessibility review of a SimeonOnSecurity route or reader task. Use for the matrix accessibility reviewer and evidence from keyboard, screen reader, semantic, and visual checks. |
| [sos-ad-creative](.agents/skills/sos-ad-creative/SKILL.md) | Create or revise SimeonOnSecurity sponsored ad artwork and CTA copy. Use for brand palettes, responsive image variants, and artwork review before wiring the Hugo placement. |
| [sos-ad-partials](.agents/skills/sos-ad-partials/SKILL.md) | Add, update, preview, or audit SimeonOnSecurity Hugo sponsor and referral partials. Use for topic targeting, rotation eligibility, approved referral destinations, slot markup, and rendered placement checks. |
| [sos-agent-discovery](.agents/skills/sos-agent-discovery/SKILL.md) | Author, audit, or repair SimeonOnSecurity llms.txt, llms-full.txt, and ARD manifests such as ard.json. Use for agent discovery links, Markdown companions, and Lighthouse agentic browsing checks for these files. |
| [sos-analytics-measurement](.agents/skills/sos-analytics-measurement/SKILL.md) | Define, verify, and report SimeonOnSecurity analytics metrics and events. Use for engagement, download, quiz, and tool measurement, report reconciliation, duplicate events, and measurement gaps. |
| [sos-article-links](.agents/skills/sos-article-links/SKILL.md) | Add, validate or repair links and source citations in SimeonOnSecurity articles. Use for external references, internal cross-links, downloads, translated routes and section anchors. |
| [sos-article-readability](.agents/skills/sos-article-readability/SKILL.md) | Review SimeonOnSecurity prose for readability and skimmability. Use for a beginner, practitioner, or expert reader pass on articles, guides, course text, and writeups. |
| [sos-article-updater](.agents/skills/sos-article-updater/SKILL.md) | Audit freshness or update published SimeonOnSecurity articles and guides. Use for outdated versions, instructions, links, screenshots, prices, and recommendations while preserving valid material and public routes. |
| [sos-beginner-reader](.agents/skills/sos-beginner-reader/SKILL.md) | Review SimeonOnSecurity content from a beginner's perspective. Use for the campaign beginner role, first-use tutorials, and gaps in definitions, prerequisites, or initial steps. |
| [sos-blooms-taxonomy-review](.agents/skills/sos-blooms-taxonomy-review/SKILL.md) | Review the cognitive level and learning progression of SimeonOnSecurity educational content. Use for the Bloom's taxonomy reviewer and checks of section objectives, learner actions, and assessment demand. |
| [sos-build-browser-tool](.agents/skills/sos-build-browser-tool/SKILL.md) | Create or fix browser-side utilities in the SimeonOnSecurity Hugo site, including reactive integrity calculations and meaningful verification of the shipped JavaScript. |
| [sos-build-course](.agents/skills/sos-build-course/SKILL.md) | Create or extend SimeonOnSecurity courses and deterministic practice-test banks. Route certification treatments separately from the AI collaboration implementation course. |
| [sos-charts](.agents/skills/sos-charts/SKILL.md) | Create SimeonOnSecurity charts for category comparisons, distributions and composition. Use for benchmark rankings, ranges, shares, table images and single-data-point graphics or metric cards. For trends, functions and topology, use sos-graphs. |
| [sos-content-media](.agents/skills/sos-content-media/SKILL.md) | Generate, replace, convert, or audit cover and inline images for SimeonOnSecurity content. Use for missing article images and complete image batches; use the ad-creative skill for advertisements. |
| [sos-content-rights-and-attribution](.agents/skills/sos-content-rights-and-attribution/SKILL.md) | Verify usage rights and source credits for SimeonOnSecurity content. Use for third-party images, screenshots, charts, code, redistributable downloads, and contributed material. |
| [sos-contribution-triage](.agents/skills/sos-contribution-triage/SKILL.md) | Triage SimeonOnSecurity website issues, pull requests, and guest submissions. Use to identify scope, ownership, evidence, and a draft response or handoff. |
| [sos-course-lab-validation](.agents/skills/sos-course-lab-validation/SKILL.md) | Verify SimeonOnSecurity offline course labs and downloadable fixtures from a fresh learner copy. Use for lab changes, ZIP packages, negative and positive fixtures, and lesson-to-capstone evidence checks. |
| [sos-course-review](.agents/skills/sos-course-review/SKILL.md) | Review SimeonOnSecurity instructional content for learning progression, worked examples, practice, and assessment alignment. Use for the instructor role on a lesson, course, or educational guide. |
| [sos-cover-images](.agents/skills/sos-cover-images/SKILL.md) | Produce or replace the lead cover for a SimeonOnSecurity article or guide, including crop review, accessible cover metadata and the Hugo asset path. |
| [sos-crawler-policy](.agents/skills/sos-crawler-policy/SKILL.md) | Review or change SimeonOnSecurity crawler policy. Use for robots.txt bot groups, crawl allow and disallow rules, page and response indexing directives, or sitemap exclusions across site origins. |
| [sos-dependency-upgrades](.agents/skills/sos-dependency-upgrades/SKILL.md) | Upgrade SimeonOnSecurity Hugo, Node packages, theme dependencies, and pinned GitHub Actions. Use for version changes, lockfile maintenance, compatibility checks, or dependency advisories. |
| [sos-disclosure-maintenance](.agents/skills/sos-disclosure-maintenance/SKILL.md) | Maintain the public SimeonOnSecurity security.txt and vulnerability-reporting guidance. Use for expiry, canonical routes, approved reporting contacts, and consistency across served copies. |
| [sos-editorial-navigation](.agents/skills/sos-editorial-navigation/SKILL.md) | Curate SimeonOnSecurity homepage cards, course and practice-test listings, related content, and course calls to action. Use for placement order, locale destinations, and rendered list membership. |
| [sos-editorial-portfolio](.agents/skills/sos-editorial-portfolio/SKILL.md) | Review SimeonOnSecurity's article inventory across topics and locales. Use to shortlist new article opportunities, prioritize refreshes, identify overlapping coverage, and propose consolidations or retirements. |
| [sos-expert-reader](.agents/skills/sos-expert-reader/SKILL.md) | Review SimeonOnSecurity content from an expert's perspective. Use for the campaign expert reader role and checks of assumptions, technical depth, tradeoffs, and boundary cases. |
| [sos-fact-checker](.agents/skills/sos-fact-checker/SKILL.md) | Check material claims in SimeonOnSecurity articles, courses, tools, and public copy. Use to match claims to evidence and verify versions, dates, measurements, and conclusions. |
| [sos-form-delivery](.agents/skills/sos-form-delivery/SKILL.md) | Verify SimeonOnSecurity contact and signup form delivery. Use for provider registration, rendered fields, keyboard operation, validation states, and approved end-to-end delivery tests. |
| [sos-freshness-review](.agents/skills/sos-freshness-review/SKILL.md) | Review a published SimeonOnSecurity page for stale versions, commands, links, screenshots, prices, or dated statements. Use for the independent freshness reviewer role. |
| [sos-graphs](.agents/skills/sos-graphs/SKILL.md) | Create SimeonOnSecurity graphs of measured trends, numeric relationships, functions or node-and-edge topology. Use for time series, XY plots, network paths and dependency maps. |
| [sos-hugo-layout-changes](.agents/skills/sos-hugo-layout-changes/SKILL.md) | Change SimeonOnSecurity Hugo layouts, theme overrides, and shared partials. Use to identify the active template, preserve context and cache behavior, and verify affected page types and pagination. |
| [sos-hugo-output-review](.agents/skills/sos-hugo-output-review/SKILL.md) | Review rendered SimeonOnSecurity output for a fixed source revision. Use for the Hugo output reviewer role and checks of front matter, active layouts, shortcodes, assets, anchors, embeds, and markup. |
| [sos-hugo-validation](.agents/skills/sos-hugo-validation/SKILL.md) | Validate or troubleshoot SimeonOnSecurity Hugo rendering, shortcodes, metadata, feeds, sitemaps, and asset URLs. Select targeted or production-config builds according to the changed surface. |
| [sos-inline-concepts](.agents/skills/sos-inline-concepts/SKILL.md) | Create a text-free conceptual inline illustration for a SimeonOnSecurity article section when the reader needs a visual anchor for an idea, such as trust boundaries or data retention. |
| [sos-inline-evidence](.agents/skills/sos-inline-evidence/SKILL.md) | Prepare an inline image tied to a specific SimeonOnSecurity claim or step, such as a real screenshot, hardware photo or annotated source diagram whose details must match the evidence. |
| [sos-instruction-compliance-review](.agents/skills/sos-instruction-compliance-review/SKILL.md) | Audit whether delegated SimeonOnSecurity agents followed explicit instructions, applicable rules, and assigned skills. Use for evidence-based checks and remediation with a stronger model after a confirmed miss. |
| [sos-link-previews](.agents/skills/sos-link-previews/SKILL.md) | Prepare or verify the Open Graph and X link-preview image for a SimeonOnSecurity article. Use when a shared website link shows the wrong image, poor framing or missing image description. |
| [sos-media-evidence-review](.agents/skills/sos-media-evidence-review/SKILL.md) | Check whether SimeonOnSecurity figures, screenshots, charts, and covers faithfully support their accompanying claims. Use for evidence provenance, crops, labels, units, captions, and misleading visual details. |
| [sos-mid-level-reader](.agents/skills/sos-mid-level-reader/SKILL.md) | Review SimeonOnSecurity content from a mid-level practitioner's perspective. Use for the campaign mid-level reader role and checks of practical applicability, validation, and common failure paths. |
| [sos-opsec-review](.agents/skills/sos-opsec-review/SKILL.md) | Review SimeonOnSecurity publication material for sensitive data exposure. Use for secrets, private identifiers, infrastructure details, screenshot redaction, document metadata, and exposed download contents. |
| [sos-pdfs](.agents/skills/sos-pdfs/SKILL.md) | Create or revise SimeonOnSecurity PDF handouts, field checklists and study guides for screen or print. Use when the requested deliverable is a finished PDF. |
| [sos-powerpoints](.agents/skills/sos-powerpoints/SKILL.md) | Create or revise editable SimeonOnSecurity PowerPoint decks for lessons, briefings and talks. Use for a new PPTX or changes to a supplied presentation. |
| [sos-public-file-delivery](.agents/skills/sos-public-file-delivery/SKILL.md) | Deliver and verify SimeonOnSecurity public PDFs, scripts, lesson files, and archives. Use for downloadable filenames, version changes, referring links, redirects, served bytes, and cache or content-type issues. |
| [sos-pwa-validation](.agents/skills/sos-pwa-validation/SKILL.md) | Verify SimeonOnSecurity service worker registration, PWA manifest and scope, cached revisits, offline navigation, and worker upgrades. Use when changing or diagnosing offline behavior, prefetching, or stale PWA content. |
| [sos-quiz-bank-maintenance](.agents/skills/sos-quiz-bank-maintenance/SKILL.md) | Maintain or audit existing SimeonOnSecurity exam question banks. Use for bank-only corrections, reproducible regeneration, answer keys, domain and objective coverage, and the JSON loaded by a practice test. |
| [sos-release-validation](.agents/skills/sos-release-validation/SKILL.md) | Verify SimeonOnSecurity website releases and public URL changes. Trace a source commit through GitHub Actions, generated artifacts, hosting deployment, and public responses. Use for stale deployments, route moves, redirects, and release sign-off. |
| [sos-repo-media-generation](.agents/skills/sos-repo-media-generation/SKILL.md) | Use the repository's bundled scripts to generate, convert, and validate article media. Apply when a page needs a cover or inline image generated or when generated media needs verification. |
| [sos-reproducibility-review](.agents/skills/sos-reproducibility-review/SKILL.md) | Review SimeonOnSecurity procedures and benchmarks for reproducible evidence. Use for supported versions, inputs, expected outcomes, safe local checks, and measurement comparisons. |
| [sos-search-indexing-operations](.agents/skills/sos-search-indexing-operations/SKILL.md) | Diagnose indexing and search-engine submission for published SimeonOnSecurity URLs. Use for sitemap delivery, IndexNow, submission evidence, and search-console coverage or canonical discrepancies. |
| [sos-search-intent-review](.agents/skills/sos-search-intent-review/SKILL.md) | Review SimeonOnSecurity pages for reader search intent, competing pages, and content boundaries. Use when titles, introductions, or nearby articles appear to answer the same query or promise different results. |
| [sos-security-safety-review](.agents/skills/sos-security-safety-review/SKILL.md) | Review SimeonOnSecurity technical guidance for unsafe defaults, excessive permissions, risky operations, unsupported security claims, and missing safeguards. Use for the security and safety reviewer role. |
| [sos-seo-metadata](.agents/skills/sos-seo-metadata/SKILL.md) | Author or audit SimeonOnSecurity search titles, descriptions, canonicals, robots directives, hreflang, and Schema.org structured markup. Use for search metadata and Google rich-result eligibility checks. |
| [sos-seo-review](.agents/skills/sos-seo-review/SKILL.md) | Review search-facing metadata and discoverability for a fixed SimeonOnSecurity page revision. Use for the SEO reviewer role, including titles, canonicals, links, locale alternates, and structured markup. |
| [sos-site-ci-maintenance](.agents/skills/sos-site-ci-maintenance/SKILL.md) | Maintain SimeonOnSecurity GitHub Actions for Hugo builds, locale selection, and repository validation. Use for workflow triggers, matrix changes, generated artifacts, and CI regressions. |
| [sos-site-incident-recovery](.agents/skills/sos-site-incident-recovery/SKILL.md) | Triage and recover SimeonOnSecurity site incidents. Use for failed rollouts, stale responses, hosting outages, or rollback decisions tied to a known-good public artifact. |
| [sos-site-localization](.agents/skills/sos-site-localization/SKILL.md) | Localize shared SimeonOnSecurity website interface text, menus, forms, and interactive status messages. Use for Hugo i18n keys, locale navigation, language fallbacks, and right-to-left interface checks. |
| [sos-source-provenance-review](.agents/skills/sos-source-provenance-review/SKILL.md) | Trace the provenance of SimeonOnSecurity citations, datasets, benchmark sources, and supplied transcripts. Use for the source provenance reviewer and to identify missing origin, attribution, or methodology. |
| [sos-third-party-integrations](.agents/skills/sos-third-party-integrations/SKILL.md) | Review SimeonOnSecurity third-party scripts, analytics, ads, embeds, and hosting proxies. Use to verify request timing, data sent, browser security policy, and visitor-facing disclosures. |
| [sos-translate-articles](.agents/skills/sos-translate-articles/SKILL.md) | Translate or audit SimeonOnSecurity Hugo article bundles. Use to add missing locales, repair translations, sync an English source revision, or verify localized coverage and rendered links. |
| [sos-translation-quality-review](.agents/skills/sos-translation-quality-review/SKILL.md) | Review a SimeonOnSecurity translation against its exact English source. Use for the translation quality reviewer role, including fluency, technical meaning, markup parity, and rendered fallback or links. |
| [sos-visual-design](.agents/skills/sos-visual-design/SKILL.md) | Apply or review SimeonOnSecurity colors, typography, logos and design constraints across website visuals, videos, decks and print. Use when matching the site brand or choosing a shared palette for multiple assets. |
| [sos-web-quality](.agents/skills/sos-web-quality/SKILL.md) | Plan, run, and verify Lighthouse and web standards audits for the SimeonOnSecurity Hugo site. Use for performance, accessibility, Best Practices, SEO, agentic browsing, and cross-category release or regression checks, including on-site search. |
| [sos-webmcp](.agents/skills/sos-webmcp/SKILL.md) | Audit, add, or repair SimeonOnSecurity WebMCP forms and JavaScript tool registration. Use for Lighthouse findings on missing declarative WebMCP, schema validity, or registered WebMCP tools. |
| [sos-website-review](.agents/skills/sos-website-review/SKILL.md) | Route and coordinate independent SimeonOnSecurity website reviews. Use when assigning reviewer roles, auditing a site surface, or reconciling multiple reviews against one revision. |
| [sos-write-article](.agents/skills/sos-write-article/SKILL.md) | Write or revise sourced SimeonOnSecurity Hugo articles and guides, including Ahrefs-led article campaigns when requested. Use the dedicated course or writeup skill for those formats. |
| [sos-write-writeup](.agents/skills/sos-write-writeup/SKILL.md) | Turn supplied CTF, HackTheBox, Sherlock, or challenge-solving material into a SimeonOnSecurity writeup while preserving technical steps and applying the site redaction conventions. |
| [sos-xml-feed-maintenance](.agents/skills/sos-xml-feed-maintenance/SKILL.md) | Maintain SimeonOnSecurity RSS variants, Google News and SmartNews feeds, image sitemaps, and sitemap indexes. Use for XML output edits and checks of eligibility, timestamps, self-links, and asset paths. |
| [sos-youtube-thumbnails](.agents/skills/sos-youtube-thumbnails/SKILL.md) | Design YouTube video and Shorts thumbnails for SimeonOnSecurity from a title, script, transcript or approved frames. Use for channel artwork tied to a specific video. |

## Cline Rules

| Rule | Topic |
|---|---|
| [01-exam-course-treatment-structure.md](.clinerules/01-exam-course-treatment-structure.md) | Exam Course "Treatment" Structure |
| [02-practice-test-question-generation.md](.clinerules/02-practice-test-question-generation.md) | Practice-Test Question Generation Logic |
| [03-content-writing-style.md](.clinerules/03-content-writing-style.md) | Content Writing Style and Skimmable Formatting |
| [04-article-front-matter-and-media.md](.clinerules/04-article-front-matter-and-media.md) | Article Front Matter, Images, Ads, and Shortcodes |
| [05-ai-writing-avoidance.md](.clinerules/05-ai-writing-avoidance.md) | AI Writing Avoidance (Anti-Pattern Rules) |
| [06-link-verification.md](.clinerules/06-link-verification.md) | Link Verification Before Publishing |
| [07-ad-cta-guidelines.md](.clinerules/07-ad-cta-guidelines.md) | Ad Creative CTA Guidelines |
| [08-clinerules-maintenance.md](.clinerules/08-clinerules-maintenance.md) | Clinerules Maintenance — Capture Lessons as You Work |
| [09-hugo-shortcodes-and-partials.md](.clinerules/09-hugo-shortcodes-and-partials.md) | Hugo Shortcodes and Partials Reference |
| [10-cover-image-generation.md](.clinerules/10-cover-image-generation.md) | Cover Image Generation Pipeline |
| [11-inline-image-strategy.md](.clinerules/11-inline-image-strategy.md) | Inline Image Strategy — Breaking Up Walls of Text |
| [12-writeups-format.md](.clinerules/12-writeups-format.md) | Writeups Format — CTF, Sherlock, and Challenge Write-Ups |
| [13-image-webp-conversion-pipeline.md](.clinerules/13-image-webp-conversion-pipeline.md) | Image WebP Conversion Pipeline |
| [14-xml-feed-and-sitemap-validation.md](.clinerules/14-xml-feed-and-sitemap-validation.md) | XML Feed and Sitemap Validation |
| [15-hugo-internal-template-overrides-and-relative-urls.md](.clinerules/15-hugo-internal-template-overrides-and-relative-urls.md) | Hugo Internal Template Overrides and relativeURLs Pitfalls |
| [16-client-side-tools.md](.clinerules/16-client-side-tools.md) | Client-Side Tools: Privacy, Recalculation, and Verification |
| [17-ai-collaboration-course.md](.clinerules/17-ai-collaboration-course.md) | AI Collaboration Implementation Course |
| [18-article-translations.md](.clinerules/18-article-translations.md) | Article Translation Coverage |
| [19-effective-ai-workflow-course.md](.clinerules/19-effective-ai-workflow-course.md) | Practical AI Workflow Course |
| [20-noncertification-course-hubs-and-labs.md](.clinerules/20-noncertification-course-hubs-and-labs.md) | Non-Certification Course Hubs and Offline Labs |
| [21-visual-design.md](.clinerules/21-visual-design.md) | Visual design for SimeonOnSecurity content |
| [22-seo-metadata-and-structured-markup.md](.clinerules/22-seo-metadata-and-structured-markup.md) | SEO Metadata and Structured Markup |
| [23-agent-discovery-files.md](.clinerules/23-agent-discovery-files.md) | Agent Discovery Files |
| [25-web-accessibility.md](.clinerules/25-web-accessibility.md) | Web accessibility for people and browser agents |
| [26-webmcp.md](.clinerules/26-webmcp.md) | WebMCP forms and tool registration |
| [27-web-quality-and-lighthouse.md](.clinerules/27-web-quality-and-lighthouse.md) | Website Quality and Lighthouse Audits |
| [28-website-release-verification.md](.clinerules/28-website-release-verification.md) | Website Release and Route Verification |
| [29-site-build-maintenance.md](.clinerules/29-site-build-maintenance.md) | Site Build and Dependency Maintenance |
| [30-editorial-inventory-and-navigation.md](.clinerules/30-editorial-inventory-and-navigation.md) | Editorial Inventory and Navigation |
| [31-public-contact-and-contributions.md](.clinerules/31-public-contact-and-contributions.md) | Public Contact and Contribution Workflows |
| [32-website-review.md](.clinerules/32-website-review.md) | Website Review Roles and Evidence |
| [33-subagent-instruction-compliance.md](.clinerules/33-subagent-instruction-compliance.md) | Subagent Instruction Compliance |
| [34-article-review-workflows.md](.clinerules/34-article-review-workflows.md) | Article Review Workflow Execution |

<!-- END GENERATED AGENT INDEX -->
