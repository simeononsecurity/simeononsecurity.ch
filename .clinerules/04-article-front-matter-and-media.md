# Article Front Matter, Images, Ads, and Shortcodes

This rule documents the conventions for standard articles (`content/articles/<slug>/index.en.md`)
and guides (`content/guides/<slug>/index.en.md`). Articles and guides share an identical schema.
Use existing articles like `tailscale-vs-headscale-comparison-guide` and `docker-vs-vms` as the
canonical reference. The prose style in `03-content-writing-style.md` still applies to article
bodies.

Use [sos-write-article](../.agents/skills/sos-write-article/SKILL.md) for article
and guide bundles, [sos-content-media](../.agents/skills/sos-content-media/SKILL.md)
when scoping cover and inline assets, and
[sos-link-previews](../.agents/skills/sos-link-previews/SKILL.md) when verifying
the image and image description a shared URL exposes.

Use [sos-article-updater](../.agents/skills/sos-article-updater/SKILL.md) for
published-article freshness and [sos-opsec-review](../.agents/skills/sos-opsec-review/SKILL.md)
for sensitive details in front matter, rendered output, and media.
Use [sos-freshness-review](../.agents/skills/sos-freshness-review/SKILL.md)
for an independent, report-only check of versions, dates, instructions, or prices.

## Front Matter

Front matter is always **YAML**, delimited by `---` ... `---`. Never use TOML (`+++`). Keys:

- `title` — quoted string. This value supplies the article's visible H1 and HTML page title.
  Make it unique, specific, and accurate to the finished article. Include a year or a claim of
  complete coverage only when the content supports it.
- `date` — original publish date, format `YYYY-MM-DD` only (no time, no timezone).
- `lastmod` — last-updated date, same `YYYY-MM-DD` format. Add or bump this whenever you revise an
  existing article.
  Follow [rule 22](22-seo-metadata-and-structured-markup.md) for UTC timestamps in rendered metadata.
- `toc` — boolean, almost always `true`.
- `draft` — boolean, effectively always `false`.
- `description` — a unique, concise meta description naming the topic and what the finished page
  covers. Put the complete main point within 120 characters. The site truncates
  Open Graph and X descriptions at 120 characters and the search description at 155.
  Do not promise advice, results, or coverage missing from the article.
- `genre` — array of broad topic categories. Optional (some older articles omit it). Include it on
  new content.
- `tags` — array of specific terms relevant to the article. Do not add search variants solely
  to repeat phrases for ranking.
- `cover` — path to the cover image, usually `/img/cover/<slug>.webp` (PNG and other names also
  exist on older posts).
- `coverAlt` — descriptive alt text for the cover image.
- `coverCaption` — short caption, frequently left empty (`""`).
- `coverCredit` / `coverCreditURL` — optional source credit and source-page URL for
  third-party covers. The project `postcover.html` override emits this credit and
  omits the default site creator, copyright, and licensing claims for credited images.

Hugo generates publish paths from taxonomy values, including `tags` and `genre`.
Use `C Sharp` in those fields in every locale. Hugo preserves `#` in the output
path and Netlify rejects the deploy. Use `C#` where appropriate in titles and
article text. After correcting an invalid taxonomy path, rebuild with the CI
locale config and run `bash tools/check_netlify_paths.sh <publish-directory>`.
The check reads literal output paths for `#`, `?`, and `%`. Rendered links
still use URL escapes for ordinary non-ASCII paths.

Do **not** add `author` or `authors` keys. Authorship is handled by the single author profile at
`content/authors/simeononsecurity/`, so article front matter carries no author field.

Representative block:

```yaml
---
title: "Topic vs Alternative: Complete 2026 Comparison Guide"
date: 2026-05-24
lastmod: 2026-05-24
toc: true
draft: false
description: "Comprehensive 2026 comparison of X and Y covering features, performance, security, and use cases."
genre: ["Network Security", "Self-Hosted", "Open Source"]
tags: ["x vs y", "x alternative", "y setup", "comparison", "self-hosted"]
cover: "/img/cover/<slug>.webp"
coverAlt: "An illustration showing ... on a dark background."
coverCaption: ""
---
```

## Embedding Images in the Body

Do not use raw markdown `![alt](url)` or `<img>` tags for body images. Use the site's custom
**`{{< figure >}}`** shortcode, which adds lazy loading, `ImageObject` schema, and automatic
affiliate/external `rel` handling.

```text
{{< figure src="wifi-security.webp" alt="A screenshot of the recommended WiFi security configuration" >}}
{{< figure src="T568A.jpg" alt="T568A Wiring Standard" caption="T568A Wiring Standard - showmecables.com" link="https://www.showmecables.com/blog/post/rj45-pinout" >}}
{{< figure src="t740.jpg" alt="HP t740 Thin Client" link="https://amzn.to/3Td6xJE" >}}
```

`figure` parameters:

- `src` — **required**. A bare filename (such as `wifi-security.webp`) resolves to a file sitting
  next to the page's `index.en.md`. A full `http(s)://` URL is used as-is.
- `alt` — **required**. Always provide descriptive alt text.
- `caption` — optional visible caption rendered under the image (supports markdown).
- `link` — optional wrap-the-image link. The shortcode auto-detects the `rel`: known affiliate
  domains (Amazon, `amzn.to`, and the others in the shortcode list) get
  `rel="nofollow noopener external sponsored"`, generic external links get `noopener external`,
  and internal `simeononsecurity.com` links are followed.
- Other optional params: `title`, `class`, `width`, `height`, `target`, `attr`, `attrlink`.
- `credit` — optional source credit for third-party images. Use alongside visible
  `attr` and `attrlink` attribution. It sets structured image credit and omits the
  default site creator, copyright, and licensing claims. `attrlink` supplies the
  structured source URL. Attribution does not establish a reuse license.

Prefer locally stored `.webp` images placed in the page's own folder, referenced by bare filename.

## Embedding YouTube Videos

Use the **`{{< youtube >}}`** shortcode with the named `id=` parameter form exclusively. Never use
the bare positional form (`{{< youtube VIDEO_ID >}}`).

```text
{{< youtube id="USjZcfj8yxE" >}}
```

- `id` — **required**, the YouTube video ID.
- `playlistid` — optional, to play within a playlist:
  `{{< youtube id="6XqYB1J1vQY" playlistid="PLBQ_gEkQNRZLSWCk7Z0PnwGVBhiKRBugw" >}}`
- Optional `autoplay="true"`, `class`, `title`, `description`.
- `enable="true"` explicitly renders this embed when the global YouTube privacy
  setting disables embeds. Leave the global setting unchanged.
- `uploadDate` accepts a verified video publication timestamp. Omit it if unknown.
- Players load on click by default. `autoload="true"` enables automatic iframe
  loading when the component enters the viewport.
- After adding an embed, inspect rendered HTML for the `lite-youtube` element, the
  requested video ID, and `VideoObject` metadata. A valid source shortcode may still
  produce no player when the global privacy setting blocks embeds, so add
  `enable="true"` per instance when the article requests playback.

The shortcode uses the privacy-friendly `lite-youtube` web component and emits `VideoObject` /
`LearningResource` schema, so a single video tag handles SEO and performance for you.

## Advertisements

**Do not hand-place ad code in article bodies.** Site-wide ads (display banners and the rotating OrangeWebsite house ads) are injected automatically by layout partials, not by content authors.

The only in-body ad shortcode is `{{< inarticle-dark >}}`, and its partial is currently commented
out, so it renders nothing. Do not add it to new articles. Leave ad placement to the layouts.

## Other Available Shortcodes

These shortcodes exist in `layouts/shortcodes/` and may be used when relevant:

- `{{< button >}}` and `{{< centerbutton >}}` — call-to-action buttons.
- `{{< gist >}}` — embed a GitHub gist.
- `{{< highlight >}}` — syntax-highlighted code blocks (fenced code blocks are also fine).
- `{{< ref >}}` and `{{< relref >}}` — resolve internal links to other pages.
- `{{< twitter >}}` / `{{< twitter_simple >}}`, `{{< instagram >}}` / `{{< instagram_simple >}}`,
  `{{< vimeo >}}` / `{{< vimeo_simple >}}` — social and video embeds.
- `{{< readfile >}}`, `{{< param >}}`, `{{< jobsdate >}}`, and the `amp-*` family for AMP pages.

Stick to the established shortcodes above instead of writing raw HTML in content.

## Anonymized Infrastructure Articles

When the user asks to anonymize a deployment, check the complete page bundle before delivery. Audit the title, description, tags, captions, alt text, link labels and URLs, figure text baked into raster images, and downloadable assets. Replace incidental host roles and vendor names with accurate generic terms. Re-render edited artwork, inspect every image, and search the final source and rendered page for the removed terms. Keep measured results and uncertainty about unverified routes explicit.
