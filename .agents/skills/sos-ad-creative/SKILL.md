---
name: sos-ad-creative
description: "Create or revise SimeonOnSecurity sponsored ad artwork and CTA copy. Use for brand palettes, responsive image variants, and artwork review before wiring the Hugo placement."
---

## Read first

Read `.clinerules/08-clinerules-maintenance.md`, rule 07, and relevant template guidance in rules 09 and 15. Read rule 13 only for conversion or deployed asset replacement. Inspect the requested brand's current generator configuration, partials, rotation entries, and preloads.

## Workflow

### Match the CTA to the reader

1. Read the English [advertising page](../../../content/advertise/index.en.md) and a representative target page for each topic. Check the title, opening, and task the guide helps the reader complete. For a rotating ad, include a general placement. Distinguish inferred intent from measured search or engagement data.
2. Record who reads the placement, what they came to do, which product benefit helps, and where the approved link lands. A RayHunter comparison reader is evaluating compatible hardware. A device collection supports “Browse RayHunter Devices.”
3. Use a single verb-first CTA with a concrete object. Match the verb to the destination and the reader's stage. Review the benefit, CTA, and image alternative together. For translations, carry over the same task and landing-page expectation. Check the longest text in the smallest slot.

Use verified offer details and the brand's exact palette. Do not invent urgency, discounts, or social proof. Apply rule 07's one-offer CTA and code-visibility requirements to the requested creative.

Check that `tools/generate_ad_images.py` exists before invoking it; it is ignored by Git and is not guaranteed in a fresh clone. If absent, report the missing generator rather than substituting the article pipeline or inventing a replacement. Continue independent copy/layout work within scope.

Generate only the requested brand and variants with the existing credentials. Inspect each resulting image for actual text, palette, dimensions, cropping, and unsupported claims. The ad generator's `--force` behavior is distinct from the cover generator; do not interchange their flags or procedures.

For requested site placement, use [ad partials](../sos-ad-partials/SKILL.md) for registration, targeting, sponsor attributes, and loading behavior. Follow rule 07 for optional image hints where the theme hint partial runs.

Use `sos-hugo-validation` for shared render checks. Confirm built pages request the intended artwork. If a render emits an image hint, compare the requested and hinted asset URLs.

## Finish

Report the generated variants, visual checks, and rendered alignment. Keep temporary generation output and credentials out of Git. Commit source artwork with its partials only when requested. Treat publication and cache purge as separate actions requiring authorization within the task.

Use [web quality](../sos-web-quality/SKILL.md) if shared ad changes affect layout stability, resource loading, or Lighthouse Best Practices.
