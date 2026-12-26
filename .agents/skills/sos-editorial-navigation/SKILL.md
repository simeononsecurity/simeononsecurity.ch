---
name: sos-editorial-navigation
description: "Curate SimeonOnSecurity homepage cards, course and practice-test listings, related content, and course calls to action. Use for placement order, locale destinations, and rendered list membership."
---

# Curate editorial navigation

Read [rule 30](../../../.clinerules/30-editorial-inventory-and-navigation.md) for placement evidence and [rule 09](../../../.clinerules/09-hugo-shortcodes-and-partials.md) for listing and course CTA behavior.

1. Trace the placement to [homepage curation data](../../../data/article_index.yml), the [course catalog](../../../content/courses-and-playbooks/index.en.md), the [practice-test listing](../../../content/practice-tests/index.en.md), [related content](../../../layouts/partials/relatedcontent.html), or the [course CTA](../../../layouts/partials/course-cta.html). Identify the current selection rule and the intended reader task.
2. Verify destinations with [article links](../sos-article-links/SKILL.md). Check localized counterparts and any existing fallback with [site localization](../sos-site-localization/SKILL.md). Preserve unrelated placements, pagination, and topic rules.
3. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to compare the rendered order and destination URLs. For curated cards, check page one and affected locales. Verify no unmatched or duplicate entries. For CTAs, check a matching page and a page where the existing selector should show no CTA.
4. Compare visible card membership and order with any emitted ItemList under [SEO metadata](../sos-seo-metadata/SKILL.md). Use [Hugo layout changes](../sos-hugo-layout-changes/SKILL.md) when selector or template behavior itself changes.
