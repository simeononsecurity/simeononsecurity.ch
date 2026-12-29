# Cover Image Generation Pipeline

Use `tools/generate_cover_images.py` for covers and missing inline images
across site content.

- [sos-cover-images](../.agents/skills/sos-cover-images/SKILL.md) covers planning, generating and replacing lead images.
- [sos-repo-media-generation](../.agents/skills/sos-repo-media-generation/SKILL.md) covers running the bundled generator and validating output.

## What the Script Does

**Step 1.** GPT-4o-mini reads the title and body (up to 6,000 characters)
and returns JSON.

- `prompt` gives detailed image instructions under 900 characters.
- `alt` provides plain-English accessibility text under 200 characters.
- `filename` supplies a hyphenated SEO slug without extension.

**Step 2.** gpt-image-2 generates native 2048×1152 WebP (exact 16:9 at 2K+).
PIL recompresses to WebP quality 85 without resizing.

- Covers go to `assets/img/cover/<seo-filename>.webp`. The script patches
  `cover`, `coverAlt` and `coverCaption` in front matter.
- `--include-inline-images` scans `![](url)`, `<img>` and `{{< figure >}}`
  references. Missing images go to the exact paths Markdown references.

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install pillow requests python-dotenv
echo 'OPENAI_API_KEY=sk-...' > .env   # already in .gitignore
```

---

## Common Commands

```bash
# Dry run — see what work is pending without making API calls
.venv/bin/python tools/generate_cover_images.py --content-dir all --force --include-inline-images --dry-run

# Full generation, background, 3 parallel workers
nohup .venv/bin/python tools/generate_cover_images.py \
  --content-dir all --force --include-inline-images --workers 3 \
  > /tmp/cover_gen.log 2>&1 &

# Monitor the log
tail -f /tmp/cover_gen.log

# Single article
.venv/bin/python tools/generate_cover_images.py \
  --content-dir articles --slug my-article-slug --force

# Inline images only
.venv/bin/python tools/generate_cover_images.py \
  --content-dir all --inline-only
```

## New Article Requirement

For every new article, preview site-wide work without modifying unrelated
pages. Then preview the article alone.

```bash
.venv/bin/python tools/generate_cover_images.py \
  --content-dir all --force --include-inline-images --dry-run
.venv/bin/python tools/generate_cover_images.py \
  --content-dir articles --slug my-article-slug --force --include-inline-images --dry-run
```

- Generate only missing or approved replacement media. When needed, repeat
  the scoped command without `--dry-run`. Site-wide writes require an explicit
  site-wide media request.
- Run one generator process across all article workers, even with multiple
  internal `--workers`.
- Run the media checker on every changed page and inspect generated covers before commit.

| Flag | Purpose |
|------|---------|
| `--content-dir all` | Scan every subdirectory under `content/` |
| `--force` | Also regenerate covers whose file is referenced but missing on disk |
| `--include-inline-images` | Also generate missing body images |
| `--inline-only` | Skip covers, only generate missing inline images |
| `--workers N` | Parallel workers (default 3), 2 API calls each |
| `--limit N` | Max images per run |
| `--dry-run` | Print work list, no API calls |
| `--slug <slug>` | Restrict to one article by slug |

---

## Where Images Are Saved

| Reference type | Saved to |
|----------------|----------|
| Cover (`/img/cover/x.webp`) | `assets/img/cover/x.webp` |
| Root-anchored inline (`/img/foo/x.webp`) | `static/img/foo/x.webp` |
| Relative inline (`x.webp`) | `content/<path>/<slug>/x.webp` (page bundle) |

---

## Stem-Matching Bug Fixed 2026-08-02

**Check.** After exact matches fail, `_image_ref_exists` checks all
`IMAGE_EXTS` in the page bundle, `static/` and `assets/`. For a `foo.jpg`
reference, existing `foo.png` suffices.

**Regression.** Two `{{< figure >}}` tags referenced the real photo
`aclu-get-flock-out-header.png` and stale `aclu-get-flock-out-header.jpg`.
Only the `.png` existed. The old exact-match check treated the stale `.jpg`
as missing and generated an unintended AI `.jpg`.

**Fix.** Loop through `IMAGE_EXTS` and test `stem + ext` in each location.
Return `True` on any supported match. For `foo.jpg` with existing `foo.png`,
never commit a generated `.jpg` alongside the original `.png`. Keep the real
`.png` and correct the stale `.jpg` reference.

## Image Existence Checks — Critical Bug Fixed 2026-08-02

Previously, `cover_file_exists()` and `_image_ref_exists()` checked only
`assets/` and `static/`, missing files beside `index.en.md`.

- `cover_file_exists(cover_val, md_path)` also checks
  `Path(md_path).parent / Path(relative).name`.
- Root-anchored `_image_ref_exists(url, md_path)` also checks
  `page_bundle_dir / Path(rel).name`.
- Every `cover_file_exists` caller passes the Markdown path `md_path` second.

For these existing bundle images, `--dry-run --force --include-inline-images`
must report “Nothing to do” instead of missing files.

## SEO Filename Behavior

Sanitize the model's descriptive slug to lowercase with hyphens, no extension
and at most 80 characters. Thread-safe reservations and disk checks trigger
automatic suffixes (`-2`, `-3`, …) on collisions within or across runs.
The generator avoids content directory slugs for covers because many
`_index.en.md` pages share generic parent names such as `index`.

## Retry and Rate Limits

- **Transient failures.** On HTTP 429 / 5xx use exponential backoff with full
  jitter (base 1s, cap 60s). Honor `Retry-After` when present.
- **Concurrency.** Default 3 workers × 2 calls each = 6 concurrent calls,
  within standard-tier gpt-image-2 limits. Reduce `--workers` for persistent
  429 errors.
- **Quota.** For HTTP 429 with `insufficient_quota` or "no credits remaining",
  stop the batch. Never retry every page. When API credits run out, use
  the host image tool for the intended cover. Convert via repository `save_image` to 2048×1152 WebP in
  `assets/img/cover/`. Inspect artwork and `coverAlt` before commit.
- **Completion.** Failures sometimes return status 0. Never count API failures
  as completed work. Count successful files and run
  `tools/check_content_media.py --require-cover --generated` on each changed page.

## Original Design When Image Services Are Unavailable

If the built-in tool returns HTTP 405 and the configured API lacks credits,
stop API retries. Only if the request permits original graphic design, use
canvas-design for a finished local editorial PNG. Convert via repository
`save_image` to 2048×1152 WebP. Inspect output and match cover alt text
to the drawing. Call the result an original illustration. Never claim AI
generation or a photograph of tested hardware. Keep design scripts, API logs
and design notes outside the published article.

## Article Body Limit

Send GPT only the first 6,000 stripped body characters to limit cost while
retaining context for a specific prompt.

## Inline Image Context Window

For missing inline images, send the prompt model 700 characters of surrounding
text from before and after the reference to identify what to illustrate.

## Comparison Covers and Regeneration

Inspect comparison covers for invented commands, model versions, benchmark results,
security promises, and marketing copy. Generated terminal screenshots are illustrations,
not evidence. Prefer a short title and abstract interface shapes when a cover otherwise
adds unsupported technical claims.

The `--force` flag only includes missing cover files. It does not overwrite existing
covers or existing inline images. For a rejected new image, replace only its exact
asset with the pipeline's `generate_image` and `save_image` helpers and an explicit,
reviewed prompt. Keep credentials in the existing environment, update the alt text,
and inspect the replacement before finishing.
