---
name: sos-hugo-layout-changes
description: "Change SimeonOnSecurity Hugo layouts, theme overrides, and shared partials. Use to identify the active template, preserve context and cache behavior, and verify affected page types and pagination."
---

# Change a Hugo layout

Read [rule 09](../../../.clinerules/09-hugo-shortcodes-and-partials.md) for template conventions, [rule 15](../../../.clinerules/15-hugo-internal-template-overrides-and-relative-urls.md) for overrides and URLs, and [rule 08](../../../.clinerules/08-clinerules-maintenance.md) for build scope.

1. Choose a representative URL, locale and output format. Identify source page kind, type and front-matter `layout`. Compare [root layouts](../../../layouts/) with the [soshellofriend theme](../../../themes/soshellofriend/layouts/). Trace the active base, named block and partial calls. Resolve overlaps with a distinctive marker in rendered output.
2. Edit the owning root template or follow rule 09 for theme overrides. Apply rule 15 to built-in `_internal` templates and depth-relative URLs. Use [SEO metadata](../sos-seo-metadata/SKILL.md) for overrides affecting metadata or structured markup and [site localization](../sos-site-localization/SKILL.md) for shared labels or locale navigation.
3. Inspect every affected shared partial caller. Preserve page or dictionary context and return shape. For `partialCached`, compare variant keys against output-changing values such as page or passed option. Verify two callers expecting different results in one build.
4. Preserve paginator setup unless the request changes listing membership. Use [Hugo validation](../sos-hugo-validation/SKILL.md) with the affected surface's workflow config. Check markup and user-facing behavior on each affected page type, a neighboring route and a translated route when relevant.
5. For listing changes, inspect page one, follow the next-page link and open the paginated URL directly. Report configuration, routes and observed markers.
