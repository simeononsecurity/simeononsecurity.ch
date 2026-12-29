---
name: sos-ad-partials
description: "Add, update, preview, or audit SimeonOnSecurity Hugo sponsor and referral partials. Use for topic targeting, rotation eligibility, approved referral destinations, slot markup, and rendered placement checks."
---

# Manage ad partials and placements

Read [rule 07](../../../.clinerules/07-ad-cta-guidelines.md) for approval, creative sizes, sponsorship, placement, and preview requirements. Use [ad creative](../sos-ad-creative/SKILL.md) for artwork or CTA design. Use [third-party integrations](../sos-third-party-integrations/SKILL.md) for changes to provider scripts, proxies, or outbound tracking.

For offer reviews, record official terms, review date, stated expiry, eligible audience or region, and approved destination. Compare live copy and assets across placements. Flag expired, unverifiable, or mismatched offers. Name affected slots and propose action under rule 07 approval requirements.

1. Identify the request type (draft preview, topic match, rotation entry, or campaign edit). Confirm the approved destination and locale scope. Check the [reader and CTA fit](../sos-ad-creative/SKILL.md#match-the-cta-to-the-reader) on a representative page before wiring new or revised copy.
2. Inspect the active `random-lazy`, `random-eager`, and `random-eager-floating` selectors under [ad partials](../../../layouts/partials/ads/), plus the [shared referral matcher](../../../layouts/partials/ads/match-referral-ad.html). Trace how the selectors pass `allowTopics` after existing product matches. The shared matcher is English-only and checks named title matches before topic and body matches.
3. Group the brand's lazy, eager, and floating partials and reuse the slot's responsive markup. Apply rule 07's sponsored link attributes, image alternatives, size and loading behavior. Update applicable inline affiliate recognition and [disclosure](../../../layouts/partials/disclosurefooter.html) only when the campaign uses those paths. Render previews in isolation. Exclude unapproved drafts from selectors, fallback pools, and image hints.
4. Keep the [root image-hint override](../../../layouts/partials/preload-images.html) free of global ad hints. If the render uses the [theme hint partial](../../../themes/soshellofriend/layouts/partials/preload-images.html), compare resource paths and any resize arguments with the variants under rule 07. Inspect requested asset URLs and duplicate requests in the browser when loading is in scope.
5. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to inspect a matching page, an unrelated page, and a competing match when precedence changes. Include a translated page for shared targeting changes. Check rendered links, destinations, selected image, alt text, in-page widths, and floating visibility at 1539×480, 1540×479, and 1540×480 px. Test topic matching separately from shuffled rotation. Confirm normal output excludes drafts. Before committing a campaign, show the size previews rule 07 requests.
