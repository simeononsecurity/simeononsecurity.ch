---
name: sos-inline-evidence
description: "Prepare an inline image tied to a specific SimeonOnSecurity claim or step, such as a real screenshot, hardware photo or annotated source diagram whose details must match the evidence."
---

# SimeonOnSecurity Evidence Figures

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md), [figure metadata and attribution](../../../.clinerules/04-article-front-matter-and-media.md) and [inline placement](../../../.clinerules/11-inline-image-strategy.md).

1. Identify the exact claim or instruction. Record the source version, visible state and details the reader must verify. For a hardware connector, use a photograph of the right board revision. For a settings screen, use a supplied capture or reproduce the authorized state in the matching product version. For a relationship diagram, derive endpoints and directions from the supplied configuration. When evidence is missing, identify the exact capture, revision or data needed and leave the figure pending.
2. Work from a copy. Crop to the relevant evidence while retaining enough context to identify the view. Preserve native aspect ratio, UI colors, labels, connector orientation and measurements. Add brand styling to captions or separate callouts. Use opaque, flattened redactions on the exported derivative for private identifiers. Inspect filenames, metadata, pixels and adjacent text before delivery.
3. Match each annotation against the source. Use numbered callouts when labels would cover controls. Pair each callout with its explanation. For a complex figure, describe the essential relationships or steps in the adjacent prose. [W3C guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/)
4. Place the clean derivative beside the article's Markdown. Use a bare filename in the figure shortcode and describe the visible evidence in `alt`. Add the source version or conditions in `caption` when needed. For third-party material, confirm reuse terms and follow rule 04 for `attr`, `attrlink` and `credit`.
5. Compare the rendered figure with the source at full size and narrow article width. For a newly produced graph, chart, table image or data-point graphic, check the small visible `© SimeonOnSecurity` in the figure margin at article width. Preserve source credits and keep the mark outside captured evidence. Confirm small labels remain legible and the callout points at the right feature. Run `.venv/bin/python tools/check_content_media.py content/articles/SLUG/index.en.md` from the checkout. The default check accepts source-image dimensions. Inspect remote and vector assets separately.

For a diagram of a worked example, derive the nodes, values, and paths from the
article's example. Label the figure as illustrative in the caption, place the
text equivalent nearby, and compare the final labels with both the source and
the rendered phone-width page. Use [graphs](../sos-graphs/SKILL.md) for the draw.
If the article slot limits diagram detail, follow rule 11 for a visible
full-size link. Test the link and verify the source opens in a new tab.

## Use source-preserving scripts or execute the fallback

The website's `tools/check_content_media.py` checks the linked finished image. For a supplied screenshot or photo, prepare the figure from a local copy. When the requested evidence is an approved Article Video Studio scene, use the companion checkout's `studio/scene_preview.py` to reproduce its frame. From the `sos-article-video-studio` checkout, supply the exported scene object as JSON with local source paths, an empty scratch output directory and the actual scene dimensions.

```bash
.venv/bin/python - SCENE.json OUTPUT_DIR WIDTH HEIGHT <<'PY'
import json
import sys
from pathlib import Path
from studio.scene_preview import render_scene_preview

scene = json.loads(Path(sys.argv[1]).read_text())
frames = render_scene_preview(scene, sys.argv[2], (int(sys.argv[3]), int(sys.argv[4])))
for frame in frames:
    print(frame["label"], frame["path"])
PY
```

Select the matching opening, intermediate or final PNG. Confirm its source details before placing a derivative in the article. For original screenshots outside Studio, or if the renderer is unavailable, execute this local editing prompt. Use the same prompt with a redacted copy when a source already contains private data.

```text
Prepare [OUTPUT FIGURE PATH] from the authentic [LOCAL SOURCE PATH] for the article’s statement “[EXACT CLAIM OR STEP]”. Open the original and confirm [VERSION, STATE AND VISIBLE DETAILS]. With a local raster editor, crop a copy to [REGION], retain [ORIENTATION/LABELS/CONTEXT], add [VERIFIED CALLOUT OR NONE], and flatten [REDACTIONS OR NONE]. Preserve the recorded pixel content, original aspect of the subject, and legibility. For a newly composed data graphic, typeset a small visible © SimeonOnSecurity in the figure margin outside the evidence pixels. Preserve third-party attribution and leave standalone source captures unbranded. Export the requested derivative at [BUNDLE PATH], compare with the original, then write alt text describing the evidence. If a necessary detail is absent, identify the specific missing source and stop before creating a substitute.
```

## Companion skills

Use [graphs](../sos-graphs/SKILL.md) for a topology drawn from records or [charts](../sos-charts/SKILL.md) for an exact plot from measurements. Use [Hugo validation](../sos-hugo-validation/SKILL.md) when the output page loses the figure, source credit or caption.

Use [accessibility](../sos-accessibility/SKILL.md) for text equivalents and [web quality](../sos-web-quality/SKILL.md) for browser audit findings on the article.
