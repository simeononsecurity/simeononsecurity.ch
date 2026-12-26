---
name: sos-inline-concepts
description: "Create a text-free conceptual inline illustration for a SimeonOnSecurity article section when the reader needs a visual anchor for an idea, such as trust boundaries or data retention."
---

# SimeonOnSecurity Concept Illustrations

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md), [inline placement and alt text](../../../.clinerules/11-inline-image-strategy.md) and [the media pipeline](../../../.clinerules/10-cover-image-generation.md). Run repository commands from the website checkout.

1. Read the paragraph the reader will encounter beside the figure. Write the idea in one sentence and choose one recognizable subject. For a section on backup isolation, show separated storage groups. Exact drive counts, port labels and a pretend management console would imply an observed deployment. Route requests for those details to [inline evidence](../sos-inline-evidence/SKILL.md).
2. Place the figure after the passage introducing the idea, or at a natural break in a long section under rule 11. Use a descriptive lowercase hyphenated WebP filename in the page bundle. The generator reads nearby prose and existing alt text. Keep the requested subject within that context.
3. For a missing generated concept, preview the page’s inline jobs. Review every listed filename. If the list includes a missing photograph, screenshot or exact diagram, generate only the intended illustration using the exact-target workflow in rule 10. Run a batch only when the entire selection fits the request.

```bash
.venv/bin/python tools/generate_cover_images.py --content-dir articles --slug SLUG --inline-only --dry-run
.venv/bin/python tools/check_content_media.py content/articles/SLUG/index.en.md
```

Inspect the finished figure at article width. If the illustration incorporates a newly produced graph, chart, table image or data-point graphic, check its small visible `© SimeonOnSecurity` at that width and preserve the source attribution. Remove invented labels and details implying a measurement or real event. Update the figure's alt text to describe what the illustration depicts. Use a caption when the reader needs to distinguish an illustration from source evidence. Confirm the figure shortcode resolves the exact file and the generated image decodes as 2048 × 1152 WebP.

## Run the generator or execute the fallback

Add the descriptive figure shortcode beside the relevant paragraph. Run the preview above. If every listed job is an authorized conceptual figure, remove `--dry-run` and run the same command. The script writes each missing asset to the reference's destination. Inspect the result and set the final alt text in the page.

When the script, provider or safe batch selection is unavailable, fill in these fields and execute this prompt with the available image tool for the single figure.

```text
Illustrate this SimeonOnSecurity passage: “[SHORT PUBLIC PASSAGE]”. Help the reader visualize [ONE CONCEPT] using [SPECIFIC SUBJECT] and [SECONDARY DETAIL IF NEEDED]. Create a clean, text-free editorial illustration on deep navy #0a0f1e with [ACCENT COLOR] emphasizing [FOCAL DETAIL]. Keep the subject legible at article width. Show the idea without invented measurements, identifiable hardware revisions, screens, labels or logos. Compose a wide 16:9 scene for a 2048 × 1152 export. If the brief includes factual data, leave room for a separately rendered graphic with small visible © SimeonOnSecurity and its source attribution.
```

Save the output at the figure's exact bundle path. Use `tools.generate_cover_images.save_image(source_path.read_bytes(), destination_path)` with pathlib paths from the website root when available, or export the same size and format locally. Inspect the actual WebP and update the shortcode.

## Companion skills

Use `imagegen` for a single conceptual asset when the batch generator cannot select only that file. Use [graphs](../sos-graphs/SKILL.md) for named relationships and [charts](../sos-charts/SKILL.md) for measured quantities.

Use [accessibility](../sos-accessibility/SKILL.md) for the illustration's text alternative and [web quality](../sos-web-quality/SKILL.md) for browser audit findings on the article.
