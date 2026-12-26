---
name: sos-graphs
description: "Create SimeonOnSecurity graphs of measured trends, numeric relationships, functions or node-and-edge topology. Use for time series, XY plots, network paths and dependency maps."
---

# Create a graph

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md). Choose the workflow from the source. Ordered observations or a formula need axes. Named entities and relationships need nodes and edges. For a ranking, share or distribution across categories, use [SimeonOnSecurity charts](../sos-charts/SKILL.md).

## Trends, functions and XY plots

- Identify both variables, units, observation times or input domain, and source. Plot timestamps at their true spacing. Use points for paired measurements. Connect ordered points only when the line has a defined meaning. Mark gaps where observations are missing.
- Label a modeled curve with its formula or assumption. Show measured points distinctly if they share the plot. Render undefined intervals as gaps. Name any log scale, smoothing window or uncertainty band. Choose axis bounds wide enough to show the relevant variation and disclose truncated scales.
- Render from data or the formula with a plotting tool. Compare representative points and extrema with the source, including boundary values for a function. Read the graph at the final display width. [ONS guide to choosing a chart type](https://service-manual.ons.gov.uk/data-visualisation/chart-types/choosing-a-chart-type)

## Topology, flows and dependencies

- Extract a node list and edge list from the source. Define each edge's meaning, direction and label. Preserve documented branches, isolated nodes, cycles and boundary crossings where relevant. Use public role names in infrastructure examples.
- Choose a layout suited to the reading task. For a data flow, arrange stages in reading order and label what moves. For dependencies, make arrow direction explicit, such as “A depends on B.” Use boundaries only where the source establishes them. Draw from the verified lists with a diagram editor or graph renderer.
- Trace each displayed path against the source. Check node names, arrowheads, endpoints and crossings at final size. Separate ambiguous overlaps. Where a relationship lacks evidence, omit the edge or explicitly label the source's uncertainty.

## Deliver the figure

Place a small, legible `© SimeonOnSecurity` once inside every generated graph, including each exported variant. Reserve a margin outside labels, nodes and plotted lines. Keep the data or topology source citation separate. For SVG and other editable outputs, add the credit as native text within the figure bounds and retain editable series, nodes and connections. For a new uncredited raster, use [the shared credit helper](../sos-visual-design/scripts/credit_data_image.py) with Pillow from the website checkout:

```sh
.venv/bin/python .agents/skills/sos-visual-design/scripts/credit_data_image.py INPUT OUTPUT
```

Use the uncredited render as `INPUT` and the final credited file as `OUTPUT`. Inspect existing credits first. After all cropping, resizing and embedding, open the final figure at the smallest intended size and verify one readable credit and unobscured data or edges.

For a web article, place the rendered asset next to the page and use the figure shortcode per rules 04 and 11 in the website checkout. Include short alt text identifying the graph. Use nearby prose or a table to convey the trend, key values, or relevant paths and relationships. Use labels, marker shapes or line styles so color is supplementary. Verify the final export at article width and in grayscale. [W3C guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/)

## Maintained Studio topology renderer

For a saved Studio `diagram_spec` and its source passages, use the sibling checkout's `studio/custom_diagram.py`. The current renderer accepts 1–9 nodes, up to 9 edges and up to 3 groups, plus reveal stages. Each edge cites a passage ID and quotes supporting text. Source IDs must come from the supplied passages. Use `tests/test_custom_diagram.py` in the Studio checkout for a schema example. This renderer draws topology and relationships.

Set `studio_root` to the Studio checkout, `spec_json` to a saved spec containing `nodes`, `edges`, `groups` and `stages`, and `passages_json` to a JSON array with `id` and `text` for each source passage. Use absolute paths and set `output_webp` to a new file under an existing scratch directory. The call validates the input and edge quotations, renders the complete final stage, and writes a lossless 1280 × 720 WebP.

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

Open the export, trace the arrows and check labels at article width. If the requested graph exceeds the schema or the Studio checkout is unavailable, use the general topology prompt.

## Local examples and checks

For ordered measurements, functions and scatter plots, use the numerical prompts below. The local RTX PRO plotters described in [SimeonOnSecurity charts](../sos-charts/SKILL.md) draw horizontal category bars. Their headless export and preview code is reusable for a new XY plotting script.

For a small four-card topology, check for the local report helper `reports/red-team-enrichment-2026-09-17/render-diagrams.py` in the website checkout. Git ignores the report directory. The helper uses Pillow and the `rsvg-convert` executable. It reads a JSON array from `diagram-specifications.json` beside the script, then renders SVG and WebP under `content/red-team-course/<slug>/<file>` in its working directory. It rewrites its input JSON. Run a scratch copy with just the requested figure. Use the general topology prompt for another layout or when the helper is absent.

From the website checkout, prepare the scratch directory. Save your one-record JSON array there as `diagram-specifications.json` before invoking the renderer.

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

`edges` contains zero-based source and target indices. The fixed layout has four positions and unlabelled arrows. Set the copy's palette to the destination roles and include the credit in the footer. The footer becomes native SVG text and carries through to the raster. Run the command and inspect the arrows, text and boundaries before copying the verified output to the requested destination.

```sh
(cd "$graph_work" && "$graph_python" render-diagrams.py)
```

For an article figure, run `.venv/bin/python tools/check_content_media.py content/articles/ARTICLE/index.en.md` after inserting its shortcode. The checker verifies the asset path and raster decoding. Inspect the graph separately for data and edge fidelity.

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

- Use [exact inline images](../sos-inline-evidence/SKILL.md) when a graph needs labels or device relationships anchored to a supplied schematic or screenshot.
- Use `data-analytics:validate-data` when timestamp alignment, missing intervals or inconsistent units need investigation before plotting.
- Use [SimeonOnSecurity PowerPoints](../sos-powerpoints/SKILL.md) when the requested deck needs editable nodes, arrows or data series.

For a web placement, use [accessibility](../sos-accessibility/SKILL.md) to check alternatives and [web quality](../sos-web-quality/SKILL.md) when auditing page performance.
