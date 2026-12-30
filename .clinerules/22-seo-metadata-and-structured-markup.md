# SEO Metadata and Structured Markup

Use the [SEO metadata skill](../.agents/skills/sos-seo-metadata/SKILL.md) for authoring, audits, and validator guidance. Follow [rule 04](04-article-front-matter-and-media.md) for article fields, [rule 18](18-article-translations.md) for locale coverage, [rule 14](14-xml-feed-and-sitemap-validation.md) for XML, and [rule 15](15-hugo-internal-template-overrides-and-relative-urls.md) for Hugo escaping and URL behavior.

## Search metadata and routing

- Check each shared URL’s Open Graph or X image, crop and image description with [sos-link-previews](../.agents/skills/sos-link-previews/SKILL.md).
- Audit or change crawler groups, indexing directives and sitemap exclusions with [sos-crawler-policy](../.agents/skills/sos-crawler-policy/SKILL.md).
- Trace submission receipts or missing search URLs with [sos-search-indexing-operations](../.agents/skills/sos-search-indexing-operations/SKILL.md).
- Review titles, canonicals, locale alternates, links and markup independently with [sos-seo-review](../.agents/skills/sos-seo-review/SKILL.md).

| Surface | Owning source |
|---|---|
| Default HTML title and document language | [`themes/soshellofriend/layouts/_default/baseof.html`](../themes/soshellofriend/layouts/_default/baseof.html) and any layout title override |
| Description, `robots` and `googlebot` | [`layouts/partials/opengraph.html`](../layouts/partials/opengraph.html) |
| Canonical, Open Graph URL and HTML alternates | [`seo/page-head.html`](../layouts/partials/seo/page-head.html) |
| Shared locale alternate set | [`seo/alternate-urls.html`](../layouts/partials/seo/alternate-urls.html), used in HTML and [`layouts/sitemap.xml`](../layouts/sitemap.xml) |
| Crawler access and sitemap exclusions | [`layouts/_default/robots.txt`](../layouts/_default/robots.txt) and [`layouts/sitemap.xml`](../layouts/sitemap.xml) |

### Verify rendered metadata

- **Copy**. Start with localized `title` and `description`. Compare rendered description
  with visible content and rule 04 truncation. Trace unexpected fallbacks through
  active section branch, page summary and locale config.
- **Canonical**. Head and Article schema default to `.Permalink` for absent or empty
  `canonical`. Set nonempty front matter overrides only deliberately. Verify one absolute
  canonical per normal indexable page. Keep locale-specific canonicals for distinct translations.
  Cross-check sitemap entries, redirects and structured data URLs identifying the page.
  Paginated listings pass the active paginator from the list layout to the uncached
  head block. Expose one self-canonical URL on each pager. Emit locale alternates on
  later pages only when equivalent localized pages form a reciprocal set.
- **Alternates**. Compare HTML and sitemap sets using each locale's production config
  and output. Verify publication, absolute final URLs, equivalent content, self-references,
  return links and intended `x-default` fallback where present.
  Resolve a sibling's route with its own front matter. An English slug override does
  not change translated routes. Rebuild linked locale artifacts after changing a
  translated permalink, canonical or publication status.
- **Indexing**. Front matter `robotsdisallow` sets head `noindex, nofollow`. Audit crawl rules,
  sitemap inclusion and host `X-Robots-Tag` headers separately. For public deindexing
  via `noindex`, confirm crawlers reach the directive.

## Search submission evidence

- Check provider eligibility and property before submission. The [Google Indexing API](https://developers.google.com/search/apis/indexing-api/v3/quickstart)
  supports only eligible job postings and livestream pages. Use sitemaps and authorized
  Search Console inspection for ordinary articles.
- Inspect the [submission workflow](../.github/workflows/sitemap_submission.yml).
  Dispatch only with user authorization. Review [IndexNow helper](../tools/indexnow_submit.py)
  results per host. Its main function returns zero even after logging submission errors.
- Separate submission responses from proof of indexing or selected canonical.

## Structured markup

Use [rule 27](27-web-quality-and-lighthouse.md) for audit evidence and
[Google's Article documentation](https://developers.google.com/search/docs/appearance/structured-data/article)
for current Article eligibility and recommended fields.

### Identify emitters and entities

- Start with [`layouts/partials/site_schema.html`](../layouts/partials/site_schema.html)
  for page and site entities. Check [`layouts/partials/schema/`](../layouts/partials/schema/)
  for specialized emitters and active figure, video and footer templates for body markup.
  Inspect rendered JSON-LD and microdata for duplicates and conflicts.
- Match Schema.org types to visible content and current Google feature documentation.
  Verify authors, dates, assets and other values. Omit unsupported optional properties.
  Align identity references across emitters, including the author `Person` ID in `Organization.founder`.
- Link listing cards to articles. [The list partial](../layouts/partials/schema/article-list.html)
  emits ItemList in both formats from visible cards only. Match IDs, positions and absolute
  links for the current pagination URL. Cover and figure markup describe images.
  Exclude extra Article nodes from list, cover and figure templates.

### Match Article formats

Publish each primary Article or BlogPosting in JSON-LD and HTML Microdata from
[`schema/article-data.html`](../layouts/partials/schema/article-data.html).
Match type and canonical `#article` identifier across JSON-LD `@id` and Microdata `itemid`.
Compare headline, author, dates, image and canonical URL across both in minified production output.

- **Properties**. In the rendered Article scope from [`schema/article-properties.html`](../layouts/partials/schema/article-properties.html),
  read `datePublished` and `dateModified` from `meta` attribute `content`, and `image`
  from `link` attribute `href`. Inspect elements before reporting extractor omissions as defects.
- **Byline**. In [`schema/article-byline.html`](../layouts/partials/schema/article-byline.html),
  set `itemprop="author"` on nested `Person`, `itemprop="name"` on author text
  and `itemprop="url"` on the profile link. Where available, use profile permalink
  plus `#person` as shared author ID. Repeat the visible byline in the footer card
  without creating another entity.
- **Dates**. Use Hugo's resolved `.PublishDate` and `.Lastmod`. Omit zero dates.
  Convert to UTC before RFC 3339 formatting with `.UTC.Format "2006-01-02T15:04:05Z07:00"`.
  Site defaults resolve date-only sources at midnight UTC. Separate visible labels
  from HTML `datetime`. Test an offset crossing a UTC date boundary.
- **Evidence**. Check headline, author, profile URL, crawlable representative image
  and applicable publication and modification dates against the article. Reserve
  general site banners for social fallbacks. Omit Article images without a sourced
  representative image. Keep licensing and credits in the image metadata.

### Validate serialization and output

- Build new JSON-LD as a `dict` or `slice` in the owning template. Serialize with
  `jsonify | safeJS` per rule 15. Preserve default HTML escaping. Apply `safeJS` after
  serialization. Parse every block and check top-level type to reject double-encoded
  strings. Derive expected entities from page type and active emitters.
- Use a targeted render for page-level changes. For shared schema, metadata or routing changes, follow
  [rule 08](08-clinerules-maintenance.md) and check representative production-config output.
  Record external Schema.org and Google feature validation separately.
- In the [Rich Results Test](https://search.google.com/test/rich-results), log UTC test time,
  URL, crawl status, feature and each issue's entity, field and severity. Saved reports
  reflect original crawls. After deployment, retest the public URL for Google-visible output.
