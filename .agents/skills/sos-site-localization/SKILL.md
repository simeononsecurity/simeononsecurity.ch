---
name: sos-site-localization
description: "Localize shared SimeonOnSecurity website interface text, menus, forms, and interactive status messages. Use for Hugo i18n keys, locale navigation, language fallbacks, and right-to-left interface checks."
---

# Localize the site interface

For repeatable locale-format and Unicode fixtures, use `localization-testing` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification). Exercise the site's actual locale origins and expected fallbacks.

Read [rule 25](../../../.clinerules/25-web-accessibility.md) for control names, status messages, and interaction checks. Use [article translation](../sos-translate-articles/SKILL.md) for article bundles.

1. Trace the visible label, computed accessible name, or runtime message to the active template or script. Check [root `i18n/` tables](../../../i18n/), the applicable [locale config](../../../config/language/), and relevant site or menu parameters. Derive which locales consume the string from the effective configs and the requested scope.
2. Reuse an existing key where the meaning and interpolation match. Preserve the caller's placeholders, counts, and plural forms when editing entries. Keep intentional brand names and technical identifiers intact. Inspect missing or fallback strings in a diagnostic render with `--printI18nWarnings` when useful. Verify deliberate fallbacks in the rendered page.
3. For menus and language switching, follow the active [header](../../../themes/soshellofriend/layouts/partials/header.html) and its selector. Test a route with a matching translation and, when affected, one without an equivalent. Verify the destination host, route, and visitor-facing fallback against the intended behavior.
4. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to render English and affected locales. Inspect visible text, accessible names, and any changed loading, empty, error, or success state. Include a right-to-left locale when changing shared layout or navigation. Check rendered language and direction, reading and keyboard order, and narrow-screen wrapping. Record the route, locale, expected text, and any unresolved fallback.
