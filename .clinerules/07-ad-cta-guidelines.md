# Ad Creative CTA Guidelines

Apply these call-to-action (CTA) and artwork standards when adding brands,
writing existing brand copy or editing `AD_SYSTEM_PROMPT` in
`tools/generate_ad_images.py`.

- [sos-ad-creative](../.agents/skills/sos-ad-creative/SKILL.md) covers CTA copy, artwork and sizes.
- [rule 27](27-web-quality-and-lighthouse.md) covers shared changes affecting loading, layout stability or browser audits.
- [ad partials](../.agents/skills/sos-ad-partials/SKILL.md) covers placement wiring, referral matching, draft previews and rendered checks.

## CTA Best Practices

Every ad must communicate one offer, one CTA and one code in under two seconds.
Similar choices discourage action when urgency is low. Never compete for clicks
within one unit. See the referral exception below.

- **Benefit.** Name the problem and buyer gain (privacy protection, surveillance
  awareness, tactical readiness). Avoid feature lists.
- **Brand.** Show a readable name beyond the logo.
- **Discount.** Make the percentage or dollar amount among the first readable elements.
  Never bury the offer below the fold or in small type. Feature `SIMEONONSECURITY` in a
  coupon badge or pill.
- **Action.** Start CTA buttons and text with a verb ("Shop Now", "Get Yours",
  "Save Today"). Never start with a noun or passive phrase.
- **Urgency.** Give an honest time anchor ("Today", "Limited Time"). Never
  invent deadlines.
- **Contrast.** Use sharp contrast. House standard is yellow (`#fbbf24`) on
  dark navy (`#111827`). Never use low-contrast gray-on-gray or light-on-light.

Adapt to the audience and placement.

- **Secondary path.** If the page or ad needs one, offer a softer link
  ("Learn More") below the visual priority of the primary CTA ("Shop Now").
  Never introduce a competing offer.
- **Social proof.** When available, place short reassurance such as
  "Trusted by 2,000+ security professionals" below the primary CTA, never above.
- **Cold audiences.** An optional question or incomplete statement invites
  clicks from readers unready to buy. This trades immediate conversions for
  long-term audience growth.

## Reader intent and CTA fit

Read the host page. Match one verified benefit to the reader's task and next
step. For general rotation, target the site's security and IT audience.

Choose the verb and object from the approved destination. Examples include “Browse RayHunter
Devices” for a product collection or “Browse Field Gear” for a store homepage
spanning multiple product lines. Stay within guide evidence and offer terms.
Review the benefit, CTA and image alternative in the smallest slot and every
applicable locale. Record evidence with the
[ad creative workflow](../.agents/skills/sos-ad-creative/SKILL.md#match-the-cta-to-the-reader).

For bandwidth sharing, state readers share unused internet bandwidth. Explain
connection use where space permits. Omit sample balances, payout promises and
passive-income claims. Verify the offer against current product and referral pages. If the
provider retires sharing, remove the campaign from the bandwidth-sharing pool
in `ads/select-english.html`. Retain named placements only if the existing
referral destination supports the new offer.

## Public Advertising Examples and Templates

Keep the fictional examples for `content/advertise/index.en.md` in
`assets/img/ads/examples/` and the editable SVGs in `static/downloads/advertise/`.
Use the Markdown image hook for the previews. The `figure` shortcode enforces a
100 px minimum image height, which does not preserve the banner proportions.
Check each example and SVG canvas against its listed size and verify the
full-size and template URLs in the rendered page.

## HTML Ad Partial Standards

Apply these standards to all brand partials (lazy, eager, eager-floating).

- Show the code in light blue (`color: #93c5fd`) on dark. Use yellow
  (`color: #fbbf24`) `<strong>` CTA text on a near-black `#111827` strip.
- Set `rel="noopener nofollow sponsored"` on every sponsor link. Name the
  brand, product category and discount code in the `<a>` element's `title`.
- Lazy variants use `fetchpriority="low" loading="lazy"`.
- In-page eager variants use `fetchpriority="high" loading="eager"`.
- Floating variants use `position: fixed; bottom: 20px; left: 20px; z-index: 9999`.
  The shared slot appears from 1540×480 px. Start with low-priority native lazy
  loading. The viewport script raises priority for a visible ad.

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

Use this pipeline for extreme aspect ratios such as the 728×90 leaderboard banner.

1. Prompt the model to fill the canvas outside the ad band with solid bright
   magenta `#FF00FF`.
2. After generation, use PIL to scan every pixel and crop to the bounding box
   of all non-magenta pixels.
3. Resize to exact target dimensions.
4. Save as WebP quality 85.

Never use sentinel `#FF00FF` in real brand artwork or copy.

## Brand Colour Enforcement (Critical)

The `#FF00FF` prompt especially risks off-brand pink, rose, coral, fuchsia
or warm purple.

- Explicitly ban pink and all warm-red/purple tones in an `AD_SYSTEM_PROMPT`
  banned-colour block.
- Repeat the ban in `build_user_brief` as a `BANNED COLOURS` line in the user
  message after the sentinel rule.
- Delete any image with visible pink or off-brand colours. Regenerate with
  `--brand <slug> --force` and inspect visually before committing. Never commit
  a pink ad.

## Brand Color Palette (STS Collective product lines)

RayHunter, FlockYou and Eye Spy share the STS Collective palette.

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

Update `tools/generate_ad_images.py` and the site.

1. Add a `BRANDS` list entry with keys `slug`, `name`, `url`, `tagline`,
   `product_descriptor`, `audience`, `colors`, `discount`, `ads`.
2. Name what the brand sells in four to six words for the generated ad subtitle
   (`product_descriptor`).
3. Create three partials in `layouts/partials/ads/<parent-folder>/`.
   - `<slug>-lazy.html` uses `fetchpriority="low" loading="lazy"`.
   - `<slug>-eager.html` uses `fetchpriority="high" loading="eager"`.
   - `<slug>-eager-floating.html` uses fixed positioning and a 255×212 image, hidden below 900px.
4. Add the lazy path to the `$ads` slice in `layouts/partials/ads/random-lazy.html`.
   Add matching paths to the `$ads` slices in `layouts/partials/ads/random-eager.html`
   and `layouts/partials/ads/random-eager-floating.html`.
5. Generate WebPs with `.venv/bin/python tools/generate_ad_images.py --brand <slug>`.
6. Inspect every image visually before commit. Regenerate pink or off-brand
   images with `--brand <slug> --force` as above.
7. Add matching prefetch blocks to
   `themes/soshellofriend/layouts/partials/preload-images.html` (see below).
   Omitting a block leaves the ad functional but forces a cold fetch instead
   of prefetch during `<head>` parsing where theme prefetch runs.
8. Commit `assets/img/ads/<slug>/` images alongside the partials.

## Preloading Ad Images

**Production overrides the theme prefetch partial.** Keep
`layouts/partials/preload-images.html` free of
global ad image hints. Check the selected asset and loading attributes in
rendered output. Apply the derivative checks below only where theme prefetch runs.

**Theme rotation.** `themes/soshellofriend/layouts/partials/preload-images.html`
emits `<link rel="prefetch">` for every brand's variants before the ad renders.
Each brand used by `random-lazy.html`, `random-eager.html` or
`random-eager-floating.html` should have a block. As of 2026-09 these included
Presearch, OrangeWebsite, Pawnsapp, Earnapp, Amazon Audible, Traffmonetizer,
StartMail, Bitdefender, STS Collective, RayHunter, FlockYou, Eye Spy and
Signal and Steel.

**Coverage.** Give each distinct partial its own block even with shared CTA styles.

- STS Collective has four (`stscollective`, `rayhunter`, `flockyou`, `eyespy`)
  across `img/ads/stscollective/` and three sibling `img/ads/` directories.
- Signal and Steel has a square/mpu partial and a separate 728x90-only banner.

**Cache identity.** Copy the `resources.Get` path and every `.Resize`
dimension/format string byte-for-byte from the partial into the block.
Hugo keys derivatives by exact `.Resize` argument. With `"468x60 webp q90"`
versus `"468x60 webp q80"`, `<link rel="prefetch">` warms a different cache
entry and the ad still fetches cold. After adding a block, build locally.
Confirm the same filename (`<stem>_<width>x<height>.webp`) in both
`<link rel="prefetch">` and the ad's rendered `<picture>`/`<img>` on one page.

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
in the image alt text. The 255×212 floating partial appears from 900px,
subject to the shared outer slot limits below.

The English selectors in `layouts/partials/ads/random-*.html` share a keyword
matcher. Named brands or services in titles outrank incidental body keywords.
Preserve existing product targeting for broader body matches.

- STS Collective product lines and Signal & Steel use catalog name patterns
  when both title and body match.
- DigitalOcean prioritizes cloud and VPS titles over body keywords. Agent
  hosting targets OpenClaw, Hermes Agent and headless or persistent AI agent titles.
- Venice targets private AI chat and uncensored models.
- UptimeRobot matches service monitoring, downtime alerts and public status pages.
- SoFi targets banking titles. Audible and Prime use the English floating slot.
- General English rotation includes DigitalOcean VPS, NextDNS, the Proton
  bundle and Venice alongside existing ads.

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
with a decorative CSS motif when the English artwork has outdated terms or rights have changed.
Match the catalog URL to the English creative, including its tracking parameters.
Leave offer amounts, discount claims, and currency out when the localized
creative cannot establish the conditions. Put affiliate and referrer
compensation disclosures in the existing page disclosure area. Keep them out
of ad markup and artwork. Suppress a candidate if locale approval, required HTML copy
or destination is missing. A slot with no candidates renders nothing.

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
