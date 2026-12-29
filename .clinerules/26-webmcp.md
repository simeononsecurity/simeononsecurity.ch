# WebMCP forms and tool registration

Audit, add or repair browser-exposed tools with [sos-webmcp](../.agents/skills/sos-webmcp/SKILL.md).
Before interpreting results, check target Chrome and Lighthouse versions and
[WebMCP setup](https://developer.chrome.com/docs/ai/webmcp).

Follow [rule 27](27-web-quality-and-lighthouse.md) for Lighthouse run settings,
[rule 25](25-web-accessibility.md) for the visible task flow, and
[rule 23](23-agent-discovery-files.md) for origin-level discovery.

## What Lighthouse checks

| Audit | How to interpret the result |
|---|---|
| [Forms missing declarative WebMCP](https://developer.chrome.com/docs/lighthouse/agentic-browsing/forms-missing-declarative-webmcp) | Informational list of forms missing either `toolname` or `tooldescription`. Review intended exposure individually. |
| [WebMCP schema validity](https://developer.chrome.com/docs/lighthouse/agentic-browsing/webmcp-schema-validity) | Fails for a single tool attribute or required field missing `name`. Chrome documents a warning for named optional fields missing `toolparamdescription` or associated `<label>`. |
| [Registered WebMCP tools](https://developer.chrome.com/docs/lighthouse/agentic-browsing/registered-webmcp-tools) | Lists observed declarative and JavaScript registrations. Empty means none observed during the snapshot. Chrome documents a warning above 40 tools. |

## Exposure and form markup

Annotate only forms approved for agent use. Exclude third-party, sensitive and
out-of-scope forms. Informational findings alone require no annotation.

### Name forms and parameters

- Give each exposed form a stable, action-oriented `toolname` unique among active tools.
  Localize descriptions for the rendered locale. Require a nonempty `tooldescription`
  covering action, result and visible side effects.
- Give each parameter a stable control `name`, associated `<label>` and specific
  `toolparamdescription`. Specify expected values, units or choices as needed.
  Name distinct parameters uniquely. Preserve intentional shared names such as
  radio groups. Verify the resulting schema in the target browser.

### Preserve ordinary submission

- Keep action, method, field names, payload, validation, accessibility and keyboard flow.
  Check interaction with the [accessibility skill](../.agents/skills/sos-accessibility/SKILL.md).
- Prevent agent control of hidden infrastructure. Retain provider-required fields and abuse controls.
  Leave `toolautosubmit` off on forms requiring user review or consent.

## JavaScript tools

### Registration and behavior

- Chrome's audit documentation shows `document.modelContext.registerTool`.
  Check the target API and feature-detect the supported entry point.
  Register only during the relevant page state, prevent duplicates and clean up on exit.
- Describe actual inputs with JSON Schema. Reuse existing action and validation paths.
  Preserve authorization and confirmation for side effects.
  Follow [rule 16](16-client-side-tools.md) for local-only utility privacy and data handling.

### Verify registration and invocation separately

- Inspect observed registration and schema. Test invocation with synthetic input
  on a local or preview page. Test ordinary forms in a browser session without WebMCP.
- Mark unsupported audits and untested actions unverified.
  See [Chrome audit setup and timing](https://developer.chrome.com/docs/lighthouse/agentic-browsing/scoring).
