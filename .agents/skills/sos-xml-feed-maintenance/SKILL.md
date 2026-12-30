---
name: sos-xml-feed-maintenance
description: "Maintain SimeonOnSecurity RSS variants, Google News and SmartNews feeds, image sitemaps, and sitemap indexes. Use for XML output edits and checks of eligibility, timestamps, self-links, and asset paths."
---

# Maintain XML feeds and sitemaps

Read [rule 14](../../../.clinerules/14-xml-feed-and-sitemap-validation.md) for output inventory and site checks. Choose build scope with [Hugo validation](../sos-hugo-validation/SKILL.md).

1. Identify output file, intended locale origin and affected page types. Trace the format from effective production workflow config to the active template.
2. Render relevant locales with the workflow's pinned Hugo binary and per-language config. Preserve Git history and `--enableGitInfo` for date checks. Distinguish workflow parity from minified diagnostic runs under rule 14.
3. Parse generated XML. Match published and excluded entries to format filters. Verify absolute URLs on intended origins, language fields where present and each feed's self-link. Check dates against resolved sources and the Google News publication window where applicable.
4. For sitemap changes, check affected locale alternates and canonicals against [rule 22](../../../.clinerules/22-seo-metadata-and-structured-markup.md). Use [SEO metadata](../sos-seo-metadata/SKILL.md) for affected canonicals or HTML language alternates.
   - Verify the [generated sitemap index](../../../layouts/_default/index.sitemapindex.xml) and resolve every child on its own origin.
   - For image sitemap changes, run [`tools/check_image_sitemap_paths.py`](../../../tools/check_image_sitemap_paths.py) against the rendered destination. Match encoded URLs to existing files and verify affected derivative sizes.
5. Record output files, locales, parser and semantic results. Use [release validation](../sos-release-validation/SKILL.md) to verify deployed responses when needed.
