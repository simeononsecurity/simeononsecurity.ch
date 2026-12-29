---
name: sos-agent-discovery
description: "Author, audit, or repair SimeonOnSecurity llms.txt, llms-full.txt, and ARD manifests such as ard.json. Use for agent discovery links, Markdown companions, and Lighthouse agentic browsing checks for these files."
---

# Manage agent discovery files

Read [rule 23](../../../.clinerules/23-agent-discovery-files.md) for paths, formats, and how ARD conformance differs from Lighthouse.

Maintain the [public website-use skill](../../../static/skills/simeononsecurity-site/SKILL.md) when content retrieval routes, formats, or language selection change. Check its ARD entry in the [shared catalog](../../../static/well-known/ai-catalog.json).

1. Identify affected files and public origins. Trace each URL to its source, build output, and any hosting rewrite. For Lighthouse findings, record installed version, audited page, and result.
2. For `llms.txt`, verify sections, locale origins, page URLs, and descriptions against live or built public content. Prefer available published Markdown companions. Review `llms-full.txt` for conflicting facts when a shared description or route changes.
3. For ARD, inventory approved public artifacts for discovery. Select a spec revision and validate the manifest with its schema and conformance tool. Run Lighthouse separately when in scope. Fetch each touched `url` artifact independently and check its actual format. Validate inline `data` against its artifact format.
4. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to scope the build. Inspect built files and affected discovery signals. On a preview or published origin, use GET to verify the final status, URL, content type, and response body. Compare bytes from both well-known routes and fetch the skill URL from the manifest. Check for HTML fallbacks and preserve existing `Link` header relations.
5. Report source, build, HTTP, schema, and Lighthouse results for the surfaces checked. Record manifest revision and pending checks. Distinguish missing unadvertised optional files from failed fetches of advertised URLs.

Use [rule 06](../../../.clinerules/06-link-verification.md) to verify destinations, [SEO metadata](../sos-seo-metadata/SKILL.md) for canonical URLs or crawl directives, and [rule 14](../../../.clinerules/14-xml-feed-and-sitemap-validation.md) when a linked sitemap or feed needs repair.

## Check the public catalog together

- Trace the public skill URL across the [catalog](../../../static/well-known/ai-catalog.json),
  [llms.txt](../../../static/llms.txt), and [llms-full.txt](../../../static/llms-full.txt).
  Check resolved URLs, descriptions, types, and intended built files.
- Verify advertised manifest paths, rewrites, and response MIME types under rule 23.
  Use [public file delivery](../sos-public-file-delivery/SKILL.md) to compare
  served bytes where live verification is in scope. Check referenced files directly.
- List only approved artifacts. Separate build evidence from hosted results.

## References

- [llms.txt proposal](https://llmstxt.org/)
- [Agent Skills specification](https://agentskills.io/specification)
- [Lighthouse llms.txt audit](https://developer.chrome.com/docs/lighthouse/agentic-browsing/llms-txt)
- [Agentic Resource Discovery specification and schema references](https://agenticresourcediscovery.org/spec/)
- [ARD conformance tool](https://github.com/ards-project/ard-spec/blob/main/conformance/bin/conformance-test)
- [Lighthouse ARD audit](https://developer.chrome.com/docs/lighthouse/agentic-browsing/ard)

Use [web quality](../sos-web-quality/SKILL.md) to compare Lighthouse runs. Route registered browser-tool findings to [WebMCP](../sos-webmcp/SKILL.md).
