---
name: sos-hugo-output-review
description: "Review rendered SimeonOnSecurity output for a fixed source revision. Use for the Hugo output reviewer role and checks of front matter, active layouts, shortcodes, assets, anchors, embeds, and markup."
---

# Review Hugo output

Read [rule 32](../../../.clinerules/32-website-review.md). Apply [Hugo validation](../sos-hugo-validation/SKILL.md) with the relevant site configuration.

1. Record source revision, locale, target routes, configuration and available renders. Confirm which source or build produced each inspected artifact.
2. Compare front matter with rendered headings, TOC anchors, links, images, embeds and interactive artifacts. Inspect shortcode output. Check canonicals and applicable JSON-LD agreement with HTML Microdata using [SEO metadata](../sos-seo-metadata/SKILL.md). Trace unexpected overrides with [Hugo layout changes](../sos-hugo-layout-changes/SKILL.md).
3. Report route, rendered evidence, owning source file when known and smallest correction. Separate source-only observations and routes lacking verified output.
