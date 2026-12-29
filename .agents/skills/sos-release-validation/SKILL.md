---
name: sos-release-validation
description: "Verify SimeonOnSecurity website releases and public URL changes. Trace a source commit through GitHub Actions, generated artifacts, hosting deployment, and public responses. Use for stale deployments, route moves, redirects, and release sign-off."
---

# Verify a website release

Read [rule 28](../../../.clinerules/28-website-release-verification.md) for deployment evidence, route checks and release authorization.

1. Identify source SHA, target host, affected paths and locales, and an expected marker per material change. For route changes, record old and new URLs and expected first and final responses.
2. Select and inspect the local render with [Hugo validation](../sos-hugo-validation/SKILL.md). For Netlify filename failures, scan the affected build with the [Hugo filename check](../sos-hugo-validation/SKILL.md#choose-the-check). Verify the rebuilt term page and its article links before assessing deployment.
3. Read the target workflow. Find the source SHA's run and inspect affected jobs. Match the run to the generated branch revision or Pages artifact and available hosting deployment evidence. Use [site CI maintenance](../sos-site-ci-maintenance/SKILL.md) for trigger or workflow changes.
4. Request affected public routes. Verify final status, URL and changed marker in body or headers. For moved routes, follow the old path separately. Verify final page, canonical and affected locale, sitemap or pagination links.
5. Use [public file delivery](../sos-public-file-delivery/SKILL.md) for downloadable artifact bytes, response headers or filename changes, [SEO metadata](../sos-seo-metadata/SKILL.md) for metadata diagnostics and [web quality](../sos-web-quality/SKILL.md) for browser task regressions.
6. Report source SHA, run, generated revision or artifact, deployment result and public checks separately. Identify the earliest stale or missing evidence. Diagnose failed or stale public rollouts with [site incident recovery](../sos-site-incident-recovery/SKILL.md). Follow rule 28's authorization limits before attempting recovery.

For requested release notes, load [changelog-generator](https://github.com/ComposioHQ/awesome-claude-skills/blob/be2a406907dbc61b73e6827ded415c96139d13a2/changelog-generator/SKILL.md) through the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill). Confirm the Git range and check each entry against its diff. Draft only. Follow rule 28 release authorization.
