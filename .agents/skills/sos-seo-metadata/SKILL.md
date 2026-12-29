---
name: sos-seo-metadata
description: "Author or audit SimeonOnSecurity search titles, descriptions, canonicals, robots directives, hreflang, and Schema.org structured markup. Use for search metadata and Google rich-result eligibility checks."
---

# SEO metadata and structured markup

Read the [SEO Cline rule](../../../.clinerules/22-seo-metadata-and-structured-markup.md) for site conventions and template ownership. Use [article writing](../sos-write-article/SKILL.md) when the metadata needs a content revision, [link previews](../sos-link-previews/SKILL.md) for social cards, and [Hugo validation](../sos-hugo-validation/SKILL.md) to select the build and inspect its output.

1. Identify the page type, locale, intended canonical URL, indexability, and requested search feature. Trace each affected field from front matter or config to the active partial or shortcode. Make page-specific edits at the source. Fix a shared emitter when the same defect spans pages.
2. Write a distinct localized title and plain-text description based on the visible page. For URLs, compare canonical, `hreflang`, redirects, sitemap, and schema references where they describe the same page. Include an English and a translated render for locale changes.
3. Inventory the structured data already emitted. Publish Article, BlogPosting, and article ItemList markup in both JSON-LD and HTML Microdata. Use shared template data and entity IDs for both formats under rule 22. Select types and properties from the visible content and maintained docs. Reuse an existing entity when a page already describes it.
4. Inspect the built HTML, including body and footer emitters. Parse every JSON-LD script as a JSON object or array of objects. Reject empty, malformed, or double-encoded blocks. Extract the Microdata properties from their containing scopes and verify the Article type, ID, headline, canonical URL, dates, image, and nested `Person` byline agree with JSON-LD and the visible page. On listings, compare positions and URLs with the visible cards on page one and a later page. Verify linked assets. Check minified output and test each affected page type plus an unaffected example when changing a shared template.
5. Use the validators below for their respective checks. For unpublished work, use rendered code only when approved for external submission. Report the pages and locales checked, local and external results, and any unverified URLs or eligibility. Lighthouse marks this audit as manual and excludes it from the SEO score.

When preparing reviewer evidence for step 4, confirm the extractor reads the element attributes specified in rule 22. Attach the scoped values from both formats and check any apparent absence against the rendered element.

For supplemental crawlability, markup, and answer-engine checks, use
[seo](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/seo/SKILL.md) and [seo-aeo-best-practices](https://github.com/sanity-io/agent-toolkit/blob/535d0f7f665131857b25ade4747bb648e00355b3/skills/seo-aeo-best-practices/SKILL.md) through the
[external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill). Apply rule 22 to the site's rendered fields
and verify search feature eligibility against the current primary source.

## References and checks

- Check Schema.org types and properties with the [Schema Markup Validator](https://validator.schema.org/).
- Find supported features, per-type properties, and eligibility policies in [Google Search structured data documentation](https://developers.google.com/search/docs/appearance/structured-data/) and [Google's general structured data guidelines](https://developers.google.com/search/docs/appearance/structured-data/sd-policies).
- Test Google-supported features with the [Rich Results Test](https://search.google.com/test/rich-results). Report the detected features and technical eligibility separately from Google's quality, indexing, and display decisions.
- Read the manual audit description in [Lighthouse structured data guidance](https://developer.chrome.com/docs/lighthouse/seo/structured-data/). Use the current validators above for testing.
- Check URL and locale behavior against [Google's canonical URL guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) and [localized versions guidance](https://developers.google.com/search/docs/specialty/international/localized-versions).

Use [web quality](../sos-web-quality/SKILL.md) for Lighthouse and cross-category audit evidence. Read [Google Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article) when a report flags author, image, headline, or date fields.

Use [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md) when tracing sitemap entries, language alternates, or exclusions to their emitted XML.
Use [crawler policy](../sos-crawler-policy/SKILL.md) for bot-specific access and for checking whether a crawler sees a page's indexing directive.
Use [search indexing operations](../sos-search-indexing-operations/SKILL.md)
when investigating provider submission, indexing, or canonical selection.
