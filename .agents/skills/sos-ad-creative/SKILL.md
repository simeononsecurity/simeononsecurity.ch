---
name: sos-ad-creative
description: "Create or revise SimeonOnSecurity sponsored ad artwork and CTA copy. Use for brand palettes, responsive image variants, and artwork review before wiring the Hugo placement."
---

## Read first

Read `.clinerules/08-clinerules-maintenance.md`, rule 07, and relevant template guidance in rules 09 and 15. Read rule 13 only for conversion or deployed asset replacement. Inspect the brand's current generator settings, partials, rotation entries, and preloads.

## Workflow

### Match the CTA to the reader

1. Read the English [advertising page](../../../content/advertise/index.en.md) and a representative target page for each topic. Check each title, opening, and reader task. Include a general placement for rotating ads. Distinguish inferred intent from measured search or engagement data.
2. Record the audience, task, relevant product benefit, and approved link destination. A RayHunter comparison reader is evaluating compatible hardware. A device collection supports “Browse RayHunter Devices.”
3. Use one verb-first CTA with a concrete object. Match the verb to the destination and reader stage. Review the benefit, CTA, and image alternative together. Preserve the task and landing-page expectation in translation. Check the longest text in the smallest slot.

Use verified offer details and the brand's exact palette. Do not invent urgency, discounts, or social proof. Follow rule 07 for a single offer and visible codes.

### Generate and inspect artwork

Check for `tools/generate_ad_images.py` before running. Git ignores the file, so fresh clones might lack the generator. If missing, report the gap. Never substitute the article pipeline or invent a replacement. Continue independent copy and layout work within scope.

Generate only the requested brand and variants with the existing credentials. Check each image for actual text, palette, dimensions, cropping, and unsupported claims. The ad and cover generators handle `--force` differently. Never swap flags or procedures.

### Verify placement

For requested site placement, use [ad partials](../sos-ad-partials/SKILL.md) for registration, targeting, sponsor attributes, and loading behavior. Follow rule 07 for optional image hints where the theme hint partial runs.

Use `sos-hugo-validation` for shared render checks. Confirm built pages request the intended artwork. If a render emits an image hint, compare the requested and hinted asset URLs.

## Finish

Report the generated variants, visual checks, and rendered alignment. Keep temporary generation output and credentials out of Git. Commit source artwork with its partials only when requested. Require separate task authorization for publication and cache purges.

Use [web quality](../sos-web-quality/SKILL.md) if shared ad changes affect layout stability, resource loading, or Lighthouse Best Practices.
