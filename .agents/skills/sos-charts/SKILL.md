---
name: sos-charts
description: "Create SimeonOnSecurity charts for category comparisons, distributions and composition. Use for benchmark rankings, ranges, shares, table images and single-data-point graphics or metric cards. For trends, functions and topology, use sos-graphs."
---

# Create a chart, table image or metric card

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md) for color roles and contrast. Name the question the chart answers, such as “How many sessions finished on each GPU?”

1. Record each series' source, values, units, category labels and test conditions. Keep counts with denominators. Preserve qualifiers such as “about,” ranges and censored results. Leave unknowns missing.
2. Choose the visual by task.
   - For exact cell lookup, use a table image. Preserve headers, row labels, units and missing cells.
   - For one data point, show value, unit, metric name, time window and any supplied comparison basis. Provide accessible text for both cards and table images.
   - Use bars for category magnitudes and dots for close values. Stack bars when components share a denominator and sum to the stated total.
   - Use histograms for observation distributions. Record bin edges and whether heights show counts, proportions or density. Compare groups with common bins.
3. Start magnitude bars at zero. Put units on axes or beside direct labels. Keep scales consistent across comparison panels. Distinguish measured from projected results with words and a cue such as hatching. See [UK Government Analysis Function chart guidance](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/).
4. Render from values with a plotting tool or the destination's native chart editor. For articles, follow website rules 04 and 11. Export a legible WebP beside the page and use the site figure shortcode. Add short alt text and give essential values and takeaway in nearby prose or a table. Reuse an adequate table. See [W3C guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/).
5. Compare rendered series, extremes, units and rounding against source data. Check percentage denominators and range endpoints. Inspect at intended width and in grayscale. Open the export to check label clipping and legend readability.

## Inside-image credit

Place one small, legible `© SimeonOnSecurity` inside every generated chart, table image or single-data-point graphic. Reserve a footer or corner clear of marks, cells and value labels. Keep benchmark authors and data citations separate. For editable or vector work, use native text inside figure bounds to retain credit in every export. Keep data, table cells and text editable in the requested format.

For new uncredited rasters, run [the shared credit helper](../sos-visual-design/scripts/credit_data_image.py) with Pillow from the website checkout.

```sh
.venv/bin/python .agents/skills/sos-visual-design/scripts/credit_data_image.py INPUT OUTPUT
```

Set `INPUT` to the new graphic and `OUTPUT` to the credited export. Skip stamping if the literal credit already appears. After final cropping, resizing or embedding, check the smallest display for one readable credit and unobscured data. Reposition native text or credit the final crop as needed.

[The RTX PRO benchmark](../../../content/articles/rtx-pro-blackwell-local-ai-benchmarks/index.en.md) uses a hatched bar for a two-card capacity projection and preserves a four-card energy range.

## Reuse the benchmark scripts

On the authoring Mac, look for the local RTX PRO working directory:

```sh
rg --files /private/tmp --max-depth 2 -g 'build_charts.py' -g 'build_extra_charts.py' | rg '/rtx-pro-benchmark\.'
```

Choose and inspect the temporary script and dataset before running.

- `build_charts.py` draws capacity and first-token wait from embedded rows, ticks, units and labels.
- `build_extra_charts.py` draws energy ranges and phase-speed comparisons.

Both require Matplotlib and Pillow, accept no CLI arguments and produce 1200 px-wide lossless WebPs beside the script plus narrow PNG previews.

Set `chart_run` to the located directory. Work in a scratch copy. The original source includes its own credit. For new data, update title, values, units, source citation, outputs and series colors. Add separate site credit in the figure margin before exporting. Run the edited script.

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

- `data-analytics:validate-data` for conflicting denominators, duplicate observations or disputed aggregates.
- [SimeonOnSecurity PowerPoints](../sos-powerpoints/SKILL.md) for editable slide charts.
- [SimeonOnSecurity PDFs](../sos-pdfs/SKILL.md) for actual-size chart checks in print handouts.
- [Accessibility](../sos-accessibility/SKILL.md) for web alternatives and [web quality](../sos-web-quality/SKILL.md) for page performance audits.
