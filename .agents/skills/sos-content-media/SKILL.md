---
name: sos-content-media
description: "Generate, replace, convert, or audit cover and inline images for SimeonOnSecurity content. Use for missing article images and complete image batches; use the ad-creative skill for advertisements."
---

## Read first

From the repository root, read `.clinerules/08-clinerules-maintenance.md`, then rules 04, 10, and 11. Read rule 13 only for conversion, stale references, or deployed image failures. Keep policy in those canonical rules. Choose by asset.

- [Cover images](../sos-cover-images/SKILL.md) for lead images, [inline concepts](../sos-inline-concepts/SKILL.md) for illustrations, [inline evidence](../sos-inline-evidence/SKILL.md) for sourced screenshots, photos, or diagrams.
- [Charts](../sos-charts/SKILL.md) for comparisons, distributions, and composition, [graphs](../sos-graphs/SKILL.md) for trends, relationships, and topology.
- [Repo media generation](../sos-repo-media-generation/SKILL.md) for bundled generation, conversion, or output checks, [ad creative](../sos-ad-creative/SKILL.md) for sponsored artwork.

## Scope and audit

Start with requested pages. Avoid site-wide regeneration. Inspect `cover`, `coverAlt`, and every body image reference. Run the read-only checker.

```bash
.venv/bin/python tools/check_content_media.py --require-cover content/articles/ARTICLE/index.en.md
```

The checker verifies exact local targets and raster decoding. Suggestions with the same stem never validate broken references. Inspect SVGs and reported remote assets separately. Check visual quality, Markdown syntax beyond checker coverage, and full Hugo resource resolution independently. Reserve `--generated` for wholly generated batches. Every selected local raster must then be native 2048×1152 WebP.

## Generate or repair

Inspect `tools/generate_cover_images.py`. Use the existing environment and repository pipeline. Never print credentials. Preview the selected article first.

```bash
.venv/bin/python tools/generate_cover_images.py --content-dir articles --slug ARTICLE --force --include-inline-images --dry-run
```

- When generation is needed, repeat the scoped command without `--dry-run`. `--force` includes missing covers and leaves existing images intact.
- Fix obsolete extensions when intended originals exist. For rejected new images, follow rule 10's exact-asset replacement procedure. Never replace real source photos with generated approximations.
- For conversion, inspect all three existing scripts and follow rule 13 in order. Rewrite references only in the correct bundle. Protect remote URLs, excluded icons, and animation. Never delete Hugo caches as a repair shortcut.

## Shrink an oversized raster ("compress")

“Compress” means fewer bytes with the same filename and format. Downloads and external links depend on the exact URL. Never delete, convert to WebP, or redirect for compression, even with a WebP twin. Retire or convert only on explicit request.

1. Measure first. For photographic PNGs, lossless Pillow `optimize=True, compress_level=9` saves about 4%, too little to commit. Use palette quantization for larger savings.
2. Compare settings on a scratch copy. Run `pngquant --force --skip-if-larger --speed 1 --quality=<q> --output <tmp> <src>`, then `oxipng -q -o 4 --strip safe <tmp>`. Visually lossless `--quality=90-100` gives about 41 dB PSNR and 60% savings. `65-85` roughly halves size again (about 37 dB) but risks banding.
3. Compute PSNR against the original with numpy. Compare full-resolution crops of every candidate beside the original. Default to the highest setting without visible differences.
4. Overwrite the original with the chosen file. Confirm unchanged dimensions with `file` and Pillow `verify()`. Include method and PSNR in the commit body.
5. Explain both limits. The unchanged URL serves `immutable` content, so the edge keeps old bytes until a single-URL Custom Purge (rule 13). Git history retains the old blob. Shrinking the repo requires user approval for a history rewrite.

## Re-host externally hosted images

1. Map each distinct remote URL to every referring file and line. Translated bundles share images across locales.
2. Download each URL once and confirm an image content type. Leave dead URLs in place and report them without substitution.
3. Convert per rule 13. Save under a descriptive name in the page bundle. Rewrite EN and locale references as bare-filename `{{< figure >}}` shortcodes preserving alt, caption and link.
4. Verify the commit diff. Every removed line must contain the remote host and every added line must be a figure. Confirm all local `src` targets resolve, all added files decode, no raster originals remain, and `rg` finds no host references.
5. Flag placeholder alt text such as "Illustration related to <heading>" for follow-up. Never silently rewrite placeholders.

## Verify and finish

- Inspect every generated image visually. Reject invented commands, model versions or claims, unreadable text, and misleading pseudo-benchmarks. Match alt text to the image. Use [accessibility](../sos-accessibility/SKILL.md) for alternatives or interaction barriers.
- Rerun the checker. Verify rendered image paths when rule 08 requires rendering. Use [web quality](../sos-web-quality/SKILL.md) for media performance findings.
- When requested, commit assets with referencing pages. Exclude build caches and temporary generation files.
- For deployed replacements, account for rule 13's immutable edge cache. Local checks do not verify live bytes. Purge only within user-authorized deployment scope. Otherwise report the URL and pending deployment step. Never purge site-wide for local authoring.
