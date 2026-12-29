---
name: sos-link-previews
description: "Prepare or verify the Open Graph and X link-preview image for a SimeonOnSecurity article. Use when a shared website link shows the wrong image, poor framing or missing image description."
---

# Prepare an article link preview

Read [visual design](../sos-visual-design/SKILL.md). Open the article in the website checkout. Start with its cover and `coverAlt`. Compare the [Open Graph partial](../../../layouts/partials/opengraph.html) and [X card partial](../../../layouts/partials/twitter_cards.html) if outputs differ.

1. Trace both partials in order. Check page cover, first `images` entry, slug match under `static/img/cover/`, then site default. Even a missing declared cover emits a URL. Check the target before editing metadata.
2. Follow [cover images](../sos-cover-images/SKILL.md) for new article covers or replacement artwork. Inspect the partials' `1200x630 webp q80` derivative of a resolved cover for distortion, legibility and framing, especially diagrams and faces. Save separately requested share graphics at the brief's destination.
3. For website integration, render the target page with [Hugo validation](../sos-hugo-validation/SKILL.md). Source shows intended selection. A local render establishes the emitted card.

## Run the website pipeline

From the website root, set `slug` to the article bundle directory name and `hugo_bin` to extended Hugo matching the [English build workflow](../../../.github/workflows/branch_build_hugo_en.yml) version. For another locale, select its config and Markdown file. The checker verifies input media. Hugo runs both partials to produce the share image and metadata.

```bash
page="content/articles/$slug"
.venv/bin/python tools/check_content_media.py "$page/index.en.md"
preview_root=$(mktemp -d)
mkdir -p "$preview_root/content/articles"
cp -R "$page" "$preview_root/content/articles/"
"$hugo_bin" version
"$hugo_bin" -D -E -F --minify --config config/language/en/config.toml \
  --contentDir "$preview_root/content" --destination "$preview_root/site" \
  --cacheDir "$preview_root/cache"
```

1. Find the rendered article by front-matter URL and page title. Parse the head with an HTML parser. Read `og:image`, dimensions and alt under [Open Graph image properties](https://ogp.me/), plus `twitter:image`, `twitter:image:alt` and `twitter:card`.
2. Open the exact meta tag image path. A cached derivative alone cannot establish the emitted URL. Map each local URL to its rendered file, decode the image and compare actual and declared dimensions.
3. Review title, description and image together at card size. For site-generated charts, graphs, table images or data-point graphics, check the actual crop for a small legible `© SimeonOnSecurity` and retain data-source credit. Correct source composition if resizing clips either credit.

## Codex fallback prompt

```text
Check the sharing preview for [ARTICLE PATH OR APPROVED PAGE URL] using $sos-link-previews. If the checker or local renderer is unavailable, use existing rendered HTML for this article or fetch the supplied public page. Extract the Open Graph and X image URLs, title, alt text and declared dimensions. Open the selected image, verify its real dimensions, and inspect its framing at card size. Compare those results with the intended cover and describe any mismatch. If only source files are available, trace the selection through the two repository partials and identify the unverified output. If the brief requests a standalone asset, export the approved cover to the requested card dimensions and destination. For a generated data graphic, typeset © SimeonOnSecurity once inside the final frame and retain its data citation. Check the final crop and deliver the requested file or findings.
```

## Companion skills

- Use [content media](../sos-content-media/SKILL.md) for missing assets or obsolete extensions.
- Use [Hugo validation](../sos-hugo-validation/SKILL.md) if rendered metadata differs from front matter or locale changes the selected URL.
- Use [SEO metadata](../sos-seo-metadata/SKILL.md) for structured data image fields and [web quality](../sos-web-quality/SKILL.md) for shared render audits.
