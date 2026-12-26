---
name: sos-cover-images
description: "Produce or replace the lead cover for a SimeonOnSecurity article or guide, including crop review, accessible cover metadata and the Hugo asset path."
---

# SimeonOnSecurity Cover Images

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md) and repository rules [04](../../../.clinerules/04-article-front-matter-and-media.md) and [10](../../../.clinerules/10-cover-image-generation.md). Run repository commands from the website checkout.

1. Read the title, opening and conclusion. Identify the subject a reader should recognize at card size. For an article about a particular hardware revision, use a verified photo when physical details matter. Use a text-free editorial illustration for a concept. Keep critical details near the center for the wide preview and social crop.
2. Check the existing `cover`, source credit and locale references. Fix a stale path when the intended original exists. For a licensed third-party cover, retain the source and set `coverCredit` and `coverCreditURL` under rule 04.
3. For a missing generated cover, preview the selected page, substituting the section and slug. Proceed with the scoped generation workflow in rule 10 when the preview selects the intended target. For an existing cover requested for replacement, use rule 10’s exact-asset procedure. `--force` includes missing files and skips existing valid covers.

```bash
.venv/bin/python tools/generate_cover_images.py --content-dir articles --slug SLUG --force --dry-run
.venv/bin/python tools/check_content_media.py --require-cover content/articles/SLUG/index.en.md
```

Open the export, check the focal point at card size and inspect the edges after a social crop. For any newly produced graph, chart, table image or data-point graphic used on the cover, verify its small visible `© SimeonOnSecurity` survives the crop alongside its source attribution. Reject fabricated text, product features or results. Confirm a generated cover decodes as 2048 × 1152 WebP under `assets/img/cover/`. Match the actual filename to `cover: "/img/cover/FILENAME.webp"` and describe the visible art in `coverAlt`. Check shared paths and localized alt text in affected translations. Run the media check after the final edit. Add `--generated` only when every local raster on the selected page uses the generated-image contract.

## Run the generator or execute the fallback

For a missing cover, run the preview above with the actual section and slug. When the selected job and generation route are authorized, run the same command without `--dry-run`. The script saves a uniquely named WebP under `assets/img/cover/` and patches English front matter. Read the resulting path from the page. A valid existing asset needs the targeted replacement workflow in rule 10.

If the generator or its provider is unavailable, substitute the bracketed fields from the actual article and execute this prompt using the available image tool. Keep private details out of the image brief.

```text
Create a wide SimeonOnSecurity editorial cover for “[ARTICLE TITLE]”. The article teaches [ONE SOURCE-SUPPORTED IDEA]. Show [CENTRAL OBJECT OR ACTION] with [ONE CONTEXT DETAIL] on a deep navy #0a0f1e or charcoal background. Use [CHOSEN EDITORIAL ACCENT] to draw attention to the subject. Make the subject recognizable when small and keep its defining features near the center. Use clean digital illustration and lighting. Keep the scene free of lettering, logos, numerals and simulated screen output. Compose for 2048 × 1152, 16:9. If the brief includes a data graphic, reserve room for its separately rendered layer. Keep its small visible © SimeonOnSecurity and source attribution within the crop.
```

Save the actual returned artwork as `assets/img/cover/[descriptive-name].webp`. When available, call `tools.generate_cover_images.save_image(source_path.read_bytes(), destination_path)` with pathlib paths from the website root. Otherwise export through a local raster editor at 2048 × 1152, preserving the subject through the crop. Set the exact front matter and inspect the saved file. If the brief requires a particular photographed unit, use its supplied photo and the [evidence workflow](../sos-inline-evidence/SKILL.md) instead of the illustration prompt.

## Companion skills

Use `imagegen` for fallback illustration when the repository generator is unavailable. Use [link previews](../sos-link-previews/SKILL.md) when a social share card also needs checking. Use [content media](../sos-content-media/SKILL.md) for a bundle repair or conversion spanning several assets.

Use [web quality](../sos-web-quality/SKILL.md) for Lighthouse findings on cover loading or layout stability. Use [SEO metadata](../sos-seo-metadata/SKILL.md) for Article image fields.
Use [accessibility](../sos-accessibility/SKILL.md) when checking the cover's rendered text alternative or its accessible name when linked.
