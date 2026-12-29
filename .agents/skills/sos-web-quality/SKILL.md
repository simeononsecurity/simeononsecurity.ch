---
name: sos-web-quality
description: "Plan, run, and verify Lighthouse and web standards audits for the SimeonOnSecurity Hugo site. Use for performance, accessibility, Best Practices, SEO, agentic browsing, and cross-category release or regression checks, including on-site search."
---

# Website quality audits

Use this skill for Lighthouse or cross-category checks. For a single finding, use the specialist below. Read [Cline rule 27](../../../.clinerules/27-web-quality-and-lighthouse.md) for site targets, evidence and routing. Use [website review](../sos-website-review/SKILL.md) to assign independent reviewers for content, build output and public behavior.

1. Record reported URL or source revision, page type, locale, viewport, affected state and audit IDs. For shared changes, sample affected page types, a translated route when available and a neighboring route for comparison. Add a paginated URL for listing template changes.
2. Render the appropriate config and inspect shipped output with [Hugo validation](../sos-hugo-validation/SKILL.md). Label each run local, preview or public. Hold fixture, browser, Lighthouse version, preset, throttling, cache and consent state constant across comparisons.
3. Run applicable [Lighthouse categories](https://developer.chrome.com/docs/lighthouse). Use Chrome DevTools for interactive audits or an installed Lighthouse CLI for repeatable navigation audits. See rule 27 for a CLI example. Save HTML or JSON outside the repository. Record unavailable categories, manual audits and audits marked not applicable.
4. Trace findings to source. Use the table for diagnosis and repair. Report failed audit IDs, impact, affected routes and exceptions. For performance, repeat comparable lab runs and report the median separately from public field data.
5. After an authorized fix, rerun failed checks. Verify representative user tasks and affected metadata or response behavior. Report actual results, UTC timestamps and pending live verification.

| Finding | Load |
|---|---|
| Performance, layout shifts, images, ads, fonts, or scripts | [Hugo validation](../sos-hugo-validation/SKILL.md), [content media](../sos-content-media/SKILL.md), [ad creative](../sos-ad-creative/SKILL.md), and installed `core-web-vitals` when applicable |
| Accessibility, focus, contrast, semantics, or agent task completion | [accessibility](../sos-accessibility/SKILL.md), [visual design](../sos-visual-design/SKILL.md) |
| Best Practices, browser behavior, or changed client-side controls | [Hugo validation](../sos-hugo-validation/SKILL.md), [browser tools](../sos-build-browser-tool/SKILL.md) for affected utilities |
| Service worker, manifest, cached content, or offline navigation | [PWA validation](../sos-pwa-validation/SKILL.md) |
| Provider scripts, analytics, embed loading, CSP, or hosting proxies | [third-party integrations](../sos-third-party-integrations/SKILL.md) |
| Event counts or provider reporting | [analytics measurement](../sos-analytics-measurement/SKILL.md) |
| Contact or signup delivery | [form delivery](../sos-form-delivery/SKILL.md) |
| Search metadata, hrefs, structured data (JSON-LD and HTML Microdata), and Google rich results | [SEO metadata](../sos-seo-metadata/SKILL.md), [article links](../sos-article-links/SKILL.md), [link previews](../sos-link-previews/SKILL.md) for social cards |
| Agent discovery, forms, and registered tools | [agent discovery](../sos-agent-discovery/SKILL.md), [WebMCP](../sos-webmcp/SKILL.md) |

## Supplemental checklists

Follow the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill) for the matching reference.

- For cross-category review, use [web-quality-audit](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/web-quality-audit/SKILL.md).
- For loading and browser traces, use [performance](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/SKILL.md) and [core-web-vitals](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/core-web-vitals/SKILL.md).
- For keyboard and assistive technology, use [accessibility](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/accessibility/SKILL.md). For UI source, use [web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md) and read Vercel's bundled `references/command.md`.
- For crawlability and search metadata, use [seo](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/seo/SKILL.md).
- For browser security, compatibility and code quality, use [best-practices](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/best-practices/SKILL.md).

## Browser regression and performance budgets

Use the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification) for `playwright-skill` when building browser regression fixtures and `lighthouse` when adding approved performance assertions to CI.

- Repeat the affected task across affected browsers, viewports and shared routes. Check keyboard use, mobile wrapping and relevant error or empty states. Record browser, viewport, route and observed result.
- Apply budgets from the owning workflow or rule. Compare baseline and candidate under identical conditions for affected metrics, request count and transferred bytes. Without a budget, report measured deltas and known sources. Record device, cache, throttling and sample count.

## Site search regression checks

1. For search changes, test the affected locale's home and `/search/` surfaces. Inspect same-origin `/index.json`. Match a known published article's localized title and permalink, then find and open the result in-browser. Trace missing or incorrect entries to the [index template](../../../layouts/_default/index.json). If a deployed index appears stale, use [release validation](../sos-release-validation/SKILL.md).
2. Test typing, submission and keyboard navigation with the [shared search script](../../../static/js/search.js). Follow [rule 25](../../../.clinerules/25-web-accessibility.md) for focus and status feedback.
3. Load `?q=<term>&page=2` with a term yielding multiple pages. Follow pagination links, reload the resulting URL and verify query, displayed page and result links.
4. Test empty input, no matches and a failed index request. Verify loading clears and the next query retries after failure. Confirm queries and pagination reuse a successful index fetch within one page load.
5. For index or loading path changes, compare response size and requests against baseline.

## Related skills and standards

Reuse loaded guidance across linked skills. Choose by affected source.

- For content, use [article](../sos-write-article/SKILL.md), [course](../sos-build-course/SKILL.md) or [writeup](../sos-write-writeup/SKILL.md).
- For visual changes, use [covers](../sos-cover-images/SKILL.md), [inline evidence](../sos-inline-evidence/SKILL.md), [inline concepts](../sos-inline-concepts/SKILL.md), [charts](../sos-charts/SKILL.md), [graphs](../sos-graphs/SKILL.md) or [repository media generation](../sos-repo-media-generation/SKILL.md).
- For issues inside downloads, use [PDF](../sos-pdfs/SKILL.md) or [PowerPoint](../sos-powerpoints/SKILL.md). For artwork inside video embeds, use [YouTube thumbnails](../sos-youtube-thumbnails/SKILL.md).
- Use [University of Minnesota Web Standards and Best Practices](https://umarcomm.umn.edu/resources/web-standards-and-best-practices) as a supplemental checklist. Apply [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for the site's AA target and [WCAG 2.1](https://www.w3.org/TR/WCAG21/) when a requirement names 2.1.
- Verify Article eligibility with [Google Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article) and the [Rich Results Test](https://search.google.com/test/rich-results).
