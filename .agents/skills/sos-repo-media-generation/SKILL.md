---
name: sos-repo-media-generation
description: "Use the repository's bundled scripts to generate, convert, and validate article media. Apply when a page needs a cover or inline image generated or when generated media needs verification."
---

# Sos Repo Media Generation

Limit repository media work to the requested page. Preserve unrelated working-tree changes. Never expose API keys or `.env` contents.

## Before changing files

1. Read applicable `.clinerules/` files, especially cover and inline-media rules.
2. Inspect the target article and run the read-only check.

   `.venv/bin/python tools/check_content_media.py --require-cover content/articles/SLUG/index.en.md`

3. Inspect the generator before use. Reuse an included script when one covers the task. Generated output never replaces source inspection.

## Cover generation

Use `tools/generate_cover_images.py` for article covers. Use `--force` only to include referenced covers missing from disk. Fix stale paths if originals exist. For an existing file, replace only on request using rule 10’s exact-asset procedure. Add `--include-inline-images` only for requested missing inline figures.

Start with a scoped dry run.

`.venv/bin/python tools/generate_cover_images.py --content-dir articles --slug SLUG --force --dry-run`

If the dry run selects the intended page, repeat without `--dry-run`. The script requests a page-specific prompt from a prompt model, generates a native 2048x1152 WebP under `assets/img/cover/` and patches article front matter fields `cover`, `coverAlt` and `coverCaption`.

## Other bundled media tools

- For WebP conversion, inspect `tools/convert_images_to_webp.py` help and scope source paths before running.
- Use `tools/optimize-images.py` on existing assets only for explicit optimization requests.
- Use `tools/check_content_media.py` to audit exact local references, front matter, figure attributes and generated cover dimensions.

## Verification

1. Open the generated file in an image viewer. Never report success if the script stopped before writing.
2. Check the generated-image contract.

   `.venv/bin/python tools/check_content_media.py --require-cover --generated content/articles/SLUG/index.en.md`

3. Confirm front matter references the exact generated asset. Inspect `git status --short` for scope.
4. Run [Hugo validation](../sos-hugo-validation/SKILL.md) when the article or asset pipeline requires rendered checks, including built URLs. Use [web quality](../sos-web-quality/SKILL.md) for browser audit findings on generated assets.

Report the exact generated path, checker result and remaining manual checks.
