# SEO Metadata and Structured Markup

Use the [SEO metadata skill](../.agents/skills/sos-seo-metadata/SKILL.md) for authoring, audits, and validator guidance. Follow [rule 04](04-article-front-matter-and-media.md) for article fields, [rule 18](18-article-translations.md) for locale coverage, [rule 14](14-xml-feed-and-sitemap-validation.md) for XML, and [rule 15](15-hugo-internal-template-overrides-and-relative-urls.md) for Hugo escaping and URL behavior.

## Search metadata and routing

| Surface | Owning source |
|---|---|
| Default HTML title and document language | [`themes/soshellofriend/layouts/_default/baseof.html`](../themes/soshellofriend/layouts/_default/baseof.html) and any layout title override |
| Description, canonical, `robots` and `googlebot` | [`layouts/partials/opengraph.html`](../layouts/partials/opengraph.html) |
| HTML language alternates and XML alternates | [`render-alternates.html`](../themes/soshellofriend/layouts/partials/render-alternates.html), invoked by [`extended_head.html`](../layouts/partials/extended_head.html), and [`layouts/sitemap.xml`](../layouts/sitemap.xml) |
| Crawler access and sitemap exclusions | [`layouts/_default/robots.txt`](../layouts/_default/robots.txt) and [`layouts/sitemap.xml`](../layouts/sitemap.xml) |

- Start with the page's localized `title` and `description`. Check the rendered description against the visible content and rule 04's site-specific truncation. For unexpected fallback text, trace the active section branch, page summary, and locale configuration.
- The head defaults the canonical URL to `.Permalink`. Use the `canonical` front-matter override only for a deliberate canonicalization decision. Verify one absolute canonical per normal indexable page. Distinct translated pages retain their locale's canonical URL. Cross-check sitemap entries, redirects, and any structured data URL identifying the same page.
- Compare the HTML and sitemap alternate sets. Verify absolute final URLs, actual equivalent content, self-references and return links for the participating locales. If `x-default` appears, check its intended fallback. Use each locale's own production config and output to verify which alternates publish.
- The `robotsdisallow` front-matter flag drives `noindex, nofollow` in the head. Audit crawl rules, sitemap inclusion, and hosting `X-Robots-Tag` headers as separate signals. When relying on `noindex` for public deindexing, verify crawler access to the directive.

## Structured markup

- Start at [`layouts/partials/site_schema.html`](../layouts/partials/site_schema.html) for page and site entities. Check [`layouts/partials/schema/`](../layouts/partials/schema/) for specialized emitters and the active figure, video, and footer templates for body markup. Inspect the rendered page for duplicates or conflicts across JSON-LD and microdata.
- Match Schema.org types to the visible page and current Google documentation for the feature you intend to support. Use verified authors, dates, assets, and other values. Keep identity references consistent across emitters, including the author `Person` ID used by `Organization.founder`. Omit optional properties when the source lacks evidence.
- For new JSON-LD, build a `dict` or `slice` in the owning template and serialize with `jsonify | safeJS` as shown in rule 15. Keep the encoder's default HTML escaping. Apply `safeJS` to the serialized JSON. Parse every emitted block and check the top-level type so a double-encoded string fails validation. Derive expected entities from the page type and active emitters.
- Use a targeted render for a page-level change. For shared schema, metadata, or routing changes, follow [rule 08](08-clinerules-maintenance.md) and check representative production-config output. Record Schema.org validation and Google feature validation separately when running external checks.
