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

Inspect the finished figure at article width. Remove invented labels and details implying a measurement or real event. Update the figure's alt text to describe what the illustration depicts. Use a caption when the reader needs to distinguish an illustration from source evidence. Confirm the figure shortcode resolves the exact file and the generated image decodes as 2048 × 1152 WebP.
