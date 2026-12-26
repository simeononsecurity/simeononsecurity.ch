---
name: sos-link-previews
description: "Prepare or verify the Open Graph and X link-preview image for a SimeonOnSecurity article. Use when a shared website link shows the wrong image, poor framing or missing image description."
---

# Prepare an article link preview

Read [visual design](../sos-visual-design/SKILL.md) and open the article in the website checkout. Start with its cover and `coverAlt`. Compare the [Open Graph partial](../../../layouts/partials/opengraph.html) and [X card partial](../../../layouts/partials/twitter_cards.html) if their output differs.

1. Follow the selection order in both partials. A page cover takes precedence, then the first `images` entry, then a slug match under `static/img/cover/`, then the site default. A declared cover with a missing resource still emits a URL. Check the actual target before adjusting metadata.
2. For a new article cover, follow [cover images](../sos-cover-images/SKILL.md). The partials make a `1200x630 webp q80` derivative from a resolved cover resource. Inspect that derivative for distortion, legibility and framing, particularly for diagrams and faces. A separately requested share graphic belongs at the brief's destination.
3. For website integration, render the target page using [Hugo validation](../sos-hugo-validation/SKILL.md). Read the emitted `og:image`, dimensions and alt, plus `twitter:image`, `twitter:image:alt` and `twitter:card`. Map each local URL to its rendered file, decode the image, and check its actual dimensions against the declared values. Review the title and description alongside the image at card size. A source-only check establishes the intended selection. A local render establishes the emitted card. [Open Graph image properties](https://ogp.me/)

## Run the website pipeline

Hugo executes the two linked partials to produce the share image and metadata. Start from the website root. Set `slug` to the article bundle directory name and `hugo_bin` to the extended Hugo binary matching the version in the [English build workflow](../../../.github/workflows/branch_build_hugo_en.yml). For another locale, select its config and Markdown file. The project checker verifies the input media. The Hugo render verifies the card.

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

Find the rendered article by its front-matter URL and page title. Parse its head with an HTML parser, then open the exact image path from the meta tag. A derivative in a cache alone does not establish which URL the page emits.

If the card uses a site-generated chart, graph, table image or data-point graphic, inspect the actual card for a small, legible `© SimeonOnSecurity` inside the final crop. Keep the data-source credit. Correct the source composition when a resize cuts off either credit.

## Codex fallback prompt

```text
Check the sharing preview for [ARTICLE PATH OR APPROVED PAGE URL] using $sos-link-previews. If the checker or local renderer is unavailable, use existing rendered HTML for this article or fetch the supplied public page. Extract the Open Graph and X image URLs, title, alt text and declared dimensions. Open the selected image, verify its real dimensions, and inspect its framing at card size. Compare those results with the intended cover and describe any mismatch. If only source files are available, trace the selection through the two repository partials and identify the unverified output. If the brief requests a standalone asset, export the approved cover to the requested card dimensions and destination. For a generated data graphic, typeset © SimeonOnSecurity once inside the final frame and retain its data citation. Check the final crop and deliver the requested file or findings.
```

## Companion skills

- Use [cover images](../sos-cover-images/SKILL.md) when the selected cover needs new artwork. Use [content media](../sos-content-media/SKILL.md) when its reference points to a missing asset or obsolete extension.
- Use [Hugo validation](../sos-hugo-validation/SKILL.md) when rendered metadata differs from front matter or the locale changes the selected URL.

Use [SEO metadata](../sos-seo-metadata/SKILL.md) for structured data image fields and [web quality](../sos-web-quality/SKILL.md) for shared render audits.
