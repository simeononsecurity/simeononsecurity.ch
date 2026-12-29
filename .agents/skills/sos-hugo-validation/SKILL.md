---
name: sos-hugo-validation
description: "Validate or troubleshoot SimeonOnSecurity Hugo rendering, shortcodes, metadata, feeds, sitemaps, and asset URLs. Select targeted or production-config builds according to the changed surface."
---

## Read first

Read `.clinerules/08-clinerules-maintenance.md` for build scope, rule 09 for templates and shortcodes, and rule 15 for rendering failures and release boundaries. Read other rules only as relevant. Use 14 for XML or dates, 13 for image conversion and 07 for ad assets.

## Choose the check

Inspect the applicable workflow before choosing flags. Store test output and logs outside the source tree. Preserve unrelated changes before clearing caches or restoring broad directories. An isolated reproduction diagnoses one mechanism without proving a full production build passed.

- For ordinary Markdown or documentation, check source and render selectively when useful. Avoid full multilingual builds by default.
- For shared templates, CSS/JS, configuration, output formats or resource processing, follow canonical build requirements and inspect representative rendered pages.
- For taxonomy path or Netlify filename fixes, rebuild with the CI locale config. Run `bash tools/check_netlify_paths.sh <publish-directory>`. Verify the replacement term page and its article links. Trace unsafe paths through `tags` and `genre` under [rule 04](../../../.clinerules/04-article-front-matter-and-media.md#front-matter).
- For XML, use the actual CI language config and workflow flags. Follow [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md) for diagnostics and semantic checks.

## Inspect outcomes

1. Check exit status and logs, then verify markup even after success. Inspect rendered image targets, requested YouTube player, TOC anchors, canonical and social metadata and relevant page/section differences. Use [web quality](../sos-web-quality/SKILL.md) for browser audits or user flows.
2. Derive expected schema types from page and active templates. Parse JSON-LD strictly. Reject invalid JSON and double-encoded strings. Use HTML parsers supporting unquoted and valueless attributes in minified output.
3. Require both JSON-LD and HTML Microdata for Article, BlogPosting and article ItemList output. Compare JSON-LD `@id` with Microdata `itemid`. Check scoped author, date, image and URL properties on articles and ordered card URLs on each sampled listing page. For Article, follow [SEO metadata](../sos-seo-metadata/SKILL.md) and compare both rendered formats with the visible page.
4. For feeds, verify absolute URLs, each feed's own self-link, news dates and titles, sitemap exclusions and distinct image derivatives. With GitInfo enabled, confirm rendered modification dates. For path rewriting, compare pages at several URL depths.
5. For source/output mismatches, read the relevant diagnostics in rule 14 or 15. Trace active templates and cached partials with [Hugo layout changes](../sos-hugo-layout-changes/SKILL.md). Reproduce the suspected Hugo mechanism in a small temporary project before changing shared settings.

## Configuration edits

- TOML headers such as `[pagination]` absorb all keys until the next header, silently moving intervening top-level keys. Add tables after the last top-level key, directly before an existing `[table]`, or merge into the same named table.
- For migrations, run `hugo config` with the CI language config before and after editing. Diff outputs. Only the intended key may change and the deprecation warning must disappear. Then render one language to a temporary destination.

## Hosting: headers and redirects

- Before claiming header presence or absence, inspect `curl -sI https://simeononsecurity.com/`. Identify Netlify origin by `x-nf-request-id` and Cloudflare edge by `cf-ray`. Netlify applies `netlify.toml` `[[headers]]`. The `[build.processing] skip_processing` setting disables only asset optimization, leaving headers unchanged.
- In `static/_redirects`, first match wins. Before editing or adding host rules, check full `https://host/path` form and placement before the host's `/*` wildcard. Both conditions must hold for a host rule to fire.
- A non-forced rule (no `!`) applies only where no file exists. Use one for retired assets after deleting the file.

## Finish

Use [release validation](../sos-release-validation/SKILL.md) for CI, hosting or public route evidence. Report exact passing output, build configuration and remaining limits. Change `bump.md` only under rule 15's two-condition policy. A commit alone does not prove deployment. Push, deploy and purge caches only within user authorization.
