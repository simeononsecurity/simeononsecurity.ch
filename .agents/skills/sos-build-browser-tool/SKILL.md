---
name: sos-build-browser-tool
description: "Create or fix browser-side utilities in the SimeonOnSecurity Hugo site, including reactive integrity calculations and meaningful verification of the shipped JavaScript."
---

## Read first

Read `.clinerules/08-clinerules-maintenance.md`, rule 16, and relevant parts of rules 09 and 15. Inspect the existing tool layout and its hyphen/underscore duplicates before editing. Read shared prose rules for user-facing text.

## Workflow

1. Reuse the content-page/layout pair and UI conventions. Use a unique CSS prefix. Fix both resolving layout variants when duplicates exist. Add new tools to the tools index when requested. Use [site localization](../sos-site-localization/SKILL.md) for new or changed shared labels or status messages.
2. Keep inputs in the browser. Rule 16 exceptions do not authorize new tools to transmit data. Never send inputs for remote processing or tracking to simplify implementation.
3. Recompute every derived value on any contributing input change. Clear stale results on empty input. Use the no-tracking path for automatic recalculation, timers, and initialization. Record the normal event only on explicit activation.

### Verify shipped behavior

- Syntax-check extracted or rendered JavaScript. Test the shipped code against independent reference vectors or standard implementations. Never test a rewrite in its place.
- Exercise input/change events in a realistic DOM or browser. Supply required Web Crypto in tests. Verify clearing, errors, debounce behavior, and silent automatic analytics. Investigate test expectations and environment before changing code after failures.
- Check network behavior and rendered UI. Use [third-party integrations](../sos-third-party-integrations/SKILL.md) for analytics or documented network exceptions.
- Run targeted checks for isolated tools and `sos-hugo-validation` for shared changes under rule 08. Use [web quality](../sos-web-quality/SKILL.md) for browser audits, [accessibility](../sos-accessibility/SKILL.md) for visible flows, and [WebMCP](../sos-webmcp/SKILL.md) for agent interfaces.

## Finish

Report user-visible changes, reference checks, and interaction tests. Use synthetic examples only. Inspect sample fragments for residual personal data. Add new integrity tools to rule 16's inventory. Commit only within requested scope.
