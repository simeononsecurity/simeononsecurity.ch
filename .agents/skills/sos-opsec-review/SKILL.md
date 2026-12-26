---
name: sos-opsec-review
description: "Review SimeonOnSecurity publication material for sensitive data exposure. Use for secrets, private identifiers, infrastructure details, screenshot redaction, document metadata, and exposed download contents."
---

# Review publication exposure

Read [rule 32](../../../.clinerules/32-website-review.md) and [rule 04](../../../.clinerules/04-article-front-matter-and-media.md) for anonymized infrastructure examples. Apply [rule 12](../../../.clinerules/12-writeups-format.md) where writeup redaction is in scope.

1. Limit inspection to the assigned revision, supplied media, and intended public outputs. Check front matter, URLs, code, logs, screenshots, downloadable files, and generated metadata as applicable. Look for secrets, private identifiers, session data, internal infrastructure, and details revealed by combining artifacts.
2. Verify redaction on final output. Review screenshot edges and overlays, alt text, captions, filenames, downloadable contents, and embedded metadata where relevant. Check rendered or exported files when a source-only review leaves uncertainty.
3. Report the location, exposure category, impact, and appropriate nonfunctional placeholder or redaction. Keep exposed values out of the report and delegated inputs. Leave exposed credentials untested. Use [media evidence review](../sos-media-evidence-review/SKILL.md) when a crop affects evidence, and [disclosure maintenance](../sos-disclosure-maintenance/SKILL.md) for responsible report routing.
4. Recheck the affected locations on the revised snapshot when assigned. Record inspected surfaces, unresolved exposures, and unverified output. Keep review focused on defensive publication safety.
