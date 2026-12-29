---
name: sos-accessibility
description: "Audit and improve SimeonOnSecurity web accessibility for people using keyboards or assistive technology and for browser agents using the accessibility tree. Use for accessible content, controls, navigation, forms, and task flows."
---

# Web accessibility for people and browser agents

Read [Cline rule 25](../../../.clinerules/25-web-accessibility.md) for site requirements. For criterion details or a broader audit, consult [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and the general `accessibility` skill when available.

1. Define the affected routes, components, and tasks. Identify the owning Markdown, shortcode, partial, layout, or script. For shared UI, sample each affected page type and include an affected translated route when available. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to choose the render scope.
2. Audit the rendered page with Lighthouse Accessibility or an available equivalent such as axe. Inspect named landmarks, headings, links, controls, and their computed names, roles, and states in the browser accessibility tree. Inspect the finished state as well as the initial view when scripts change the page. [Chrome DevTools accessibility reference](https://developer.chrome.com/docs/devtools/accessibility/reference/)
3. Complete the affected task using only the keyboard. Check focus order, visibility, and restoration where applicable. Use an available screen reader to check names, reading order, errors, and status announcements. Check reflow, text enlargement, and contrast in both site themes for affected visual surfaces. [W3C Easy Checks](https://www.w3.org/WAI/test-evaluate/preliminary/)
4. Run the Lighthouse Accessibility for agents audit when available. Start a representative task from a fresh page. Find and operate controls by role and accessible name, then verify the result or state change. For example, open search, enter a query, and identify a result by its link name. Use an available browser agent or role-and-name-based browser automation. A tree inspection alone only verifies exposed semantics. [Chrome Lighthouse accessibility for agents](https://developer.chrome.com/docs/lighthouse/agentic-browsing/accessibility-for-agents)
5. Fix the owning source when edits are in scope. Repeat the failed check and verify a neighboring state or route for shared changes. Report each barrier with the route, locale, steps, impact, and the relevant WCAG criterion when known. Record the browser, assistive technology, and audit tools used, along with checks you could not run. [Lighthouse accessibility scoring](https://developer.chrome.com/docs/lighthouse/accessibility/scoring)

For a secondary WCAG checklist, use [accessibility](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/accessibility/SKILL.md). For UI source
review, use [web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md) and its bundled
`references/command.md`. Use the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill) and verify the
relevant task in the browser under rule 25.

## Related skills

- Use [article links](../sos-article-links/SKILL.md) for link names and destinations, and [content media](../sos-content-media/SKILL.md) for cover and figure descriptions.
- Use [visual design](../sos-visual-design/SKILL.md) for contrast, focus tokens, and color cues.
- Use [browser tools](../sos-build-browser-tool/SKILL.md) for client-side tools with derived results, validation errors, or copy controls.
- Use the [PDF](../sos-pdfs/SKILL.md) or [PowerPoint](../sos-powerpoints/SKILL.md) skill when the barrier is in a downloadable file.

Use [web quality](../sos-web-quality/SKILL.md) to configure and compare Lighthouse runs. Use [WebMCP](../sos-webmcp/SKILL.md) when the task exposes registered browser tools.
