---
name: sos-cover-images
description: "Produce or replace the lead cover for a SimeonOnSecurity article or guide, including crop review, accessible cover metadata and the Hugo asset path."
---

# SimeonOnSecurity Cover Images

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md) and repository rules [04](../../../.clinerules/04-article-front-matter-and-media.md) and [10](../../../.clinerules/10-cover-image-generation.md). Run repository commands from the website checkout.

1. Read the title, opening and conclusion. Choose a subject recognizable at card size. Center key details for wide previews and social crops.
2. Use a verified photo when physical details of a hardware revision matter. For a specific photographed unit, skip the illustration prompt. Use the supplied photo and the [evidence workflow](../sos-inline-evidence/SKILL.md). Reserve text-free editorial illustrations for concepts.
3. Check `cover`, source credit and locale references. Fix stale paths when originals exist. For licensed third-party covers, retain the source and set `coverCredit` and `coverCreditURL` under rule 04.

## Run the generator or execute the fallback

For requested replacements, follow rule 10's exact-asset procedure. `--force` includes missing files and skips valid covers.

For a missing generated cover, substitute the actual section and slug. Run the first command to preview. Run the second after the final edit.

```bash
.venv/bin/python tools/generate_cover_images.py --content-dir articles --slug SLUG --force --dry-run
.venv/bin/python tools/check_content_media.py --require-cover content/articles/SLUG/index.en.md
```

Confirm the preview selects the intended target. Under rule 10, rerun without `--dry-run` only with authorization for both the job and generation route. The generator saves a unique WebP under `assets/img/cover/` and patches English front matter. Read the resulting path from the page.

If the generator or provider is unavailable, use `imagegen` for fallback illustrations. Fill bracketed fields from the article, exclude private details and execute this prompt with the available image tool.

```text
Create a wide SimeonOnSecurity editorial cover for “[ARTICLE TITLE]”. The article teaches [ONE SOURCE-SUPPORTED IDEA]. Show [CENTRAL OBJECT OR ACTION] with [ONE CONTEXT DETAIL] on a deep navy #0a0f1e or charcoal background. Use [CHOSEN EDITORIAL ACCENT] to draw attention to the subject. Make the subject recognizable when small and keep its defining features near the center. Use clean digital illustration and lighting. Keep the scene free of lettering, logos, numerals and simulated screen output. Compose for 2048 × 1152, 16:9. If the brief includes a data graphic, reserve room for its separately rendered layer. Keep its small visible © SimeonOnSecurity and source attribution within the crop.
```

Save returned artwork as `assets/img/cover/[descriptive-name].webp`. When available, call `tools.generate_cover_images.save_image(source_path.read_bytes(), destination_path)` with pathlib paths from the website root. Otherwise export at 2048 × 1152 in a local raster editor, preserving the subject through the crop. Set exact front matter.

### Verify the final cover

- Open the saved export. Inspect the focal point at card size and edges after social cropping. Reject fabricated text, product features or results.
- For new graphs, charts, table images or data-point graphics on covers, verify the small visible `© SimeonOnSecurity` and source attribution survive cropping.
- Confirm generated covers decode as 2048 × 1152 WebP under `assets/img/cover/`. Match filenames to `cover: "/img/cover/FILENAME.webp"`. Describe visible art in `coverAlt`. Check shared paths and localized alt text in affected translations.
- Run the media check after final edits. Add `--generated` only if every local raster on the page meets the generated-image contract.

## Companion skills

- [Link previews](../sos-link-previews/SKILL.md) for social share cards.
- [Content media](../sos-content-media/SKILL.md) for multi-asset bundle repairs or conversions.
- [Web quality](../sos-web-quality/SKILL.md) for Lighthouse findings on cover loading or layout stability.
- [SEO metadata](../sos-seo-metadata/SKILL.md) for Article image fields.
- [Accessibility](../sos-accessibility/SKILL.md) for rendered text alternatives or linked cover names.
