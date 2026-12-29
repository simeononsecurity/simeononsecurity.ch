---
name: sos-powerpoints
description: Create or revise editable SimeonOnSecurity PowerPoint decks for lessons, briefings and talks. Use for a new PPTX or changes to a supplied presentation.
---

# SimeonOnSecurity PowerPoint decks

Read [visual design](../sos-visual-design/SKILL.md) for site palette and imagery. In linked Codex installations, resolve repository links from the physical skill directory. Open supplied decks first. Preserve slide size, masters, template, editable objects, notes and unaffected slides. Default to widescreen for new decks unless the brief or venue specifies otherwise.

## Select a production route

Use the user's matching deck generator when supplied. Check inputs, switches, template and destination before running. For website lessons, inspect the source bundle and checkout tools, including ignored scripts with `rg --files --hidden --no-ignore tools`.

For multi-slide talks, supplied masters, native data charts or speaker notes, follow the deck authoring route below. For one branded, editable scene slide with native shapes, use `studio.render.export_pptx` from the sibling `sos-article-video-studio` checkout. Run there with Studio's Python. Set `output_pptx` to the requested absolute file path. Replace sample title and steps with approved copy.

```sh
.venv/bin/python -B - "$output_pptx" <<'PY'
import sys
from pathlib import Path
from studio.render import export_pptx

export_pptx(
    ["Confirm the source window", "Record the observed count"],
    Path(sys.argv[1]),
    "Review the session count",
    layout="steps",
)
PY
```

For existing Studio scenes, pass approved slide content, title, source URL, layout and visual type. Reopen generated scenes to verify titles, reading order and required alt text.

## Codex fallback prompt

Without a suitable generator, insert the brief and execute this prompt.

> Build an editable SimeonOnSecurity PowerPoint from [approved source] for [audience and purpose]. Use [supplied template or site design]. Give each slide a descriptive title. Use native slide text, labeled data and evidence sourced from the brief. Keep one small, visible © SimeonOnSecurity inside each generated graph, chart, table image or single-datapoint graphic. Anchor the credit to the graphic, retain the data source credit, and check legibility after cropping and export. Place detailed supporting material in speaker notes. Save [requested PPTX], reopen the file, render each slide, and check that editable elements and notes survive export.

## Companion skills

Use the host's `presentations:Presentations` for authoring, template fidelity and export. Use [sos-charts](../sos-charts/SKILL.md) for rankings or category comparisons, [sos-graphs](../sos-graphs/SKILL.md) for trends or relationships and [sos-inline-evidence](../sos-inline-evidence/SKILL.md) for exact UI, device or procedure claims.

## Compose the deck

1. Define what the audience should learn or decide. Tie each slide to a supported lesson point, finding or action. State the conclusion in a unique descriptive title. Keep units, scope and material caveats beside results. Move detailed commands, assumptions and sources to notes when only the outcome belongs on screen.
2. Use the host's available authoring workflow to export editable `.pptx`. Apply shared type and color roles through theme or masters. Use native title and body placeholders, text, lists, tables and editable charts where appropriate. Preserve original screenshots as evidence. Crop to the relevant control or result and maintain presentation-size legibility.
3. Keep one small visible © SimeonOnSecurity inside each generated graph, chart, table image or single-datapoint graphic. Reuse existing visible marks and preserve data attribution. For editable visuals, anchor the credit inside or export graphic and credit as a group. Check data and credit legibility at final crop and size.
4. Start body text around 18 pt or larger. Increase for projection. Split dense slides before shrinking type. Label series or state changes with words, symbols or patterns alongside color.
5. Give meaningful visuals alt text and mark ornamental images decorative. Order title, explanation, evidence and conclusion for coherent read-aloud delivery. See [Microsoft PowerPoint accessibility guidance](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities).

## Check the exported PPTX

1. Reopen the export in a presentation reader. Render every slide or inspect the slide show. Check legibility, overflow, clipped labels, substituted fonts, stretched evidence images and unintended overlaps.
2. For local files, locate the installed host Presentations skill directory. Call `load_workspace_dependencies`. Use the reported Python for `container_tools/inspect_presentation_package_integrity.py --fail-on-findings "$output_pptx"`.
3. For previews, set `RUNTIME_NODE` to the reported Node executable and `RUNTIME_NODE_MODULES` to its package directory. Run `"$runtime_python" "$presentation_skill/container_tools/render_slides.py" "$output_pptx" --output_dir "$qa_dir"`. Inspect images separately from package checks.
4. Inspect a representative slide in edit mode. Confirm title, body text and intended editable diagram or chart remain separate objects. Check units, legends, hyperlinks and source notes against the brief. For revisions, confirm unaffected slides and speaker notes survived export.
5. Verify unique titles, alt text and logical object order. Use PowerPoint's Accessibility Checker and Reading Order pane when available. Report viewer, checks and unresolved issues. Deliver the requested PPTX without slide previews or temporary PDF renders.

Use [web quality](../sos-web-quality/SKILL.md) for the linking page and this skill for deck contents.
