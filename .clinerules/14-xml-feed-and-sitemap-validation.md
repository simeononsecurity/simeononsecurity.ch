# XML Feed and Sitemap Validation

Use [XML feed maintenance](../.agents/skills/sos-xml-feed-maintenance/SKILL.md)
to trace, edit and verify these 8 outputs. See [rule 22](22-seo-metadata-and-structured-markup.md)
for HTML and structured data, [rule 27](27-web-quality-and-lighthouse.md) for broader audits.

| Output | Source |
|---|---|
| `index.xml` (default RSS) | `themes/soshellofriend/layouts/_default/rss.xml` |
| `rssall.xml`, `fulltext.xml`, `smartnews.xml`, `news.xml`, `imagessitemap.xml` | `layouts/_default/` |
| `sitemap.xml` | `layouts/sitemap.xml` |
| `sitemap-index.xml` | `layouts/_default/index.sitemapindex.xml` |

## Validate Workflow Output and Diagnostic Builds

1. Match the workflow's pinned Hugo version, locale config and flags.
   The [matrix workflow](../.github/workflows/branch_build_hugo.yml) omits `--minify`
   for Polish and Russian. To isolate leading whitespace before the XML declaration,
   add `--minify` only in a separate diagnostic destination.
2. Run `python3 tools/check_public_xml.py <destination>` and `xmllint --noout <file>.xml`
   on workflow-equivalent output. The Netlify branch builds run the Python check before
   packaging. Fix declaration whitespace in the template. Keep the matrix flags intact.
3. For an automated reader's 403, inspect the matching branch artifact
   (alternate English example, `git show origin/website-en-alt:<file>.xml`).
   Record its revision. Follow [rule 28](28-website-release-verification.md)
   for public response evidence.

## Publication URLs and Feed Eligibility

- Publish a separate sitemap index per origin. Include the same-host regular, image
  and News sitemaps when configured. Keep canonical mirrors out of standard and image
  maps. Keep the shared language-alternate output aligned with rule 22.
- Save source Markdown as UTF-8. Truncate a plain-text excerpt on Unicode characters,
  escape it for the HTML inside CDATA, and avoid slicing rendered HTML by byte count.
  Parse unminified Polish and Russian output before reporting a pass.
- Include only published canonical pages with titles in RSS. For SmartNews use the
  editorial sections and require a publication date, creator and representative
  thumbnail per item. Keep the original article content in the SmartFormat payload.
- Filter Google News by original publication date at build time. The
  [Netlify edge function](../netlify/edge-functions/news-sitemap.ts) removes entries after
  48 hours at request time and suppresses stale cache validators. Netlify branch builds
  retain it during packaging. Test fresh, expired and future entries and verify the
  deployed response after an authorized release.
- Ignore embedded schema and explorer HTML in Hugo's content collection. Preserve
  the source files for their parent shortcodes. Check that the generated site contains
  parent markup and no standalone fragment route.

## Do Not Assume `relativeURLs = true` Breaks Feed URLs

`config/_default/config.toml` and `config/language/en/config.toml` set
`relativeURLs = false` and `canonifyURLs = true`. Check the selected
`config/language/<lang>/config.toml` for overrides. With `relativeURLs = true`,
isolated Hugo v0.163.3 tests confirmed `relativeURLs` rewrites only HTML, leaving
RSS/sitemap/XML (`isHTML: false`) intact. `.Permalink` and `absURL` stay absolute.
Regardless of `relativeURLs`, `.Permalink` includes scheme and host, and
`absURL`/`absLangURL` work unchanged.

Here, root-relative paths signal missing `baseurl`. Check for bare `hugo` without
`--config` or a config lacking `baseurl`. Bare `hugo` auto-loads `config/_default/`
and `config/<environment>/`, skipping `config/language/` and silently losing
`baseurl`. A stale uncommitted `public/` tree once mimicked a production bug.
Every production workflow passes `--config config/language/<lang>/config.toml`.
Before editing, rebuild with CI's exact `--config` and diff against
`git show origin/website-en-alt:<file>`.

## Real Bugs Found and Fixed (2026-09)

**News and Git dates**

- In `layouts/_default/index.news.xml`, use each page's `.Title` in `range` for
  `<news:title>`. Site-level `{{ $.Title }}` gave every live `news.xml` entry
  the title "simeononsecurity". Keep `.Title` in page scope.
- Unscoped `.Lastmod` filtering for both the 48-hour window and
  `news:publication_date` plus shallow checkout admitted ~893 of ~956 URLs,
  including `/hof/`, `/ctfranks/` and `/recommendations/organizations/`.
  (1) Restrict sections by setting `{{ $newsSections := slice "articles" "writeups"
  "blog" "til" "guides" }}` and checking `in $newsSections .Section`.
  (2) Use original front matter `.Date` for both recency and
  `news:publication_date` to avoid Git errors. Google requires "Specify the original date
  and time when the article was first published... Don't specify the time when you
  added the article to your sitemap".
- Historical per-language workflows (now a matrix) paired `actions/checkout`
  default `fetch-depth: 1` with `hugo --enableGitInfo`. As Hugo's GitInfo
  "Hosting considerations" explains, shallow clones often collapse `Lastmod`
  to the latest repo commit instead of each file's last change. Live `sitemap.xml`
  had only 2 distinct `<lastmod>` values across 956 URLs. Prioritize accurate
  `Lastmod` across all languages, `sitemap.xml` `<lastmod>` and any theme
  or partial reading `.Lastmod`. Every affected `branch_build_hugo_*.yml`
  checkout gained `fetch-depth: 0`. `branch_build_hugo_en_github.yml` already had full history.

**Feed links**

- For `atom:link rel="self"` in `index.fulltext.xml`, `index.smartnews.xml` and
  `index.rssall.xml`, replace `.OutputFormats.Get "RSS"` (always default
  `/index.xml`) with `.OutputFormats.Get "<own format
  name>"` (`"fulltext"`, `"smartnews"`, `"rssall"` respectively). Match
  `[outputFormats.<name>]` in `config/_default/config.toml`. All three feeds
  previously linked to `/index.xml`.
- For `<image><url>` in `index.xml` (theme `rss.xml`), `rssall.xml` and
  `smartnews.xml`, replace `{{ printf "%s%s" .Permalink .Site.Params.RssImage }}`
  with `{{ .Site.Params.RssImage | absURL }}`. `.Permalink` ends in `/` and
  `RssImage` (`/img/banner.webp`) starts with `/`. Concatenating `https://.../`
  and `/img/banner.webp` yields `//`.

**Images and exclusions**

- The copy error, repeated 4x, in `layouts/_default/index.imagessitemap.xml` and three
  sites in `themes/soshellofriend/layouts/partials/preload-images.html` sent
  the 1920px `resources.Copy` to `$mediumfilename` instead of `$largefilename`.
  The last write silently replaced the cached 731px image with 1920px content.
  The sitemap duplicated `_731x411.webp` and never wrote a separate 1920px
  `_1920x1080.webp`. Use `resources.Copy $largefilename` at all 4 sites.
- Apply the same filename fix in `themes/soshellofriend/layouts/partials/postcover.html`.
  Every article cover's `<picture><source srcset>` used
  `{{ $optimizedmedium }} 1920w, {{ $optimizedmedium }} 731w, ...`.
  The 1920w descriptor skipped `$optimizedlarge` and `sizes` never requested
  `1920px`. Point `1920w` at `$optimizedlarge` and set `(min-width: 4096px)` to `1920px`.
- Google's live Image Sitemap docs (updated 2025-12-10) confirm only
  `<image:loc>` counts. Google dropped `<image:title>`, `<image:caption>`,
  `<image:geo_location>` and `<image:license>`. The fix removed all 5 occurrences
  of `<image:title>`/`<image:caption>` from `index.imagessitemap.xml`.
- Match `layouts/sitemap.xml` on `sitemap_ignore`. The canary-token honeypot
  `content/admin/index.html` sets `robotsdisallow: true` and `sitemap_ignore: true`.
  Testing unused `sitemap_exclude` in `index.imagessitemap.xml` exposed the page.
  Replace `sitemap_exclude` with `sitemap_ignore` in `index.imagessitemap.xml`.

## Validation Checklist After Touching Any XML Template

1. Rebuild with the real locale `--config` and workflow flags. Separate extra
   minified diagnostics.
2. Check well-formedness with `xmllint --noout <file>.xml`.
3. Run `grep -o '<loc>[^<]*</loc>'` and check `<link>`, `<guid>` and `<image:loc>`
   too. Require `https://` everywhere, never a bare `/`.
4. Check `grep -o 'atom:link href="[^"]*"'` for each feed's own filename.
   Reject `/index.xml` on alternate feeds.
5. Expect 0 `news.xml` entries unless front matter `date` shows publication
   within 48 hours. Confirm distinct per-article `<news:title>` values.
6. Verify all four `imagessitemap.xml` variants on disk in `img/cover/`.
   Require distinct file sizes and dimensions. Typical 16:9 names include
   `_240x135`, `_480x270`, `_731x411` and `_1920x1080`.
7. Run `python3 tools/check_image_sitemap_paths.py <hugo-destination>`.
   The checker decodes each same-site `<image:loc>` exactly once before file
   lookup. URL `%20` must match a space, never literal `%20`. The checker
   reports remote hosts separately and skips local lookup for them.

## Encoded Cover Names Are URLs, Not `resources.Copy` File Paths

`assets/img/cover/TLS_ Securing Your Website Data.webp` contains spaces.
`urlize` preserves `%20` from `$cover.RelPermalink`. Passing this name directly
to `resources.Copy` writes literal `%20`. HTTP decodes `%20` to spaces, so
lookup fails despite matching raw URL and disk strings.

For `index.imagessitemap.xml`, `postcover.html`, social metadata
(`opengraph.html`/`twitter_cards.html`/`site_schema.html`) and `relatedcontent.html`,
build the URLized derivative name, then pass `((urls.Parse $filename).Path)`
to `resources.Copy`. Verify both decoded destination file and unchanged
percent-encoded sitemap/HTML source URL. Never replace `%20` in `<image:loc>`
or rename the original to pass an audit.

No current cover source contains a literal percent. Require a separate
collision-safe naming policy and test before adding one. In an isolated Hugo
0.163.3 fixture, `A B.webp` and `A%20B.webp` shared one `.RelPermalink`.
`A%B.webp` failed before copying.

## Front-Matter `lastmod` Is Ignored While `enableGitInfo` Is On (Found 2026-09-20)

Adding `lastmod:` leaves `.Lastmod` unchanged. Hugo resolves `lastmod` in order.

```toml
[frontmatter]
  lastmod = [':git', 'lastmod', 'modified', 'date', 'publishdate', 'pubdate', 'published']
```

`:git` wins because `config/_default/config.toml` and every
`config/language/<lang>/config.toml` set `enableGitInfo = true`.
Check live precedence.

```bash
npx hugo config | grep -A6 -i frontmatter
```

Readers and crawlers see the file's last commit date regardless of front matter
`lastmod`. Even after uncommitted edits, `dateModified` reports the previous commit.
Keep `.clinerules/14`'s `fetch-depth: 0` fix.

Decide policy before reordering. `lastmod = ['lastmod', ':git', ...]` gives front
matter priority, affecting `sitemap.xml` `<lastmod>` and every `dateModified`
schema value across all 17 languages. Only filters based on modification dates inherit the change.
The current news sitemap uses `.Date` for both the 48-hour window and
publication timestamp.

Verify the rendered value.

```bash
grep -o 'dateModified[^,]*' public/articles/<slug>/index.html | head -1
```

## The "Modified:" Indicator Only Renders on Guides, Not Articles (Found 2026-09-20)

`themes/soshellofriend/layouts/_default/single.html` gates `lastmod.html` twice.

```gotemplate
{{ if eq .Type $contentTypeName }}
  {{ if $.Site.Params.LastModDisplay }}
    {{ partialCached "lastmod.html" . .Page ... }}
```

Both configs set `contentTypeName` to `"guides"`, so `$contentTypeName` excludes
`.Type == "articles"`. One built tree confirmed these counts.

| Page kind | `.Type` | `post-moddate` spans rendered |
|---|---|---|
| Guide | `guides` | 1 |
| Article | `articles` | 0 |
| Homepage article cards | (calls the partial directly) | 1 per card |

Articles show only publication dates. Guides and homepage cards add
`(Modified: YYYY-MM-DD)`. The locale label exists (`lastModDisplay` in
`config/_default/config.toml`, e.g. `"Modifié :"`). Treat article display as
a product decision. Changing `contentTypeName` or removing the `.Type` guard
adds spans to roughly every article.
