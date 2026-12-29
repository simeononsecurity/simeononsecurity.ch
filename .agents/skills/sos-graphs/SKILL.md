---
name: sos-graphs
description: "Create SimeonOnSecurity graphs of measured trends, numeric relationships, functions or node-and-edge topology. Use for time series, XY plots, network paths and dependency maps."
---

# Create a graph

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md). Use axes for ordered observations or formulas, nodes and edges for named entities and relationships, and [SimeonOnSecurity charts](../sos-charts/SKILL.md) for category rankings, shares or distributions.

## Trends, functions and XY plots

1. Identify both variables, units, observation times or input domain, and source. Space timestamps accurately. Plot paired measurements as points. Connect ordered points only where the line has a defined meaning.
2. Leave gaps for missing observations and undefined intervals. Label modeled curves with the formula or assumption and distinguish measured points. Name any log scale, smoothing window or uncertainty band. Show relevant variation within axis bounds and disclose truncated scales.
3. Render the data or formula with a plotting tool. Compare representative points and extrema against the source, including function boundaries. Check readability at final width. See the [ONS guide to choosing a chart type](https://service-manual.ons.gov.uk/data-visualisation/chart-types/choosing-a-chart-type).

## Topology, flows and dependencies

1. Extract node and edge lists from the source. Define each edge's meaning, direction and label. Preserve relevant documented branches, isolated nodes, cycles and boundary crossings. Use public role names in infrastructure examples. Omit unsupported edges or label the source's uncertainty explicitly.
2. Match layout to the reading task. Order data flow stages for reading and label what moves. State dependency direction explicitly, such as “A depends on B.” Use only documented boundaries.
3. Draw from verified lists with a diagram editor or graph renderer. Trace each displayed path against the source. At final size, check node names, arrowheads, endpoints and crossings. Separate ambiguous overlaps.

## Deliver the figure

Check existing credits first. Place one small, legible `© SimeonOnSecurity` inside every generated graph and exported variant. Reserve a margin clear of labels, nodes and plotted lines. Cite data or topology separately.

- For SVG and other editable outputs, use native text inside the figure. Keep series, nodes and connections editable.
- For a new uncredited raster, run [the shared credit helper](../sos-visual-design/scripts/credit_data_image.py) with Pillow from the website checkout. Set `INPUT` to the uncredited render and `OUTPUT` to the final credited file.

```sh
.venv/bin/python .agents/skills/sos-visual-design/scripts/credit_data_image.py INPUT OUTPUT
```

After cropping, resizing and embedding, open the final figure at the smallest intended size. Verify one readable credit and unobscured data or edges.

For web articles, place the asset beside the page. Follow website rules 04 and 11 for the figure shortcode. Identify the graph in short alt text. Explain trends, key values or relevant paths and relationships in nearby prose or a table. Supplement color with labels, marker shapes or line styles. Check the final export at article width and in grayscale. See [W3C guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/).

## Maintained Studio topology renderer

For a saved Studio `diagram_spec` and source passages, render topology and relationships with the sibling checkout's `studio/custom_diagram.py`. Use the general topology prompt if Studio is unavailable or the graph exceeds the schema.

The renderer supports 1–9 nodes, up to 9 edges, up to 3 groups and reveal stages. Use only supplied passage IDs. Each edge must cite a passage ID and quote supporting text. See Studio's `tests/test_custom_diagram.py` for a schema example.

Set absolute paths for all inputs and output.

- `studio_root` points to the Studio checkout.
- `spec_json` holds the saved spec with `nodes`, `edges`, `groups` and `stages`.
- `passages_json` holds a JSON array with `id` and `text` per source passage.
- `output_webp` names a new file in an existing scratch directory.

This call validates inputs and edge quotations and renders the complete final stage as a lossless 1280 × 720 WebP.

```sh
PYTHONPATH="$studio_root" "$studio_root/.venv/bin/python" - "$spec_json" "$passages_json" "$output_webp" <<'PY'
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from studio.custom_diagram import draw_diagram_spec, validate_diagram_evidence, validate_diagram_spec

spec_path, passages_path, destination = map(Path, sys.argv[1:])
spec = json.loads(spec_path.read_text())
passages = json.loads(passages_path.read_text())
validate_diagram_spec(spec, {passage["id"] for passage in passages})
validate_diagram_evidence(spec, passages)
canvas = Image.new("RGB", (1280, 720), "#161617")
draw_diagram_spec(canvas, spec, (48, 44, 1232, 676), lambda: None, ImageFont.load_default)
ImageDraw.Draw(canvas).text((24, 710), "© SimeonOnSecurity", font=ImageFont.load_default(size=20),
                            fill="#d0d0d3", anchor="ls")
canvas.save(destination, format="WEBP", lossless=True)
PY
```

Open the export, trace arrows and check labels at article width.

## Local examples and checks

Use the numerical prompts below for ordered measurements, functions and scatter plots. The local RTX PRO plotters in [SimeonOnSecurity charts](../sos-charts/SKILL.md) draw horizontal category bars. Reuse their headless export and preview code for a new XY plotting script as appropriate.

For small four-card topologies, look for `reports/red-team-enrichment-2026-09-17/render-diagrams.py` in the website checkout. Git ignores the report directory. Use the general topology prompt for other layouts or a missing helper.

The helper uses Pillow and `rsvg-convert`. It reads and rewrites the JSON array in `diagram-specifications.json` beside the script. It renders SVG and WebP under `content/red-team-course/<slug>/<file>` in the working directory. Run only a scratch copy with the requested figure.

Prepare scratch space from the website checkout. Before rendering, save the one-record array there as `diagram-specifications.json`.

```sh
graph_python="$PWD/.venv/bin/python"
graph_work=$(mktemp -d)
mkdir -p "$graph_work/content/red-team-course"
cp reports/red-team-enrichment-2026-09-17/render-diagrams.py "$graph_work/"
```

Example input:

```json
[{"slug":"example","file":"review-flow","title":"Document review","subtitle":"How a draft reaches the archive","cards":[["Draft","Writer"],["Review","Editor"],["Archive","Librarian"],["Publish","Approved copy"]],"edges":[[0,1],[1,3],[3,2]],"footer":"Example process  |  © SimeonOnSecurity"}]
```

Use zero-based source and target indices in `edges`. The fixed layout has four positions and unlabelled arrows. Match the scratch copy's palette to destination roles. Add the credit to the footer for native SVG text and raster credit. Run the command, inspect arrows, text and boundaries, then copy verified output to the requested destination.

```sh
(cd "$graph_work" && "$graph_python" render-diagrams.py)
```

After inserting an article shortcode, run `.venv/bin/python tools/check_content_media.py content/articles/ARTICLE/index.en.md` for asset paths and raster decoding. Inspect data and edge fidelity separately.

## Codex prompts by graph type

**Measured trend**

```text
Use $sos-graphs and $sos-visual-design to graph the measurements supplied with this request. Parse timestamps, series, units and missing-value markers. Use true time spacing and leave visible breaks for missing observations. Create and run a local plotting script. Label each series and the axes, indicate the time zone when relevant and include the source. Render the requested output, or a bundle-local WebP for an article. Check the first and last observations, extrema and gaps against the input and inspect the graph at phone width. Place one small, visible © SimeonOnSecurity inside the graph, clear of its labels, and keep source attribution separate. Use native text in editable or vector output. For a new uncredited raster, apply the shared credit helper. Check the final crop and resized export for a single readable credit. Deliver the graph with short alt text and an accessible trend summary.
```

**Function or numeric relationship**

```text
Use $sos-graphs and $sos-visual-design to plot the formula or XY observations supplied with my request. For a function, take its stated domain, units and parameter values, mark undefined intervals and check endpoints and one independently calculated interior point. For paired observations, draw a scatter plot with source values on both axes. Preserve missing pairs as missing. Identify any explicitly requested model curve separately from observations. Write and run the plotting script, render the requested figure, check the exported axes and legend at final size and inspect the result. Place one small, visible © SimeonOnSecurity inside the graph, clear of its labels, and keep source attribution separate. Use native text in editable or vector output. For a new uncredited raster, apply the shared credit helper. Check the final crop and resized export for a single readable credit. Return the figure with alt text and a summary of the relationship.
```

**Topology, flow or dependencies**

```text
Use $sos-graphs and $sos-visual-design to draw the relationships documented in the supplied source. Build a node list and directed or undirected edge list. Define each arrow's meaning. Preserve documented branches, isolated nodes, cycles and boundaries. Use a local diagram renderer or draw and render SVG from the verified lists. Apply site label and surface colors, avoid overlaps and keep labels readable at article width. Compare every node, endpoint and direction with the source. Place one small, visible © SimeonOnSecurity inside the graph, clear of its labels, and keep source attribution separate. Use native text in editable or vector output. For a new uncredited raster, apply the shared credit helper. Check the final crop and resized export for a single readable credit. Return the final graph in the requested format, short alt text and a text description of the relevant paths. Identify any relationship the source leaves unclear.
```

## Companion skills

- Use `data-analytics:validate-data` before plotting when timestamp alignment, missing intervals or inconsistent units need investigation.
- Use [exact inline images](../sos-inline-evidence/SKILL.md) to anchor labels or device relationships to supplied schematics or screenshots.
- Use [SimeonOnSecurity PowerPoints](../sos-powerpoints/SKILL.md) for decks requiring editable nodes, arrows or data series.

- For web placement, check alternatives with [accessibility](../sos-accessibility/SKILL.md) and audit page performance with [web quality](../sos-web-quality/SKILL.md) when needed.
