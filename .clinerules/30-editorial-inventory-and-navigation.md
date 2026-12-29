# Editorial Inventory and Navigation

Use [sos-editorial-portfolio](../.agents/skills/sos-editorial-portfolio/SKILL.md)
to shortlist new articles or prioritize refreshes, consolidation, or retirement.
Use [sos-editorial-navigation](../.agents/skills/sos-editorial-navigation/SKILL.md)
when selecting homepage cards, course links, related content, or calls to action.

Use [sos-search-intent-review](../.agents/skills/sos-search-intent-review/SKILL.md)
when assessing overlapping reader tasks or query intent across specific pages.

- Group localized URLs by source bundle and resolve older routes through the
  current slug and aliases. Record the reader task, evidence of overlap or staleness,
  and affected locales. Keep estimates separate from measured visits. Handle edits
  under [rules 04](04-article-front-matter-and-media.md) and
  [18](18-article-translations.md), and public URL changes under [rule 28](28-website-release-verification.md).
- [Homepage curation](../data/article_index.yml) supplies the page-one curated
  cards. Validate the paths in each affected locale. The related-content and
  course CTA partials have their own selection rules. Check both matching and
  unmatched pages under [rule 09](09-hugo-shortcodes-and-partials.md).
- Use the course and practice-test listings named in [rule 01](01-exam-course-treatment-structure.md)
  when changing certification placement. Where a listing emits ItemList markup,
  match its ordered URLs to the visible cards under [rule 22](22-seo-metadata-and-structured-markup.md).

## Audit recent refreshes for lost detail

- Compare recent article commits and pending refreshes with the pre-refresh
  source. Use large deletions to shortlist pages. Rank candidates by the reader
  decisions, procedures, examples, and verification steps lost in each revision.
- Restore supported material within the current draft. Record why outdated or
  unsupported claims were removed. Check the original section fragments and
  apply the restored material to the corresponding localized editions.
- For a requested revision, edit from the pre-refresh version of each locale.
  Add depth within the existing sections and place new material beside the
  relevant passage. Before committing, compare headings, links, media, code
  blocks, examples, and decision steps against that version. Account for each
  replacement or removal and preserve existing fragments where practical.

## Article opportunity research

- Record one reader task, primary query, intended search market, proposed title and
  slug, closest site route, and planned reader outcome per candidate. Check titles,
  headings, aliases, and the relevant passage in each nearby bundle. If an existing
  page completes the same task, recommend a refresh. Propose a separate page when
  the reader needs a distinct procedure, decision, or result. Name the site page
  from which readers would reach the new article.
- Keep first-party impressions and clicks, third-party keyword estimates, and
  qualitative search evidence separate. For measured or estimated figures, name
  the report, property or market, time window, and filters. Label a dated homepage
  selection as historical context. If a data source is unavailable, state the gap.
  Search results, forum threads, and vendor announcements support intent or timing.
  Record the search provider, date, and any location setting alongside the queries.
  Use another approved public source if the first reader hits a quota. Public search
  observations supply no search volume, ranking forecast, or keyword difficulty score.
- Open primary sources and compare existing answers against the specific reader
  task. Rank candidates by audience fit, evidence of the task, distinction from
  existing coverage, and feasibility of an original contribution. Specify the
  reproducible example, documented comparison, or decision aid the article will add.
  Keep the shortlist and its evidence outside published content.
- For an approved draft, carry the selected brief into
  [article writing](../.agents/skills/sos-write-article/SKILL.md) and its claim evidence
  matrix. Plan a read-only follow-up after the first 28 days of verified indexing
  when first-party data is available. Record impressions and clicks for the canonical
  URL and intended query group, with market and period. Check whether the older page
  and new page receive impressions for the same task before proposing a correction.
