# Agent Discovery Files

Use the [agent discovery skill](../.agents/skills/sos-agent-discovery/SKILL.md)
for authoring, audits, and validation. Its references cover the upstream formats
and Lighthouse checks.

## Site paths and publishing

- Edit [`static/llms.txt`](../static/llms.txt) and
  [`static/llms-full.txt`](../static/llms-full.txt) for the corresponding root
  URLs. For shared files, verify the built output on each affected origin.
  Check locale links against the active Hugo configs and published routes.
- If adding `/.well-known/ard.json`, check
  [`static/_redirects`](../static/_redirects). Its forced Netlify rewrite
  serves `/well-known/:splat` for `/.well-known/*`, even when the dotted source
  exists. Put the rewrite's target in `static/well-known/` while the rule
  applies. Verify the response through the actual hosting route.
- If using `Agentmap:`, inspect both [`static/robots.txt`](../static/robots.txt)
  and [the Hugo robots template](../layouts/_default/robots.txt). The static
  file takes precedence in the documented build. Keep the directive consistent
  across both sources and confirm the served response. Follow
  [rule 22](22-seo-metadata-and-structured-markup.md) for crawler policy.
- Advertise only approved public content and resources. Keep drafts, credentials,
  internal URLs, and private tools out of files and headers.

## llms.txt and related text files

- For proposal conformance, start with one H1 naming the site or section. Follow
  with an optional summary blockquote, an optional `Base URL:` line, and any
  brief context before H2 sections of Markdown link lists. Use descriptive link
  text and short notes. Resolve relative links against `Base URL:` when supplied
  or against the fetched file URL otherwise.
- Keep the index curated. Prefer verified Markdown equivalents when the site
  publishes them. If advertising Markdown or context with HTML links or HTTP
  headers, use `rel="alternate" type="text/markdown"` for the Markdown page
  and `rel="describedby"` for its covering `llms.txt`. Verify both destinations.
- Keep `llms-full.txt` as an optional expanded companion. Check shared facts
  and routes against the short index. Use sitemaps for URL inventories and
  `robots.txt` for crawler directives.
- Lighthouse checks retrieval of the origin's `/llms.txt`. A 404 is not
  applicable and server errors are flagged. Check Markdown structure separately.

## ARD manifests

- Validate the intended ARD revision with its own schema and conformance tool.
  Check the `entries` array, stable absolute URI identifiers, artifact media
  types, and exactly one of `url` or `data` per entry. ARD v1.0 recommends
  `specVersion` on the manifest and `displayName` plus 2–5 representative
  queries on each entry.
- ARD v1.0 recognizes both `/.well-known/ai-catalog.json` and
  `/.well-known/ard.json`, and both `ai-catalog` and `ard` link relations.
  Its guidance for new well-known publishers favors the AI Catalog name. Serve
  the well-known payload as `application/ai-catalog+json` when possible.
  On this site, use one manifest for both paths if both advertise the same
  catalog.
- Chrome's documented Lighthouse audit uses the v0.91 checks. Its primary
  discovery paths are `Agentmap:`, HTML or HTTP `rel="ard"`, and
  `/.well-known/ard.json`. It warns on AI Catalog-only discovery and requires
  `displayName` and a domain-anchored `urn:air:<publisher>:<namespace>:<name>`.
  Check the actual audit version before changing v1.0 names or identifiers to
  satisfy an older check.
- Check every advertised manifest location. Lighthouse flags broken advertised
  URLs even when another route works. Verify the availability and format of
  linked artifacts separately.
