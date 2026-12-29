---
name: sos-webmcp
description: "Audit, add, or repair SimeonOnSecurity WebMCP forms and JavaScript tool registration. Use for Lighthouse findings on missing declarative WebMCP, schema validity, or registered WebMCP tools."
---

# Manage WebMCP tools

Read [Cline rule 26](../../../.clinerules/26-webmcp.md) for exposure boundaries, audit severity and implementation requirements. Use [web quality](../sos-web-quality/SKILL.md) for Lighthouse setup and evidence.

1. Record URL, locale, page state, Chrome and Lighthouse versions and how WebMCP is enabled. Confirm installed audit support. Inspect the rendered DOM, including forms added after load. Trace affected forms or registrations to the owning Hugo layout, partial, shortcode or JavaScript.
2. Inventory intended tools, inputs, effects and availability.
   - For native forms, inspect tool attributes, control names, associated labels and parameter descriptions. Use [accessibility](../sos-accessibility/SKILL.md) for the visible task, native labels, keyboard behavior and error feedback.
   - For JavaScript, inspect input schemas and when tools appear or disappear.
3. For audits only, report findings and proposed fixes. For authorized fixes, edit the owning source and preserve the native pathway. Use [sos-build-browser-tool](../sos-build-browser-tool/SKILL.md) for utility logic changes. Choose build scope with [Hugo validation](../sos-hugo-validation/SKILL.md). Sample affected page types and locales for shared code.
4. Rerun applicable Lighthouse Agentic Browsing audits on the rendered page. Compare registered names and schemas with intended tools. For missing snapshot entries, check registration timing, route and page state in a WebMCP-enabled browser.
5. Test the normal form and registered tool separately on local or preview routes. Use synthetic inputs and a stub or test endpoint for submissions with side effects. Check valid and invalid inputs, expected results and applicable approval steps. Enter and leave relevant states to verify registration and cleanup.
6. Report URLs, tool versions, the three applicable audit results and what invocation verified. Without WebMCP support, report completed DOM checks and mark runtime registration and invocation unverified.

## References

- [Chrome WebMCP setup and origin trial](https://developer.chrome.com/docs/ai/webmcp)
- [Agentic browsing audit setup and snapshot behavior](https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring)
- [WebMCP specification and explainers](https://github.com/webmachinelearning/webmcp)
- Consult the [repository skills index](../../../AGENTS.md#repository-skills) for agent discovery manifests and `llms.txt`. Use [agent discovery](../sos-agent-discovery/SKILL.md) for origin-level discovery files.
