---
name: sos-source-provenance-review
description: "Trace the provenance of SimeonOnSecurity citations, datasets, benchmark sources, and supplied transcripts. Use for the source provenance reviewer and to identify missing origin, attribution, or methodology."
---

# Review source provenance

Read [rule 32](../../../.clinerules/32-website-review.md). Verify cited destinations with [article links](../sos-article-links/SKILL.md).

1. Trace each in-scope reference to the original author or organization, document or dataset, date or version and relevant section. Identify reprints, vendor summaries, syndicated reports and supplied material.
2. Check attribution. Capture primary evidence or methodology where available. For public source capture, use [article-extractor](https://github.com/michalparkola/tapestry-skills-for-claude-code/blob/80e1dc56df74d1cb849ad649c7ead9756e7929bb/article-extractor/SKILL.md) through the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill). Record publisher and original URL. Verify extracted passages against the source before relying on them.
3. Report the source trail and evidence gaps. Flag shared origins across citations, transcripts with insufficient provenance and unavailable upstream sources.
4. Use [fact checker](../sos-fact-checker/SKILL.md) to test support for specific claims and [rights and attribution](../sos-content-rights-and-attribution/SKILL.md) for permitted reuse.
