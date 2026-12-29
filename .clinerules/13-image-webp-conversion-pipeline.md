# Image WebP Conversion Pipeline

Repeat the repo-wide WebP migration to save bandwidth when contributor PRs,
manual uploads or older scripts add static PNG/JPG/JPEG files needing conversion.
Use [sos-content-media](../.agents/skills/sos-content-media/SKILL.md) to scope article
conversion or in-place compression and
[sos-repo-media-generation](../.agents/skills/sos-repo-media-generation/SKILL.md)
for bundled conversion, reference rewrites and validation.

## Why This Matters

Before conversion, PNG + JPEG totaled ~572MB versus ~112MB of WebP. The theme cover
partial and `/carousel/` (`layouts/section/carousel.html`) served ~380MB of PNGs
from `assets/img/cover/` without compression. The gallery loops over every page's
raw cover and eagerly loads the first 24 in the initial DOM. Quality 85 `.webp` conversion cut
file sizes by 75-90% without visible loss. Hugo already re-encodes responsive
srcsets as WebP (`.Resize "... webp q80"`).

## The Three Scripts (`tools/`)

Run these idempotent scripts in order. All three are safe to rerun.

1. `convert_images_to_webp.py` converts PNG/JPG/JPEG at quality 85, deletes
   raster originals and writes temporary `tools/_webp_conversion_map.tsv`.
   Keep all `.gif` files and PWA/OS icons (`static/img/windows11|ios|android/`,
   `favicon.png`, `apple-touch-icon-*.png`, `maskable_icon.png`, `512x512.png`,
   `96x96.png`). Older iOS Safari and Windows support WebP inconsistently.
   ```bash
   .venv/bin/python3 tools/convert_images_to_webp.py --dry-run   # preview
   .venv/bin/python3 tools/convert_images_to_webp.py --dir assets/img/cover
   ```
   For same-stem `.webp` collisions, the script checks `PIL.Image.open().load()`
   and regenerates any corrupt or 0-byte `.webp` from source. In 2026-09 a failed
   AI generation left a 0-byte cover `.webp`. Before collision validation, Hugo
   failed with `resize: source size must be greater than 0`.

2. `rewrite_webp_references.py` reads `tools/_webp_conversion_map.tsv` and updates
   all converted references in Markdown front matter and bodies, TOML config,
   Hugo templates and XML feeds.
   ```bash
   .venv/bin/python3 tools/rewrite_webp_references.py --dry-run
   .venv/bin/python3 tools/rewrite_webp_references.py
   ```
   - `assets/img/cover/*` permits repo-wide basename replacement. Covers occupy
     one flat directory with one per article and no collisions.
   - `assets/img/ads/**/*` requires `img/ads/.../file.ext` with and without a
     leading `/` to match `resources.Get "..."` and `content/advertise/index.en.md`.
   - `content/**/*` permits inline bundle rewrites only in text files in the
     image's own directory. Three GPS-mining guides use different images named
     `installedantenna.png`. Global basename swaps corrupt unrelated articles.
   - Never rewrite basename matches in `http(s)://` URLs. Update local
     `copyasadmin.png` and leave `https://github.com/.../demo/copyasadmin.png?raw=true` intact.

3. `fix_ad_permalink_idiom.py` repairs a mismatch step 2 misses in every `layouts/partials/ads/**`
   partial and `themes/soshellofriend/layouts/partials/preload-images.html`.
   ```gotemplate
   {{ $Xsrc := resources.Get "path/file.EXT" }}
   {{ $Xsrcpermalink := replace $Xsrc.RelPermalink ".EXT" "" }}
   ```
   Step 2 points `resources.Get` to `.webp` but leaves `replace ... ".EXT" ""`
   stripping the old extension. `$Xsrcpermalink` silently retains `.webp`.
   Hugo writes the double extension from `printf "%s_%dx%d.%s" ... "webp"`,
   e.g. `file.webp_255x255.webp`, breaking `<link rel=prefetch>` and `<img>`
   references to the correctly named derivative.
   The script changes a non-WebP extension to `.webp` in every
   `replace $VAR.RelPermalink "...."` line immediately after `resources.Get "....webp"`.
   Preserve `.gif` Resize targets. Both `orangewebsite` and the Presearch floating
   ad intentionally resize to `.gif` instead of `.webp`.
   ```bash
   .venv/bin/python3 tools/fix_ad_permalink_idiom.py --dry-run
   .venv/bin/python3 tools/fix_ad_permalink_idiom.py
   ```

Skip cover partials. Unlike hardcoded ad extensions, `postcover.html`,
`opengraph.html`, `twitter_cards.html` and `relatedcontent.html` strip the resolved
PNG, JPEG or WebP MIME subtype at build time via `$cover.MediaType.SubType`.

## Verification After Conversion

Use [rule 27](27-web-quality-and-lighthouse.md) for page-level image loading
and layout-shift findings.

1. Scan every `.webp` in the repo before trusting the batch.
   ```bash
   .venv/bin/python3 -c "
   from PIL import Image
   import os
   prune = {'node_modules','public','.git','.venv','resources','themes','__pycache__'}
   bad = []
   for root, dirs, files in os.walk('.'):
       dirs[:] = [d for d in dirs if d not in prune]
       for f in files:
           if f.lower().endswith('.webp'):
               p = os.path.join(root, f)
               if os.path.getsize(p) == 0:
                   bad.append((p, 'zero-byte')); continue
               try:
                   im = Image.open(p); im.load()
               except Exception as e:
                   bad.append((p, str(e)))
   print('bad:', len(bad))
   for p, r in bad: print(' ', p, r)
   "
   ```
2. Run a full local Hugo build after bulk conversion, rename, deletion,
   cover-reference rewrite, image-processing changes or other shared `resources`
   pipeline changes. Skip ordinary Markdown edits referencing existing validated
   images. After a cache wipe, heavy concurrency sometimes causes transient resize
   timeouts on valid WebP files. Retry once before diagnosing a bug.
   ```bash
   rm -rf resources/_gen public
   nohup sh -c 'npx hugo --gc --minify -D --panicOnWarning' > /tmp/build.log 2>&1 &
   # poll with: tail -f /tmp/build.log ; grep -ci 'error\|panic' /tmp/build.log
   ```
   A cold-cache full-language build with `-D` typically takes 9-10 minutes.
3. After confirming the rewrite, delete `tools/_webp_conversion_map.tsv`.
   Keep this intermediate file out of Git.

## Hugo resource caches

Track originals in `assets/`, page bundles or `static/`. Hugo writes processed
images and assets to `resources/_gen/`. CI caches this directory between builds
and publishes from `public/`.

Scope root ignores to `/resources/_gen/` and `/resources/json/`.
Expect no output from `git ls-files -- resources/_gen resources/json`,
even after a `--gc` build.

## Purge Cloudflare Cache After Deleting/Renaming Images (Critical)

For every conversion, rename or deletion pass, including WebP conversion and
cover or ad-image regeneration, identify affected paths. Follow
[rule 28](28-website-release-verification.md) for authorization before purging. In Cloudflare dashboard →
Caching → Configuration → Purge Cache, choose Custom Purge for specific old URLs
or Purge Everything for site-wide conversion. Deleting and redeploying leaves
the separate edge cache intact.

`netlify.toml` sends `Cache-Control: public, immutable, s-maxage=31536000,
max-age=31536000` on `/img/*` and every `.png`/`.jpg`/`.jpeg`/`.webp` response.
Browsers and Cloudflare need no revalidation for up to a year. In 2026-09,
`741bfbe84e4` converted ~928 PNG/JPG/JPEG files and deleted the originals.
Weeks after deletion from Git and Netlify, repeated requests for
`installedantenna.png` still returned nearly the original 13.3MB from
Cloudflare instead of a small 404 page.

## Excluded From Conversion (Keep as PNG)

- Keep Windows tile and iOS touch icons in `static/img/windows11/*`,
  `static/img/ios/*` and `static/img/android/*` for `static/manifest.json`.
- Keep `static/img/favicon.png`, `apple-touch-icon-192.png`,
  `apple-touch-icon-144-precomposed.png`, `maskable_icon.png`, `512x512.png` and
  `96x96.png` for direct references in `layouts/partials/extended_head.html` and
  `static/manifest.json`.
- Skip all `.gif` files, including tutorial screen recordings and the OrangeWebsite
  animation. Animated GIF-to-WebP conversion falls outside this static pipeline.

## 2275 Cover References Left Pointing at Deleted Raster Files (Found and Fixed 2026-09)

Run this fresh after every bulk rename or conversion and when diagnosing missing
covers. Compare each broken translation's `cover:` with its English sibling's
`cover:` before attributing failures to one commit.

```python
import os, re, glob
broken = []
for md in glob.glob('content/**/index.*.md', recursive=True) + glob.glob('content/**/_index.*.md', recursive=True):
    with open(md, errors='ignore') as f:
        text = f.read()
    m = re.search(r'^cover:\s*"?(/img/cover/[^"\n]+)"?', text, re.M)
    if not m:
        continue
    cover_path = m.group(1).strip().strip('"')
    if not os.path.exists('assets' + cover_path):
        broken.append((md, cover_path))
print(len(broken))
```

- **Extension mismatch.** Check `os.path.splitext(basename)[0] + ".webp"` in
  `assets/img/cover/` for each broken path. Before writing, verify the same-stem
  `.webp` exists and the exact old path occurs exactly once per file. Only then
  replace the extension in place to protect unrelated matches. Missing same-stem
  `.webp` files require `tools/generate_cover_images.py --force` for genuine image
  loss. All 2275 historical references passed the checks across every locale
  before editing. None of those 2275 needed regeneration.
- **Translation mismatch.** A slug-derived filename matching neither the English
  cover nor any real file points to glotta. All 16 non-English translations of
  the 2026 article `content/articles/flock-cameras-public-safety-or-surveillance-2026/`
  used a never-generated `cover:` from the URL slug instead of the English image.
  This separate bug produces the same symptom.

The missing cover at
`/articles/the-ideal-ubiquiti-unifi-networking-setup-both-simple-and-advanced/`
traced to the original `741bfbe84e4` conversion. `convert_images_to_webp.py`
deleted `.png`/`.jpg`/`.jpeg` and created `.webp` correctly.
`rewrite_webp_references.py` applied a global TSV-based cover substitution
(`dict[old_string] = new_string` across every text file) but silently missed 2275
`cover:` lines across 17 languages, covering 222 unique English articles/sections
and varying translation subsets. Missing TSV and logs left the cause of these 2275 misses unresolved.
For missing paths, `resources.Get` in `postcover.html` returns `nil`, yielding
`<figure class="post-cover"></figure>`, a dead `og:image` URL and zero build
warnings or errors. See `.clinerules/15-hugo-internal-template-overrides-and-relative-urls.md`.

## Upstream Fix: Image-Generation Scripts Already Output WebP

`tools/generate_ad_images.py` and `tools/generate_cover_images.py` needed no changes.
Both OpenAI/gpt-image-2 pipelines already request `"output_format": "webp"` and
save via `img.save(dest_path, "WEBP", quality=85, method=6)`. See
`.clinerules/10-cover-image-generation.md` and `.clinerules/07-ad-cta-guidelines.md`.
Convert only older backlog and images bypassing these scripts.

## "Image Cannot Be Displayed" Report Traced to Cloudflare Edge, Not the Repo (2026-09)

For a single browser report ("cannot be displayed because it contains errors"),
check source, Git, cache, build and output before changing code or content.
The following checks cleared `A_cartoon_illustration_depicting_a_home_with_interconnected_devices.webp`
in `content/articles/the-ideal-ubiquiti-unifi-networking-setup-both-simple-and-advanced/index.en.md`.

- `assets/img/cover/` source decoded cleanly at 1456x816 with `webpinfo -diag`,
  `dwebp` and `PIL.Image.load()`.
- `git log --all --oneline -- 'assets/img/cover/....webp'` across all 19 language
  branches confirmed identical blob `8ce8762952df3d97b992633c2b1f47e551549541`
  via `git ls-tree <commit> --
  <path>` + `git cat-file -s <blob>` for every commit, including `origin/website-en-alt`
  HEAD (Netlify's serving branch per `.clinerules/14`).
- Every Hugo derivative (`_240x135`, `_480x269`, `_731x410`, `_1200x630`,
  `_1920x1076`) decoded cleanly in `resources/_gen/images/` and a fresh `/tmp` build.
- `PIL.Image.open().load()` found zero corrupt files across all 6,467 `.webp`
  files excluding `node_modules`/`public`/`.git`/`.venv`/`themes`.
- `<figure class=post-cover>` emitted `<picture>` with four resized derivatives
  in `srcset`. `imagessitemap.xml` listed only resized derivatives, no raw path.

After clean checks, stop searching the repo. The incident pointed to Cloudflare
edge caching (`Cache-Control: public, immutable, s-maxage=31536000`). A bot challenge
prevented direct inspection. `fetch_web_content`, `mcp-webresearch visit_page`
and raw `curl` with a browser `User-Agent` all returned `403` on every tested
`simeononsecurity.com` URL, including unrelated covers, homepage and `sitemap.xml`,
except `robots.txt` and `favicon.ico` (`200`).

With approval, have someone with zone access manually purge the specific URL
via dashboard or API. If scope is unclear, obtain approval for Purge Everything. CI has no automated purge.
`branch_build_hugo_en.yml` declares `CLOUDFLARE_API_TOKEN`/`CLOUDFLARE_ZONE_ID`
but comments out every consuming step.

## Restricting Pinterestbot in `robots.txt`

Pinterest image scraping consumed significant bandwidth. Keep served
`static/robots.txt` (verified identical to `public/robots.txt`) in sync with
`layouts/_default/robots.txt`. Static takes priority today. The unused Hugo
template protects against `enableRobotsTXT` changes.

- Use `Pinterestbot` per `pinterest.com/bot.html` and retain `Pinterest` as a
  second `User-agent:` for third-party lists. Pinterest silently truncates
  `Crawl-delay` above 1 second to 1. Use the strictest limit, `Crawl-delay: 1`.
- Pinterestbot fetches only images and cannot render page HTML. Restrict its
  `User-agent` block to images with `Disallow: /` and `Allow: /img/`.
- Keep `pinterest.com` and `pinterest.com/` as explicit `User-agent` tokens in
  `static/robots.txt` and `layouts/_default/robots.txt`. Added in 2026-09,
  these cover affiliated fetchers identifying by bare domain instead of
  `Pinterestbot`, including previews triggered by pasting links into Pinterest.
