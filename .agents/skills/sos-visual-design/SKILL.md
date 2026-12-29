---
name: sos-visual-design
description: "Apply or review SimeonOnSecurity colors, typography, logos and design constraints across website visuals, videos, decks and print. Use when matching the site brand or choosing a shared palette for multiple assets."
---

# Apply the SimeonOnSecurity visual design

For personal Codex installs, resolve the skill directory symlink first. Resolve this skill family's repository paths from the website checkout. Use the checkout as a reference. Write deliverables to the requested destination.

1. Identify medium, smallest viewing size and the reader's key fact or action. For sets, choose shared type, surface, accent and label roles once.
2. Select the matching row in [visual design rule 21](../../../.clinerules/21-visual-design.md) for role-based colors, verified contrast pairs, type and artwork sources.
   - On a dark benchmark slide, pair dark page with main text, optionally add a pink title detail and label series directly.
   - For print, use light stock, dark labels and distinct markers. Keep values and units identical across formats.
3. Choose the format's production skill from [the repository routing table](../../../AGENTS.md). Separate generated editorial art from factual evidence. Use the supplied screenshot, measured values or verified schematic for exact claims.
4. Inspect the export at final size on its intended background. Check the smallest label, each accent's meaning, logo proportions and crop. For reviews, name the affected element, foreground/background pair and specific correction.

## Read the site tokens and check a color pair

From the website checkout, read live values with `rg -n -- '--(background|color|border-color|accent|link):|#fe5186|font-family: Inter' themes/soshellofriend/assets/style-base.css`. For editorial art, check the generator's separate illustration brief with `rg -n -A 9 'Art style:' tools/generate_cover_images.py`.

From the companion `sos-article-video-studio` checkout, test contrast with `studio/thumbnail_palette.py`. Supply actual foreground and background as six-digit hex values. This read-only example also shows how to select a Studio thumbnail background and accent.

```bash
python3 -B - '#d0d0d3' '#161617' <<'PY'
import sys
from studio.thumbnail_palette import contrast, generated_palette

ratio = contrast(sys.argv[1], sys.argv[2])
print(f"Text contrast: {ratio:.2f}:1, normal text passes: {ratio >= 4.5}")
print("Studio background and accent:", generated_palette("#161617", "#00aaff"))
PY
```

## Add a copyright credit to data images

Typeset `© SimeonOnSecurity` once inside every generated chart, graph, table image or data-point graphic. Retain the data source citation.

- For native plots, SVGs or editable slides, anchor the credit inside the artwork before export.
- For fixed-size thumbnails or cards, reserve footer space on the original canvas and draw the credit during composition.
- For uncredited static sRGB rasters with room for added height, run the [footer helper](scripts/credit_data_image.py) from the website checkout. Pillow 10.1+ with FreeType is required. The helper keeps the original graphic above a new footer. Supply a new PNG or lossless WebP output path.

```bash
.venv/bin/python .agents/skills/sos-visual-design/scripts/credit_data_image.py \
  input.png output.webp --theme dark
```

Use `--theme light` for print or light figures. Adjust `--font-size PIXELS` as needed at final display width. Inspect the export for the full credit and clear space around data marks.

## Codex fallback prompt

If the palette helper is unavailable, fill the fields from the brief and execute this prompt.

```text
Use $sos-visual-design on [ASSET OR BRIEF] for [MEDIUM, SIZE AND BACKGROUND]. Read rule 21 and select the surface, main text, accent and status colors for this use. Calculate contrast from linear sRGB luminance for the actual foreground/background pairs. Give normal text at least 4.5:1 and essential graphic marks at least 3:1. Keep source evidence and the existing logo faithful. For every generated chart, graph, table image or data-point graphic, typeset © SimeonOnSecurity in small readable text inside the final frame and retain the data source citation. For a review, return each failing element with a specific replacement and its measured ratio. For a production request, apply the selected roles through the matching format skill and inspect the exported asset at the intended size.
```

## Companion skills

- Choose [cover images](../sos-cover-images/SKILL.md) for lead illustrations or [YouTube thumbnails](../sos-youtube-thumbnails/SKILL.md) for video covers with typeset headlines.
- Use [charts](../sos-charts/SKILL.md) or [graphs](../sos-graphs/SKILL.md) when color distinguishes series or edges. Use [inline evidence](../sos-inline-evidence/SKILL.md) when recoloring would alter recorded evidence.
- Use [PDFs](../sos-pdfs/SKILL.md) for print proofs, [PowerPoints](../sos-powerpoints/SKILL.md) for editable slide themes and [ad creative](../sos-ad-creative/SKILL.md) for sponsor palettes and CTAs.
- Verify shared web UI changes with [web quality](../sos-web-quality/SKILL.md). Use [accessibility](../sos-accessibility/SKILL.md) for focus, contrast and task flows.
