---
name: sos-inline-concepts
description: "Create a text-free conceptual inline illustration for a SimeonOnSecurity article section when the reader needs a visual anchor for an idea, such as trust boundaries or data retention."
---

# SimeonOnSecurity Concept Illustrations

Read [SimeonOnSecurity visual design](../sos-visual-design/SKILL.md), [inline placement and alt text](../../../.clinerules/11-inline-image-strategy.md) and [the media pipeline](../../../.clinerules/10-cover-image-generation.md). Run repository commands from the website checkout.

1. Read the adjacent paragraph. Summarize the idea in one sentence and choose one recognizable subject. For backup isolation, show separated storage groups. Exact drive counts, port labels or a mock management console imply an observed deployment. Route those details to [inline evidence](../sos-inline-evidence/SKILL.md).
2. Add a descriptive figure shortcode after the introducing passage or at a natural break in a long section under rule 11. Use a descriptive lowercase hyphenated WebP filename in the page bundle. Match the subject to nearby prose and existing alt text, both generator inputs.
3. For a missing concept, preview inline jobs with the first command. Review every filename. Run the second command after generation.

```bash
.venv/bin/python tools/generate_cover_images.py --content-dir articles --slug SLUG --inline-only --dry-run
.venv/bin/python tools/check_content_media.py content/articles/SLUG/index.en.md
```

## Run the generator or execute the fallback

Remove `--dry-run` and repeat the preview command only if every job is an authorized conceptual figure. The script writes each missing asset to its referenced destination. If the list includes a missing photograph, screenshot or exact diagram, generate only the intended illustration with rule 10's exact-target workflow.

If the script, provider or safe batch selection is unavailable, fill in and run this single-figure prompt with the available image tool.

```text
Illustrate this SimeonOnSecurity passage: “[SHORT PUBLIC PASSAGE]”. Help the reader visualize [ONE CONCEPT] using [SPECIFIC SUBJECT] and [SECONDARY DETAIL IF NEEDED]. Create a clean, text-free editorial illustration on deep navy #0a0f1e with [ACCENT COLOR] emphasizing [FOCAL DETAIL]. Keep the subject legible at article width. Show the idea without invented measurements, identifiable hardware revisions, screens, labels or logos. Compose a wide 16:9 scene for a 2048 × 1152 export. If the brief includes factual data, leave room for a separately rendered graphic with small visible © SimeonOnSecurity and its source attribution.
```

Save fallback output at the exact bundle path. From the website root, use `tools.generate_cover_images.save_image(source_path.read_bytes(), destination_path)` with pathlib paths when available. Otherwise export locally at the same size and format.

For either workflow, inspect the actual WebP at article width.

- Remove invented labels and details implying measurements or real events. For newly produced graphs, charts, table images or data-point graphics, verify a small visible `© SimeonOnSecurity` at article width and preserve source attribution.
- Update shortcode alt text to describe the finished illustration. Add a caption when readers need help distinguishing illustration from source evidence.
- Confirm the shortcode resolves the exact file and the image decodes as 2048 × 1152 WebP.

## Companion skills

- Use `imagegen` for one concept when the batch generator cannot isolate the file.
- Use [graphs](../sos-graphs/SKILL.md) for named relationships and [charts](../sos-charts/SKILL.md) for measured quantities.
- Use [accessibility](../sos-accessibility/SKILL.md) for text alternatives and [web quality](../sos-web-quality/SKILL.md) for browser audit findings on the article.
