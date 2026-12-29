# Agent Discovery Files

Use the [agent discovery skill](../.agents/skills/sos-agent-discovery/SKILL.md)
for authoring, audits, validation and references on upstream formats and Lighthouse checks.
Follow [rule 27](27-web-quality-and-lighthouse.md) for Lighthouse settings and evidence,
[rule 26](26-webmcp.md) for browser tool registration.

## Site paths and publishing

Advertise only approved public content and resources. Exclude drafts, credentials,
internal URLs and private tools from files and headers.

### Files and rewrites

- Edit [`static/llms.txt`](../static/llms.txt) and [`static/llms-full.txt`](../static/llms-full.txt)
  for corresponding root URLs. Verify built output for shared files on every affected origin. Verify locale
  links against active Hugo configs and published routes.
- Serve both manifest paths from [`static/well-known/ai-catalog.json`](../static/well-known/ai-catalog.json).
  Keep the target outside dot directories. Deployment glob `public/*` drops them.
  In [`static/_redirects`](../static/_redirects), put exact `/.well-known/ard.json`
  before `/.well-known/*`, which handles `/.well-known/ai-catalog.json`.
- For `Agentmap:`, inspect [`static/robots.txt`](../static/robots.txt) and
  [Hugo's robots template](../layouts/_default/robots.txt). The documented build prioritizes
  the static file. Align directives and verify served output. Follow
  [rule 22](22-seo-metadata-and-structured-markup.md) for crawler policy.

### Public skill and MIME types

Keep the [website-use skill](../static/skills/simeononsecurity-site/SKILL.md)
self-contained under `static/skills/`. On public URL changes, update the catalog entry,
both LLM files' links and [`netlify.toml`](../netlify.toml) MIME rules.

- Skill ARD entry and response use `application/agent-skills+md`.
- Both manifest responses use `application/ai-catalog+json`.

## llms.txt and related text files

- **Proposal format**. Start with one site or section H1. Follow with optional
  summary blockquote, optional `Base URL:` line and brief context as needed.
  Under H2s, list Markdown links with descriptive text and short notes.
  Resolve relative links against `Base URL:` if present, otherwise the fetched URL.
- **Selection**. Curate the index. Prefer verified Markdown equivalents where published.
  For HTML links or HTTP headers advertising Markdown or context, use `rel="alternate" type="text/markdown"` for Markdown
  and `rel="describedby"` for the covering `llms.txt`. Verify both destinations.
- **Scope**. Align shared facts and routes in optional expanded `llms-full.txt` with
  the short index. Keep URL inventories in sitemaps and crawler directives in `robots.txt`.
- **Lighthouse**. Origin `/llms.txt` retrieval checks treat 404 as inapplicable and
  flag server errors. Verify Markdown structure separately.

## ARD manifests

### Revision-specific requirements

Validate with the intended revision's schema and conformance tool. Check `entries`
array, stable absolute URI identifiers, artifact media types and exactly one of
`url` or `data` per entry.

- ARD v1.0 recommends manifest `specVersion` plus `displayName` and 2–5 representative queries per entry.
- ARD v1.0 accepts `/.well-known/ai-catalog.json`, `/.well-known/ard.json` and
  link relations `ai-catalog` and `ard`. Favor AI Catalog for new well-known publishers
  and `application/ai-catalog+json` where possible. Share one site manifest across
  paths advertising the same catalog.
- Chrome's documented Lighthouse audit uses ARD v0.91 checks. These prioritize `Agentmap:`, HTML or HTTP
  `rel="ard"` and `/.well-known/ard.json`. They warn on AI Catalog-only discovery
  and require `displayName` and domain-anchored `urn:air:<publisher>:<namespace>:<name>`.
  Verify audit version before changing v1.0 names or identifiers for older checks.

### Retrieval checks

- Check every advertised manifest URL. Lighthouse flags failures even when alternatives work.
  Verify linked artifact availability and format separately.
- Fetch both well-known URLs and compare JSON bytes. Fetch the skill from the returned
  entry and confirm Markdown front matter. After workflow changes, exercise at least
  one actual content retrieval path from the skill.
