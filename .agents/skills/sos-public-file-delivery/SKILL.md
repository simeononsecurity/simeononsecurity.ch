---
name: sos-public-file-delivery
description: "Deliver and verify SimeonOnSecurity public PDFs, scripts, lesson files, and archives. Use for downloadable filenames, version changes, referring links, redirects, served bytes, and cache or content-type issues."
---

# Verify public file delivery

Read [rule 28](../../../.clinerules/28-website-release-verification.md) for public file and route checks. Use [course lab validation](../sos-course-lab-validation/SKILL.md), [PDFs](../sos-pdfs/SKILL.md), or [PowerPoints](../sos-powerpoints/SKILL.md) when the assignment includes the artifact's contents.

1. Trace the exact public URL from the referring page to its source under [`static/downloads/`](../../../static/downloads/), [`static/files/`](../../../static/files/), or the owning bundle. Record the expected filename, referring pages, locale hosts, and any deliberate aliases. Follow the established filename and cache contract for replacements.
2. Use [Hugo validation](../sos-hugo-validation/SKILL.md) when a build affects the link or output. Compare the rendered link with the emitted file, including case and URL escaping. Check file size and bytes against the intended source where the output is a static copy.
3. If hosted verification is in scope, use [release validation](../sos-release-validation/SKILL.md) to identify the built artifact and public revision. Compare the expected first and final response, content type, cache headers, and disposition when specified with [`netlify.toml`](../../../netlify.toml), [`static/_headers`](../../../static/_headers), and [`static/_redirects`](../../../static/_redirects).
4. Verify the served body, after normal HTTP content decoding, against the built file with a byte or digest comparison. Inspect scripts as data during delivery verification. Record the URL, artifact revision, status, effective headers, comparison result, and any unavailable public evidence.
