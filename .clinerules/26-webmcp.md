# WebMCP forms and tool registration

Use [sos-webmcp](../.agents/skills/sos-webmcp/SKILL.md) when auditing, adding, or
repairing the site's browser-exposed WebMCP tools. Check the target Chrome and
Lighthouse versions and their WebMCP setup before interpreting results.
[Chrome WebMCP documentation](https://developer.chrome.com/docs/ai/webmcp)

Follow [rule 27](27-web-quality-and-lighthouse.md) for Lighthouse run settings,
[rule 25](25-web-accessibility.md) for the visible task flow, and
[rule 23](23-agent-discovery-files.md) for origin-level discovery.

## What Lighthouse checks

| Audit | How to interpret the result |
|---|---|
| Forms missing declarative WebMCP | Lists forms missing either `toolname` or `tooldescription`. Treat the list as informational and review each form for intended exposure. [Chrome audit](https://developer.chrome.com/docs/lighthouse/agentic-browsing/forms-missing-declarative-webmcp) |
| WebMCP schema validity | Fails when a form supplies only one of the two tool attributes or a required field lacks a `name`. Chrome documents a warning for named optional fields missing a `toolparamdescription` or an associated `<label>`. [Chrome audit](https://developer.chrome.com/docs/lighthouse/agentic-browsing/webmcp-schema-validity) |
| Registered WebMCP tools | Lists declarative and JavaScript registrations observed during the audit. An empty list means the snapshot observed none. Chrome documents a warning above 40 tools. [Chrome audit](https://developer.chrome.com/docs/lighthouse/agentic-browsing/registered-webmcp-tools) |

## Exposure and form markup

- Add metadata only to forms approved for agent use. Leave third-party,
  sensitive, or otherwise out-of-scope forms unexposed. An informational
  finding alone does not require annotation.
- Give each exposed form both a stable, action-oriented `toolname` and a
  nonempty `tooldescription` describing the action, its result, and any
  user-visible side effect. Keep tool names distinct among active tools and
  localize descriptions for the rendered locale.
- Give each input parameter a stable control `name`, an associated
  `<label>`, and a specific `toolparamdescription`. Describe expected
  values, units, or choices where needed. Keep distinct parameters uniquely
  named. Preserve intentional shared names, such as a radio group, and verify
  the resulting schema in the target browser.
- Preserve the existing form action, method, field names, payload, validation,
  accessibility, and keyboard flow. Keep hidden form infrastructure out of
  agent-controlled inputs. Preserve provider-required fields and abuse controls.
  Leave `toolautosubmit` off forms that require user review or consent.
  Use the [accessibility skill](../.agents/skills/sos-accessibility/SKILL.md)
  when checking form interaction.

## JavaScript tools

- For actions implemented in JavaScript, Chrome's audit documentation shows
  `document.modelContext.registerTool`. Check the target browser's API and
  feature-detect its supported entry point. Register during the relevant page
  state, clean up when that state ends, and guard against duplicate
  registration.
- Describe the actual inputs with JSON Schema and reuse the existing action
  and validation path. Preserve authorization and confirmation for side
  effects. For a local-only site utility, follow
  [rule 16](16-client-side-tools.md) for privacy and data handling.
- Check the observed registration and schema, then verify invocation separately
  with synthetic input on a local or preview page. Test the ordinary form in a
  browser session without WebMCP. Treat unsupported audits and untested actions
  as unverified. [Chrome audit setup and timing](https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring)
