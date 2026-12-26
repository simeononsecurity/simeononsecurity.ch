# Ad Creative CTA Guidelines

This rule documents the call-to-action (CTA) and creative direction standards used
in the `tools/generate_ad_images.py` ad generation pipeline. Apply these principles
any time you add a new brand, write ad copy for an existing brand, or update the
`AD_SYSTEM_PROMPT` in the generator.

Use [sos-ad-creative](../.agents/skills/sos-ad-creative/SKILL.md) when preparing
CTA copy, brand artwork, or size variants.
Use [rule 27](27-web-quality-and-lighthouse.md) when a shared ad change
affects loading, layout stability, or browser audit findings.
Use [ad partials](../.agents/skills/sos-ad-partials/SKILL.md) for placement
wiring, referral matching, draft previews, and rendered verification.

## CTA Best Practices

Every ad generated for this site follows these rules:

- **Action-oriented verbs.** CTA button or text must open with a verb: "Shop Now",
  "Get Yours", "Save Today". Never a noun or passive phrase.
- **Value proposition front-and-center.** The discount percentage or dollar amount
  must be one of the first readable elements. Do not bury it below the fold or
  in small type.
- **Urgency.** Include a time anchor ("Today", "Limited Time") to create a reason
  to act. Keep it honest — do not invent deadlines that do not exist.
- **Code visibility.** The discount code (`SIMEONONSECURITY`) must be a focal
  element of the ad. Display it as a coupon badge or pill. It is not an afterthought.
- **High contrast.** CTA text must stand out sharply against the background. Yellow
  (`#fbbf24`) on dark navy (`#111827`) is the house standard. Never low-contrast
  gray-on-gray or light-on-light.
- **Scannable in under two seconds.** One clear offer, one CTA, one code. No
  competing calls to action in the same ad unit.
- **Brand name always visible.** The brand name must appear as a readable element,
  not hidden in a logo alone.
- **Consumer benefit, not product feature.** The copy must state what the buyer
  gains (privacy protection, surveillance awareness, tactical readiness) rather than
  listing product attributes. Name the problem it solves.
- **Single focused offer.** When a viewer does not feel an urgent need, presenting
  multiple similar options causes them to take no action. One ad, one offer.
- **Two-option pattern (primary + low-commitment alternative).** If an ad or page
  needs a secondary path, disguise the second action as a softer alternative, not
  a competing offer. Example: "Shop Now" as the primary CTA and "Learn More" as
  the secondary link. The primary must be more visually prominent.
- **Social proof when available.** Short copy like "Trusted by 2,000+ security
  professionals" reinforces that the viewer is not alone in purchasing. Place below
  the primary CTA, not above it.
- **Curiosity hook for audience building.** Ads targeting cold audiences can use a
  question or incomplete statement to drive clicks from people who are not yet ready
  to buy. This trades short-term conversion for long-term audience growth.

## Public Advertising Examples and Templates

Keep the fictional examples for `content/advertise/index.en.md` in
`assets/img/ads/examples/` and the editable SVGs in `static/downloads/advertise/`.
Use the Markdown image hook for the previews. The `figure` shortcode enforces a
100 px minimum image height, which does not preserve the banner proportions.
Check each example and SVG canvas against its listed size and verify the
full-size and template URLs in the rendered page.

## HTML Ad Partial Standards

Every brand ad partial (lazy, eager, eager-floating) must follow this structure:

- Discount code displayed with `color: #93c5fd` (light blue) on dark background.
- CTA text displayed with `color: #fbbf24` (yellow) as a `<strong>` element.
- Background for the CTA strip: `#111827` (near-black).
- Link uses `rel="noopener nofollow sponsored"` on all sponsor links.
- `title` attribute on the `<a>` tag names the brand, the product category, and
  the discount code.
- Lazy variants: `fetchpriority="low" loading="lazy"`.
- Eager variants: `fetchpriority="high" loading="eager"`.
- Floating variants: `position: fixed; bottom: 20px; left: 20px; z-index: 9999`.
  Hidden on viewports below 900px via `@media (min-width: 900px)`.

## Sentinel-Crop Pipeline

The image generation pipeline uses a sentinel-colour technique to handle extreme
aspect ratios (such as the 728×90 leaderboard banner):

1. The prompt instructs the image model to fill all canvas area outside the ad
   content band with solid bright-magenta `#FF00FF`.
2. After generation, PIL scans every pixel, finds the bounding box of all
   non-magenta pixels, and crops to that box.
3. The cropped image is resized to the exact target pixel dimensions.
4. Output is saved as WebP quality 85.

The sentinel colour `#FF00FF` must never appear in actual brand artwork or copy.

## Brand Colour Enforcement (Critical)

The image model may hallucinate off-brand colours — most commonly **pink, rose,
coral, fuchsia, or warm purple** — especially when the sentinel colour `#FF00FF`
is present in the prompt. To prevent this:

- The `AD_SYSTEM_PROMPT` must include an explicit banned-colour block naming pink
  and all warm-red/purple tones as forbidden.
- The `build_user_brief` function must repeat the ban as a `BANNED COLOURS` line
  directly in the user message, after the sentinel rule.
- If a generated image contains visible pink or off-brand colour, delete it and
  regenerate with `--brand <slug> --force`. Do not commit a pink ad.
- After regeneration, visually inspect the output before committing.

## Brand Color Palette (STS Collective product lines)

All three STS Collective product-line brands (RayHunter, FlockYou, Eye Spy) share
the STS Collective palette:

| Role    | Hex       | Usage                            |
|---------|-----------|----------------------------------|
| Primary | `#1a1a2e` | Ad content band background       |
| Accent  | `#f5a623` | Product highlights, borders      |
| CTA     | `#fbbf24` | `<strong>` CTA text in partials  |
| Code    | `#93c5fd` | Discount code text in partials   |
| Strip   | `#111827` | CTA strip background in partials |

No other colour is permitted in STS Collective brand ads. Pink, rose, coral,
salmon, warm red, and warm purple are all banned.

## Adding a New Brand

When adding a new brand to `tools/generate_ad_images.py`:

1. Add an entry to the `BRANDS` list with keys: `slug`, `name`, `url`, `tagline`,
   `product_descriptor`, `audience`, `colors`, `discount`, `ads`.
2. `product_descriptor` must name what the brand sells in four to six words. It
   appears as a subtitle in the generated ad so viewers know immediately what the
   brand offers.
3. Create three HTML partials in `layouts/partials/ads/<parent-folder>/`:
   - `<slug>-lazy.html` — `fetchpriority="low" loading="lazy"`
   - `<slug>-eager.html` — `fetchpriority="high" loading="eager"`
   - `<slug>-eager-floating.html` — fixed position, 255×212 image, hidden below 900px
4. Add the lazy partial path to the `$ads` slice in
   `layouts/partials/ads/random-lazy.html`, and add the matching eager/floating
   partial paths to the `$ads` slices in `layouts/partials/ads/random-eager.html`
   and `layouts/partials/ads/random-eager-floating.html`.
5. Run the generator to produce the WebP images:
   `.venv/bin/python tools/generate_ad_images.py --brand <slug>`
6. Visually inspect every generated image before committing. If any image contains
   pink or off-brand colour, run `--brand <slug> --force` to regenerate it.
7. Add matching prefetch blocks to
   `themes/soshellofriend/layouts/partials/preload-images.html` (see
   "Preloading Ad Images" below). Skipping this step does not break the ad
   itself, but it means the browser has to discover and fetch the ad image cold
   instead of having it prefetched during `<head>` parsing.
8. Commit the generated images in `assets/img/ads/<slug>/` alongside the partials.

## Preloading Ad Images

The production layout overrides the theme's ad prefetch partial. Keep
`layouts/partials/preload-images.html` free of global ad image hints. Check the
rendered page for the selected ad asset and its intended loading attributes.
Apply the matching-derivative checks below only where the theme prefetch runs.

`themes/soshellofriend/layouts/partials/preload-images.html` emits
`<link rel="prefetch">` tags for every ad brand's image variants so the browser
starts fetching them before the ad partial itself renders further down the page.
Every brand actually used in the `random-lazy.html` / `random-eager.html` /
`random-eager-floating.html` rotation pools should have a corresponding block
here (Presearch, OrangeWebsite, Pawnsapp, Earnapp, Amazon Audible,
Traffmonetizer, StartMail, Bitdefender, STS Collective, RayHunter, FlockYou,
Eye Spy, and Signal and Steel, as of 2026-09).

**The `resources.Get` path and every `.Resize` call's dimension/format string
must be copy-pasted byte-for-byte from the ad partial into the preload block.**
Hugo's resource cache keys a resized image by its exact `.Resize` argument
string, so `"468x60 webp q90"` and `"468x60 webp q80"` are two different cache
entries even though they look almost identical. If the preload block uses a
different resize string than the ad partial, the `<link rel="prefetch">`
warms a resource the ad never actually requests, and the real ad image is
still fetched cold. Verify alignment after adding a new preload block by
building locally and confirming the prefetched filename
(`<stem>_<width>x<height>.webp`) appears both in the `<link rel="prefetch">`
tag and in the ad partial's own rendered `<picture>`/`<img>` markup on the
same built page.

When a brand has more than one distinct ad partial (STS Collective's
`stscollective`, `rayhunter`, `flockyou`, and `eyespy` are four separate
partials sharing one `img/ads/stscollective/` and three sibling `img/ads/`
directories; Signal and Steel has a square/mpu partial and a separate
728x90-only banner partial), give each partial its own preload block. Do not
assume one block covers a whole brand family just because the CTA styling is
shared.

## Referral Ads with Official Brand Assets

Lead with the product benefit relevant to the page. Give each service one CTA.
Keep the visitor's referral reward and eligibility in supporting text. Use the
sponsored link attributes and the site's disclosure mechanism without placing
commission subtext in the artwork. Omit a coupon badge when the link carries the
referral. Use a logo only when the referral terms permit the specific asset.

Keep referral copy and the destination in the brand's lazy, eager, and floating
partials under `layouts/partials/ads/`. Store the final WebP creatives in
`assets/img/ads/<brand>/` at 300×250, 468×60, 728×90, and 255×212. Serve the
in-page sizes in a responsive `<picture>` and include the benefit, offer, and CTA
in the image alt text. The 255×212 floating slot appears from 900px.
The selectors in `layouts/partials/ads/random-*.html` share the keyword matcher.
A named brand or service in the title takes priority over incidental body
keywords. DigitalOcean prioritizes cloud and VPS topics in titles over body
keywords. Broader body matches preserve existing product targeting. SoFi uses
banking or financial-security title keywords. DigitalOcean agent hosting uses
OpenClaw, Hermes Agent, and headless or persistent AI agent titles. Venice uses
private AI chat and uncensored model topics. General English rotation includes
DigitalOcean VPS, NextDNS, the Proton bundle, and Venice alongside existing ads.
UptimeRobot uses the keyword matcher for service monitoring, downtime alerts,
and public status page topics.

Check Proton plan links by selecting each service on the live referral page and
opening the resulting URL in a fresh session. The `pr.tn` shortener drops plan
parameters. Preserve the referral ID in the canonical service URL. Register both
forms in the link hook, affiliate disclosure, and button, centerbutton, and
figure shortcodes. Check each referral campaign in the three rendered placements
and show size previews before committing.

For inactive drafts, keep the brand partials and WebPs in the same directories.
Use the official product URL for preview until an approved tracking link is
available. Leave the drafts out of rotation, keyword selectors, and preloads.
Render the partials in an isolated review build and check that the normal site
build publishes none of the draft creatives.
