# Inline Image Strategy — Breaking Up Walls of Text

This rule documents when, where, and how to add inline images to existing articles
and new content on this site. The goal is to prevent walls of text and give readers
a visual anchor every 400 words or fewer.

Use [sos-content-media](../.agents/skills/sos-content-media/SKILL.md) for an
inline media inventory or batch. Use
[sos-inline-concepts](../.agents/skills/sos-inline-concepts/SKILL.md) for a
concept illustration, or
[sos-inline-evidence](../.agents/skills/sos-inline-evidence/SKILL.md) for a
sourced screenshot, photo, or diagram tied to a claim.

Use [sos-content-rights-and-attribution](../.agents/skills/sos-content-rights-and-attribution/SKILL.md)
when reusing external or contributed material. Verify permission for the
intended use and preserve the required credit in the rendered output.

Use [sos-media-evidence-review](../.agents/skills/sos-media-evidence-review/SKILL.md)
for an independent check of a visual against its source and accompanying claim.

---

## The Core Rule: No 400-Word Desert

Per `.clinerules/03-content-writing-style.md`: any stretch of 400 words or more
without a `{{< figure >}}`, `{{< youtube >}}`, table, or code block is a wall.
Break it up.

**Quick scan method**: after drafting or auditing an article, search for `##`
headings that have no visual element before the next `##`. If the prose between
two headings is more than 400 words with no visual element, add a `{{< figure >}}`.

The word limit is a backstop. Scan the rendered body at desktop and phone widths.
Check adjacent paragraphs, long lists, and tables with wrapped cells. Break up a
dense stretch with a task heading, shorter paragraphs, a useful list, or a figure
at the point where a reader needs the visual. A heading or table in the source
alone does not establish a readable break in the rendered page.

---

## When to Add an Inline Image

Add a `{{< figure >}}` at a section break when any of these are true:

- **Concept is structural** — a system has components, layers, or a flow that a
  diagram communicates faster than text. Example: a surveillance camera capturing
  three simultaneous signal types (plate, Bluetooth, TPMS).
- **Comparison exists** — two versions, two modes, or two states that benefit from
  a side-by-side visual. Example: Proxmox VE 8 vs VE 9 component versions.
- **Process has steps** — an upgrade path, installation flow, or decision tree.
- **Abstract concept needs grounding** — a policy argument, legal framework, or
  threat model that benefits from a summary diagram.
- **400-word rule triggered** — any section that exceeds the word limit with no
  other visual break.

Do not add a figure just to fill space. The image must illustrate the section it
follows. A caption-less stock photo that vaguely relates to the topic is worse than
no image.

For a practical guide, map figures to the worked example before drafting. Draw
the equipment path, decision branches, before-and-after states, or work sequence
where seeing the relationship helps the reader act. Use the same names, values,
and directions in the prose and figure. Label hypothetical examples in captions
and explain the key relationship in nearby text. Use
[sos-graphs](../.agents/skills/sos-graphs/SKILL.md) for a labeled diagram.

For a complex deployment, plan distinct diagrams for the overall topology and
the paths readers must trace during implementation or recovery. A branch guide
with a campus connection might need separate WAN, closet cabling, admission, and
failover figures. Build each from the worked example. Keep the pilot diagram
beside the pilot instructions.

When the article width limits diagram detail, include an
[`open` link](09-hugo-shortcodes-and-partials.md#figure--images-with-schema-and-smart-link-handling)
to the full-size source in a new tab. Verify the link, the opened image, and
the adjacent prose or table that explains the key relationship.

---

## Where to Place the Figure

Place the figure after the paragraph or steps it illustrates. Use a section
break or a natural pause within a longer section. Keep the figure and the
instructions it explains close enough to compare on a phone.

Preferred placement patterns:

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

Image files live in the page bundle directory alongside `index.en.md`.

**Naming rules:**
- Lowercase, hyphenated slug. No spaces, no underscores, no uppercase.
- Descriptive enough that the filename alone tells you what the image shows.
  `flock-tpms-bluetooth-surveillance.webp` is good. `image1.webp` is not.
- Use `.webp` extension for all AI-generated images (the generator outputs WebP).
- Keep names under 60 characters.
- Do not reuse the article slug as the image name — that collides with the cover
  image naming in `assets/img/cover/`.

**Examples of good names:**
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

`alt` text rules:
- Describe what is visually present, not what the image is called.
- Start with a noun phrase: "Diagram showing...", "Screenshot of...", "Chart comparing..."
- 10–25 words is the target range.
- Do not repeat the surrounding heading or caption word-for-word.

`caption` rules:
- Use a caption only when it adds information the alt text and prose do not cover.
- One sentence. No period at the end.
- Skip the caption if the surrounding prose already explains the image fully.

---

## Generating Missing Images

For a generated chart, graph, table image or data-point graphic, use the data workflow in [the visual design rule](21-visual-design.md). Render the actual values or relationships, typeset the copyright inside the image, and check its readability at article width.

When you add a `{{< figure src="new-image.webp" ... >}}` and the file does not
exist on disk, the AI pipeline in `tools/generate_cover_images.py` will generate
it automatically.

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

The script reads 700 chars of surrounding text around each missing image reference
to generate a contextually accurate prompt. The closer the `{{< figure >}}` is to
the content it illustrates, the better the generated image will be.

### How the generator finds images to create

The generator scans every `{{< figure >}}` and `![](...)` reference. If the target
file does not exist in the page bundle, `static/`, or `assets/`, it generates one.

It respects stem-matching: if `foo.png` exists, a reference to `foo.webp` or
`foo.jpg` will NOT trigger a new generation (the same-stem file satisfies it).
See `.clinerules/10-cover-image-generation.md` for the full stem-matching details.

### After generation

Images are saved to the page bundle directory alongside `index.en.md`. Verify them
visually before committing. If an image is off-topic or contains unsupported claims,
replace its exact asset through the controlled regeneration procedure in
`10-cover-image-generation.md`. The `--force` flag does not overwrite existing images.
Update the alt text to match the replacement and inspect it again.

---

## Auditing an Existing Article for Walls of Text

Use this checklist when auditing any article:

1. Open the article.
2. Scan the rendered body on desktop and a phone-sized viewport. Record the
   section and location of each visually dense stretch. Use the word count to
   find candidates, then inspect the actual layout.
3. Split text at changes in reader task and walk through each procedure. Identify
   places where a diagram would make the next decision or action clearer.
4. Draw or source each relevant figure, give the file a descriptive name, and
   insert the figure shortcode near the step or example. Check captions,
   alternatives, labels, and reading order at article width.
5. Commit article changes and their images together.

---

## Repeatable Media Audit

Run the read-only checker on explicit page paths before and after media work:

```bash
.venv/bin/python tools/check_content_media.py --require-cover content/articles/<slug>/index.en.md
```

Dependencies are declared in `tools/requirements.txt`. The checker parses YAML,
checks cover and figure alt text, resolves exact local references, and decodes
raster files with Pillow. Same-stem alternatives are repair suggestions, not a
passing result. Fenced examples and HTML comments are excluded. Remote images and
non-raster files are listed for manual verification; they are not fetched.

Use `--generated` only when every selected local raster comes from the current
2048×1152 WebP generation pipeline. Do not impose that size on source photographs
or legacy artwork. The checker does not replace visual review, a full Markdown
parser, external-link verification, or rendered Hugo path checks.

## Git Workflow

Commit article changes and generated images together. Do not commit a `{{< figure >}}`
reference without the corresponding image file in the same commit — that creates a
broken reference in the build.

```bash
git add content/articles/<slug>/index.en.md
git add content/articles/<slug>/*.webp
git commit -m "content(<slug>): add inline images to break wall-of-text sections"
```

If multiple articles are updated in one session, group the commit by article or by
batch if all images were generated in a single pipeline run.

---

## When NOT to Add an Image

- A table or figure already explains the same relationship at article width.
- The section is a code-heavy tutorial with multiple fenced blocks — code blocks
  count as visual breaks.
- The section reads clearly on a phone and presents no relationship or step
  that a diagram would clarify.
- The concept is purely textual (a policy argument, a list of references) with no
  structural component a diagram would illuminate.
- The article already has a `{{< youtube >}}` embed covering the same concept.

One well-placed image per section is the target. Do not add multiple figures to a
single `##` section unless each image illustrates a genuinely different sub-concept.

---

## Summary Checklist

Before publishing any article audit pass:

- [ ] Every `##` section checked for 400-word deserts
- [ ] Rendered body scanned at desktop and phone widths, including short dense sections
- [ ] Each diagram illustrates a specific relationship, step, or decision in the nearby example
- [ ] Each new `{{< figure >}}` has descriptive `alt` text (10–25 words)
- [ ] Image filenames are lowercase-hyphenated slugs, under 60 characters
- [ ] Generator run, output verified visually
- [ ] No stem-conflict with existing images (`.png` exists for a `.webp` reference)
- [ ] Article changes and image files committed together
