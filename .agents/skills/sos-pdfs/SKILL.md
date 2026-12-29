---
name: sos-pdfs
description: Create or revise SimeonOnSecurity PDF handouts, field checklists and study guides for screen or print. Use when the requested deliverable is a finished PDF.
---

# SimeonOnSecurity PDFs

Read [visual design](../sos-visual-design/SKILL.md) for the site's palette and asset choices. Resolve repository links from the physical skill directory when using a linked Codex installation. Write the deliverable to the destination in the brief.

## Select a production route

Use the user's matching PDF script when supplied. Check its inputs, output path and available switches before running. For a website handout, inspect the source bundle, checkout tools and relevant report scripts. Search their contents for export calls such as `write_pdf`, `reportlab` or `print-to-pdf`, including ignored scripts. Confirm the candidate creates the requested PDF. Some reporting scripts only download existing publications. Reuse a matching project template. For an HTML source, a tested local route is `weasyprint --pdf-tags "$source_html" "$output_pdf"`. Give the HTML a title, language and meaningful image alternatives before export. Check the installed WeasyPrint help for tagging support.

## Codex fallback prompt

With no suitable generator, use the following as your authoring prompt. Substitute the current brief and execute the work.

> Turn [approved source] into a SimeonOnSecurity [handout, checklist or guide] for [audience], sized for [screen or paper]. Write semantic HTML in temporary storage using the site's light print palette, live text, clear headings and labeled figures. Keep one small, visible © SimeonOnSecurity inside each generated graph, chart, table image or single-datapoint graphic. Anchor the credit to the graphic, retain the data source credit, and check legibility after cropping and export. Export a tagged PDF to [requested destination] with an available tagged-PDF exporter. Inspect every rendered page, its metadata, tags and reading order. Deliver the PDF with any outstanding check identified.

## Companion skills

Use the installed `pdf:pdf` skill for PDF rendering, extraction or forms. Use [sos-charts](../sos-charts/SKILL.md) for numeric category comparisons, [sos-graphs](../sos-graphs/SKILL.md) for trends or topology, and [sos-inline-evidence](../sos-inline-evidence/SKILL.md) for a faithful screen capture or technical illustration.

## Build the document

- Start from the approved article, lesson or supplied source. Record its edition and language. For a study guide, preserve domain names, weights and scope. For a lab handout, keep commands selectable and distinguish expected output from observations. Keep scored exercises separate from their answer key. Read the [course workflow](../sos-build-course/SKILL.md) when adapting a course assessment.
- Match the page dimensions and orientation to the supplied template, stock or print brief. For a field checklist, use a light page, dark body type and restrained brand accents. Allow space beside each check for a mark or recorded result. Test grayscale if readers will print the sheet.
- Use the available PDF authoring workflow. Build headings, lists, table headers, links and captions as document elements. Keep captions beside their figures and repeat headers across table page breaks. Use descriptive link text and absolute public destinations so links work outside the site. Keep recurring headers, footers and decorative artwork out of the reading flow.
- Place one small, visible © SimeonOnSecurity inside each generated graph, chart, table image or single-datapoint graphic. Keep existing data-source attribution. Reuse an existing visible mark. For editable visuals, anchor the credit inside the graphic or export the graphic and credit as a group. Inspect the final crop at its intended size to confirm both the data and the credit remain legible.
- Export with live text and document structure tags using a capable authoring tool. Set the title and language, give meaningful figures alternative text, and add heading bookmarks when readers need section navigation. Identify any missing tagging support before reporting accessibility results. [Adobe PDF accessibility guidance](https://helpx.adobe.com/acrobat/using/create-verify-pdf-accessibility.html)

## Check the exported PDF

For a PDF/UA audit, use `pdf-accessibility` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification). Verify machine-checkable tags and inspect reading order manually.

1. Open the final PDF. Confirm its page count and physical dimensions. Render every page and inspect margins, page breaks, table rows, code wrapping and figure captions. For a fixed-size print job, review at actual size.
   In Codex Desktop, call `load_workspace_dependencies` to locate the bundled binaries. Run `pdfinfo "$output_pdf"` for page metadata and `pdftoppm -r 150 -png "$output_pdf" "$qa_dir/page"` for previews in an existing temporary directory. Add `-gray` for the print check.
2. Select or extract a representative command and compare the characters with the source. Follow links in the exported file. Inspect the tags and reading order for a page with columns, a table or a figure. Run an available accessibility checker and review the items requiring human judgment. Report the checks performed and any outstanding finding.
3. If the assignment includes a website download, follow the owning page's existing download convention. For example, the [Practical AI Workflow hub](../../../content/effective-ai-course-start/index.en.md) links to a file under `static/downloads/` through `/downloads/`. Verify the page target against the delivered filename. Keep QA renders in temporary storage.

Use [web quality](../sos-web-quality/SKILL.md) for the page linking to the PDF and this skill for checks inside the file.
Use [public file delivery](../sos-public-file-delivery/SKILL.md) when the task includes verifying the deployed download.
