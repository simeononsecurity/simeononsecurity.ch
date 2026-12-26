---
name: sos-agent-discovery
description: "Author, audit, or repair SimeonOnSecurity llms.txt, llms-full.txt, and ARD manifests such as ard.json. Use for agent discovery links, Markdown companions, and Lighthouse agentic browsing checks for these files."
---

# Manage agent discovery files

Read [rule 23](../../../.clinerules/23-agent-discovery-files.md) for site paths, format requirements, and differences between ARD conformance and Lighthouse.

Maintain the [public website-use skill](../../../static/skills/simeononsecurity-site/SKILL.md) when content retrieval routes, formats, or language selection change. Its ARD entry lives in the [shared catalog](../../../static/well-known/ai-catalog.json).

1. Establish which files and public origins the request covers. Trace each URL to its source, build output, and any hosting rewrite. For a finding from Lighthouse, record the installed Lighthouse version, audited page, and audit result.
2. For `llms.txt`, verify the listed sections, locale origins, page URLs, and descriptions against live or built public content. Prefer published Markdown companions where available. Review `llms-full.txt` for conflicting facts when a shared description or route changes.
3. For ARD, inventory the public artifacts the site is meant to advertise. Choose the target spec revision and validate the manifest with the matching schema and conformance tool. If Lighthouse is in scope, run its audit separately. Fetch each touched `url` artifact independently and check its actual format. Validate inline `data` against its artifact format.
4. Inspect the built files and affected discovery signals. Use [Hugo validation](../sos-hugo-validation/SKILL.md) to choose the build scope. On a preview or published origin, use GET to verify the final status, URL, content type, and response body. Compare the bytes returned by both well-known routes and fetch the skill URL from the manifest. Check for HTML fallbacks and preserve existing `Link` header relations.
5. Report source, build, HTTP, schema, and Lighthouse results for the surfaces checked. Record the manifest revision and any checks still pending. Treat an absent, unadvertised optional file separately from an advertised URL with a failed fetch.

Use [rule 06](../../../.clinerules/06-link-verification.md) to verify destinations, [SEO metadata](../sos-seo-metadata/SKILL.md) for canonical URLs or crawl directives, and [rule 14](../../../.clinerules/14-xml-feed-and-sitemap-validation.md) when a linked sitemap or feed needs repair.

## Check the public catalog together

- Trace the public skill URL across the [catalog](../../../static/well-known/ai-catalog.json),
  [llms.txt](../../../static/llms.txt), and [llms-full.txt](../../../static/llms-full.txt).
  Check resolved URLs, descriptions, types, and intended built files.
- Verify advertised manifest paths, rewrites, and response MIME types under rule 23.
  Use [public file delivery](../sos-public-file-delivery/SKILL.md) to compare
  served bytes where live verification is in scope. Check referenced files directly.
- Keep the public inventory scoped to approved artifacts, and report built-output
  and hosted checks with their separate evidence.

## References

- [llms.txt proposal](https://llmstxt.org/)
- [Agent Skills specification](https://agentskills.io/specification)
- [Lighthouse llms.txt audit](https://developer.chrome.com/docs/lighthouse/agentic-browsing/llms-txt)
- [Agentic Resource Discovery specification and schema references](https://agenticresourcediscovery.org/spec/)
- [ARD conformance tool](https://github.com/ards-project/ard-spec/blob/main/conformance/bin/conformance-test)
- [Lighthouse ARD audit](https://developer.chrome.com/docs/lighthouse/agentic-browsing/ard)

Use [web quality](../sos-web-quality/SKILL.md) to compare Lighthouse runs. Route registered browser-tool findings to [WebMCP](../sos-webmcp/SKILL.md).
