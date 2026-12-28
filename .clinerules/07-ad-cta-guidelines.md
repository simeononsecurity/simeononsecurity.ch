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

## Reader intent and CTA fit

Start with the task the reader came to complete. Read the host page and match
one verified product benefit to the reader's next step. For general rotation,
choose a benefit relevant to the site's security and IT audience.

Use the approved destination to choose the verb and object. A product collection
supports “Browse RayHunter Devices.” A store homepage supports “Browse Field
Gear” when the catalogue spans multiple product lines. Keep claims within the
guide's evidence and the offer's terms. Review the benefit, CTA, and image
alternative in the smallest slot and in each applicable locale. Follow the
[ad creative workflow](../.agents/skills/sos-ad-creative/SKILL.md#match-the-cta-to-the-reader)
to record the evidence.

For bandwidth-sharing ads, say the reader shares unused internet bandwidth.
Explain how the service uses the connection when the format has room. Leave
out sample balances, payout promises, and passive-income claims. Verify the
current offer against the provider's product and referral pages. If the
provider retires bandwidth sharing, remove the campaign from the
bandwidth-sharing topic pool in `ads/select-english.html`; keep named
placements only if the existing referral destination supports the new offer.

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
- In-page eager variants: `fetchpriority="high" loading="eager"`.
- Floating variants: `position: fixed; bottom: 20px; left: 20px; z-index: 9999`.
  The shared slot appears from 1540×480 px. Use native lazy loading at low
  priority initially. The viewport script raises priority for a visible ad.

## Responsive artwork and outlines

Put the image outline on the sponsored link. Let the link follow the selected
artwork and any CTA strip. Keep the picture and image block-level with no
internal margins. Let the image scale down with its aspect ratio intact when
the article column is narrower than the creative.

Use `ads/creative-picture.html` to emit intrinsic dimensions on the fallback
image and each responsive source. STS Collective, RayHunter, FlockYou, Eye Spy,
and Signal & Steel use dedicated artwork for 728×90, 468×60, their mobile
rectangle, and 255×212 floating. The Signal & Steel banner-only variant uses a
320×40 mobile fallback. Fingerprint each URL so refreshed artwork bypasses the
immutable browser cache. Keep the theme's optional image hints on the same
fingerprinted resources from `ads/brand-artwork-assets.html`.
Describe Signal & Steel as tactical communications and survival equipment in
its English artwork and translated copy.

Recompose any distorted or letterboxed artwork for the target size. Check the
source image dimensions and rendered link bounds at 467, 468, 727, and 728 px.
Check one narrow article column and a visible floating placement. Confirm the
outline follows the creative and the keyboard focus ring clears the outline.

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

Keep the English artwork and destination in the brand's lazy, eager, and floating
partials under `layouts/partials/ads/`. Store the final WebP creatives in
`assets/img/ads/<brand>/` at 300×250, 468×60, 728×90, and 255×212. Serve the
in-page sizes in a responsive `<picture>` and include the benefit, offer, and CTA
in the image alt text. The 255×212 floating slot appears from 900px.
The English selectors in `layouts/partials/ads/random-*.html` share the keyword matcher.
A named brand or service in the title takes priority over incidental body
keywords. The STS Collective product lines and Signal & Steel use the catalog's
name patterns to resolve the placement when the title and body both match.
DigitalOcean prioritizes cloud and VPS topics in titles over body
keywords. Broader body matches preserve existing product targeting. DigitalOcean agent hosting uses
OpenClaw, Hermes Agent, and headless or persistent AI agent titles. Venice uses
private AI chat and uncensored model topics. General English rotation includes
DigitalOcean VPS, NextDNS, the Proton bundle, and Venice alongside existing ads.
UptimeRobot uses the keyword matcher for service monitoring, downtime alerts,
and public status page topics. SoFi uses banking article titles. Audible and Prime use
the English floating slot.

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

## Campaign eligibility and translated placements

Register every campaign in `data/ad_campaigns.yaml`. The key is the partial
path below `layouts/partials/ads/`, without the placement suffix. Set status
to `active`, `inactive`, `hold`, or `draft`. Production slots and direct
shortcodes call `ads/render-campaign.html`. Call raw artwork partials only
from an isolated draft preview.

Give each active campaign an explicit `locales` list, including `en` if
approved. Review product availability and follow the exact referral redirect
in a representative market before adding a locale. A working landing page
does not establish access to a service with known network blocks. Record the
evidence and market in the eligibility review. Use `[en, es, fr]` for STS
Collective and Signal & Steel, including their product and direct variants.
Use `[en]` for the US SoFi, Audible, and Amazon Prime campaigns.

For a localized HTML draft, use `preview_locales` to track translated copy
without granting production eligibility. Set `topics` to a locale copy key
containing title phrases for translated context placements. Named matches still
take precedence. Check whether a personal referral program permits public
advertising before adding `locales` or setting the campaign to `active`.

Set `translated` to `rotation`, `context`, or `explicit` after reviewing
the program terms, the destination, the offer, and any market limitation.
The translated selector rotates general offers, chooses context campaigns
from relevant titles, and leaves explicit campaigns for direct calls.
Leave English-only campaigns out of translated selection. The site locale
represents the language edition and its intended audience. Publishers still
need storefront eligibility and shipping disclosures for visitors in other
countries.

Add benefit copy and any availability or shipping note to every applicable
`data/ad_copy/<locale>.yaml` file. Translated placements use responsive text
banners with the site's theme tokens, a localized advertisement label,
product name, benefit, and CTA. Include copy only for campaigns enabled in
that locale. Use existing approved artwork in English. Use `english_html`
with a decorative CSS motif
when the English artwork has outdated terms or rights have changed.
Match the catalog URL to the English creative, including its tracking parameters.
Leave offer amounts, discount claims, and currency out when the localized
creative cannot establish the conditions. Put affiliate and referrer
compensation disclosures in the existing page disclosure area. Keep them out
of ad markup and artwork. Missing locale approval or required HTML copy and
destination suppresses the candidate. A slot with no candidates renders nothing.

Run `python3 tools/test_ad_localization.py --hugo <CI Hugo binary>`. The
fixture renders each brand partial across the configured locales and verifies
links, copy, context matching, direct-embed parity, and suppression of drafts
and campaigns with missing locale approval, destination, or copy.
Inspect a real page in each changed locale. Check the shared floating slot at
1539 and 1540 px, and at heights of 479 and 480 px. The theme hides the outer
slot until both thresholds are met. Review printable and narrow-screen output,
and verify Arabic direction and keyboard focus.

See the [December 2026 ad eligibility review](../docs/ad-localization-eligibility.md)
for the initial campaign decisions and evidence.

## Amazon product ads

Use the English recommendations as the product source. Register each item as
an `english_html` campaign with `amazon_product: true`, `locales: [en]`,
and its own ASIN destination, title keywords, benefit, product image, image
alt text, and CTA. Use the site owner's Associates tag in Amazon's direct
product link format. Check the exact listing and image rights before enabling
the campaign. Credit licensed photos on the site's affiliate disclosure page.
Use the shared product media panel and shopping button. Record crops and
display masks with the photo credits.

On English single pages, check existing named, contextual, and offer matches
first. Check Amazon product titles next, then use the existing general
rotation when no product is eligible. Keep the Amazon Associate statement and
image credits link in the page disclosure area.
