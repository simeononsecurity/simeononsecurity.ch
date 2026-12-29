---
name: sos-release-validation
description: "Verify SimeonOnSecurity website releases and public URL changes. Trace a source commit through GitHub Actions, generated artifacts, hosting deployment, and public responses. Use for stale deployments, route moves, redirects, and release sign-off."
---

# Verify a website release

For a Netlify filename failure, scan the affected build with the [Hugo filename check](../sos-hugo-validation/SKILL.md#choose-the-check). Verify the rebuilt term page and its article links before assessing the hosting deploy.

Read [rule 28](../../../.clinerules/28-website-release-verification.md) for deployment and route evidence. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to choose the local render and inspect its output.

Use [public file delivery](../sos-public-file-delivery/SKILL.md) when a rollout involves downloadable artifact bytes, response headers, or filename changes.
Use [site CI maintenance](../sos-site-ci-maintenance/SKILL.md) for trigger or
workflow changes and [site incident recovery](../sos-site-incident-recovery/SKILL.md)
when diagnosing a failed or stale public rollout.


When release notes are requested, use [changelog-generator](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/changelog-generator/SKILL.md) through the
[external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill). Confirm the Git range and check each entry
against its diff. Draft only and follow the release authorization in rule 28.

1. Identify the source SHA, target host, affected paths and locales, and an expected marker for each material change. For route changes, record the old and new URLs and expected first and final responses.
2. Read the workflow for the target. Locate its run for the source SHA and inspect the affected job results. Match that run to the generated branch revision or Pages artifact and the available hosting deployment evidence.
3. Request the affected public routes. Verify final status, URL, and the changed marker in the body or headers. When a route moves, follow the old path separately and verify the final page, canonical, and any affected locale, sitemap, or pagination links. Use [SEO metadata](../sos-seo-metadata/SKILL.md) for metadata diagnostics and [web quality](../sos-web-quality/SKILL.md) for browser task regressions.
4. Report the source SHA, run, generated revision or artifact, deployment result, and public checks as separate observations. Identify the earliest stage with stale or missing evidence. Follow rule 28's release authorization boundary before attempting a recovery action.
