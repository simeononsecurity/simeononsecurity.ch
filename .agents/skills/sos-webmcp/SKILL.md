---
name: sos-webmcp
description: "Audit, add, or repair SimeonOnSecurity WebMCP forms and JavaScript tool registration. Use for Lighthouse findings on missing declarative WebMCP, schema validity, or registered WebMCP tools."
---

# Manage WebMCP tools

Read [Cline rule 26](../../../.clinerules/26-webmcp.md) for exposure boundaries,
audit severity, and implementation requirements.

1. Record the audited URL, locale, page state, Chrome and Lighthouse versions,
   and how WebMCP is enabled. Confirm the installed version supports the
   requested audits. Trace each affected form or registration to its Hugo
   layout, partial, shortcode, or JavaScript owner. Inspect the rendered DOM,
   including forms added after load.
2. Inventory the intended tools and their inputs, effects, and availability.
   For a native form, inspect the tool attributes, control names, associated
   labels, and parameter descriptions. For JavaScript registration, inspect the
   input schema and when tools appear or disappear. If the task is audit-only,
   report findings and proposed fixes.
3. For an authorized fix, preserve the native pathway and edit the owning
   source. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to choose
   the build scope. For shared code, sample affected page types and locales.
4. Re-run the applicable Lighthouse Agentic Browsing audits on the rendered
   page. Compare registered names and schemas with the intended tools. If a
   tool is absent from the snapshot, inspect registration timing, route, and
   page state in a WebMCP-enabled browser.
5. Exercise the normal form and the registered tool separately on local or
   preview routes. Use synthetic inputs and a stub or test endpoint for
   submissions with side effects. Check valid and invalid input, the expected
   result, and the approval step where applicable. For state-dependent tools,
   enter and leave the relevant state to check registration and cleanup.
6. Report URLs, tool versions, the three applicable audit results, and what
   invocation verified. If WebMCP support is unavailable, report the rendered
   DOM checks completed and mark runtime registration and invocation unverified.

Use [sos-accessibility](../sos-accessibility/SKILL.md) for native labels,
keyboard behavior, and error feedback. Use
[sos-build-browser-tool](../sos-build-browser-tool/SKILL.md) when changing the
logic of a site utility. For agent discovery manifests and `llms.txt`,
consult the [repository skills index](../../../AGENTS.md#repository-skills).

## References

- [Chrome WebMCP setup and origin trial](https://developer.chrome.com/docs/ai/webmcp)
- [Agentic browsing audit setup and snapshot behavior](https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring)
- [WebMCP specification and explainers](https://github.com/webmachinelearning/webmcp)

Use [web quality](../sos-web-quality/SKILL.md) for Lighthouse setup and evidence. Use [accessibility](../sos-accessibility/SKILL.md) for the corresponding visible task and [agent discovery](../sos-agent-discovery/SKILL.md) for origin-level discovery files.
