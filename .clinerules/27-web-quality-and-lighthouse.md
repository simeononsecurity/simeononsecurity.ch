# Website Quality and Lighthouse Audits

Use [sos-web-quality](../.agents/skills/sos-web-quality/SKILL.md) to coordinate
Lighthouse, web standards, and cross-category checks. Follow [rule 08](08-clinerules-maintenance.md)
and [Hugo validation](../.agents/skills/sos-hugo-validation/SKILL.md) to scope the build.
Use [sos-website-review](../.agents/skills/sos-website-review/SKILL.md) when
assigning independent reviewers to specific audit findings or site surfaces.

Use [sos-pwa-validation](../.agents/skills/sos-pwa-validation/SKILL.md) for
service worker, manifest, and offline behavior. Use
[sos-third-party-integrations](../.agents/skills/sos-third-party-integrations/SKILL.md)
for provider scripts, embeds, analytics, CSP, or hosting proxies.

Use [sos-analytics-measurement](../.agents/skills/sos-analytics-measurement/SKILL.md)
when verifying event counts or reports. Record the property, time window, metric
unit, and filters. Keep synthetic browser evidence, provider reports, and
performance audit results distinct. Follow [rule 16](16-client-side-tools.md)
for tool input and activation.

## Reproduce the audit

- When the homepage audit reports 503s for assets and destinations, repeat an
  ordinary GET and a GET with `Sec-Purpose: prefetch`. Cloudflare Speed Brain
  returns an empty 503 for destinations outside its edge cache. Check the
  response's `Speculation-Rules` header and the browser initiator. Netlify
  serves `/speculation/home.rules` for `/` to suppress the edge-injected
  speculation there. Keep service-worker registration and offline navigation
  separate from browser speculation when verifying the homepage. Register the
  service worker after load and handle an already-complete document.

- Record the URL, locale, revision or deployment, audited state, UTC run time,
  browser and Lighthouse versions, mode, device, throttling, and cache state.
  Use the same settings for before and after comparisons. Check mobile and
  desktop when a change affects both. Use navigation audits for load behavior
  and test relevant interactive states separately.
- Use the categories and audit IDs exposed by the installed version.
  In DevTools, select the applicable categories. With an installed CLI, check
  supported flags with `lighthouse --help` and save output outside the checkout.
  For example, run
  `lighthouse "$AUDIT_URL" --output=json --output-path="$AUDIT_REPORT"`
  with an absolute report path. Inspect the final URL, runtime errors, and audit
  details before comparing scores. Record manual, unavailable, and inapplicable
  audits separately.
- For a shared change, compare affected home, listing, article, or tool routes as
  applicable. Include pagination and a translated route when affected. Check
  the actual rendered markup, network requests, or user interaction behind a
  result. Treat Lighthouse scores as evidence for the audited run and state.

## Route findings

| Surface | Owning checks |
|---|---|
| Performance | Compare repeated lab runs using the same preset and report medians. Inspect the LCP element and its loading path, layout-shift sources, main-thread work, images, fonts, and third-party requests. Use available CrUX or PageSpeed Insights field data for LCP, INP, and CLS. Note URL versus origin coverage and missing field data. Follow [rule 09](09-hugo-shortcodes-and-partials.md), [rule 13](13-image-webp-conversion-pipeline.md), and [rule 07](07-ad-cta-guidelines.md) for affected media or ads. |
| Accessibility | Follow [rule 25](25-web-accessibility.md) for WCAG 2.2 AA, keyboard, screen reader, and task-flow checks. Use [WCAG 2.1](https://www.w3.org/TR/WCAG21/) when the audit's governing requirement specifies it. Automated scores cover a subset of conformance criteria. |
| Best Practices | Inspect reported console and network failures, HTTPS and mixed content, browser compatibility, image rendering, and flagged dependencies or headers. Verify security headers on the effective public response when hosting is in scope. Use [rule 16](16-client-side-tools.md) for affected client-side utilities and [rule 21](21-visual-design.md) for relevant UI checks. |
| SEO and discoverability | Follow [rule 22](22-seo-metadata-and-structured-markup.md) for canonical URLs, crawl directives, and structured data, [rule 06](06-link-verification.md) for destinations, and [rule 14](14-xml-feed-and-sitemap-validation.md) for XML. Run the Rich Results Test separately from Lighthouse SEO. |
| Agentic browsing | Follow [rule 23](23-agent-discovery-files.md) for discovery files, [rule 25](25-web-accessibility.md) for agent tasks, and [rule 26](26-webmcp.md) for browser tools. Verify each supported feature against the deployed or rendered origin and the installed Lighthouse version. |

Use [Chrome Lighthouse](https://developer.chrome.com/docs/lighthouse) for audit
definitions, [Core Web Vitals](https://web.dev/articles/vitals) for metric
thresholds and field interpretation, and the [University of Minnesota web
standards checklist](https://umarcomm.umn.edu/resources/web-standards-and-best-practices)
as supplementary guidance. For a markup issue, validate the actual affected
HTML with the [Nu HTML Checker](https://validator.github.io/validator/) or an equivalent
and verify behavior in the browser. Consult [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
for conformance scope, including full pages and complete processes.
