---
name: sos-translate-articles
description: "Translate or audit SimeonOnSecurity Hugo article bundles. Use to add missing locales, repair translations, sync an English source revision, or verify localized coverage and rendered links."
---

# Translate or audit an article bundle

Read [rule 18](../../../.clinerules/18-article-translations.md) for coverage, translation, validation and review. For batches, follow its claim, source hash, frozen snapshot and review steps.

1. Locate `content/articles/**/index.en.md` and sibling `index.<locale>.md` files. Derive configured locales from [`config/_default/config.toml`](../../../config/_default/config.toml). Record the source revision, requested locales and missing or incomplete files.
2. Select the workflow.
   - For audits, inspect current files without edits. Check localized taxonomy, links and fragments, then run the applicable read-only checks in step 5.
   - For missing-only work, preserve existing locale files and report inherited findings.
   - For repairs, compare affected sections and metadata with English.
   - For syncs, identify changed claims, steps, examples and links. Apply those changes to requested locales after source verification.
3. Before editing a locale, record the SHA-256 of the complete, verified English `index.en.md`. For new or revised articles, wait for source review and a frozen revision. Use the approved English source throughout. If its hash changes, pause locale work, confirm the new reviewed source and sync every affected locale before review.
4. Translate reader-facing text around preserved terms. Keep meaning, structure, shortcodes, code, literal markers and technical identifiers per rule 18. Use [site localization](../sos-site-localization/SKILL.md) for shared interface strings. Apply [rule 04](../../../.clinerules/04-article-front-matter-and-media.md#front-matter) to localized taxonomy. Use `C Sharp` in `tags` and `genre`. After taxonomy path fixes, run the [Hugo filename check](../sos-hugo-validation/SKILL.md#choose-the-check).
5. From the repository root, run `python3 tools/check_translation_english_leakage.py <bundle> --fail-on-english-fallback` on the selected bundle. Check staged candidates before integration and repeat on the in-tree bundle. Compare every finding with source and translation.
   - The checker covers the entire bundle, including missing configured locales. For limited scope, record inherited or out-of-scope findings without claiming full verification.
   - Render changed locales under rule 18 with [Hugo validation](../sos-hugo-validation/SKILL.md). Check localized headings and markup. Verify destinations and fragments with [article links](../sos-article-links/SKILL.md).
6. Use [translation quality review](../sos-translation-quality-review/SKILL.md) when independent review applies. For an [authorized solo article refresh](../../../.clinerules/18-article-translations.md#authorized-solo-article-refreshes), verify the exact frozen source and locale candidates yourself and record self-review before the local commit. Report verified, missing, incomplete and blocked locales, inherited findings and pending render checks.
