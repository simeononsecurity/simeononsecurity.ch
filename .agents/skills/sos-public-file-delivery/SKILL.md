---
name: sos-public-file-delivery
description: "Deliver and verify SimeonOnSecurity public PDFs, scripts, lesson files, and archives. Use for downloadable filenames, version changes, referring links, redirects, served bytes, and cache or content-type issues."
---

# Verify public file delivery

Read [rule 28](../../../.clinerules/28-website-release-verification.md) for public file and route checks. For artifact contents in scope, use [course lab validation](../sos-course-lab-validation/SKILL.md), [PDFs](../sos-pdfs/SKILL.md) or [PowerPoints](../sos-powerpoints/SKILL.md).

1. Trace the exact public URL from referring page to [`static/downloads/`](../../../static/downloads/), [`static/files/`](../../../static/files/) or the owning bundle. Record expected filename, referring pages, locale hosts and deliberate aliases. Preserve established filename and cache contracts for replacements.
2. Use [Hugo validation](../sos-hugo-validation/SKILL.md) when a build affects the link or output. Match the rendered link to the emitted file, including case and URL escaping. Compare static copy size and bytes against the intended source.
3. For hosted checks in scope, identify built artifact and public revision with [release validation](../sos-release-validation/SKILL.md). Check expected first and final responses, content type, cache headers and any specified disposition against [`netlify.toml`](../../../netlify.toml), [`static/_headers`](../../../static/_headers) and [`static/_redirects`](../../../static/_redirects).
4. After normal HTTP content decoding, compare served body and built file by bytes or digest. Inspect scripts as data. Record URL, artifact revision, status, effective headers, comparison result and unavailable public evidence.
