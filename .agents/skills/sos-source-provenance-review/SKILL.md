---
name: sos-source-provenance-review
description: "Trace the provenance of SimeonOnSecurity citations, datasets, benchmark sources, and supplied transcripts. Use for the source provenance reviewer and to identify missing origin, attribution, or methodology."
---

# Review source provenance

Read [rule 32](../../../.clinerules/32-website-review.md) and use [article links](../sos-article-links/SKILL.md) to verify cited destinations.


For public source capture, use [article-extractor](https://github.com/michalparkola/tapestry-skills-for-claude-code/blob/80e1dc56df74d1cb849ad649c7ead9756e7929bb/article-extractor/SKILL.md) through the
[external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill). Record the publisher and original URL.
Check the extracted passage against the source before treating it as evidence.

1. Trace each in-scope reference to the original author or organization, document or dataset, date or version, and relevant section. Identify reprints, vendor summaries, syndicated reports, and supplied material.
2. Check attribution and capture the primary evidence or methodology where available. Record when citations share a single source, when a transcript cannot establish provenance, or when the upstream source is unavailable.
3. Report the source trail and any evidence gaps. Use [fact checker](../sos-fact-checker/SKILL.md) to test whether the evidence supports a specific claim and [rights and attribution](../sos-content-rights-and-attribution/SKILL.md) for permitted reuse.
