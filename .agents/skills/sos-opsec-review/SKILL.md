---
name: sos-opsec-review
description: "Review SimeonOnSecurity publication material for sensitive data exposure. Use for secrets, private identifiers, infrastructure details, screenshot redaction, document metadata, and exposed download contents."
---

# Review publication exposure

Read [rule 32](../../../.clinerules/32-website-review.md) and [rule 04](../../../.clinerules/04-article-front-matter-and-media.md) for anonymized infrastructure examples. Apply [rule 12](../../../.clinerules/12-writeups-format.md) for writeup redaction in scope.

1. Limit defensive review to the assigned revision, supplied media and intended public outputs. Inspect applicable front matter, URLs, code, logs, screenshots, downloads and generated metadata. Look for secrets, private identifiers, session data, internal infrastructure and disclosures across combined artifacts. Never test exposed credentials or include exposed values in reports or delegated inputs.
2. Verify final redactions. Check relevant screenshot edges and overlays, alt text, captions, filenames, download contents and embedded metadata. Inspect renders or exports if source review leaves uncertainty. Use [media evidence review](../sos-media-evidence-review/SKILL.md) if cropping affects evidence.
3. Report location, exposure category, impact and suitable nonfunctional placeholder or redaction. Use [disclosure maintenance](../sos-disclosure-maintenance/SKILL.md) for responsible report routing.
4. When assigned, recheck affected locations on the revised snapshot. Record inspected surfaces, unresolved exposures and unverified output.
