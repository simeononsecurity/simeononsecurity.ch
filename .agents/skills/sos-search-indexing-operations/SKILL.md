---
name: sos-search-indexing-operations
description: "Diagnose indexing and search-engine submission for published SimeonOnSecurity URLs. Use for sitemap delivery, IndexNow, submission evidence, and search-console coverage or canonical discrepancies."
---

# Trace search indexing

Read [rule 22](../../../.clinerules/22-seo-metadata-and-structured-markup.md) for crawling and indexing and [rule 14](../../../.clinerules/14-xml-feed-and-sitemap-validation.md) for sitemap validation.

1. Record the URL, locale origin, expected canonical, intended indexing state and observation time. Check the served revision with [release validation](../sos-release-validation/SKILL.md). Trace relevant signals with [crawler policy](../sos-crawler-policy/SKILL.md), [SEO metadata](../sos-seo-metadata/SKILL.md) and [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md).
2. Check the [submission workflow](../../../.github/workflows/sitemap_submission.yml) and [IndexNow helper](../../../tools/indexnow_submit.py) for provider, origin, selection window and URL set. Verify provider eligibility before recommending submission. Use dry-run mode only for collection evidence when useful. Exclude credentials and key files from reports.
3. With authorized access, match workflow logs or provider receipts to the affected property and URL. Flag missing provider evidence. Report the live response, crawl eligibility, submission result and observed indexing or selected canonical separately.
4. Propose a scoped fix and verification steps. Follow rule 22 for authorized submission and [site CI maintenance](../sos-site-ci-maintenance/SKILL.md) for workflow changes.
