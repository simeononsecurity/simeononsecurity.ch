---
name: sos-site-localization
description: "Localize shared SimeonOnSecurity website interface text, menus, forms, and interactive status messages. Use for Hugo i18n keys, locale navigation, language fallbacks, and right-to-left interface checks."
---

# Localize the site interface

Read [rule 25](../../../.clinerules/25-web-accessibility.md) for control names, status messages and interaction checks. For article bundles, use [article translation](../sos-translate-articles/SKILL.md).

1. Trace the visible label, computed accessible name or runtime message to the active template or script. Check [root `i18n/` tables](../../../i18n/), [locale config](../../../config/language/) and relevant site or menu parameters. Identify affected locales from effective configs and requested scope.
2. Reuse keys with matching meaning and interpolation. Preserve caller placeholders, counts, plural forms, intentional brand names and technical identifiers.
3. Render English and affected locales with [Hugo validation](../sos-hugo-validation/SKILL.md). Include a right-to-left locale for shared layout or navigation changes. Use `--printI18nWarnings` for diagnostic renders of missing or fallback strings when useful.
   - Test actual locale origins and verify deliberate fallbacks on rendered pages. For repeatable locale-format and Unicode fixtures, use `localization-testing` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification).
   - Inspect visible text, accessible names and changed loading, empty, error or success states. Check rendered language and direction, reading and keyboard order and narrow-screen wrapping.
   - For menus and language switching, trace the active [header](../../../themes/soshellofriend/layouts/partials/header.html) and selector. Test a translated route and, when affected, one without an equivalent. Verify the intended destination host, route and visitor-facing fallback.
4. Record route, locale, expected text and any unresolved fallback.
