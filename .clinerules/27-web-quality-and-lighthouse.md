# Website Quality and Lighthouse Audits

Coordinate Lighthouse, web standards and cross-category checks with [sos-web-quality](../.agents/skills/sos-web-quality/SKILL.md).
Scope builds under [rule 08](08-clinerules-maintenance.md) and [Hugo validation](../.agents/skills/sos-hugo-validation/SKILL.md).

- Assign independent reviewers to specific findings or site areas with [sos-website-review](../.agents/skills/sos-website-review/SKILL.md).
- Check service workers, manifest and offline behavior with [sos-pwa-validation](../.agents/skills/sos-pwa-validation/SKILL.md).
- Check provider scripts, embeds, analytics, CSP and hosting proxies with [sos-third-party-integrations](../.agents/skills/sos-third-party-integrations/SKILL.md).
- Verify event counts and reports with [sos-analytics-measurement](../.agents/skills/sos-analytics-measurement/SKILL.md).
  Record property, time window, metric unit and filters. Separate synthetic browser evidence,
  provider reports and performance results. Follow [rule 16](16-client-side-tools.md) for tool input and activation.

## Reproduce the audit

### Scope and settings

- Record URL, locale, revision or deployment, audited state, UTC time, browser and
  Lighthouse versions, mode, device, throttling and cache state. Match before/after settings.
- For shared changes compare affected home, listing, article and tool routes.
  Include pagination and a translated route when affected. Test mobile and desktop when both apply.
  Use navigation audits for load behavior. Test relevant interactive states separately.

### Run and interpret

- Use installed categories and audit IDs. Select applicable DevTools categories.
  For CLI runs, verify flags with `lighthouse --help` and save outside the checkout
  using an absolute report path, e.g.
  `lighthouse "$AUDIT_URL" --output=json --output-path="$AUDIT_REPORT"`.
- Inspect final URL, runtime errors and audit details before comparing scores.
  Separate manual, unavailable and inapplicable audits. Verify underlying rendered markup,
  requests or interaction. Scores describe only the audited state and run.

### Homepage 503 responses

- Repeat ordinary GET and GET with `Sec-Purpose: prefetch` for affected assets and destinations.
  Cloudflare Speed Brain returns empty 503 responses outside its edge cache.
- Inspect the `Speculation-Rules` response header and browser initiator. Netlify serves
  `/speculation/home.rules` for `/` to suppress edge-injected speculation there.
- Verify service-worker registration and offline navigation separately from browser
  speculation. Register after load and handle already-complete documents.

## Route findings

### Performance

- Repeat lab runs under one preset and report medians. Inspect LCP element and load path,
  layout-shift sources, main-thread work, images, fonts and third-party requests.
- Use available CrUX or PageSpeed Insights field data for LCP, INP and CLS.
  Report URL versus origin coverage and missing data.
- For media or ads follow [rule 09](09-hugo-shortcodes-and-partials.md),
  [rule 13](13-image-webp-conversion-pipeline.md) and [rule 07](07-ad-cta-guidelines.md).

### Accessibility

Follow [rule 25](25-web-accessibility.md) for WCAG 2.2 AA, keyboard, screen-reader
and task-flow checks. Apply [WCAG 2.1](https://www.w3.org/TR/WCAG21/) when required.
Automation covers only some criteria. Check [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
conformance scope, including full pages and complete processes.

### Best Practices

- Inspect reported console and network failures, HTTPS, mixed content, browser compatibility,
  image rendering and flagged dependencies or headers. Where hosting falls within scope,
  verify security headers on the effective public response.
- Apply [rule 16](16-client-side-tools.md) to affected client-side utilities and
  [rule 21](21-visual-design.md) to relevant UI checks.

### SEO and discoverability

Follow [rule 22](22-seo-metadata-and-structured-markup.md) for canonicals, crawl directives
and structured data, [rule 06](06-link-verification.md) for destinations and
[rule 14](14-xml-feed-and-sitemap-validation.md) for XML. Run the Rich Results Test separately from Lighthouse SEO.

### Agentic browsing

Follow [rule 23](23-agent-discovery-files.md) for discovery files, [rule 25](25-web-accessibility.md)
for agent tasks and [rule 26](26-webmcp.md) for browser tools. Verify each supported feature
against the deployed or rendered origin and installed Lighthouse version.

### Standards and markup checks

- Use [Chrome Lighthouse](https://developer.chrome.com/docs/lighthouse) for audit definitions
  and [Core Web Vitals](https://web.dev/articles/vitals) for thresholds and field interpretation.
  Supplement with the [University of Minnesota web standards checklist](https://umarcomm.umn.edu/resources/web-standards-and-best-practices).
- For markup issues, validate affected HTML with [Nu HTML Checker](https://validator.github.io/validator/)
  or equivalent. Verify browser behavior.
