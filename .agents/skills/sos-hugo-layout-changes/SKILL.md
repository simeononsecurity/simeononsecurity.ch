---
name: sos-hugo-layout-changes
description: "Change SimeonOnSecurity Hugo layouts, theme overrides, and shared partials. Use to identify the active template, preserve context and cache behavior, and verify affected page types and pagination."
---

# Change a Hugo layout

Read [rule 09](../../../.clinerules/09-hugo-shortcodes-and-partials.md) for site template conventions, [rule 15](../../../.clinerules/15-hugo-internal-template-overrides-and-relative-urls.md) for overrides and URL handling, and [rule 08](../../../.clinerules/08-clinerules-maintenance.md) for build scope.

Use [SEO metadata](../sos-seo-metadata/SKILL.md) when an override changes metadata or structured markup. Use [site localization](../sos-site-localization/SKILL.md) when changing shared labels or locale navigation.

1. Start with a representative URL, locale, and output format. Identify the source page kind, type, and front-matter `layout`. Compare candidates under [root layouts](../../../layouts/) and the [soshellofriend theme](../../../themes/soshellofriend/layouts/). Trace the active base, named block, and partial call chain. Confirm the owner with a distinctive marker in rendered output when candidates overlap.
2. Edit the owning root template or follow rule 09's override convention for theme customizations. For a shared partial, inspect every affected caller and preserve its page or dictionary context and return shape. Follow rule 15 for built-in `_internal` templates and depth-relative URLs.
3. If the partial uses `partialCached`, compare its variant keys with values that change the output, such as the page or a passed option. Verify two callers with different expected results in the same build. Preserve the existing paginator setup unless the request changes which pages the listing includes.
4. Use [Hugo validation](../sos-hugo-validation/SKILL.md) with the workflow config for the affected surface. Check the expected markup and user-facing behavior on each affected page type, a neighboring route, and a translated route when relevant. For listing changes, inspect page one, follow the next-page link, and open the paginated URL directly. Report the configuration, routes, and observed markers.
