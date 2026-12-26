---
name: sos-charts
description: "Create SimeonOnSecurity charts for category comparisons, distributions and composition. Use for benchmark rankings, ranges, shares, table images and single-data-point graphics or metric cards. For trends, functions and topology, use sos-graphs."
---

# Create a chart, table image or metric card

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md) for color roles and contrast. Name the question the chart answers, such as “How many sessions finished on each GPU?”

1. Extract the values, units, category labels and test conditions from the source. Keep counts and denominators together. Preserve qualifiers such as “about,” ranges and censored results. Record the source of each series. Leave unknown values missing.
2. Use a table image when the requested visual depends on exact cell lookup. Preserve headers, row labels, units and missing cells. For a single-data-point graphic, show the value, unit, metric name, time window and comparison basis if supplied. Keep an accessible text equivalent for either output. Use bars for category magnitudes, dots for close values, and a histogram for a distribution of observations. Use a stacked bar when the components share a denominator and sum to the stated total. For a histogram, record the bin edges and whether heights represent counts, proportions or density. Use common bins when comparing groups.
3. Start magnitude bars at zero. Put units on the axis or next to direct labels. Distinguish measured and projected results with words plus a visual cue such as hatching. Keep scales consistent across comparison panels. [UK Government Analysis Function chart guidance](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)
4. Render from the values with a plotting tool or the destination's native chart editor. For an article, export a legible WebP beside the page and use the site's figure shortcode. Follow rules 04 and 11 in the website checkout. Add short alt text and supply the essential values and takeaway in nearby prose or a table. Reuse an existing table when sufficient. [W3C guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/)
5. Compare the rendered series, extremes, units and rounding against the source. Check percentages against their stated denominator and ranges against their endpoints. Inspect the chart at its intended display width and in grayscale. Open the final export to catch clipped labels or unreadable legends.

## Inside-image credit

Place a small, legible `© SimeonOnSecurity` once inside every generated chart, table image or single-data-point graphic. Reserve a footer or corner outside the plotted marks, cells and value labels. Keep benchmark authors and data citations separate. For editable or vector work, add the credit as native text within the figure bounds so every export carries it. Keep data, table cells and text editable in the requested authoring format.

For a new uncredited raster, run [the shared credit helper](../sos-visual-design/scripts/credit_data_image.py) with Pillow from the website checkout:

```sh
.venv/bin/python .agents/skills/sos-visual-design/scripts/credit_data_image.py INPUT OUTPUT
```

Set `INPUT` to the new graphic and `OUTPUT` to its credited export. Skip stamping a graphic which already shows the literal credit. After the final crop, resize, or embedding, inspect the smallest displayed version for one readable credit and unobscured data. Reposition the native text or credit the final crop if needed.

For a worked example, see [the RTX PRO benchmark](../../../content/articles/rtx-pro-blackwell-local-ai-benchmarks/index.en.md). Its capacity comparison uses a hatched bar for a two-card projection. Its energy chart keeps a four-card range intact.

## Reuse the benchmark scripts

On the authoring Mac, look for the local RTX PRO working directory:

```sh
rg --files /private/tmp --max-depth 2 -g 'build_charts.py' -g 'build_extra_charts.py' | rg '/rtx-pro-benchmark\.'
```

These temporary scripts take no CLI arguments. `build_charts.py` draws capacity and first-token wait from embedded rows, ticks, units and labels. `build_extra_charts.py` draws energy ranges and phase-speed comparisons. Both require Matplotlib and Pillow, write 1200 px-wide lossless WebPs beside the script and make narrow PNG previews. Use the script which matches the requested figure. Check the located script and its dataset before execution.

For example, set `chart_run` to the directory returned above and run from a scratch copy. The original source includes its own credit. For a new dataset, update the title, values, units, source citation, outputs and series colors in the copy. Add the separate site credit in the figure margin before exporting. Run the adapted script after those edits.

```sh
chart_work=$(mktemp -d)
cp "$chart_run/build_charts.py" "$chart_work/build_charts.py"
# Edit the copy here when producing a new chart.
MPLCONFIGDIR="$chart_work/mpl" "$chart_run/.plot-env/bin/python" "$chart_work/build_charts.py"
```

For the range example, substitute `build_extra_charts.py` in both commands. If the scratch scripts or environment have expired, use the prompt below. Inspect the narrow preview, compare the export with the source table and copy only the requested final figure to its destination. For a website placement, run `.venv/bin/python tools/check_content_media.py content/articles/ARTICLE/index.en.md` from the website checkout after adding the figure. Follow [rule 03](../../../.clinerules/03-content-writing-style.md) for paired benchmark tables.

## Codex prompt for a new dataset

```text
Use $sos-charts and $sos-visual-design. Take the dataset and comparison question from my request. Read the source table or file, identify the categories, measurements, units, scope and source credit, and preserve the original precision, ranges, missing cells and measured versus projected status. Choose a bar, dot, distribution or composition chart to answer the question, or produce the requested table image or single-data-point card. Preserve exact table headers and cells or the metric value, unit and time window. Create and run a local plotting script in a scratch directory with a working plotting runtime. Use direct labels, a second cue for estimates and the brand colors for the destination. Place one small, visible © SimeonOnSecurity inside each graphic, clear of the data. Keep the data source citation separate. For editable and vector output, put the credit in a native text element inside the figure. For a new uncredited raster, use the shared credit helper. Inspect the final crop or resized export for a single readable credit. Export the requested format. For a website article, produce a bundle-local WebP and supply figure shortcode, alt text and the equivalent values in accessible text or a table. Compare every plotted series against the input and open a phone-width preview. Deliver the finished chart and report missing source fields or unresolved discrepancies.
```

## Companion skills

- Use `data-analytics:validate-data` for conflicting denominators, duplicate observations or a disputed aggregate.
- Use [SimeonOnSecurity PowerPoints](../sos-powerpoints/SKILL.md) when the deliverable needs an editable chart inside a slide deck.
- Use [SimeonOnSecurity PDFs](../sos-pdfs/SKILL.md) when the chart belongs in a print handout and needs an actual-size print check.

For a web placement, use [accessibility](../sos-accessibility/SKILL.md) to check alternatives and [web quality](../sos-web-quality/SKILL.md) when auditing page performance.
