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

For a web article, place the rendered asset next to the page and use the figure shortcode per rules 04 and 11 in the website checkout. Include short alt text identifying the graph. Use nearby prose or a table to convey the trend, key values, or relevant paths and relationships. Use labels, marker shapes or line styles so color is supplementary. Verify the final export at article width and in grayscale. [W3C guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/)
