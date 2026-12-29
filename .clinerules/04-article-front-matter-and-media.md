# Article Front Matter, Images, Ads, and Shortcodes

Use one schema for standard articles (`content/articles/<slug>/index.en.md`) and
guides (`content/guides/<slug>/index.en.md`). Follow `tailscale-vs-headscale-comparison-guide`
and `docker-vs-vms` as canonical examples. Apply `03-content-writing-style.md` to body text.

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

Always delimit YAML with `---` ... `---`. Never use TOML (`+++`).
Omit `author` and `authors`. The single profile at `content/authors/simeononsecurity/` supplies authorship.

| Field | Convention |
|---|---|
| `title` | Quote a unique, specific, accurate string for visible H1 and HTML title. Include years or completeness claims only when supported. |
| `date` | Original publication date, `YYYY-MM-DD` only. Omit time and timezone. |
| `lastmod` | Add or update on every revision. Use the last revision date, `YYYY-MM-DD`. Follow [rule 22](22-seo-metadata-and-structured-markup.md) for UTC in rendered metadata. |
| `toc` | Boolean, almost always `true`. |
| `draft` | Boolean, effectively always `false`. |
| `description` | Write concise, unique metadata naming topic and coverage. Fit the full main point within 120 characters. The site truncates Open Graph and X at 120 characters and search at 155. Promise only advice, results and coverage the page delivers. |
| `genre` | Broad category array. Optional on older posts. Include on new content. |
| `tags` | Specific relevant term array. Omit variants added solely for ranking. |
| `cover` | Image path, usually `/img/cover/<slug>.webp`. Older posts also use PNG and other names. |
| `coverAlt` | Descriptive cover alt text. |
| `coverCaption` | Short caption, often empty (`""`). |
| `coverCredit` / `coverCreditURL` | Optional third-party credit and source-page URL. For credited images, the `postcover.html` override emits credit and omits default site creator, copyright and license claims. |

Hugo builds publish paths from taxonomies. Use `C Sharp` in `tags`, `genre` and other
taxonomies across locales. Hugo retains literal `#`, causing Netlify deployment rejection.
Use `C#` in titles and prose where appropriate.

After fixing invalid taxonomy paths, rebuild with the CI locale config. Run
`bash tools/check_netlify_paths.sh <publish-directory>` to check literal output paths
for `#`, `?` and `%`. Rendered links still URL-escape ordinary non-ASCII paths.

Example front matter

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

Use `{{< figure >}}` for lazy loading, `ImageObject` schema and automatic affiliate/external
`rel` handling. Never use raw Markdown `![alt](url)` or `<img>` tags for body images.

```text
{{< figure src="wifi-security.webp" alt="A screenshot of the recommended WiFi security configuration" >}}
{{< figure src="T568A.jpg" alt="T568A Wiring Standard" caption="T568A Wiring Standard - showmecables.com" link="https://www.showmecables.com/blog/post/rj45-pinout" >}}
{{< figure src="t740.jpg" alt="HP t740 Thin Client" link="https://amzn.to/3Td6xJE" >}}
```

Required `figure` parameters

- `src`. Prefer local `.webp` files beside `index.en.md`. Reference by bare filename, e.g.
  `wifi-security.webp`. Full `http(s)://` URLs pass through unchanged.
- `alt`. Describe the image.

Optional parameters

- `caption` displays Markdown below the image.
- `link` wraps the image. The shortcode sets `rel` automatically. Listed affiliates
  (Amazon, `amzn.to` and others) get `rel="nofollow noopener external sponsored"`.
  Other external links get `noopener external`. Internal `simeononsecurity.com` links remain followed.
- `title`, `class`, `width`, `height`, `target`, `attr`, `attrlink`.
- Pair third-party `credit` with visible `attr` and `attrlink` attribution. Structured credit
  replaces default site creator, copyright and license claims. `attrlink` supplies the
  structured source URL. Attribution alone grants no reuse rights.

## Embedding YouTube Videos

Use `{{< youtube >}}` with named `id=` only. Never use positional `{{< youtube VIDEO_ID >}}`.

```text
{{< youtube id="USjZcfj8yxE" >}}
```

- Supply the required YouTube video `id`.
- Optionally add `playlistid` for playlist playback.
  `{{< youtube id="6XqYB1J1vQY" playlistid="PLBQ_gEkQNRZLSWCk7Z0PnwGVBhiKRBugw" >}}`
- Optional `autoplay="true"`, `class`, `title`, `description`.
- `enable="true"` overrides a global privacy block for this instance only.
  Leave global settings unchanged.
- Supply `uploadDate` only for verified publication timestamps. Omit unknown dates.
- Default players load on click. Set `autoload="true"` to load the iframe on viewport entry.

The privacy-friendly `lite-youtube` component supports performance and the shortcode
emits `VideoObject` / `LearningResource` schema for SEO. Verify rendered HTML contains
`lite-youtube`, the requested ID and `VideoObject` metadata. Global privacy settings
sometimes suppress valid embeds. When blocked, add `enable="true"` per requested player.

## Advertisements

Never hand-place ads in article bodies. Layout partials inject display banners and
rotating OrangeWebsite house ads. The only in-body shortcode, `{{< inarticle-dark >}}`,
renders nothing because its partial is commented out. Omit from new articles.

## Other Available Shortcodes

Use these `layouts/shortcodes/` options where relevant. Use established shortcodes in place of raw HTML.

- `{{< button >}}` and `{{< centerbutton >}}` create call-to-action buttons.
- `{{< gist >}}` embeds a GitHub gist.
- `{{< highlight >}}` highlights code syntax. Fenced code blocks also work.
- `{{< ref >}}` and `{{< relref >}}` resolve internal links to other pages.
- `{{< twitter >}}` / `{{< twitter_simple >}}`, `{{< instagram >}}` / `{{< instagram_simple >}}`,
  `{{< vimeo >}}` / `{{< vimeo_simple >}}` provide social and video embeds.
- `{{< readfile >}}`, `{{< param >}}`, `{{< jobsdate >}}`, and the `amp-*` family for AMP pages.

## Anonymized Infrastructure Articles

When asked to anonymize a deployment, check the entire bundle before delivery.

- Audit title, description, tags, captions, alt text, link labels and URLs,
  text embedded in raster images and downloadable assets.
- Replace incidental host roles and vendor names with accurate generic terms.
  Keep measurements and uncertainty about unverified routes explicit.
- Re-render edited artwork, inspect every image and search final source and
  rendered page for removed terms.
