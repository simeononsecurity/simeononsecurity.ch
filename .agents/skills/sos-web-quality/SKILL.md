---
name: sos-web-quality
description: "Plan, run, and verify Lighthouse and web standards audits for the SimeonOnSecurity Hugo site. Use for performance, accessibility, Best Practices, SEO, agentic browsing, and cross-category release or regression checks, including on-site search."
---

# Website quality audits

Read [Cline rule 27](../../../.clinerules/27-web-quality-and-lighthouse.md) for site targets, evidence requirements, and routing. Use the specialist skill for a single finding. Load this skill when running Lighthouse or coordinating checks across categories.

Use [website review](../sos-website-review/SKILL.md) to assign independent
reviewers across content, build output, and public behavior.

1. Record the reported URL or source revision, page type, locale, viewport, affected state, and audit IDs. For shared changes, sample affected page types, include a translated route when available, and choose a neighboring route for comparison. Add a paginated URL when changing listing templates.
2. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to render the appropriate config and inspect the shipped output. Record whether each run used a local build, preview, or public deployment. Compare runs against the same fixture, including browser, Lighthouse version, preset, throttling, cache, and consent state.
3. Run applicable categories from the [Chrome Lighthouse documentation](https://developer.chrome.com/docs/lighthouse). Use Chrome DevTools for interactive audits or an installed Lighthouse CLI for repeatable navigation audits. A CLI example appears in rule 27. Save HTML or JSON evidence outside the repository. Record unavailable categories, manual audits, and audits marked not applicable.
4. Trace each finding to its source. Use the relevant skills below for diagnosis and repair. Report failed audit IDs, impact, affected routes, and exceptions. For performance, repeat comparable lab runs and report the median. Record public field data separately.
5. Re-run the failing checks after an authorized fix. Verify representative user tasks and the affected metadata or response behavior. Report actual results, UTC timestamps, and any pending live verification.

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

Use the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill) to load the matching reference.

- Use [web-quality-audit](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/web-quality-audit/SKILL.md) for cross-category review.
- Use [performance](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/performance/SKILL.md) and [core-web-vitals](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/core-web-vitals/SKILL.md) for loading and browser traces.
- Use [accessibility](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/accessibility/SKILL.md) for keyboard and assistive technology and
  [web-design-guidelines](https://github.com/vercel-labs/agent-skills/blob/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines/SKILL.md) for UI source. Read Vercel's bundled `references/command.md`.
- Use [seo](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/seo/SKILL.md) for crawlability and search metadata.
- Use [best-practices](https://github.com/addyosmani/web-quality-skills/blob/afa8da942115f2961fdbfa80807ea0b232ff6c00/skills/best-practices/SKILL.md) for browser security, compatibility, and code quality.

## Browser regression and performance budgets

Use the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification) for `playwright-skill` when building browser regression fixtures and `lighthouse` when adding approved performance assertions to CI.

- Choose browsers, viewports, and shared routes affected by the change. Repeat
  the affected task on each, including keyboard, mobile wrapping, and relevant
  error or empty states. Record the browser, viewport, route, and observed result.
- Apply existing budgets in the owning workflow or rule. Compare baseline and
  candidate under the same conditions for affected metrics, request count, and
  transferred bytes. Where no budget exists, report measured deltas and known
  sources. Record the device, cache, throttling, and sample count.

## Site search regression checks

1. For a search change, use the affected locale's home and `/search/` surfaces. Inspect `/index.json` from the same origin. Match a known published article to its localized title and permalink, then find and open the result in the browser. Trace missing or incorrect entries to the [index template](../../../layouts/_default/index.json).
2. With the [shared search script](../../../static/js/search.js), check typing, submit, and keyboard navigation. Load `?q=<term>&page=2` with a term yielding multiple pages, use the pagination links, then reload the reflected URL. Verify the query, displayed page, and result links. Follow [rule 25](../../../.clinerules/25-web-accessibility.md) for focus and status feedback.
3. Check empty input, no matches, and a failed index request. Verify the loading state clears and a subsequent query retries after failure. Confirm queries and pagination within one page load reuse the successful index fetch. If the index or loading path changed, compare response size and requests against the baseline. Use [release validation](../sos-release-validation/SKILL.md) when a deployed index appears stale.

## Related skills and standards

For affected content, use the [article](../sos-write-article/SKILL.md), [course](../sos-build-course/SKILL.md), or [writeup](../sos-write-writeup/SKILL.md) skill for the owning source. For visual source changes, use [covers](../sos-cover-images/SKILL.md), [inline evidence](../sos-inline-evidence/SKILL.md), [inline concepts](../sos-inline-concepts/SKILL.md), [charts](../sos-charts/SKILL.md), [graphs](../sos-graphs/SKILL.md), or [repository media generation](../sos-repo-media-generation/SKILL.md) as applicable. Use [PDF](../sos-pdfs/SKILL.md) or [PowerPoint](../sos-powerpoints/SKILL.md) for issues inside a download. Use [YouTube thumbnails](../sos-youtube-thumbnails/SKILL.md) for artwork inside an affected video embed. Reuse loaded guidance across linked skills.

Use the [University of Minnesota Web Standards and Best Practices](https://umarcomm.umn.edu/resources/web-standards-and-best-practices) as a supplementary checklist. Use [WCAG 2.2](https://www.w3.org/TR/WCAG22/) for the site's AA target and [WCAG 2.1](https://www.w3.org/TR/WCAG21/) when an applicable requirement names 2.1. Use [Google Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article) and the [Rich Results Test](https://search.google.com/test/rich-results) for Article eligibility.
