---
name: sos-search-indexing-operations
description: "Diagnose indexing and search-engine submission for published SimeonOnSecurity URLs. Use for sitemap delivery, IndexNow, submission evidence, and search-console coverage or canonical discrepancies."
---

# Trace search indexing

Read [rule 22](../../../.clinerules/22-seo-metadata-and-structured-markup.md) for crawl and indexing checks and [rule 14](../../../.clinerules/14-xml-feed-and-sitemap-validation.md) for sitemap validation.

1. Record the URL, locale origin, expected canonical, intended indexing state, and observation time. Use [release validation](../sos-release-validation/SKILL.md) to check the served revision. Use [crawler policy](../sos-crawler-policy/SKILL.md), [SEO metadata](../sos-seo-metadata/SKILL.md), and [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md) to trace the applicable signals.
2. Inspect the [submission workflow](../../../.github/workflows/sitemap_submission.yml) and [IndexNow helper](../../../tools/indexnow_submit.py) for the applicable provider, origin, selection window, and URL set. Verify provider eligibility before recommending submission. Use the helper's dry-run mode only for collection evidence when useful. Keep credentials and key files out of reports.
3. Match workflow logs or provider receipts to the affected property and URL when authorized access exists. Separately record the live response, crawl eligibility, submission result, and observed indexing or selected canonical. Mark unavailable provider evidence explicitly.
4. Propose a scoped correction and its verification. Follow rule 22 for authorized submission and [site CI maintenance](../sos-site-ci-maintenance/SKILL.md) for workflow changes.
