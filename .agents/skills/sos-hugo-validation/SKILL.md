---
name: sos-hugo-validation
description: "Validate or troubleshoot SimeonOnSecurity Hugo rendering, shortcodes, metadata, feeds, sitemaps, and asset URLs. Select targeted or production-config builds according to the changed surface."
---

## Read first

Read `.clinerules/08-clinerules-maintenance.md` for build scope, rule 09 for templates and shortcodes, and rule 15 for rendering failures and release boundaries. Read rule 14 for XML outputs or dates, rule 13 for image conversion, and rule 07 for ad assets only when relevant.

## Choose the check

- Taxonomy path or Netlify filename fixes: rebuild with the CI locale config and run `bash tools/check_netlify_paths.sh <publish-directory>`. Verify the replacement term page and its article links. Check `tags` and `genre` under [rule 04](../../../.clinerules/04-article-front-matter-and-media.md#front-matter) when tracing an unsafe path.
- Ordinary Markdown or documentation: source checks and a targeted render when useful. Do not launch a full multilingual build by default.
- Shared templates, CSS/JS, configuration, output formats, or resource processing: follow the canonical build requirements and inspect representative rendered pages.
- XML: use the real CI language config and workflow flags. Follow [XML feed maintenance](../sos-xml-feed-maintenance/SKILL.md) for diagnostics and semantic checks.

Inspect the applicable workflow before choosing flags. Put test output and logs outside the source tree. Do not clear caches or restore broad directories without first preserving unrelated changes. A minimal isolated reproduction diagnoses one mechanism; it does not establish a full production build passed.

## Inspect outcomes

Check exit status and logs, then the expected markup. A successful build alone does not establish correct behavior. Verify the rendered image targets, requested YouTube player, TOC anchors, canonical and social metadata, and relevant page/section differences.

Parse JSON-LD with a strict JSON parser. Reject a double-encoded string as well as invalid JSON. Derive expected schema types from the page and active templates. For Article, BlogPosting, and article ItemList output, require both JSON-LD and HTML Microdata. Compare JSON-LD `@id` with Microdata `itemid`. Check scoped author, date, image, and URL properties on articles and ordered card URLs on each sampled listing page. HTML parsers must handle unquoted and valueless attributes in minified output.

For feeds, verify absolute URLs, each feed's own self-link, news dates/titles, sitemap exclusions, and distinct image derivatives. Confirm rendered modification dates when GitInfo is enabled. Compare pages at several URL depths when investigating path rewriting.

For a source/output mismatch, use [Hugo layout changes](../sos-hugo-layout-changes/SKILL.md) to trace active templates and cached partials. Reproduce the suspected Hugo mechanism in a small temporary project before changing shared settings. Read the relevant diagnostic section of rule 14 or 15.

## Configuration edits

- A TOML table header such as `[pagination]` takes every following key until the next header, so a table added among top-level keys silently moves those keys into it. Add a new table after the last top-level key, directly before an existing `[table]`, or merge it into an existing table of the same name.
- Prove a config migration with `hugo config` before and after the edit, using the CI language config. Diff the two outputs: only the intended key may change, and the deprecation warning must be gone. Then render one language to a temporary destination.

## Hosting: headers and redirects

- Before claiming the site does or does not send a header, read the live response with `curl -sI https://simeononsecurity.com/`. `x-nf-request-id` identifies the Netlify origin and `cf-ray` the Cloudflare edge. `netlify.toml` `[[headers]]` apply on Netlify. `[build.processing] skip_processing` only disables asset optimization and has no effect on headers.
- In `static/_redirects` the first matching rule wins. A host-scoped rule needs the full `https://host/path` form and must come before that host's `/*` wildcard. Without both, the rule never fires, so check this before editing or adding host rules.
- A non-forced rule (no `!`) applies only when no file exists at that path. Use it for retired assets after deleting the file.

## Finish

Report exactly which output and build configuration passed, and any remaining limitation. Do not change `bump.md` unless rule 15's two-condition policy applies. A commit does not prove deployment; push, deployment, and cache purge remain within the user's authorized scope.

Use [release validation](../sos-release-validation/SKILL.md) when the task needs CI, hosting, or public route evidence.

Use [web quality](../sos-web-quality/SKILL.md) when a finding depends on browser audits or user flows. For Article markup, follow [SEO metadata](../sos-seo-metadata/SKILL.md) and check the rendered JSON-LD and microdata against the visible page.
