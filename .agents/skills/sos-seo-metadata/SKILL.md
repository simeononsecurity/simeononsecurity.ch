---
name: sos-seo-metadata
description: "Author or audit SimeonOnSecurity search titles, descriptions, canonicals, robots directives, hreflang, and Schema.org structured markup. Use for search metadata and Google rich-result eligibility checks."
---

# SEO metadata and structured markup

Read the [SEO Cline rule](../../../.clinerules/22-seo-metadata-and-structured-markup.md) for site conventions and template ownership. Apply rule 22 to rendered fields.

1. Identify page type, locale, intended canonical URL, indexability and requested search feature. Trace each affected field from front matter or config to the active partial or shortcode. Edit page-specific sources for individual defects. Fix the shared emitter for defects spanning pages.
2. Write a distinct localized title and plain-text description from visible content. Use [article writing](../sos-write-article/SKILL.md) for content revisions and [link previews](../sos-link-previews/SKILL.md) for social cards. Compare canonical, `hreflang`, redirects, sitemap and schema references for the same page.
3. Inventory existing structured data. Choose types and properties from visible content and maintained docs. Reuse existing entities. Publish Article, BlogPosting and article ItemList markup in both JSON-LD and HTML Microdata using shared template data and entity IDs.
4. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to select the build and inspect HTML, including body and footer emitters. For locale changes, render English and a translation. For shared template changes, check minified output and test each affected page type plus an unaffected example.
   - Parse each JSON-LD script as a JSON object or array of objects. Reject empty, malformed or double-encoded blocks.
   - Extract Microdata properties within their scopes. Match Article type, ID, headline, canonical URL, dates, image and nested `Person` byline to JSON-LD and the visible page.
   - On listings, match positions and URLs to visible cards on page one and a later page. Verify linked assets.
   - For step 4 reviewer evidence, confirm the extractor reads rule 22's specified element attributes. Attach scoped values from both formats. Check apparent omissions against rendered elements.
5. Run the relevant validators below. For unpublished work, use rendered code only with approval for external submission. Verify eligibility against current primary sources. Report pages, locales, local and external results and any unverified URLs or eligibility.

## References and checks

- Check Schema.org types and properties with the [Schema Markup Validator](https://validator.schema.org/).
- Find supported features, per-type properties and eligibility policies in [Google Search structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/) and [Google's general structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies). For flagged author, image, headline or date fields, read [Google Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article).
- Run the [Rich Results Test](https://search.google.com/test/rich-results) for Google-supported features. Report detected features and technical eligibility separately from Google's quality, indexing and display decisions.
- Read [Lighthouse structured data guidance](https://developer.chrome.com/docs/lighthouse/seo/structured-data/). Lighthouse excludes this manual audit from the SEO score. Use the current validators above for testing and [web quality](../sos-web-quality/SKILL.md) for Lighthouse and cross-category audit evidence.
- Check URLs and locales against [Google's canonical URL guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) and [localized versions guidance](https://developers.google.com/search/docs/specialty/international/localized-versions).
- Trace sitemap entries, language alternates or exclusions to emitted XML with [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md). Check bot-specific access and indexing directive visibility with [crawler policy](../sos-crawler-policy/SKILL.md). Investigate provider submission, indexing or canonical selection with [search indexing operations](../sos-search-indexing-operations/SKILL.md).
- For supplemental crawlability, markup and answer-engine checks, use [seo](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/seo/SKILL.md) and [seo-aeo-best-practices](https://github.com/sanity-io/agent-toolkit/blob/535d0f7f665131857b25ade4747bb648e00355b3/skills/seo-aeo-best-practices/SKILL.md) through the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill).
