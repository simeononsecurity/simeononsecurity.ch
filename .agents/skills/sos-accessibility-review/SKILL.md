---
name: sos-accessibility-review
description: "Run an independent accessibility review of a SimeonOnSecurity route or reader task. Use for the matrix accessibility reviewer and evidence from keyboard, screen reader, semantic, and visual checks."
---

# Review accessibility evidence

For a macOS VoiceOver user journey, use `voiceover-test` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification) when its local MCP is available.

Read [rule 32](../../../.clinerules/32-website-review.md) and use [site accessibility](../sos-accessibility/SKILL.md) for the applicable standards and checks.

1. Record the route, revision, locale, device, and task. Review relevant headings, labels, alternatives, tables, links, focus order, reflow, and contrast.
2. Exercise the affected task by keyboard. Check screen reader or accessibility-tree output where applicable. Record automated checks, manual observations, and any missing browser states separately.
3. Report the blocking interaction or content, steps and observed result, reader impact, and corrective change. Limit the verdict to the scope exercised.
