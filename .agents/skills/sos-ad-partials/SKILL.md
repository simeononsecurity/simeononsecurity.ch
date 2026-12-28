---
name: sos-ad-partials
description: "Add, update, preview, or audit SimeonOnSecurity Hugo sponsor and referral partials. Use for topic targeting, rotation eligibility, approved referral destinations, slot markup, and rendered placement checks."
---

# Manage ad partials and placements

Read [rule 07](../../../.clinerules/07-ad-cta-guidelines.md) for approval, creative sizes, sponsorship, placement, and preview requirements. Use [ad creative](../sos-ad-creative/SKILL.md) when the task needs artwork or CTA design.

Use [third-party integrations](../sos-third-party-integrations/SKILL.md) when placement changes also affect provider scripts, proxies, or outbound tracking.

For an offer review, record the official terms, review date, expiry when stated,
eligible audience or region, and approved destination. Compare copy and assets
across live placements. Flag expired, unverifiable, or mismatched offers with
the affected slots and the proposed action. Follow rule 07 for approval.

1. Establish whether the request is a draft preview, topic match, rotation entry, or edit to an existing campaign. Confirm the approved destination and locale scope. Check the [reader and CTA fit](../sos-ad-creative/SKILL.md#match-the-cta-to-the-reader) on a representative page before wiring new or revised copy. Inspect the active `random-lazy`, `random-eager`, and `random-eager-floating` selectors under [ad partials](../../../layouts/partials/ads/), plus the [shared referral matcher](../../../layouts/partials/ads/match-referral-ad.html). Trace how the selectors pass `allowTopics` after existing product matches. The shared matcher is English-only and checks named title matches before topic and body matches.
2. Keep the requested brand's lazy, eager, and floating partials together and reuse the responsive markup for the slot. Apply rule 07's sponsored link attributes, image alternatives, size and loading behavior. Update applicable inline affiliate recognition and [disclosure](../../../layouts/partials/disclosurefooter.html) only when the campaign uses those paths. Keep unapproved drafts out of the selectors, fallback pools, and image hints. Use an isolated render for previews.
3. Keep the [root image-hint override](../../../layouts/partials/preload-images.html) free of global ad hints. On a render that actually uses the [theme hint partial](../../../themes/soshellofriend/layouts/partials/preload-images.html), compare resource paths and any resize arguments with the variants under rule 07. Inspect requested asset URLs and duplicate requests in the browser when loading is in scope.
4. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to inspect a matching page, an unrelated page, and a competing match when precedence changes. Include a translated page for shared targeting changes. Check rendered links and destinations, chosen image and alt text, in-page widths, and floating visibility at 1539×480, 1540×479, and 1540×480 px. Test topic matching independently of shuffled rotation. Verify drafts stay absent from normal output and show rule 07's requested size previews before committing a campaign.
