# Visual design for SimeonOnSecurity content

For browser audits of shared UI, follow [rule 27](27-web-quality-and-lighthouse.md)
and use [rule 25](25-web-accessibility.md) for contrast, focus, and interaction.

Use [sos-visual-design](../.agents/skills/sos-visual-design/SKILL.md) when
choosing or reviewing site colors, typography, logos, or a shared palette.
Choose the production skill by the requested output.

- Use [sos-charts](../.agents/skills/sos-charts/SKILL.md) for comparisons, distributions, and composition.
- Use [sos-graphs](../.agents/skills/sos-graphs/SKILL.md) for trends, relationships, and topology.
- Use [sos-pdfs](../.agents/skills/sos-pdfs/SKILL.md) for finished PDF handouts and [sos-powerpoints](../.agents/skills/sos-powerpoints/SKILL.md) for editable slides.
- Use [sos-youtube-thumbnails](../.agents/skills/sos-youtube-thumbnails/SKILL.md) for artwork promoting a specific video or Short.

## Website colors and type

The site selects `soshellofriend` and defaults to dark mode in [the site configuration](../config/_default/config.toml). The [head partial](../themes/soshellofriend/layouts/partials/prepended_head.html) loads [style-base.css](../themes/soshellofriend/assets/style-base.css) and [style-append.css](../themes/soshellofriend/assets/style-append.css). Read those files first when matching the site's appearance. The theme's separate `css/variables.css` contains different dark values.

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

- The logo cursor and filled actions use pink `#fe5186`. Use `--on-brand` (`#20131a`) for text on pink. The pair measures 5.76:1. Use the theme's focus outline token for visible keyboard focus.
- Use the control border for boundaries required to identify interactive elements. Use the decorative border for dividers. Keep text at full opacity, including secondary labels.
- Reserve status colors for their meanings. Include a word, symbol or line pattern for each state.
- The site uses Inter with system fallbacks. Use a readable sans serif when Inter is unavailable. Use monospace for commands and literal output. Match the mark to the placement. The [site header](../themes/soshellofriend/layouts/partials/logo.html) renders the configured lowercase wordmark with a prompt mark and cursor. The configuration identifies [banner.webp](../static/img/banner.webp) as the publisher logo. Use the existing asset at its original proportions when a publisher logo is requested.

## Choose colors for the medium

| Output | Starting point | Visual check |
|---|---|---|
| Website figures and slides | Choose the light or dark page and text pair. Use one focal accent and additional series colors as needed. | Read labels at the final display size. Place transparent figures on both page colors. |
| Generated cover and concept art | The [editorial image prompts](../tools/generate_cover_images.py) call for deep navy (for example `#0a0f1e`) or charcoal with blue, green, purple or cyan accents. Use a topic-specific focal subject and a text-free scene. | Inspect the actual illustration and its smallest intended crop. |
| Screenshots, measured plots and technical diagrams | Keep evidence colors and exact values. Put branding in the surrounding caption, frame or labels when useful. | Compare each relevant control, series or connection with the source. |
| Print handouts | Start with the light text/background pair and economical fills. Use headings, rules or outlines to carry structure. | Print or preview at actual size and in grayscale. |
| Sponsor ads | Follow the sponsor's palette and approved CTA treatment in [rule 07](07-ad-cta-guidelines.md). | Check the selected sponsor and placement. |

## Copyright on generated data images

Put the exact text `© SimeonOnSecurity` in small, legible type inside every newly generated chart, graph, table image or single-data-point graphic. This includes topology diagrams, KPI cards and data graphics embedded in covers, thumbnails, PDFs and slides. Keep the original data source or third-party attribution separately. For a third-party figure, preserve its own credit and add the site credit only to the new site-authored composition.

Prefer reserving a lower corner or footer in the native renderer. Typeset the exact string after image generation. Keep the credit inside the final crop, clear of labels, legends and plotted values. For an editable diagram, group the credit with its figure before exporting. For an existing visible site credit, verify the wording and position before adding another. Zoom the final export to its actual display size and confirm the notice is legible. [Raster helper and usage](../.agents/skills/sos-visual-design/SKILL.md)

## Document the production route

When replacing a published data image, keep its source path and format. Match the article's dataset revision and classification rules before redrawing bars or series. If the available rows disagree with a published subtotal, use explicitly reported values for a labeled comparison. Preserve the original plot geometry for series whose values you cannot reproduce. Record the discrepancy and inspect the credit on the exported figure and its smallest article derivative.

For each visual production skill, document the user's matching script, its inputs, its invocation and its output. Identify companion checkouts and temporary scripts explicitly. When a generator is unavailable or unsuitable, give Codex a complete prompt to carry out the same deliverable and verify the result. Name supplemental skills with the specific condition for loading each one. Keep one-off scratch paths out of required dependencies.

## Check legibility

For web text, check for at least 4.5:1 contrast for normal text and 3:1 for large text (18 pt regular or 14 pt bold). Meaningful graphical marks need at least 3:1 against adjacent colors when the mark is necessary to understand the content. Use these as design targets for exported figures and documents. Pair each chart color with a label, marker, dash or other cue. [Text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [Non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)

The main text pairs above measure 11.75:1 in dark mode and 15.91:1 in light mode. Secondary text on the panel measures 6.27:1 in dark mode and 6.12:1 in light mode. Measure the foreground against its rendered surface in both themes and in hover and focus states. For text over artwork, measure against the lightest or darkest area behind the letters, or add a solid backing. Inspect the exported result at reading size.
