---
name: sos-powerpoints
description: Create or revise editable SimeonOnSecurity PowerPoint decks for lessons, briefings and talks. Use for a new PPTX or changes to a supplied presentation.
---

# SimeonOnSecurity PowerPoint decks

Read [visual design](../sos-visual-design/SKILL.md) for the site's palette and imagery. Resolve repository links from the physical skill directory when using a linked Codex installation. Open any supplied deck first and preserve its slide size, masters, notes and unaffected slides. Use widescreen for a new deck unless the brief or venue specifies another size.

## Select a production route

Use the user's matching deck generator when supplied. Inspect its inputs, supported switches, template and output destination before running. For a website lesson, inspect the source bundle and checkout tools, including ignored scripts with `rg --files --hidden --no-ignore tools`. Preserve the user's template and editable objects.

For one branded, editable scene slide, use the sibling `sos-article-video-studio` checkout's `studio.render.export_pptx`. Set `output_pptx` to an absolute, requested file path. Run this from the Studio checkout with its Python environment. Replace the sample title and steps with approved copy.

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

For an existing Studio scene, pass its approved slide content, title, source URL, layout and visual type. This exporter writes one slide with native shapes. Use the deck authoring route below for a multi-slide talk, supplied masters, native data charts or speaker notes. Reopen a generated scene to check titles, reading order and any required alternative text.

## Codex fallback prompt

With no suitable generator, use this as your authoring prompt. Substitute the current brief and execute the work.

> Build an editable SimeonOnSecurity PowerPoint from [approved source] for [audience and purpose]. Use [supplied template or site design]. Give each slide a descriptive title. Use native slide text, labeled data and evidence sourced from the brief. Keep one small, visible © SimeonOnSecurity inside each generated graph, chart, table image or single-datapoint graphic. Anchor the credit to the graphic, retain the data source credit, and check legibility after cropping and export. Place detailed supporting material in speaker notes. Save [requested PPTX], reopen the file, render each slide, and check that editable elements and notes survive export.

## Companion skills

Use the host's `presentations:Presentations` skill for deck authoring, template fidelity and export. Use [sos-charts](../sos-charts/SKILL.md) for rankings or category comparisons, [sos-graphs](../sos-graphs/SKILL.md) for trends or relationships, and [sos-inline-evidence](../sos-inline-evidence/SKILL.md) when a slide makes an exact claim about a UI, device or procedure.

## Compose the deck

- Determine what the audience should learn or decide. Map each slide to a supported lesson point, finding or action. Put the conclusion in a unique, descriptive slide title. Keep detailed commands, assumptions and sources in notes when the audience only needs the outcome on screen. Keep units, scope and material caveats beside the displayed result.
- Use the host's available presentation authoring workflow and export an editable `.pptx`. Apply shared type and color roles through theme or master layouts. Use native title and body placeholders, text, lists, tables and editable charts where appropriate. Preserve original screenshots as evidence. Crop to the relevant control or result and keep the figure legible at presentation size.
- Place one small, visible © SimeonOnSecurity inside each generated graph, chart, table image or single-datapoint graphic. Keep existing data-source attribution. Reuse an existing visible mark. For editable visuals, anchor the credit inside the graphic or export the graphic and credit as a group. Inspect the final crop at its intended size to confirm both the data and the credit remain legible.
- Start with body type around 18 pt or larger and increase size for a projected talk. Split a dense slide before shrinking type. Label chart series or state changes with words, symbols or patterns alongside color. Write alt text for meaningful visuals and mark ornamental images as decorative. Order objects so the title, explanation, evidence and conclusion make sense when read aloud. [Microsoft PowerPoint accessibility guidance](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities)

## Check the exported PPTX

1. Reopen the exported deck in a presentation reader. Render every slide or inspect the slide show. Check legibility, overflow, clipped labels, substituted fonts, stretched evidence images and unintended overlaps.
   For a local file, locate the installed host Presentations skill directory and call `load_workspace_dependencies`. Use the reported Python for `container_tools/inspect_presentation_package_integrity.py --fail-on-findings "$output_pptx"`. To generate previews, set `RUNTIME_NODE` to the reported Node executable and `RUNTIME_NODE_MODULES` to its package directory, then run `"$runtime_python" "$presentation_skill/container_tools/render_slides.py" "$output_pptx" --output_dir "$qa_dir"`. Inspect the images separately from the package check.
2. Inspect a representative slide in edit mode. Confirm the title, body text and intended editable diagram or chart remain separate objects. Check units, legends, hyperlinks and source notes against the brief. For a revision, verify unaffected slides and speaker notes survived export.
3. Check title uniqueness, alt text and logical object order. Use PowerPoint's Accessibility Checker and Reading Order pane when available. State the viewer and checks used, along with any unresolved issue. Deliver the requested PPTX. Keep slide previews and temporary PDF renders outside the deliverable.

Use [web quality](../sos-web-quality/SKILL.md) for the page linking to the deck and this skill for checks inside the file.
