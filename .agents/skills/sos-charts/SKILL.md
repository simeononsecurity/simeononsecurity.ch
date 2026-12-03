---
name: sos-charts
description: "Create SimeonOnSecurity charts for category comparisons, distributions and composition. Use for benchmark rankings, ranges and shares. For trends, functions and topology, use sos-graphs."
---

# Create a chart

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md) for color roles and contrast. Name the question the chart answers, such as “How many sessions finished on each GPU?”

1. Extract the values, units, category labels and test conditions from the source. Keep counts and denominators together. Preserve qualifiers such as “about,” ranges and censored results. Record the source of each series. Leave unknown values missing.
2. Use bars for category magnitudes, dots for close values, and a histogram for a distribution of observations. Use a stacked bar when the components share a denominator and sum to the stated total. For a histogram, record the bin edges and whether heights represent counts, proportions or density. Use common bins when comparing groups.
3. Start magnitude bars at zero. Put units on the axis or next to direct labels. Distinguish measured and projected results with words plus a visual cue such as hatching. Keep scales consistent across comparison panels. [UK Government Analysis Function chart guidance](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/)
4. Render from the values with a plotting tool or the destination's native chart editor. For an article, export a legible WebP beside the page and use the site's figure shortcode. Follow rules 04 and 11 in the website checkout. Add short alt text and supply the essential values and takeaway in nearby prose or a table. Reuse an existing table when sufficient. [W3C guidance for complex images](https://www.w3.org/WAI/tutorials/images/complex/)
5. Compare the rendered series, extremes, units and rounding against the source. Check percentages against their stated denominator and ranges against their endpoints. Inspect the chart at its intended display width and in grayscale. Open the final export to catch clipped labels or unreadable legends.

For a worked example, see [the RTX PRO benchmark](../../../content/articles/rtx-pro-blackwell-local-ai-benchmarks/index.en.md). Its capacity comparison uses a hatched bar for a two-card projection. Its energy chart keeps a four-card range intact.
