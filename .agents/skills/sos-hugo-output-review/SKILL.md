---
name: sos-hugo-output-review
description: "Review rendered SimeonOnSecurity output for a fixed source revision. Use for the Hugo output reviewer role and checks of front matter, active layouts, shortcodes, assets, anchors, embeds, and markup."
---

# Review Hugo output

Read [rule 32](../../../.clinerules/32-website-review.md) and use [Hugo validation](../sos-hugo-validation/SKILL.md) with the applicable site configuration.

1. Record the source revision, locale, target routes, configuration, and available rendered artifacts. Establish what source or build the inspected output represents.
2. Compare front matter with rendered headings, TOC anchors, links, images, embeds, and interactive artifacts. Inspect shortcode output. Use [SEO metadata](../sos-seo-metadata/SKILL.md) for canonicals and agreement between applicable JSON-LD and HTML Microdata. Use [Hugo layout changes](../sos-hugo-layout-changes/SKILL.md) to trace an unexpected override.
3. Report the route, rendered evidence, owning source when known, and smallest correction. Record source-only observations and routes lacking verified output separately.
