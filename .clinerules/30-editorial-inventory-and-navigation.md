# Editorial Inventory and Navigation

Use [sos-editorial-portfolio](../.agents/skills/sos-editorial-portfolio/SKILL.md)
to prioritize refreshes, consolidation, or retirement across published content.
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
