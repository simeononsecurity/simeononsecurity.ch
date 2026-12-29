# Visual design for SimeonOnSecurity content

Audit shared UI in browsers under [rule 27](27-web-quality-and-lighthouse.md).
Check contrast, focus and interaction under [rule 25](25-web-accessibility.md).

- Choose or review site colors, typography, logos and shared palettes with [sos-visual-design](../.agents/skills/sos-visual-design/SKILL.md).
- Compare items, distributions and composition with [sos-charts](../.agents/skills/sos-charts/SKILL.md).
  Show trends, relationships and topology with [sos-graphs](../.agents/skills/sos-graphs/SKILL.md).
- Produce finished PDF handouts with [sos-pdfs](../.agents/skills/sos-pdfs/SKILL.md)
  and editable slides with [sos-powerpoints](../.agents/skills/sos-powerpoints/SKILL.md).
- Promote specific videos or Shorts with [sos-youtube-thumbnails](../.agents/skills/sos-youtube-thumbnails/SKILL.md).

## Website colors and type

[Site configuration](../config/_default/config.toml) defaults to `soshellofriend` in dark mode.
Read the configuration, [head partial](../themes/soshellofriend/layouts/partials/prepended_head.html)
and its loaded [style-base.css](../themes/soshellofriend/assets/style-base.css) and
[style-append.css](../themes/soshellofriend/assets/style-append.css) first.
The theme's separate `css/variables.css` lists different dark values.

| Role | Dark | Light |
|---|---|---|
| Page | `#161617` | `#ffffff` |
| Panel or code surface | `#323337` | `#eaeaea` |
| Header | `#252627` | `#fafafa` |
| Main text | `#d0d0d3` | `#222222` |
| Secondary text | `#b6b6bf` | `#55555f` |
| Decorative border | `#4a4b50` | `#dcdcdc` |
| Control border | `#898a95` | `#6b6876` |
| Focus outline | `#ff88ae` | `#8a2350` |
| Prose link | `#82ceff` | `#005aaa` |

### Controls, typography and marks

- Use pink `#fe5186` for logo cursor and filled actions. Pair with `--on-brand` text
  (`#20131a`, 5.76:1). Use the theme focus outline token for visible keyboard focus.
- Identify interactive boundaries with control borders. Reserve decorative borders for dividers.
  Keep all text, including secondary labels, fully opaque.
- Reserve status colors for their meanings. Add a word, symbol or line pattern per state.
- Follow the site's Inter and system fallbacks. Substitute readable sans serif if unavailable.
  Use monospace for commands and literal output.
- Match placement. The [site header](../themes/soshellofriend/layouts/partials/logo.html)
  shows the configured lowercase wordmark, prompt mark and cursor. For publisher logos,
  use the configured [banner.webp](../static/img/banner.webp) at original proportions.

## Choose colors for the medium

| Output | Starting point | Visual check |
|---|---|---|
| Website figures and slides | Pair light or dark page and text. Use one focal accent plus necessary series colors. | Read labels at final size. Test transparent figures on both backgrounds. |
| Generated covers and concept art | Follow [editorial image prompts](../tools/generate_cover_images.py). Use deep navy (e.g. `#0a0f1e`) or charcoal with blue, green, purple or cyan accents. Use a text-free scene with a topic-specific focal subject. | Inspect the illustration and smallest intended crop. |
| Screenshots, measured plots and technical diagrams | Preserve evidence colors and exact values. Brand captions, frames or labels where useful. | Compare relevant controls, series and connections against source. |
| Print handouts | Use light-theme text and background, economical fills and structural headings, rules or outlines. | Print or preview at actual size and in grayscale. |
| Sponsor ads | Follow sponsor palette and approved CTA under [rule 07](07-ad-cta-guidelines.md). | Verify sponsor and placement. |

## Copyright on generated data images

Place `© SimeonOnSecurity` in small, legible type inside every new chart, graph,
table image or single-data-point graphic. Include topology diagrams, KPI cards
and data graphics embedded in covers, thumbnails, PDFs and slides.

- Keep data sources and third-party credits separate. Preserve third-party figure credits.
  Add site credit only to the new site-authored composition.
- Check existing site credit wording and position before adding another.
  Prefer reserving a lower corner or footer in the native renderer.
- Typeset the exact notice after generation. Stay inside the final crop and clear
  of labels, legends and values. Group credit with editable diagrams before export.
- Zoom the export to actual display size and verify legibility.
  See [Raster helper and usage](../.agents/skills/sos-visual-design/SKILL.md).

## Document the production route

### Replace published data images

- Preserve source path and format. Match the article's dataset revision and classification
  rules before redrawing bars or series.
- When rows conflict with a published subtotal, label the comparison and use explicitly
  reported values. Preserve plot geometry for unreproducible series. Record discrepancies.
- Inspect credit on the export and smallest article derivative.

### Maintain visual production skills

- For each skill, document the user's matching script, inputs, invocation and output. Identify companion
  checkouts and temporary scripts. Exclude one-off scratch paths from dependencies.
- For missing or unsuitable generators, supply a complete Codex prompt to produce
  and verify the same deliverable. Name each supplemental skill and its loading condition.

## Check legibility

Enforce these minimums on the web. Use them as design targets for exported figures and documents.

| Element | Minimum contrast |
|---|---|
| Normal [text](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | 4.5:1 |
| Large text (18 pt regular or 14 pt bold) | 3:1 |
| [Graphical marks](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html) essential to understanding | 3:1 against adjacent colors |

| Site measurement | Dark | Light |
|---|---|---|
| Main text on page | 11.75:1 | 15.91:1 |
| Secondary text on panel | 6.27:1 | 6.12:1 |

- Measure foreground against rendered surfaces in both themes, including hover and focus.
- For text over artwork, measure against the lightest or darkest area behind letters
  or add solid backing.
- Pair every chart color with a label, marker, dash or other cue. Inspect exports at reading size.
