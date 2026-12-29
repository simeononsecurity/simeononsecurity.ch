---
name: sos-crawler-policy
description: "Review or change SimeonOnSecurity crawler policy. Use for robots.txt bot groups, crawl allow and disallow rules, page and response indexing directives, or sitemap exclusions across site origins."
---

# Verify crawler policy

Read [rule 22](../../../.clinerules/22-seo-metadata-and-structured-markup.md) for crawling and indexing signals, and [rule 09](../../../.clinerules/09-hugo-shortcodes-and-partials.md) for bot groups. Use [SEO metadata](../sos-seo-metadata/SKILL.md) for other page metadata and [agent discovery](../sos-agent-discovery/SKILL.md) for advertised agent resources.

1. Record affected origins, crawler product tokens, and representative allowed and disallowed paths. Separate expected crawl rules, indexing directives, and sitemap inclusion.
2. Inspect [`static/robots.txt`](../../../static/robots.txt) and the [Hugo robots template](../../../layouts/_default/robots.txt). Apply approved changes consistently where both govern the same behavior. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to verify emitted policy for the relevant locale build.
3. Test output locally with named tokens and an unmatched token for wildcard fallback. Check overlapping paths and repeated matching groups under [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.2.1). Test a permitted neighboring path per scoped exclusion.
4. Separately verify HTML meta robots, effective `X-Robots-Tag`, and URL inclusion in applicable sitemaps. Use [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md) for sitemap entries. When relying on `noindex`, confirm the crawler has access to the directive. Use [release validation](../sos-release-validation/SKILL.md) for public responses. Report observed directives by origin.
