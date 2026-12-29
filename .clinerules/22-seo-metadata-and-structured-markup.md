# SEO Metadata and Structured Markup

Use the [SEO metadata skill](../.agents/skills/sos-seo-metadata/SKILL.md) for authoring, audits, and validator guidance. Follow [rule 04](04-article-front-matter-and-media.md) for article fields, [rule 18](18-article-translations.md) for locale coverage, [rule 14](14-xml-feed-and-sitemap-validation.md) for XML, and [rule 15](15-hugo-internal-template-overrides-and-relative-urls.md) for Hugo escaping and URL behavior.

## Search metadata and routing

Use [sos-link-previews](../.agents/skills/sos-link-previews/SKILL.md) when
checking the Open Graph or X image, crop, or image description for a shared URL.
Use [sos-crawler-policy](../.agents/skills/sos-crawler-policy/SKILL.md) when
changing or auditing crawler groups, indexing directives, or sitemap exclusions.
Use [sos-search-indexing-operations](../.agents/skills/sos-search-indexing-operations/SKILL.md)
to trace submission receipts or investigate missing URLs in search.
Use [sos-seo-review](../.agents/skills/sos-seo-review/SKILL.md) for an independent
review of titles, canonicals, locale alternates, links, or markup.

| Surface | Owning source |
|---|---|
| Default HTML title and document language | [`themes/soshellofriend/layouts/_default/baseof.html`](../themes/soshellofriend/layouts/_default/baseof.html) and any layout title override |
| Description, canonical, `robots` and `googlebot` | [`layouts/partials/opengraph.html`](../layouts/partials/opengraph.html) |
| HTML language alternates and XML alternates | [`render-alternates.html`](../themes/soshellofriend/layouts/partials/render-alternates.html), invoked by [`extended_head.html`](../layouts/partials/extended_head.html), and [`layouts/sitemap.xml`](../layouts/sitemap.xml) |
| Crawler access and sitemap exclusions | [`layouts/_default/robots.txt`](../layouts/_default/robots.txt) and [`layouts/sitemap.xml`](../layouts/sitemap.xml) |

- Start with the page's localized `title` and `description`. Check the rendered description against the visible content and rule 04's site-specific truncation. For unexpected fallback text, trace the active section branch, page summary, and locale configuration.
- The head and Article schema default the canonical URL to `.Permalink` when `canonical` is absent or empty. Use a nonempty front-matter override only for a deliberate canonicalization decision. Verify one absolute canonical per normal indexable page. Distinct translated pages retain their locale's canonical URL. Cross-check sitemap entries, redirects, and any structured data URL identifying the same page.
- Compare the HTML and sitemap alternate sets. Verify absolute final URLs, actual equivalent content, self-references and return links for the participating locales. If `x-default` appears, check its intended fallback. Use each locale's own production config and output to verify which alternates publish.
- The `robotsdisallow` front-matter flag drives `noindex, nofollow` in the head. Audit crawl rules, sitemap inclusion, and hosting `X-Robots-Tag` headers as separate signals. When relying on `noindex` for public deindexing, verify crawler access to the directive.

## Search submission evidence

Check provider eligibility and the applicable property before submitting URLs.
The [Google Indexing API](https://developers.google.com/search/apis/indexing-api/v3/quickstart)
only supports eligible job postings and livestream pages. Use sitemaps and
authorized Search Console inspection for ordinary articles. Keep a submission
response separate from evidence of indexing or the selected canonical. Inspect
the [submission workflow](../.github/workflows/sitemap_submission.yml) without
dispatching it unless the user authorizes the operation.
Check per-host result lines from [the IndexNow helper](../tools/indexnow_submit.py).
The helper logs submission errors and its main function still returns zero.

## Structured markup

Use [rule 27](27-web-quality-and-lighthouse.md) for audit evidence and
[Google's Article documentation](https://developers.google.com/search/docs/appearance/structured-data/article)
for current Article eligibility and recommended fields.

- Start at [`layouts/partials/site_schema.html`](../layouts/partials/site_schema.html) for page and site entities. Check [`layouts/partials/schema/`](../layouts/partials/schema/) for specialized emitters and the active figure, video, and footer templates for body markup. Inspect the rendered page for duplicates or conflicts across JSON-LD and microdata.
- Publish each primary Article or BlogPosting in both JSON-LD and HTML Microdata. Resolve both from [`schema/article-data.html`](../layouts/partials/schema/article-data.html). Use the same type and canonical `#article` identifier in JSON-LD `@id` and Microdata `itemid`. Check headline, author, dates, image, and canonical URL across both formats in the minified production render.
- In [`schema/article-properties.html`](../layouts/partials/schema/article-properties.html), the scoped `meta` elements for `datePublished` and `dateModified` carry their values in `content`. The scoped `link` for `image` carries its URL in `href`. Read these attributes from the rendered Article scope. If an evidence extractor reports a missing value, inspect the element before reporting a markup defect.
- Use `itemprop="author"` on the nested `Person` scope in [`schema/article-byline.html`](../layouts/partials/schema/article-byline.html). Put `itemprop="name"` on the author's text and `itemprop="url"` on the profile link. Use the profile permalink plus `#person` as the shared author identifier when the profile exists. The footer author card repeats the visible byline without creating a separate structured-data entity.
- Listing cards link to the articles. [The list partial](../layouts/partials/schema/article-list.html) emits an ItemList in both formats from the cards actually shown, with matching IDs, positions, and absolute links for the current pagination URL. Cover and figure markup describe the image. Keep additional Article nodes out of those templates.
- For Article dates, use Hugo's resolved `.PublishDate` and `.Lastmod`. Convert to UTC before formatting RFC 3339 with `.UTC.Format "2006-01-02T15:04:05Z07:00"`. Omit zero dates. A date-only source resolves at midnight UTC with the site's Hugo defaults. Keep the visible label separate from the HTML `datetime` attribute. Test conversion with a source offset that crosses a UTC date boundary.
- Check headline, author and profile URL, representative crawlable image, and applicable publication and modification dates against the actual article. A general site banner belongs in social fallbacks. Omit an Article image when the page lacks a sourced representative image. Keep image licensing and credits with the actual image metadata.
- Match Schema.org types to the visible page and current Google documentation for the feature you intend to support. Use verified authors, dates, assets, and other values. Keep identity references consistent across emitters, including the author `Person` ID used by `Organization.founder`. Omit optional properties when the source lacks evidence.
- For new JSON-LD, build a `dict` or `slice` in the owning template and serialize with `jsonify | safeJS` as shown in rule 15. Keep the encoder's default HTML escaping. Apply `safeJS` to the serialized JSON. Parse every emitted block and check the top-level type so a double-encoded string fails validation. Derive expected entities from the page type and active emitters.
- Use a targeted render for a page-level change. For shared schema, metadata, or routing changes, follow [rule 08](08-clinerules-maintenance.md) and check representative production-config output. Record Schema.org validation and Google feature validation separately when running external checks.
- In the [Rich Results Test](https://search.google.com/test/rich-results), record the tested URL, crawl status, feature, and each issue's entity, field, and severity. Record the UTC test time. A saved report reflects its original crawl. Use a fresh public URL test after deployment to check Google-visible output.
