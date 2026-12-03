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
5. Compare the rendered figure with the source at full size and narrow article width. Confirm small labels remain legible and the callout points at the right feature. Run `.venv/bin/python tools/check_content_media.py content/articles/SLUG/index.en.md` from the checkout. The default check accepts source-image dimensions. Inspect remote and vector assets separately.
