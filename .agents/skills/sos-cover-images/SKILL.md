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

Open the export, check the focal point at card size and inspect the edges after a social crop. Reject fabricated text, product features or results. Confirm a generated cover decodes as 2048 × 1152 WebP under `assets/img/cover/`. Match the actual filename to `cover: "/img/cover/FILENAME.webp"` and describe the visible art in `coverAlt`. Check shared paths and localized alt text in affected translations. Run the media check after the final edit. Add `--generated` only when every local raster on the selected page uses the generated-image contract.
