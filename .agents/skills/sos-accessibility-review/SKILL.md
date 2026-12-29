---
name: sos-accessibility-review
description: "Run an independent accessibility review of a SimeonOnSecurity route or reader task. Use for the matrix accessibility reviewer and evidence from keyboard, screen reader, semantic, and visual checks."
---

# Review accessibility evidence

Read [rule 32](../../../.clinerules/32-website-review.md) and use [site accessibility](../sos-accessibility/SKILL.md) for applicable standards and checks.

1. Record the route, revision, locale, device, and task. Review relevant headings, labels, alternatives, tables, links, focus order, reflow, and contrast.
2. Test the task by keyboard. Check screen reader or accessibility-tree output where applicable. For macOS VoiceOver journeys, use `voiceover-test` via the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification) when its local MCP is available. Log automated checks, manual observations, and missing browser states separately.
3. Report blocking interactions or content, steps, observed results, reader impact, and fixes. Limit the verdict to tested scope.
