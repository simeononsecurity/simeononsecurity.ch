# Inline Image Strategy — Breaking Up Walls of Text

Use these workflows for new and existing articles.

- [sos-content-media](../.agents/skills/sos-content-media/SKILL.md) for inline inventories and batches
- [sos-inline-concepts](../.agents/skills/sos-inline-concepts/SKILL.md) for concept illustrations
- [sos-inline-evidence](../.agents/skills/sos-inline-evidence/SKILL.md) for sourced screenshots, photos and diagrams supporting claims
- [sos-content-rights-and-attribution](../.agents/skills/sos-content-rights-and-attribution/SKILL.md) for external or contributed material. Verify permission for intended use and required credit in rendered output.
- [sos-media-evidence-review](../.agents/skills/sos-media-evidence-review/SKILL.md) for independent comparison of visuals to sources and claims

## The Core Rule: No 400-Word Desert

Under `.clinerules/03-content-writing-style.md`, break up any stretch of
400 words or more without a `{{< figure >}}`, `{{< youtube >}}`, table or code
block. After drafting or auditing, scan from each `##` to the next `##`.
Add a `{{< figure >}}` for prose over 400 words without a visual break.

Check desktop and phone renders even below 400 words. Adjacent paragraphs,
long lists and wrapped table cells sometimes look dense despite source headings
or tables. Use task headings, shorter paragraphs, useful lists or a figure
where readers need a visual.

Measure the rendered image element separately from the article body. The
responsive figure shortcode applies its own width limits. Record the actual
image width and visible caption when checking labels and credits on phones.

## When to Add an Inline Image

Add a `{{< figure >}}` at a section break for these cases.

- **Structure.** Show components, layers or flows faster than prose, such as a
  surveillance camera capturing plate, Bluetooth and TPMS signals simultaneously.
- **Comparison.** Show versions, modes or states side by side when useful,
  such as Proxmox VE 8 vs VE 9 component versions.
- **Process.** Show upgrade paths, installation steps or decision trees.
- **Abstract relationships.** Summarize policy arguments, legal frameworks
  or threat models when diagrams clarify them.
- **400-word limit.** Illustrate the preceding section when over the limit
  without another visual break. Never use filler such as a vaguely relevant,
  captionless stock photo.

**Practical guides.** Before drafting, map figures to the worked example.
Draw equipment paths, decisions, before-and-after states or work sequences
where relationships guide action. Match names, values and directions in
prose and figures. Identify hypothetical examples in captions. Use
[sos-graphs](../.agents/skills/sos-graphs/SKILL.md) for labeled diagrams.

**Complex deployments.** Plan distinct diagrams for topology and the paths
readers trace during implementation or recovery. Build from the worked example.
A branch guide with a campus connection might
need distinct WAN, closet cabling, admission and failover figures. Keep the
pilot diagram beside pilot instructions.

## Where to Place the Figure

Place each figure after the paragraph or steps illustrated, at a break or
natural pause close enough for phone comparison. Explain the key relationship
in nearby text. When phone readers see labels clearly, keep diagrams inline
and skip redundant enlargement links. Prefer this placement.

```markdown
## Section Title

Prose explaining the concept...

{{< figure src="concept-diagram.webp" alt="Descriptive alt text" >}}

______

## Next Section
```

For long sections, place the visual before the next dense stretch and split the
section around distinct tasks where useful.

---

## How to Name Image Files

Store images beside `index.en.md` in the bundle. Use lowercase hyphenated
slugs under 60 characters without spaces, underscores or capitals. Describe
the image unambiguously (`flock-tpms-bluetooth-surveillance.webp` over
`image1.webp`). Use `.webp` for all AI output, the generator's format. Never reuse
article slugs, which collide with cover names in `assets/img/cover/`.

**Good examples**

- `rayhunter-heuristics-overview.webp`
- `proxmox-ve-8-to-9-component-changes.webp`
- `flock-tpms-bluetooth-surveillance.webp`
- `alpr-data-sharing-network-diagram.webp`
- `imsi-catcher-threat-actor-tiers.webp`

---

## The `{{< figure >}}` Shortcode

Always use the site shortcode. Never use raw `![alt](src)` or `<img>` tags.

**Minimum required form:**
```text
{{< figure src="descriptive-name.webp" alt="Plain-English description of what is shown" >}}
```

**With caption:**
```text
{{< figure src="descriptive-name.webp" alt="Plain-English description" caption="One-line caption that adds context the surrounding prose does not already provide" >}}
```

- **Alternative text.** Describe visible content in `alt`, beyond the image
  name. Start with a noun phrase ("Diagram showing...", "Screenshot of...",
  "Chart comparing..."). Aim for 10–25 words. Never copy a heading or caption
  verbatim.
- **Caption.** Add `caption` only for information missing from both prose
  and alt text. Use one sentence without a final period. Skip if prose fully
  explains the image.

## Generating Missing Images

For generated charts, graphs, table images or data-point graphics, follow
[the visual design rule](21-visual-design.md) data workflow. Render actual
values or relationships. Typeset copyright inside the image. Verify readability
at article width.

For a missing `{{< figure src="new-image.webp" ... >}}` asset,
`tools/generate_cover_images.py` generates the file automatically when run.

### Run the generator

```bash
# Dry run first — see what is missing without API calls
.venv/bin/python tools/generate_cover_images.py \
  --content-dir all --include-inline-images --dry-run

# Generate missing inline images only (skip covers already present)
nohup .venv/bin/python tools/generate_cover_images.py \
  --content-dir all --include-inline-images --inline-only \
  > /tmp/inline_gen.log 2>&1 &

# Monitor
tail -f /tmp/inline_gen.log
```

Keep `{{< figure >}}` close to relevant content. The script uses 700
surrounding characters to build the prompt.

### How the generator finds images to create

The generator scans all `{{< figure >}}` and `![](...)` references. Generate
only for files absent from the bundle, `static/` and `assets/`. Existing
`foo.png` suppresses generation for `foo.webp` or `foo.jpg`. See
`.clinerules/10-cover-image-generation.md` for stem matching.

### After generation

Inspect images beside `index.en.md` visually before commit. For irrelevant
artwork or unsupported claims, replace only the exact asset following
`10-cover-image-generation.md`. The `--force` flag never overwrites existing
images. Match alt text to the replacement and inspect again.

## Auditing an Existing Article for Walls of Text

1. Open the article.
2. Locate candidates by word count. Check actual desktop and phone layouts.
   Record each dense stretch by section and position.
3. Split text at task changes. Walk each procedure to identify decisions
   or actions a diagram would clarify.
4. Draw or source each figure. Name descriptively. Insert the shortcode near
   the step or example. Check captions, alternatives, labels and reading order
   at article width.
5. Commit text and images together.

## Repeatable Media Audit

Run the read-only checker on explicit page paths before and after media work.

```bash
.venv/bin/python tools/check_content_media.py --require-cover content/articles/<slug>/index.en.md
```

`tools/requirements.txt` lists dependencies. The checker parses YAML,
checks cover and figure alt text, resolves exact local paths and decodes
rasters with Pillow. Same-stem alternatives suggest repairs but fail the check.
The checker skips fenced examples and HTML comments and lists remote images
and non-rasters for manual review without fetching them.

Use `--generated` only if all selected local rasters come from the current
2048×1152 WebP pipeline. Exempt source photos and legacy artwork from this size.
The checker substitutes for neither visual review nor full Markdown parsing.
Verify external links and rendered Hugo paths separately.

## Git Workflow

Commit article changes and generated files together. A `{{< figure >}}`
reference without its image in the same commit breaks the build reference.

```bash
git add content/articles/<slug>/index.en.md
git add content/articles/<slug>/*.webp
git commit -m "content(<slug>): add inline images to break wall-of-text sections"
```

For multiple articles, commit per article or by batch if one pipeline run
generated all images.

## When NOT to Add an Image

Skip figures in these cases.

- A table or figure already explains the relationship at article width.
- A code-heavy tutorial already has multiple fenced blocks as visual breaks.
- The section reads clearly on phones with no step or relationship to clarify.
- Pure text such as a policy argument or references has no useful diagram structure.
- A `{{< youtube >}}` embed covers the same concept.

Target one well-placed image per section. Use multiple figures under one
`##` only for genuinely distinct concepts.

## Summary Checklist

Check each item before publishing an audited article.

- [ ] Every `##` section checked for 400-word deserts
- [ ] Rendered body scanned at desktop and phone widths, including short dense sections
- [ ] Each diagram illustrates a specific relationship, step, or decision in the nearby example
- [ ] Each new `{{< figure >}}` has descriptive `alt` text (10–25 words)
- [ ] Image filenames are lowercase-hyphenated slugs, under 60 characters
- [ ] Generator run, output verified visually
- [ ] No stem-conflict with existing images (`.png` exists for a `.webp` reference)
- [ ] Article changes and image files committed together
