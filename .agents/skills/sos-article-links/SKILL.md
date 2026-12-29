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

- Place a source in the sentence or paragraph containing the claim. Use a descriptive label a reader could recognize on its own. Link a product's manual to document behavior, a versioned release to support a version-specific claim, and the original study to support a measured result.
- Cross-link a prerequisite, procedure or next step where the reader needs it. Use the verified root-relative permalink for an internal article. Add a fragment when the intended answer sits within a long page. On translated pages, confirm the destination exists on the target language domain. Label an English-only destination and use its absolute English URL per [rule 18](../../../.clinerules/18-article-translations.md).
- Use ordinary Markdown for prose links. The [site render hook](../../../layouts/_default/_markup/render-link.html) assigns link attributes, including sponsored attributes for recognized affiliate destinations. Preserve meaningful query parameters, source versions and fragments. For figure links and image credits, follow [rule 04](../../../.clinerules/04-article-front-matter-and-media.md).

Examples from the Home Assistant Yellow recovery workflow:

```markdown
Keep a backup outside the device. [Home Assistant’s backup guide](https://www.home-assistant.io/common-tasks/general/backups/) describes the available storage locations.

Before changing the HTTP settings file, [preserve your recovery options](/articles/home-assistant-yellow-core-rollback-http-recovery/#preserve-recovery-options).
```

## Validate the destination and the claim

1. Review the links requested or touched by the edit. For a full article audit, include reference-style definitions, figure targets and credits, front matter, and rendered shortcode links. Read the surrounding sentence. Examples inside code blocks and HTML comments are source text.
2. For a public external URL, open the exact destination. Follow redirects and check the final URL, title or H1, platform, version, and passage supporting the claim. A successful response from a generic homepage, soft 404, or unrelated section fails this check. For a PDF, open the file and verify its title and cited page or section. For a fragment, check the target element or section in the document.
3. For an internal link, find the target bundle and read its front matter, including `url`, `slug` and aliases where present. Prefer the current permalink. Check the rendered destination and its actual `id` for fragments, including translated headings. Map root-relative downloads to the file under `static/`, or inspect the bundle resource when the download belongs to a page. Open the file to confirm its type and contents.
4. If a reader encounters a redirect, challenge, sign-in wall or rate limit, distinguish the observed response from the destination's existence. Retry a public source with an available browser or public-source reader. Replace a confirmed bad link with a verified equivalent when edits are requested. For a read-only audit, report the finding. Keep unresolved links visible in the handoff and keep verification logs outside the article.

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

From the website checkout, locate the optional local manifest checker at `reports/sensecap-m1-research-2026-09-12/check-links.py`. This ignored report script reads `article-urls.json` from its own directory, follows redirects and writes `link-validation.json` beside the script. Use a scratch copy and supply only the reviewed public HTTP(S) destinations in scope. Keep private, signed, and action URLs out of batch probes and third-party readers.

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

- Use [fact checker](../sos-fact-checker/SKILL.md) for an independent claim-to-source review.
- Use [article writing](../sos-write-article/SKILL.md) when the evidence requires a substantive revision to the surrounding prose.
- Use [Hugo validation](../sos-hugo-validation/SKILL.md) for ambiguous permalinks, translated fragments or unexpected rendered link attributes.
- Use [content media](../sos-content-media/SKILL.md) for a broken figure resource, and [link previews](../sos-link-previews/SKILL.md) for a wrong sharing-card image.

Route Lighthouse link and cross-category findings through [web quality](../sos-web-quality/SKILL.md). Use [SEO metadata](../sos-seo-metadata/SKILL.md) when redirects or URLs affect canonical or structured data signals.
