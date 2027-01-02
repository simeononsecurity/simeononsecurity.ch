# Hugo Shortcodes and Partials Reference

Use shortcodes from `layouts/shortcodes/` in content. Never write raw HTML.
This inventory also covers key template partials in `layouts/partials/`.
See `04-article-front-matter-and-media.md` for `figure` and `youtube` details.

- [Hugo layout changes](../.agents/skills/sos-hugo-layout-changes/SKILL.md) traces active templates and verifies shared partial and layout changes.
- [sos-hugo-output-review](../.agents/skills/sos-hugo-output-review/SKILL.md) covers independent rendered review of an assigned revision.

## Hugo Architecture Quick Reference

Hugo generates static pages. Map every URL to a `content/` file or directory.

- **Bundles.** `index.md` creates a single-page leaf bundle. Hugo skips other
  Markdown files there. `_index.md` adds content to the generated directory list.
- **Lookup.** Type and location determine templates. For `content/blog/post.md`,
  Hugo tries `layouts/blog/single.html` before `layouts/_default/single.html`.
- **Overrides.** Project `layouts/` overrides the theme. Copy theme partials to
  `layouts/partials/` and edit the copies. Never modify theme files directly.
- **Publishing.** Remove `draft: true` from production front matter. Hugo silently
  skips drafts. Raw Markdown HTML requires `markup.goldmark.renderer.unsafe = true`
  in site config. Use shortcodes instead.
- **Japanese and Chinese.** If bold text ends in punctuation such as `）` before
  a word, follow closing `**` with a space or sentence punctuation. Check
  rendered text for `<strong>` and literal asterisks.

### Section pagination and article list schema

Hugo caches the first `.Paginator` or `.Paginate` call for each list page.
Use `.Paginator` for sections and apply the configured `contentTypeName` filter
on the homepage. A guide-only filter in sections empties `/articles/` and
`/writeups/`. The listing template passes the same pages it renders to
`schema/article-list.html`. Page one of the homepage passes the curated cards
from `data/article_index.yml`. Verify card links, list membership, and the next
page in the `config/language/en/config_alt.toml` build for
`simeononsecurity.com`. Follow [rule 22](22-seo-metadata-and-structured-markup.md)
for markup and [rule 27](27-web-quality-and-lighthouse.md) for browser audits.

## Hugo Content File Conventions for This Site

- Store all content in `content/`. Use `content/articles/<slug>/index.en.md`
  for articles and `content/guides/<slug>/index.en.md` for guides.
- Place images beside `index.en.md`. Reference bundle-relative bare filenames
  in `{{< figure >}}`.
- Set `toc: true` above 1,500 words. Hugo builds the TOC from `##` and `###`.
- Put `<!--more-->` after the first two to three sentences to set list summaries.
- Remove `draft: true` before publishing. Hugo silently skips drafts.
- Update `lastmod:` on article revisions for “Last updated”.
- `layout:` selects a template. Quiz pages use `layout: "<exam>_quiz"` for
  quiz section templates. Omit `layout` on ordinary articles and guides.

## Shortcodes Available to Content Authors

Invoke `layouts/shortcodes/` in Markdown with `{{< shortcode-name param="value" >}}`
or `{{< shortcode-name >}}inner content{{< /shortcode-name >}}`.
`{{< >}}` passes inner content as raw HTML. Use `{{% %}}` to parse inner
Markdown before passing content to the template. Default to `{{< >}}`.

### Preserve older section links with `section-alias`

Place `{{< section-alias "previous-id" "another-old-id" >}}` on its own line
immediately above the current section serving the same reader task. Pass the
exact historical IDs, including localized spelling. The shortcode adds scroll
targets without adding headings or table-of-contents entries. Compare the old
and new renders and check that each preserved ID appears exactly once.

For a standalone navigation link formatted as a heading, keep the link as
a paragraph and preserve its old ID with `section-alias`. The translation
structure check ignores this shortcode because readers see no extra text.
Use rendered HTML to check the alias and the link destination.

### `figure` — Images with schema and smart link handling

**Required:** `src`, `alt`

```
{{< figure src="filename.webp" alt="Descriptive alt text" >}}
{{< figure src="filename.webp" alt="Alt text" caption="Caption text" >}}
{{< figure src="filename.webp" alt="Alt text" link="https://amzn.to/XXXXX" >}}
```

- `src` accepts a bundle-relative filename or unchanged full `https://` URL.
  Never write raw `<img>` tags in content.
- `alt` requires descriptive text for accessibility and SEO.
- `caption` supports Markdown below the image. `title` adds an `<h4>` in figcaption.
- `attr` / `attrlink` show attribution text and link. Pair third-party metadata
  `credit` with `attr` and `attrlink` for visible credit. Credited figures omit
  default site creator, copyright and license claims.
- `link` wraps the image in an anchor with automatic `rel`. Image `contentUrl`
  uses resolved `src` independently of optional click-through `link`.
  - Known affiliates (Amazon, `amzn.to`, etc.) use `rel="nofollow noopener external sponsored"`.
  - Other external links use `rel="noopener external"`.
  - Internal simeononsecurity.com links use `rel="follow me"`.
- `class` styles `<figure>`. `width` and `height` pass through to `<img>`.
- Use `loading="eager"` only above the fold. Defaults are native
  `loading="lazy"` and `fetchpriority="low"`.

**Sources.** Prefer descriptive `.webp` names (`cluster-overview.webp` over
`image1.png`). Aim for 900–1200 px wide diagrams, 1400–1800 px screenshots and
1600–2000 px hero/cover images.

**Responsive output.** The shortcode emits `ImageObject` JSON-LD. Local bundle
WebP/JPEG/PNG figures receive WebP `srcset` (320/480/800/1280/1600 px, no
upscaling), article-column `sizes` and intrinsic dimensions unless supplied.
Keep real `src` and `ImageObject.contentUrl` for search and no-JS fallback.
Keep remote images, SVGs and animations at original URLs without resizing.
Infer dimensions only for processable rasters. Hugo 0.163.3 SVG page resources
lack `.Width`/`.Height`, as a certification badge SVG revealed during a
shared-template build.

**Translated bundles.** Resolve local resources with `.Page.Resources.GetMatch`.
Use each `.RelPermalink` for both `img src` and `ImageObject.contentUrl`.
Hugo emits inherited shared resources under the default language. Appending
filenames to `.Page.Permalink` creates missing locale-prefixed paths. Preserve
remote and root-relative `src` paths. After shortcode edits verify translated
output and the emitted resource path.

### `youtube` — Embedded YouTube video with schema

**Required:** `id`

```
{{< youtube id="USjZcfj8yxE" >}}
{{< youtube id="6XqYB1J1vQY" playlistid="PLBQ_gEkQNRZLSWCk7Z0PnwGVBhiKRBugw" >}}
```

Always pass `id` by name (`id=`), never by position. Optional parameters
include `playlistid` for playlist playback, `autoplay` set to `"true"` for
autoplay and `title`, `description`, `class` for metadata and styling.
The privacy-friendly `lite-youtube` component accompanies `VideoObject`
and `LearningResource` JSON-LD. Check the privacy defaults below.

### `button` — Call-to-action link button

```
{{< button href="https://example.com" description="Optional description" >}}
  Button text
{{< /button >}}

{{< button relref="/articles/my-post/" >}}
  Internal link button
{{< /button >}}
```

- `href` opens external URLs in a new tab. As with `figure`, known affiliates
  automatically get `rel="nofollow noopener external sponsored"`, other external
  links `rel="noopener external"`.
- `relref` resolves internal paths via Hugo's `relref` and sets `rel="follow"`.
- Optional `description` appears below the button. Optional `class` adds a CSS class.
- Buttons emit `WebPage` schema with `name` and `url`.

### `centerbutton` — Horizontally centered call-to-action button

Use for standalone centered CTAs. This wraps identical `button` output in `<center>`.

```
{{< centerbutton href="https://amzn.to/XXXXX" >}}
  Buy on Amazon
{{< /centerbutton >}}
```

### `gist` — Embed a GitHub Gist

```
{{< gist username gist-id >}}
{{< gist username gist-id "specific-file.py" >}}
```

Positional parameters: `username`, `gist-id`, optional filename.

### `highlight` — Syntax-highlighted code with options

```
{{< highlight python "linenos=table,hl_lines=2 3,linenostart=1" >}}
def hello():
    print("Hello")
{{< /highlight >}}
```

Use fenced code blocks (` ```python`) in most cases. Reserve `highlight` for when you need
line numbers (`linenos=table`) or line highlighting (`hl_lines=`).

### `readfile` — Include a file's raw content

```
{{< readfile "/static/scripts/example.sh" >}}
```

Pass one positional project-root-relative path. Embed shared scripts or
configuration from `static/` as raw HTML.

### Review-only interactive article embeds

Keep the prototype beside the article in its leaf bundle. Read the file via
`readFile` in a dedicated shortcode. Embed in a sandboxed `data:` iframe.
Keep `draft: true` during unpublished review. Never link to local `file:` URLs.

Hugo minification sometimes converts base64 data URLs to percent-encoded HTML.
Decode iframe payloads from both unminified and minified output. Confirm
controls, data and executable script survive.

### `ref` / `relref` — Resolve internal page URLs

```
[Link text]({{< ref "/articles/my-post/" >}})
[Link text]({{< relref "/guides/setup/" >}})
```

Use only for build-time target checks. `ref` returns an absolute URL and
`relref` a current-page-relative URL. Normally use root-relative Markdown
(`[text](/path/to/page/)`).

### `twitter` / `twitter_simple` — Embed a tweet

```
{{< twitter user="simeononsec" id="1234567890" >}}
{{< twitter_simple user="simeononsec" id="1234567890" >}}
```

`twitter_simple` omits the extra JS and renders a lighter embed.

### `instagram` / `instagram_simple` — Embed an Instagram post

```
{{< instagram shortcode >}}
{{< instagram_simple shortcode >}}
```

### `vimeo` / `vimeo_simple` — Embed a Vimeo video

```
{{< vimeo 146022717 >}}
{{< vimeo_simple 146022717 >}}
```

### `param` — Output a site or page parameter

```
{{< param "author" >}}
```

Outputs the value of a named front matter or site parameter.

### `jobsdate` — Output authored dates for job listings

```
{{< jobsdate >}}
```

Set `job_posted` to the original posting date and `job_reviewed` to the latest
confirmed review date in the jobs page front matter, as quoted ISO dates. Do not
use the site build date to renew listings. Keep `datePosted` in
`content/jobs/pageschema.html` consistent with the original date. Publish an
expiration date only when a real deadline exists. Verify both listings' visible
dates, JSON-LD, and the role fragment links in rendered HTML.

### `inarticle-dark` — In-article ad slot (currently disabled)

```
{{< inarticle-dark >}}
```

The commented-out partial renders nothing. Layouts place ads automatically.
Never add this shortcode to new articles.

### AMP shortcodes — AMP-compatible embeds

Use only in AMP variants.

- `{{< amp-adsense >}}` embeds AdSense.
- `{{< amp-gif src="..." >}}` embeds a GIF.
- `{{< amp-iframe src="..." >}}` embeds an iframe.
- `{{< amp-image src="..." >}}` embeds an image.
- `{{< amp-video src="..." >}}` embeds a video.

### `__h_simple_assets` — Internal theme helper (do not use)

Never call this theme utility from content.

## YouTube Privacy Defaults and Explicit Embeds

Use [sos-third-party-integrations](../.agents/skills/sos-third-party-integrations/SKILL.md)
when checking requests on page load or player activation.

`config/_default/privacy.toml` sets `[privacy.youtube] disable = true`. Ordinary
YouTube shortcodes therefore render no player. For an explicitly requested embed,
opt in per shortcode. Leave global privacy unchanged.

```text
{{< youtube id="VIDEO_ID" enable="true" title="Actual video title" uploadDate="VERIFIED_ISO_DATE" >}}
```

- **Scope.** `enable="true"` overrides global disable for one instance.
  Respect `privacyEnhanced` and its privacy-enhanced host when configured.
  Disabled instances emit neither loader nor player. Keep a watch link in
  the article. The no-JavaScript fallback also uses the normal watch URL.
- **Loading.** Players load on click. `autoload="true"` opts into
  intersection-triggered iframe loading. In lite-youtube 1.5.0, presence alone
  enables `nocookie` and `autoload`. Omit false attributes because
  `nocookie="false"` and `autoload="false"` still enable them.
  Without `yieldToMain`, the loader falls back to direct loading.
- **Metadata.** Interpolate `title` into `videotitle`. Never emit literal
  `$title`. Use verified video metadata for optional `uploadDate`. Omit unknown
  dates. Never substitute article publication dates.
- **Verify.** With global disable, build and test an enabled instance and an
  ordinary shortcode. Require `<lite-youtube videoid=...>` for the requested
  video. A bare ID or loader URL proves nothing about playback. Check rendered
  title, privacy attribute, absence of automatic loading and VideoObject date
  accuracy.

## Notable Partials (for layout authors, not content authors)

Call `layouts/partials/` only from templates, never from content Markdown.

### Ad partials (`layouts/partials/ads/`)

- `random-lazy.html` — randomly selects a lazy-loading ad from the registered ad pool.
  This is the primary ad injection point in article layouts.
- `random-eager.html` — eager-loading variant for above-the-fold ad slots.
- `random-eager-floating.html` — fixed-position floating ad. The theme displays the
  shared slot from 1540 px wide and 480 px high.
- `render-campaign.html` — eligibility and creative renderer for selectors and
  direct shortcodes. The campaign catalog and localized copy live in `data/`.
- `ads/stscollective/` — product-line ad partials: `stscollective`, `rayhunter`,
  `flockyou`, `eyespy`. Each has `-lazy`, `-eager`, and `-eager-floating` variants.
- `ads/signalandsteel/` — Signal & Steel brand ad partials including banner variants.

Use [sos-ad-partials](../.agents/skills/sos-ad-partials/SKILL.md) when changing
slot markup, topic targeting, or approved rotation entries. Follow
[rule 07](07-ad-cta-guidelines.md) for all affected variants.

### Schema partials (`layouts/partials/schema/`)

- `article-list.html` — emits an `ItemList` of the displayed article links.

### Other partials

| Partial | What it does |
|---------|-------------|
| `site_schema.html` | Emits site-wide `Organization` and `WebSite` JSON-LD schema |
| `quiz_jsonld.html` | Emits `FAQPage` JSON-LD with keyed answers for general practice-test pages |
| `breadcrumbs.html` | Renders breadcrumb nav and emits `BreadcrumbList` JSON-LD |
| `share-buttons.html` | Social share buttons (Twitter/X, LinkedIn, etc.) |
| `authorblock.html` | Author bio block rendered at the bottom of articles |
| `relatedcontent.html` | "Related articles" section based on Hugo's related-content engine |
| `referredarticles.html` | Curated "you may also like" links |
| `disclosurefooter.html` | FTC affiliate disclosure footer |
| `donatebutton.html` | Donate / support button |
| `editbuttons.html` | "Edit on GitHub" and "Report an issue" buttons |
| `comments.html` | Comment section integration |
| `course-cta.html` | Shows one free course CTA when English article tags uniquely match a course's curated `course_keywords` |
| `extended_head.html` | Additional `<head>` tags injected per-page |
| `prepend_head.html` | Tags inserted at the very top of `<head>` |
| `google_tag_manager.html` | GTM snippet |
| `googleadsload.html` | Google AdSense script loader |
| `amazonadsload.html` | Amazon Associates script loader |
| `instantpage.html` | instant.page prefetch library |
| `load_service_worker.html` | Service worker registration |
| `yieldToMain.html` | `scheduler.postTask` / `setTimeout` yield helper for INP |
| `console-log.html` | Injects a console.log Easter egg |
| `mailerlite.html` | Mailing list signup form |
| `cybersentinelsclub.html` | Cyber Sentinels Club promo block |
| `blocks/image.html` | Reusable image block used inside other partials |

In `authorblock.html`, limit the bio with `strings.Substr . 0 500` inside
`with .Params.description`. Hugo's `first 500` on a string slices bytes and can
split a multibyte character. Verify the result by decoding rendered Japanese
article HTML as strict UTF-8 and checking the author bio against its source.

### Author profile links and article share buttons

`authorblock.html` and `share-buttons.html` share the `.social-action` styles
in `themes/soshellofriend/assets/style-base.css`. Render each glyph through
`social-icon.html` using a symbol ID from `static/img/social-icons.svg`.
Keep the sprite attribution and provide an accessible name on icon-only links.
Use the author page's permalink for the bio card's `rel="author"` link.
Check both article share rows and the author links in light and dark themes.
Verify keyboard focus, 44 px targets, wrapping at 320 px, and the same-origin
sprite URL on an English and a translated article.

### Curated free-course CTAs

- **Configure.** Set `course_landing: true` and curated `course_keywords` on
  every English course landing page. Use specific keywords at least four
  characters long. Include likely future article terms from lessons and
  outcomes even without current tags. Avoid generic SEO phrases.
- **Match.** `course-cta.html` compares keywords to English article tags by
  case-insensitive substring. Show one free-course CTA after the body for
  exactly one matching course. Suppress for zero or multiple matches.
- **Place and test.** Copy the theme template into the project override
  `layouts/_default/single.html` before editing. Add the partial immediately
  after `.Content`. Never change the theme copy. Check single-match, nonmatching
  and multi-course articles plus a course landing page in built output.

### Bandwidth and responsive image delivery

**Covers.** `layouts/partials/postcover.html` overrides the older theme
`postcover.html`. Use actual processed `.Width` for `srcset` descriptors.
Requested widths overstate many covers narrower than 1920 px.

- Match `sizes` to CSS caps, 240px from 384px viewport width, 480px from
  780px and 731px from 2560px. Below 384px use `calc(85vw - 34px)` (85% of
  viewport width after the 40px article gutter). After CSS changes, remeasure
  slots and update `sizes`, including high-DPR mobile.
- Use one responsive head preload for the eager, high-priority single-page
  cover. Share `srcset`, `sizes` and media condition through
  `postcover-assets.html`. Match the article cover asset across preload and
  picture. Related cards emit separate cover sources.
- HTML-escape the candidate list for `imagesrcset`, then mark the whole
  attribute with `safeHTMLAttr`. Direct interpolation treats the list as one
  URL and percent-encodes spaces before width descriptors.

**Figures.** Fix `<figure>` at `min(80vw, 640px)` within the container and
`<img>` at 80% of the box to preserve rendered widths across candidates.
Set `sizes` to 64vw below the 900px article-column breakpoint and 512px
on wider screens. Cap at original local raster width to avoid stretching
a 320px source to desktop width. Never change `sizes` alone. Otherwise
`display: table` follows the selected image's intrinsic width. Smaller hints
shrink rendered images and overstate slot width. Scroll lazy figures into view.
Check requests and `currentSrc`. Fallback `src` does not prove original download.

**Priority.** The root `image-preloads` block hints only at layout-declared
early images. Avoid global theme ad and cover hints. Use native lazy loading
for home and list covers, article figures and floating ads.

- Inline `assets/js/image-loading.js` after image markup to set priority before
  Chromium starts native lazy requests where possible. Measure the viewport
  and test candidate visibility at sampled points inside each visible rectangle.
  Leave approaching images to native lazy loading.
- Match cover preload to `currentSrc` and verify one shared request. Check actual
  priority for initially visible lazy requests, scrolling and hidden floating ads.

**Carousel.** In `layouts/section/carousel.html`, use 480/731px WebP thumbnails
of existing covers for 300px tiles. Match `srcset`/`sizes` across initial HTML
and intersection-loaded batches.

- Override the theme's 80% cap in inline `.carousel-item img` CSS with
  `max-width: 100%`. Keep click-to-expand and update `sizes` to the expanded
  slot. Cap at `100vw - 20px` on narrow screens to prevent horizontal scroll.
- Retain original cover URLs for build-time deduplication and SEO metadata.
  Exclude from automatic tile `srcset` and deferred JSON.
- Use `jsonify | safeJS`. Plain `jsonify` double-encodes JSON inside
  `<script type="application/json">`, so `JSON.parse` returns a string and
  silently disables lazy batches. Assert the parsed rendered payload is an
  array. Check local browser `currentSrc` on mobile and high-DPR viewports.
  Scroll to verify new batches appear.

**Article overflow.** Apply these rules in `layouts/partials/extended_head.html`.

- Scope `overflow-wrap: anywhere` to inline code inside `.post-content`, excluding
  `pre code`. Long comma-separated commands then wrap while blocks scroll
  independently.
- Allow long translated headings to break inside the column. A German H1
  anchor widened a 320px viewport to 433px. Compare
  `document.documentElement.scrollWidth` with `innerWidth` on narrow articles
  after changes.
- Below 500px, override the theme's later 320px grid minimum only for related
  cards to fit the padded article column at 320px. Never hide page overflow.

## Narrow Article Tables and Table of Contents

- **Tables.** At 320px the career article column spans 280px. Fixed-layout
  cells sometimes paint beyond tables and widen the page. Preserve independent
  horizontal table scrolling in `themes/soshellofriend/assets/style-append.css`.
  Never clip `.post-content` or hide page overflow.
- **Related cards.** `layouts/partials/extended_head.html` already fixes the old
  320px track on current `master`. Avoid duplicate overrides.
- **TOC.** German `Fortgeschrittene/Spezialisierte…` also overflows. Cap mobile
  `#TableOfContents a` alone to parent width. Wrap long words without changing
  link text or target.
- **Verify.** The stylesheet loads in the head and near the footer, where the
  later copy sometimes beats head-injected probes. Run
  `tools/mobile_article_overflow_probe.js` on rendered EN and DE career
  articles at 320px. The page must fit while wide tables and EN `pre` scroll
  independently.

## Homepage (`layouts/_default/index.html`) Search Was Missing Its Runtime (Fixed 2026-09)

**Failure.** Hugo `kind = home` in
`themes/soshellofriend/layouts/_default/index.html` had a search `<form>`,
`<input id="search-query">` and schema.org `SearchAction`. Without the runtime
for `static/js/search.js`, submit performed a full-page GET to `/search?q=...`.
The dedicated `layouts/section/search.html` had in-place search.

**Repair.** Immediately after the homepage `.search-form` div, copy the exact
missing results, template and library `<script>` block from
`layouts/section/search.html`. Include `#search-results`,
`#search-pagination`, `.search-loading`, `#search-result-template` and
`<script>` tags for Fuse.js, Mark.js and `search.js`. Keep the `<form>` GET
as no-JS fallback. With JavaScript, `search.js` intercepts input events and
calls `event.preventDefault()` on submit. Hugo `kind = home` uses only
`_default/index.html`, never `list.html` or `single.html`. The fix leaves
`/search` and section/list pages unchanged.

**Test the widget.** Reuse the `search.js` test on any embedding template.

- Build locally. Install `jsdom` with `npm install jsdom fuse.js@6.6.2`
  in a scratch `/tmp` directory. Load the built homepage HTML and inject
  the pinned Fuse.js.
- Mock `fetch("/index.json")` with built `/index.json`. Run `eval()` on
  unmodified `static/js/search.js`. Dispatch a real `input` on `#search-query`.
- Check `#search-results` for actual result markup on a known content match,
  empty state for nonsense and pagination links for a broad query.

**Mobile layout.**

- Later-loaded `themes/soshellofriend/assets/style-append.css` gives
  `#search-query` a 300px minimum and 20px horizontal margins. With button
  and box padding, the centered form overflows 320–384px viewports. Preserve
  margins and full-width widget. Set shrinkable 100% width on `.search-form form`
  and override the minimum with more specific `.search-form #search-query`.
- The nowrap flex footer also overflows. Let `.footer__copyright` wrap below
  600px without hiding logo or links. Long German titles push `.posts` to
  min-content width. Wrap only mobile `.posts .post-title a` at 683px and below.
- Run `tools/homepage_mobile_overflow_probe.js` on rendered EN and DE
  homepages at 320px and 375px. Check desktop search and footer interactions.
  Never mask failures with page-level `overflow-x: hidden`.

## robots.txt Disallow Directives Do Not Inherit Across `User-agent:` Groups

The static file and Hugo template contain different policies. For example,
`static/robots.txt` repeats `Disallow: /quiz-dicts/` in several groups, and
`layouts/_default/robots.txt` omits it. Check the emitted file for the affected
origin before changing either source.

Under [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html#section-2.2.1), a
named crawler uses its matching groups and combines rules if multiple groups
match. The wildcard group supplies the fallback for an unmatched crawler token.
For an approved site-wide exclusion, keep the path in each affected named group
and the wildcard group. Use
[sos-crawler-policy](../.agents/skills/sos-crawler-policy/SKILL.md) to verify the
emitted behavior for named and unmatched tokens.

## `/carousel/` Noindexed and Hardened (Fixed 2026-09)

**Indexing.** `content/carousel/_index.en.md` via `layouts/section/carousel.html`
aggregates every cover without unique text. This thin, duplicate page invites
image scraping and needs no search crawling. Despite `sitemap_ignore: true`,
missing `robotsdisallow: true` left `layouts/partials/opengraph.html` emitting
`<meta name="robots" content="index, follow...">`. The fix added
`robotsdisallow: true` using existing `opengraph.html` support from the
`content/admin` honeypot pattern. Both robots sources include
`Disallow: /carousel/`. Check emitted group coverage as above.

**Failed tiles.** Server-rendered `<img>` tags and `IntersectionObserver`
batches in `carousel.html` lacked `onerror`. Blocked or broken images (bot
noise, stale Cloudflare cache, dead files) left permanent broken icons.
Remove failed tiles in both paths.

- Initial `<img>` uses `onerror="this.closest('.carousel-item').remove()"`.
- JavaScript batches use `img.onerror = function () { wrapper.remove(); }`.

**Removed duplicate.** `layouts/section/image-carousel.html` predated
`carousel.html` lazy batches and click-to-expand and lacked these fixes.
No `content/` file selected `layout: "image-carousel"`. Before deletion,
`grep -rn "image-carousel\|image_carousel" content/ layouts/ static/_redirects`
confirmed no references.

## Donate/Sponsor Button CSS Had a Stale Duplicate in `style-base.css` (Fixed 2026-09)

**Historical overlap.** Every page loaded the fixed “Support SimeonOnSecurity”
CTA from `layouts/partials/donatebutton.html` via `extended_footer.html`.
At widths >= 901px, the button overlapped visible floating ads
(`stscollective`, `eyespy`, `rayhunter`, `flockyou`, `signalandsteel`,
`audible`, `bitdefender`, `presearch`, etc.). All shared
`position: fixed; bottom: 20px; left: 20px; z-index: 9999`.
Hover replaced brand pink with flat gray (`var(--background-secondary)`).

**Cascade diagnosis.** The first inline `<style>` edit appeared ineffective.
`themes/soshellofriend/assets/style-base.css` blocked rendering on every page
via `prepended_head.html`. Stale `.sponsor-button` / `.sponsor-button a`
rules kept the gray hover and old position in built HTML.
`.sponsor-button a` (specificity 0,1,1) beat `.sponsor-button-link` (0,1,0)
regardless of load order. When a partial's `<style>` edit appears missing,
grep all `themes/soshellofriend/assets/*.css` for the same class first.
The fix removed the duplicate from `style-base.css` and left a comment
pointing to the partial as sole source.

**Historical fixes.** See the next section for current fixed-position thresholds.

- At `min-width: 901px`, floating ads then switched from `display:none` to
  visible. Moving `.sponsor-button` to `bottom: 296px` stacked the CTAs vertically.
- Added `max-width` to contain localized `support_button_text` (up to ~48
  English characters) on narrow screens, a `:focus-visible` outline and the
  theme's first `prefers-reduced-motion` guard.
- Removed `@media (max-width: 767px) { .sponsor-button a::after { margin: auto; } }`.
  No `::after` pseudo-element existed.

## Article end and footer layout

Keep the closing `related-image` wrapper after all image branches in
`layouts/partials/relatedcontent.html`. An extra closing `div` in a fallback
branch lets the browser close the article early. In the rendered DOM, confirm
both share rows, comments and tags stay under `article.post`, and the footer
banner and site footer stay under `.container`. Exercise a related card with a
cover and one using the default banner.

Center the lazy sponsor banner in `.footer-ad`. Keep the `.floating-ad-slot`
and donation CTA fixed only at widths of at least 1540px and heights of at least
480px, where they clear the article and footer. At smaller sizes the donation
CTA sits in the page flow and the footer banner carries the sponsor placement.
Keep the two media queries in sync.

Keep the local `resources/_gen/` cache when troubleshooting CSS or templates.
Hugo reuses those files on later builds. For a cold-cache check, build in a fresh
checkout and verify the rendered asset URLs resolve in the output.

## Practice quiz frame

Keep section template overrides limited to `define` blocks, template comments,
and whitespace at the top level. A stray character before `define "main"` makes
Hugo render the file without the base template. Confirm each minified practice
route contains its full document and starts the intended question bank.

Use `practice-quiz-styles.html` with a single `main.utility-frame.practice-quiz`
wrapping the whole quiz. Keep the question controls inside `#quiz-container`.
Answer rows pair a radio with its text in one label. After the explanation or
score state, clear the answers' inline `display` override when showing another
question so the shared grid applies again. Register the Continue handler only
once. Verify radio labels, feedback, and advancement at a narrow viewport.

## Sibling Sites: Subdomain Tools and the English-Only Footer "Tools" Group (Added 2026-09)

The hub and English footer list seven standalone tools on dedicated
`simeononsecurity.com` subdomains, up from six in the original inventory. Each sibling site has its own application,
dataset and build pipeline. Browser-only utilities on the main domain are
separate. The table also includes repository-only research.

| Subdomain | Project | What it does | Data source | Freshness |
|---|---|---|---|---|
| `heliummap.simeononsecurity.com` | `track-helium-mobile-wifi` | Maps Helium Mobile and Helium Free WiFi hotspots | WiGLE.net + Helium Blockchain Exporter API | Upstream repo archived 2025-04-29, so the map is a dated snapshot |
| `offloadsearch.simeononsecurity.com` | `location-search-tool` | Rates one address for carrier offload | FCC Broadband Map, Nominatim, Google Maps / Foursquare / Yelp | Static page, client-side |
| `openroamingmap.simeononsecurity.com` | `track-openroaming-passpoint` | Maps Hotspot 2.0, Passpoint, and OpenRoaming APs | WiGLE.net | Daily rebuild, yearly reset with archives |
| `flockfinder.simeononsecurity.com` | `flock-finder` | Maps suspected Flock Safety ALPR cameras by WiFi OUI fingerprint | WiGLE.net + public OUI research | Daily at 06:00 UTC, 730-day retention |
| `eyespy.simeononsecurity.com` | `eye-spy` | Web flasher and dashboard for ESP32 passive surveillance detection firmware | None (device telemetry only) | Firmware releases, M5Stack Atom Lite |
| `flockyouesp32.simeononsecurity.com` | `flock-you-esp32` | Web flasher and dashboard for WiFi promiscuous-mode Flock Safety camera detection | None (device telemetry only) | Fork of `colonelpanichacks/flock-you`, ESP32 DevKit and M5 boards |
| `atsresumeimprover.simeononsecurity.com` | `ats-resume-improver` | ATS resume scoring, keyword gap analysis, cover letter generation | None (browser-local, optional user-supplied AI key) | React + Vite + TypeScript + Docker |
| (no subdomain, repository only) | `track-carrier-openroaming-support` | Tracks OpenRoaming support per carrier PLMNID with NAPTR and SRV lookups | mcc-mnc.com PLMNID list | Weekly GitHub Actions run, results committed to the README |

- **Flock Finder.** Always say “suspected” and recommend on-site confirmation.
  An OUI match indicates a known Flock Safety MAC prefix only. Prefixes
  overlap, change owners or suffer spoofing. Cameras wake only for uploads,
  so WiGLE observations arrive sporadically.
- **Helium Map.** Only this sibling has an archived upstream. Cite the archive
  date. Never claim live daily updates.
- **Camera detection.** Distinguish both firmware projects. Eye Spy's subdomain
  hosts its flasher and dashboard. `eye-spy` targets M5Stack Atom Lite
  (ESP32-PICO-D4), with more sensors and one RGB score LED.
  `flock-you-esp32` forks `colonelpanichacks/flock-you` for any ESP32 with
  4MB flash, five WiFi and BLE techniques, Flask GPS wardriving dashboard
  and $5 to $12 builds.
- **Research.** `track-carrier-openroaming-support` publishes carrier and
  realm lookup tables weekly via GitHub Actions to the README. Its About
  panel links `simeononsecurity.com` without a subdomain. List under
  `## Related Research Projects` on `/sibling-sites/`. Never include in
  footer Tools, which requires a subdomain.

### The `/sibling-sites/` Hub Page

`content/sibling-sites/index.en.md` indexes all seven tools. Keep only
`index.en.md` for English. Never add translated `index.<lang>.md` files.

- Give each tool a `##` section ending with a `{{< centerbutton >}}` CTA.
- Include the two-column `## Sibling Sites at a Glance` table,
  `## What Counts as a Sibling Site` comparing browser-only `/tools/` utilities,
  `## Why They Live on Subdomains` and `## Next Steps`.
- The original `## ItemList` JSON-LD block used raw HTML. Keep the removed
  script out of Markdown. Put page schema in a template or shortcode per
  [rule 15](15-hugo-internal-template-overrides-and-relative-urls.md).
- Cover and inline generation used
  `tools/generate_cover_images.py --content-dir all --slug sibling-sites --force --include-inline-images`.

### The Footer "Tools" Group Is Language-Gated

Use [sos-site-localization](../.agents/skills/sos-site-localization/SKILL.md)
when checking a footer change on English and translated routes.

`themes/soshellofriend/layouts/partials/footer.html` carries a fourth nav group, `Tools`,
between `<nav class="footer__nav">` and the `Company` group. It links `/sibling-sites/`
plus all seven tool subdomains. Wrap the entire group in this condition.

```gotemplate
{{ if or (eq .Site.Language.Lang "en") (eq .Site.Language.Lang "EN") }}
```

Never render this English-only group on translated subdomains. Footer
`partialCached` keys by `.Site.Language.Lang`. For new siblings, update the
tool content page (if applicable), footer group and `/sibling-sites/`.

- `{{ ("sibling-sites/" | absURL) }}` uses the language baseURL.
  `config/language/en/config.toml` sets `baseurl = "https://simeononsecurity.ch"`.
  Like other footer `absURL` links, the English hub uses `.ch`. Tools stay
  on `.com`. Match the social row with
  `target="_blank" rel="noopener external"` on external tool links.
- `{{< button >}}` and `{{< centerbutton >}}` derive `title` from
  `$.Page.Title`, ignoring button text. All hub CTAs share the page title
  tooltip by existing design. Change the shortcode for per-button titles.
