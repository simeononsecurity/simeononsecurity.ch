---
name: sos-article-links
description: "Add, validate or repair links and source citations in SimeonOnSecurity articles. Use for external references, internal cross-links, downloads, translated routes and section anchors."
---

# Add and validate article links

Read [rule 06](../../../.clinerules/06-link-verification.md) for verification and [rule 03](../../../.clinerules/03-content-writing-style.md) for citation placement. Run commands from the website checkout. For a linked Codex installation, resolve the physical skill directory to find repository resources.

For authorized extraction of a public source, use
[article-extractor](https://github.com/michalparkola/tapestry-skills-for-claude-code/blob/80e1dc56df74d1cb849ad649c7ead9756e7929bb/article-extractor/SKILL.md) through the [external skill fetch procedure](../../../docs/external-agent-skills.md#load-or-fetch-a-skill).
Record the original URL and publisher. Verify the cited claim against the
original page and follow the repository's reuse and attribution rules.

## Write the link

- Cite the source in the claim's sentence or paragraph. Choose a label readers recognize in isolation. Link manuals for product behavior, versioned releases for version-specific claims, and original studies for measured results.
- Link prerequisites, procedures and next steps where needed. For internal articles, verify and use root-relative permalinks. Add fragments for answers within long pages.
- On translated pages, verify the target on the language domain. Label English-only destinations and use absolute English URLs per [rule 18](../../../.clinerules/18-article-translations.md).
- Use Markdown in prose. The [site render hook](../../../layouts/_default/_markup/render-link.html) assigns attributes, including sponsored attributes for recognized affiliate links. Preserve meaningful query parameters, source versions and fragments. Follow [rule 04](../../../.clinerules/04-article-front-matter-and-media.md) for figure links and image credits.

### Home Assistant Yellow recovery examples

```markdown
Keep a backup outside the device. [Home Assistant’s backup guide](https://www.home-assistant.io/common-tasks/general/backups/) describes the available storage locations.

Before changing the HTTP settings file, [preserve your recovery options](/articles/home-assistant-yellow-core-rollback-http-recovery/#preserve-recovery-options).
```

## Validate the destination and the claim

1. Review requested and touched links in context. Read the surrounding sentence. Treat examples in code blocks and HTML comments as source text. For full audits, include reference-style link definitions, figure targets and credits, front matter and rendered shortcode links.
2. Open each exact public URL. Follow redirects and check final URL, title or H1, platform, version and supporting passage. Reject generic homepages, soft 404 pages and unrelated sections even on a successful response. Check fragment targets in the document. Open PDFs to verify title and cited page or section.
3. For internal links, inspect target bundle front matter including any `url`, `slug` and aliases. Prefer the current permalink. Verify rendered destinations and fragment `id` values, including translated headings. Resolve root-relative downloads under `static/` and page downloads against bundle resources. Open files to confirm type and contents.
4. Distinguish redirects, challenges, sign-in walls and rate limits from proof of destination existence. Retry public sources in a browser or public-source reader. Replace confirmed bad links with verified equivalents only for requested edits. In read-only audits, report findings. Include unresolved links in the handoff. Keep verification logs outside the article.

## Audit a batch for link rot

For a rendered route or shared template sweep, use `docsite-link-sweep` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification). Keep this site's locale origins and link conventions.

1. List destinations from the selected source bundles and locale routes. Keep a
   map from each distinct public URL to every referring page and fragment.
2. Record status, redirect destination, checked date, and whether the destination
   still supports the claim. Distinguish broken routes, missing anchors, changed
   evidence, and transient blocks. Retry only ambiguous results with an appropriate reader.
3. Rank fixes by reader impact. Verify replacement links and resulting prose
   before authorized edits. Use [editorial portfolio](../sos-editorial-portfolio/SKILL.md)
   when findings affect which articles need a broader refresh.

## Use the local checker when available

Look for the optional Git-ignored checker at `reports/sensecap-m1-research-2026-09-12/check-links.py`. The script reads `article-urls.json` beside itself, follows redirects and writes `link-validation.json` there. Use a scratch copy with only reviewed, in-scope public HTTP(S) URLs. Exclude private, signed and action URLs from batch probes and third-party readers.

```sh
work=$(mktemp -d)
cp reports/sensecap-m1-research-2026-09-12/check-links.py "$work/"
# Example manifest. Replace with the reviewed URLs from the article.
printf '%s\n' '["https://www.home-assistant.io/common-tasks/general/backups/"]' > "$work/article-urls.json"
.venv/bin/python "$work/check-links.py"
```

Inspect every result's `status`, `final_url`, `title` or `error`. The process can exit successfully with failed rows. Read the destination body and verify fragments separately. For public URLs, use an available public-source reader for content and search for a replacement. A cached extract supports a content check only.

## Codex fallback prompt

```text
Use $sos-article-links for [ARTICLE PATH] in [audit-only / edit] mode. For each requested link, read the surrounding claim and identify the intended destination. Check public external links with an available browser or public web reader. Record the final destination and the passage supporting the claim; report an HTTP status only if observed. Resolve internal routes, downloads and fragments against the checkout and relevant rendered page. In edit mode, insert or repair descriptive Markdown links near their claims and verify each changed target. In audit mode, return findings without editing. Report the article location, any unresolved destination and the reason.
```

## Companion skills

- [Fact checker](../sos-fact-checker/SKILL.md) for independent claim verification against sources.
- [Article writing](../sos-write-article/SKILL.md) for substantive prose revisions required by evidence.
- [Hugo validation](../sos-hugo-validation/SKILL.md) for ambiguous permalinks, translated fragments or unexpected rendered link attributes.
- [Content media](../sos-content-media/SKILL.md) for broken figures and [link previews](../sos-link-previews/SKILL.md) for wrong sharing-card images.
- [Web quality](../sos-web-quality/SKILL.md) for Lighthouse link and cross-category findings.
- [SEO metadata](../sos-seo-metadata/SKILL.md) for redirects or URLs affecting canonical or structured data signals.
