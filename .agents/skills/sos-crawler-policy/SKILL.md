---
name: sos-crawler-policy
description: "Review or change SimeonOnSecurity crawler policy. Use for robots.txt bot groups, crawl allow and disallow rules, page and response indexing directives, or sitemap exclusions across site origins."
---

# Verify crawler policy

Read [rule 22](../../../.clinerules/22-seo-metadata-and-structured-markup.md) for crawling and indexing signals, and [rule 09](../../../.clinerules/09-hugo-shortcodes-and-partials.md) for bot groups. Use [SEO metadata](../sos-seo-metadata/SKILL.md) for other page metadata and [agent discovery](../sos-agent-discovery/SKILL.md) for advertised agent resources.

1. Record each affected origin, crawler product token, and representative allowed and disallowed path. State the expected crawl rule, page indexing directive, and sitemap inclusion separately.
2. Inspect [`static/robots.txt`](../../../static/robots.txt) and the [Hugo robots template](../../../layouts/_default/robots.txt). Use [Hugo validation](../sos-hugo-validation/SKILL.md) to confirm the emitted policy for the applicable locale build. Apply the approved decision consistently where both sources govern the same behavior.
3. Evaluate the emitted rules locally using named crawler tokens and an unmatched token for wildcard fallback. Check overlapping path rules and repeated matching groups under [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.2.1). Test a permitted neighboring path for each scoped exclusion.
4. Check HTML meta robots, the effective `X-Robots-Tag`, and the URL's presence in applicable sitemaps as separate checks. Use [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md) for sitemap entries. When relying on `noindex`, verify the affected crawler is allowed to see the directive. Use [release validation](../sos-release-validation/SKILL.md) for public responses and report the observed directives by origin.
