---
name: sos-xml-feed-maintenance
description: "Maintain SimeonOnSecurity RSS variants, Google News and SmartNews feeds, image sitemaps, and sitemap indexes. Use for XML output edits and checks of eligibility, timestamps, self-links, and asset paths."
---

# Maintain XML feeds and sitemaps

Read [rule 14](../../../.clinerules/14-xml-feed-and-sitemap-validation.md) for the output inventory and site-specific checks. Use [Hugo validation](../sos-hugo-validation/SKILL.md) for build scope.

Use [SEO metadata](../sos-seo-metadata/SKILL.md) when a sitemap change affects canonicals or HTML language alternates.

1. Identify the output file, intended locale origin, and affected page types. Trace the format from the production workflow's effective config to its active template. Treat [`static/sitemap-index.xml`](../../../static/sitemap-index.xml) as a maintained file. Check its referenced sitemap routes when changing sitemap coverage.
2. Render the relevant locales with the workflow's pinned Hugo binary and per-language config. Preserve Git history and `--enableGitInfo` when checking dates. Use rule 14 to distinguish workflow parity from a minified diagnostic run.
3. Parse the generated XML. Confirm published and excluded entries match the format's filters. Check absolute URLs on the intended origins, language fields where present, and each feed's own self-link. Check date fields against their resolved source and the expected publication window for Google News. For sitemap changes, compare affected locale alternates and canonicals with [rule 22](../../../.clinerules/22-seo-metadata-and-structured-markup.md).
4. For image sitemap changes, run [`tools/check_image_sitemap_paths.py`](../../../tools/check_image_sitemap_paths.py) against the rendered destination. Check encoded URLs against existing files and verify affected derivative sizes. Record output files, locales, parser and semantic results. Use [release validation](../sos-release-validation/SKILL.md) when a deployed response needs verification.
