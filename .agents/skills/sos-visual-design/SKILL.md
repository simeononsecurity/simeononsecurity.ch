---
name: sos-visual-design
description: "Apply or review SimeonOnSecurity colors, typography, logos and design constraints across website visuals, videos, decks and print. Use when matching the site brand or choosing a shared palette for multiple assets."
---

# Apply the SimeonOnSecurity visual design

Read [the visual design rule](../../../.clinerules/21-visual-design.md) for role-based colors, verified contrast pairs, type and artwork sources. For a personal Codex install, resolve the skill directory's symlink first. Repository paths in this skill family start at the website checkout. Use that checkout as a reference and write deliverables to the requested destination.

1. Identify where the reader will see the asset, the smallest viewing size, and the fact or action the reader needs to take away. For a set, choose shared type, surface, accent and label roles once.
2. Select the matching row in rule 21. For example, a dark slide with benchmark data uses the dark page and main text pair, a pink title detail if useful, and directly labeled data series. A printable version of the same benchmark uses light stock, dark labels and distinguishable markers. Preserve the same values and units in both.
3. Use the requested format's production skill from [the repository routing table](../../../AGENTS.md). Keep generated editorial art separate from factual evidence. Use the supplied screenshot, measured values or verified schematic whenever the visual makes an exact claim.
4. Inspect the export against its intended background and at final viewing size. Check the smallest label, the meaning of each accent, logo proportions and the intended crop. For a design review, name the affected element, its foreground/background pair, and a specific correction.

## Read the site tokens and check a color pair

From the website checkout, read the live stylesheet values with `rg -n -- '--(background|color|border-color|accent|link):|#fe5186|font-family: Inter' themes/soshellofriend/assets/style-base.css`. Check the generator's separate illustration brief with `rg -n -A 9 'Art style:' tools/generate_cover_images.py` when working on editorial art.

For contrast, the companion `sos-article-video-studio` checkout provides `studio/thumbnail_palette.py`. From that checkout, pass the actual foreground and background as six-digit hex values. This read-only command also shows the helper for choosing a Studio thumbnail background and accent.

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

Typeset `© SimeonOnSecurity` once inside every generated chart, graph, table image or data-point graphic. In a native plot, SVG or editable slide, anchor the text inside the artwork before export. Keep the data source citation. For an uncredited static sRGB raster, run the [footer helper](scripts/credit_data_image.py) from the website checkout. It requires Pillow 10.1+ with FreeType, keeps the original graphic above an added footer, and writes a new PNG or lossless WebP:

```bash
.venv/bin/python .agents/skills/sos-visual-design/scripts/credit_data_image.py \
  input.png output.webp --theme dark
```

Use `--theme light` for print or light figures. Adjust `--font-size PIXELS` if needed at the final display width. The helper adds height and takes a new output path. For a fixed-size thumbnail or card, reserve footer space on the original canvas and draw the credit there during composition. Inspect the final export for the complete string and clear space around data marks.

## Codex fallback prompt

If the palette helper is unavailable, fill the fields from the brief and execute this prompt:

```text
Use $sos-visual-design on [ASSET OR BRIEF] for [MEDIUM, SIZE AND BACKGROUND]. Read rule 21 and select the surface, main text, accent and status colors for this use. Calculate contrast from linear sRGB luminance for the actual foreground/background pairs. Give normal text at least 4.5:1 and essential graphic marks at least 3:1. Keep source evidence and the existing logo faithful. For every generated chart, graph, table image or data-point graphic, typeset © SimeonOnSecurity in small readable text inside the final frame and retain the data source citation. For a review, return each failing element with a specific replacement and its measured ratio. For a production request, apply the selected roles through the matching format skill and inspect the exported asset at the intended size.
```

## Companion skills

- Use [cover images](../sos-cover-images/SKILL.md) for a lead illustration or [YouTube thumbnails](../sos-youtube-thumbnails/SKILL.md) for a video cover with a typeset headline.
- Use [charts](../sos-charts/SKILL.md) or [graphs](../sos-graphs/SKILL.md) when color distinguishes data series or edges. Use [inline evidence](../sos-inline-evidence/SKILL.md) when recoloring would alter recorded evidence.
- Use [PDFs](../sos-pdfs/SKILL.md) for a print proof or [PowerPoints](../sos-powerpoints/SKILL.md) for an editable slide theme. Use [ad creative](../sos-ad-creative/SKILL.md) for a sponsor's palette and CTA.

Use [web quality](../sos-web-quality/SKILL.md) to verify changes to shared web UI. Use [accessibility](../sos-accessibility/SKILL.md) for focus, contrast, and task flows.
