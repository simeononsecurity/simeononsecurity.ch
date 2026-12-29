---
name: sos-translate-articles
description: "Translate or audit SimeonOnSecurity Hugo article bundles. Use to add missing locales, repair translations, sync an English source revision, or verify localized coverage and rendered links."
---

# Translate or audit an article bundle

Apply [rule 04](../../../.clinerules/04-article-front-matter-and-media.md#front-matter) to localized taxonomy values. Use `C Sharp` in `tags` and `genre`, and run the [Hugo filename check](../sos-hugo-validation/SKILL.md#choose-the-check) after fixing a taxonomy path.

Read [rule 18](../../../.clinerules/18-article-translations.md) for coverage, translation, validation, and review requirements.

Start translation from a complete, verified English `index.en.md` revision.
Record its SHA-256 before editing a locale. If the English article is being
written or revised, wait until the source review finishes and the new revision
is frozen. If the hash changes during translation, pause the locale work,
confirm the new reviewed source, and sync every affected locale before review.

Use [article links](../sos-article-links/SKILL.md) when verifying localized destinations and fragments. Use [site localization](../sos-site-localization/SKILL.md) for shared interface strings.
Use [translation quality review](../sos-translation-quality-review/SKILL.md) for an independent verdict on specific locales against the English source.

1. Locate the `content/articles/**/index.en.md` source and its sibling `index.<locale>.md` files. Derive configured locales from [`config/_default/config.toml`](../../../config/_default/config.toml). Record the source revision, requested locales, and which files are missing or incomplete.
2. Select the workflow. For missing-only work, preserve existing locale files and report inherited findings. For repair, compare the affected sections and metadata against English. To sync an English revision, identify the changed claims, steps, examples, and links, then apply those changes to the requested locales. For an audit, collect findings from the current files without editing them.
3. Preserve meaning, structure, shortcodes, code, literal markers, and technical identifiers as specified in rule 18. Translate reader-facing text around preserved terms. Keep the approved English source as the reference for the translation pass.
4. Run `python3 tools/check_translation_english_leakage.py <bundle> --fail-on-english-fallback` on the selected bundle from the repository root. The checker reports findings across the bundle, including missing configured locales. For a limited-scope request, record inherited or out-of-scope findings without calling the full bundle verified. Check staged candidates before integration and repeat the check on the in-tree bundle. Review each finding against the actual source and translation. Render changed locales under rule 18 and verify localized links, headings, fragments, and markup. Use [Hugo validation](../sos-hugo-validation/SKILL.md) for the applicable render.
5. For batch work, follow rule 18's claim, source hash, frozen snapshot, and review steps. Report verified, missing, incomplete, and blocked locales with any inherited findings and render checks still pending.
