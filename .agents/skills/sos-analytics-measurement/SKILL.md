---
name: sos-analytics-measurement
description: "Define, verify, and report SimeonOnSecurity analytics metrics and events. Use for engagement, download, quiz, and tool measurement, report reconciliation, duplicate events, and measurement gaps."
---

# Verify site analytics measurement

Read [rule 27](../../../.clinerules/27-web-quality-and-lighthouse.md) for measurement evidence and [rule 16](../../../.clinerules/16-client-side-tools.md) for tool input and activation.

For requested content experiments, use [content-experimentation-best-practices](https://github.com/sanity-io/agent-toolkit/blob/535d0f7f665131857b25ade4747bb648e00355b3/skills/content-experimentation-best-practices/SKILL.md)
through the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill). Apply site traffic, consent, and measurement constraints. Before evaluating results, define the hypothesis, primary metric, assignment unit, and stopping rule.

1. Define the question, event or metric, time zone, window, scope, and segments. Specify the counting unit (events, sessions, or users) and mark estimates. Trace the observed event from the [analytics partial](../../../layouts/partials/google_tag_manager.html) or feature handler to its configured destination.
2. With synthetic input, use [third-party integrations](../sos-third-party-integrations/SKILL.md) to compare initial load, explicit action, repeat action, and applicable disabled or consent states. Check for duplicates and verify tool data stays within approved boundaries.
3. Reconcile browser evidence with an authorized reporting view. Check date and property, locale and route filters, exclusions, reporting delay, and deduplication. Use payload categories and aggregate evidence in reports.
4. Record the metric definition, observed behavior, discrepancy, and evidence gaps. For tool triggers or shared UI changes, use [browser tools](../sos-build-browser-tool/SKILL.md) or [web quality](../sos-web-quality/SKILL.md) for behavior checks.
