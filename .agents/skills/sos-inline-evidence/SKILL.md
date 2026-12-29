---
name: sos-inline-evidence
description: "Prepare an inline image tied to a specific SimeonOnSecurity claim or step, such as a real screenshot, hardware photo or annotated source diagram whose details must match the evidence."
---

# SimeonOnSecurity Evidence Figures

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md), [figure metadata and attribution](../../../.clinerules/04-article-front-matter-and-media.md) and [inline placement](../../../.clinerules/11-inline-image-strategy.md).

Identify the exact claim or instruction. Record source version, visible state and details readers must verify. If evidence is missing, specify the required capture, revision or data and leave the figure pending.

- For hardware connectors, use a photo of the correct board revision.
- For settings, use a supplied capture or reproduce the authorized state in the matching product version.
- For relationships, derive endpoints and directions from the supplied configuration.
- For worked examples, draw with [graphs](../sos-graphs/SKILL.md) using the article's nodes, values and paths. Label the figure illustrative in the caption. Provide a nearby text equivalent and compare final labels against both source and rendered phone-width page.

1. Crop a local copy to relevant evidence with enough context to identify the view. Preserve native aspect ratio, UI colors, labels, connector orientation and measurements. Style captions or separate callouts for branding. Flatten opaque redactions over private identifiers in the export. Inspect filenames, metadata, pixels and adjacent text before delivery.
2. Verify each annotation against the source. Where labels would cover controls, number callouts and pair each with its explanation. Explain complex relationships or steps in nearby prose under [W3C guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/).
3. Save the clean derivative beside the article Markdown. Use a bare filename in the figure shortcode. Describe visible evidence in `alt` and add version or conditions in `caption` as needed. For third-party material, confirm reuse terms and follow rule 04 for `attr`, `attrlink` and `credit`.
4. Compare render and source at full size and narrow article width. Check small labels and callout targets. For newly produced graphs, charts, table images or data-point graphics, verify a small visible `© SimeonOnSecurity` in the margin at article width. Keep the mark outside captured evidence and preserve source credits.
5. Check the linked finished image from the website checkout with `.venv/bin/python tools/check_content_media.py content/articles/SLUG/index.en.md`. The default `tools/check_content_media.py` check accepts source-image dimensions. Inspect remote and vector assets separately.

## Use source-preserving scripts or execute the fallback

For approved Article Video Studio scene evidence, reproduce the frame with `studio/scene_preview.py` from the `sos-article-video-studio` checkout. Supply exported scene JSON with local source paths, an empty scratch output directory and actual scene dimensions.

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

Select the matching opening, intermediate or final PNG. Confirm source details before placing a derivative. For original screenshots outside Studio or an unavailable renderer, run this local editing prompt. Use a redacted copy if the source contains private data.

```text
Prepare [OUTPUT FIGURE PATH] from the authentic [LOCAL SOURCE PATH] for the article’s statement “[EXACT CLAIM OR STEP]”. Open the original and confirm [VERSION, STATE AND VISIBLE DETAILS]. With a local raster editor, crop a copy to [REGION], retain [ORIENTATION/LABELS/CONTEXT], add [VERIFIED CALLOUT OR NONE], and flatten [REDACTIONS OR NONE]. Preserve the recorded pixel content, original aspect of the subject, and legibility. For a newly composed data graphic, typeset a small visible © SimeonOnSecurity in the figure margin outside the evidence pixels. Preserve third-party attribution and leave standalone source captures unbranded. Export the requested derivative at [BUNDLE PATH], compare with the original, then write alt text describing the evidence. If a necessary detail is absent, identify the specific missing source and stop before creating a substitute.
```

## Companion skills

- Use [graphs](../sos-graphs/SKILL.md) for topology from records or [charts](../sos-charts/SKILL.md) for exact plots from measurements.
- Use [Hugo validation](../sos-hugo-validation/SKILL.md) if the page loses the figure, source credit or caption.
- Use [accessibility](../sos-accessibility/SKILL.md) for text equivalents and [web quality](../sos-web-quality/SKILL.md) for browser audit findings on the article.
