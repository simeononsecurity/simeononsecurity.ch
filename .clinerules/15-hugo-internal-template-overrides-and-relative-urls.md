# Hugo Internal Template Overrides and relativeURLs Pitfalls

Two Hugo bugs fixed in 2026-09 produced wrong runtime output without build
warnings or errors. Use
[sos-hugo-layout-changes](../.agents/skills/sos-hugo-layout-changes/SKILL.md)
to trace or edit overrides, [sos-hugo-validation](../.agents/skills/sos-hugo-validation/SKILL.md)
for rendered URLs or templates and
[sos-release-validation](../.agents/skills/sos-release-validation/SKILL.md)
for deployed output or workflow triggers.

## Bug 1: `{{ template "_internal/X.html" . }}` Does Not Override Hugo's Built-In X.html

Hugo v0.163.3 silently selects embedded partials over same-named files in
`layouts/_internal/` for `template "_internal/...."`. Calls such as
`{{ template "_internal/opengraph.html" . }}` in
`themes/soshellofriend/layouts/partials/head.html` bypassed
`layouts/_internal/opengraph.html`, `layouts/_internal/twitter_cards.html` and
`layouts/_internal/google_news.html`.

- **Symptom.** The rendered `<head>` showed only the built-in Open Graph set
  (`og:url`, `og:title`, `og:description`, `og:locale`, `og:type`, `og:image`).
  Production missed all ~250 custom lines from `opengraph.html`, including
  `<meta name="robots">` on every page, googlebot, HandheldFriendly, keywords,
  canonical-adjacent tags, schema.org itemprops, pagination link rels and wot-verification.
- **Diagnose.** Build with `--panicOnWarning`. Even on a clean build, grep for
  `<meta name=robots` in minified output and check quoted attributes in
  unminified HTML. If both lack the tag but later, separate calls still emit
  `extended_head.html`'s `theme-color`/`canonical`, check the suspect
  `template "_internal/..."` call for a collision.
- **Check each name.** Compare every `_internal/` name with
  https://gohugo.io/templates/embedded/ before changing calls. Collisions include
  `opengraph.html`, `twitter_cards.html`, `google_news.html`, `disqus.html` and
  `google_analytics.html`. Isolated tests confirmed noncolliding
  `microsoft_clarity.html`, `utterances.html`, `schema.html` and `pagination.html`
  work with `{{ template "_internal/customname.html" . }}`.
- **Fix collisions.** Move files to `layouts/partials/<name>.html` or
  `layouts/_partials/<name>.html`. Replace `{{ template "_internal/<name>.html" . }}`
  with `{{ partial "<name>.html" . }}` per Hugo docs. A minimal project confirmed
  both outcomes.

```
# layouts/_internal/opengraph.html + {{ template "_internal/opengraph.html" . }}
-> renders Hugo's own built-in Open Graph tags, project file is ignored entirely.

# layouts/partials/opengraph.html + {{ partial "opengraph.html" . }}
-> renders the project's custom content correctly.
```

## Bug 2: `relativeURLs = true` Rewrites Absolute href/src Into Depth-Relative Paths

`config/_default/config.toml` and `config/language/en/config.toml` both set
`relativeURLs = true` before the fix. HTML post-processing rewrites literal
root-relative `href`/`src` values in `<a href>`, `<script src>` and `<link href>`
according to page depth. For example, `/js/x.js` becomes `./js/x.js` at root,
`../js/x.js` one level down and `../../js/x.js` two levels down. An isolated
Hugo project confirmed the rewrite.

```
baseURL = "https://example.org/"
relativeURLs = true
# source template: <script src="/js/test.js">
# rendered at site root:        <script src="./js/test.js">
# rendered one level deep:      <script src="../js/test.js">
```

`relativeURLs` leaves Go helpers `.Permalink`, `.RelPermalink`, `absURL`, `relURL`,
`absLangURL` and `relLangURL` unchanged. Only the rendered HTML pass rewrites values.

- **Symptom.** Cloudflare logged thousands of progressively deeper 404s such as
  `/tags/.net-framework-4.0/writeups/guides/practice-tests/recommendhome/checklists/js/sw-prefetch.js`.
- **Cause.** `extended_head.html`/`prepend_head.html` hardcode
  `<script defer src="/js/sw-prefetch.js">`. With `relativeURLs=true`, Hugo
  computes `./js/sw-prefetch.js` for root-level `404.html`. Netlify serves custom
  `404.html` at any deep request URL (SPA-style 404 handling). Clients resolve
  against the requested URL instead of `/404.html`, adding path segments on retries.
- **Fix.** Keep `relativeURLs = false` in `config/_default/config.toml` and
  `config/language/en/config.toml`. The former English `true` override
  superseded `_default`. Isolated tests confirm `canonifyURLs`
  safely stays `true` alongside `relativeURLs = false`, yielding absolute
  `https://example.org/js/x.js`. `.RelPermalink`/`relURL` stay root-relative
  (e.g. `/sub/`) regardless of either setting.
- **Verify.** Grep built HTML for `sw-prefetch` on home, a section list and a
  deeply nested article. Expect the same fully qualified URL at every depth.

## General Lesson: Config-Level Settings That Silently Corrupt Output With No Build Signal

A 100% clean `--panicOnWarning` build misses both bugs. For missing meta tags,
wrong URLs or 404 patterns in logs, compare rendered output with template intent.

1. Reproduce the exact symptom in a fresh local build with production `--config`.
2. Grep rendered HTML for expected content.
3. If expected output is absent, check settings and template invocation before
   blaming template logic.
4. Confirm the mechanism in a minimal Hugo project under `/tmp` before repo edits.

## Current `bump.md` Policy (User Directive, 2026-09-19)

Use `bump.md` only when at least two conditions hold. Record which two in
the commit or review notes before editing `bump.md`.

1. A critical functionality fix affects every site variant.
2. A content update affects every language.
3. The change requires updating every language version.

With fewer than two, leave `bump.md` unchanged. Commit minor UI or front-end
source edits without `bump.md`. Let GitHub Actions schedule normal language
builds and deployments. Never touch `bump.md` solely to force unrelated
language builds after ordinary content, rule or interface changes.

## Pushing a Content Fix to `master` Does Not Guarantee It Deploys (Confirmed 2026-09)

Inspect live workflows. Consolidation replaced 19 independent language workflows.

| Workflow | Positive push filters and effect |
|---|---|
| Matrix `.github/workflows/branch_build_hugo.yml` | Covers 16 non-English languages. Changes under `layouts/**`, `themes/**`, `assets/**`, `static/**`, `data/**` or `config/_default/**` make the detect job rebuild all 16. |
| `EN_alt` | Includes `layouts/**` and `themes/**`. |
| Legacy `EN` | Only `bump.md`. |
| `EN_github` | Includes `index.en.md` and `bump.md`. Check the branch filter `[$default-branch]` separately. |

A shared layout-only commit triggers the matrix and EN_alt, skipping legacy EN.
When the two-condition `bump.md` policy applies, updating `bump.md` also triggers
legacy EN and other bump-filtered outputs.

Local merges trigger no workflows or deployment. Pushing to `master` requires
separate authorization. Triggered builds might force-push generated `website-*` branches.

Verify the Actions run list after every deployment-sensitive push. Filters
match changed paths. `**/index.en.md` matches files named `index.en.md`
across directories. Other edits under `content/` need a matching filter. Apparent matches sometimes reflect unrelated queued pushes.
`Branch Build Hugo - es` and `- zh` appeared alongside a docs-only `.clinerules`
commit outside their filters, likely catching up while other languages never ran.

## Ad Placement Bug Fixed Alongside This (2026-09)

`layouts/partials/ads/random-eager.html` and `random-eager-floating.html` used
`{{ if and (not .IsHome) (.IsPage) }}`. `.IsPage` returns `true` only for
`kind = page` (single content) and `false` for `kind = section` lists.
Without dedicated `section.html`/`taxonomy.html`/`term.html` templates, all section,
tag and taxonomy lists call both partials through `_default/list.html`.

The `.IsPage` guard hid eager banners and floating ads from `/articles/`,
`/writeups/`, every `/tags/<x>/` and all other lists. Only the footer's
`random-lazy.html` showed ads. Match `random-lazy.html` with
`{{ if not .IsHome }}` in both eager partials.

## Invalid JSON-LD in `extended_footer.html` (Fixed 2026-09) and the Raw-HTML-in-Markdown Minifier Flake

Neither failure originated in the reporting page's content.

### Finding 1: trailing comma made `OnlineBusiness` schema invalid on every page

`themes/soshellofriend/layouts/partials/extended_footer.html` ended its
`OnlineBusiness` JSON-LD block with a trailing comma.

```json
"url": "https://simeononsecurity.com",
  }
```

JavaScript allows trailing commas. Strict JSON rejects them. Every page shipped
invalid `application/ld+json` without build warnings, so Google Rich Results and
schema validators discarded `OnlineBusiness`. Remove the comma. Never disable
`--minify` or the JSON minifier to mask the error.

### Finding 2: raw HTML in markdown is the minifier flake trigger

After the comma fix, `npx hugo --minify -D --config config/language/en/config.toml`
still failed intermittently on the same page.

```
failed to process "/sibling-sites/index.html": "...:8281:36": expected comma character
or an array or object ending on line 8281 and column 36
```

1. **Frequency.** Identical retries passed. On the content then present,
   2 of 9 minified builds failed (about 22 percent). `Total in ... ms` before
   failure placed the error after complete rendering, during post-processing.
2. **Control.** The unminified page rendered fully with valid JSON-LD in every
   block. Only minification introduced corruption.
3. **Misleading dump.** Hugo saves input to `$TMPDIR/hugo-transform-error<N>`.
   The reported line 8281 had context labeled `16:` and the dump showed a
   truncated `</s` closing tag. Verify independently.
4. **Unique input.** Only `content/sibling-sites/index.en.md` under `content/`
   included raw HTML, a literal `<script type="application/ld+json">` block
   and `<u>`. All other pages used templates and shortcodes.
5. **Positions.** One failure hit the raw `<script>` closing tag, the other
   the immediately following MailerLite `<style type="text/css">` block.
6. **Ads excluded.** All 43 files in `layouts/partials/ads/` had balanced
   `div`, `span`, `a` and `style` tags and no `<script>`.

Never author raw HTML in Markdown. Follow rule 09 ("Use shortcodes instead of
raw HTML to avoid this requirement"). Put page schema in a template or shortcode.
Replace `<u>` with a `> **Warning:**` blockquote callout. Removing both constructs
brought sibling-sites in line with other pages.

### Diagnosing a minifier failure on a page you just added

1. Retry once. A passing retry indicates an intermittent trigger. The error
   names the output under minification, which might differ from the bad token's origin.
2. Compare with `hugo -D --config config/language/<lang>/config.toml` without
   `--minify`. A clean render isolates minification from content and template logic.
3. Run `grep -rn '<[a-z]' content/<section>/<slug>/index.en.md`. Remove suspect raw tags.
4. Parse every JSON-LD block with the type check below. Match both quoted and
   unquoted `type` attributes in minified output.
5. Check whether the element comes from `layouts/partials/ads/`, the only
   nondeterministic build content. `random-lazy.html`, `random-eager.html` and
   `random-eager-floating.html` pick randomly per page and build. Run
   `grep -rn '<script' layouts/partials/ads/`. In 2026-09, ads included inline
   `<style>` only, no `<script>`, ruling out JS or JSON minifier errors from ads.
6. Derive expected JSON-LD types and count from page type and active emitters,
   including figures, video and other page-specific markup. Follow
   [rule 22](22-seo-metadata-and-structured-markup.md) for the full check.

## Emitting JSON-LD From a Template Requires `jsonify` Plus `safeJS`

Keep page-specific structured data in templates, outside Markdown bodies.
For the author `Person` profile, `layouts/partials/extended_head.html` calls
`layouts/partials/schema/author_person.html` behind
`{{ if and .IsPage (eq .Section "authors") }}`.

Build new objects with `dict` and `slice`. Go's JSON encoder escapes strings
and prevents manual quote and trailing-comma errors. Keep default HTML escaping.

`{{ $person | jsonify }}` alone double-encodes JSON. Hugo's `html/template`
treats `<script>` content as JavaScript and escapes `jsonify` output as a JS
string literal.

```
<script type="application/ld+json">"{\"@context\":\"https://schema.org\", ...}"</script>
```

Apply `safeJS` only to encoded JSON so JSON-LD receives the serialized object.

```gotemplate
<script type="application/ld+json">{{ $person | jsonify | safeJS }}</script>
```

Parse and type-check every rendered block, including hand-written
`site_schema.html` markup. A double-encoded outer string parses successfully
as a Python `str`.

```python
import re, json
html = open('/tmp/build/<page>/index.html', encoding='utf-8').read()
for i, b in enumerate(re.findall(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>', html, re.S)):
    obj = json.loads(b)
    nodes = obj if isinstance(obj, list) else [obj]
    if not nodes or not all(isinstance(node, dict) for node in nodes):
        raise ValueError(f'Block {i}: expected a JSON object or array of objects')
    print(i, 'PARSED', [node.get('@type') for node in nodes])
```

Match each emitted `@id` to cross-page references. `site_schema.html` points
`Organization.founder` at `$baseURL + authors/simeononsecurity/#person`.
Publish a profile `Person` with this exact `@id` to resolve both nodes to one entity.

## HTMLParser Checks Need Empty-Attribute Handling

Python's `HTMLParser` returns `None` for valueless minified attributes, including
empty `href`. Normalize with `(attrs.get('href') or '').startswith('#')`.
`attrs.get('href', '').startswith('#')` fails for an existing key with value
`None`. Rerun the corrected output audit before diagnosing an article rendering defect.

## Targeted Content Builds Need Real Bundle Copies

Copy the page bundle into the temporary content directory for isolated renders.
Hugo 0.163.3 skipped a directory symlink and succeeded without the article.
Refresh the copy after media generation or source edits. Confirm expected article
HTML exists before checking embeds, metadata or images.

## Check Localized Prose When Heading Anchors Match

Some English and translated bundles use bold lead-ins. Check all expected headings.
If a release sample lacks a distinct localized heading, compare a substantial
opening-prose prefix from the exact locale Markdown against English first.
Verify the prefix in a rendered `articleBody` paragraph. Exclude titles,
tables of contents and template callouts.

For fragment checks, omit `a.h-anchor[aria-hidden="true"]` permalink markers
when matching rendered heading text to source. Compare the actual heading `id`
with the decoded fragment in the referring link.
