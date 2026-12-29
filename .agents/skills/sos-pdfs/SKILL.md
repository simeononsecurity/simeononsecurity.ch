---
name: sos-pdfs
description: Create or revise SimeonOnSecurity PDF handouts, field checklists and study guides for screen or print. Use when the requested deliverable is a finished PDF.
---

# SimeonOnSecurity PDFs

Read [visual design](../sos-visual-design/SKILL.md) for site palette and assets. In linked Codex installations, resolve repository links from the physical skill directory. Deliver to the brief's destination.

## Select a production route

- Use the user's matching PDF script when supplied. Check inputs, output path and available switches before running.
- For website handouts, inspect the source bundle, checkout tools and relevant report scripts, including ignored scripts. Search for export calls such as `write_pdf`, `reportlab` or `print-to-pdf`. Confirm the candidate creates the requested PDF. Some scripts only download existing publications. Reuse a matching project template.
- For HTML, check installed WeasyPrint help for tagging support. Set title, language and meaningful image alternatives before using the tested local command `weasyprint --pdf-tags "$source_html" "$output_pdf"`.

## Codex fallback prompt

Without a suitable generator, insert the brief and execute this prompt.

> Turn [approved source] into a SimeonOnSecurity [handout, checklist or guide] for [audience], sized for [screen or paper]. Write semantic HTML in temporary storage using the site's light print palette, live text, clear headings and labeled figures. Keep one small, visible © SimeonOnSecurity inside each generated graph, chart, table image or single-datapoint graphic. Anchor the credit to the graphic, retain the data source credit, and check legibility after cropping and export. Export a tagged PDF to [requested destination] with an available tagged-PDF exporter. Inspect every rendered page, its metadata, tags and reading order. Deliver the PDF with any outstanding check identified.

## Companion skills

Use installed `pdf:pdf` for rendering, extraction or forms. Use [sos-charts](../sos-charts/SKILL.md) for numeric category comparisons, [sos-graphs](../sos-graphs/SKILL.md) for trends or topology and [sos-inline-evidence](../sos-inline-evidence/SKILL.md) for faithful screen captures or technical illustrations.

## Build the document

1. Record edition and language of the approved article, lesson or supplied source. Preserve study guide domain names, weights and scope. Keep lab commands selectable and distinguish expected output from observations. Separate scored exercises from answer keys. Read the [course workflow](../sos-build-course/SKILL.md) for course assessment adaptations.
2. Match dimensions and orientation to the supplied template, stock or print brief. Give field checklists a light page, dark body type, restrained brand accents and space beside each check for a mark or result. Test grayscale for printed sheets.
3. In the available PDF workflow, use document elements for headings, lists, table headers, links and captions. Keep captions beside figures and repeat headers across table page breaks. Use descriptive links with absolute public destinations for off-site use. Exclude recurring headers, footers and decorative art from reading order.
4. Keep one small visible © SimeonOnSecurity inside each generated graph, chart, table image or single-datapoint graphic. Reuse existing visible marks and preserve data attribution. For editable visuals, anchor the credit inside or export graphic and credit as a group. Check data and credit legibility at final crop and size.
5. Export live text and structure tags with a capable tool. Set title and language, add alt text for meaningful figures and bookmark headings when readers need section navigation. Identify missing tagging support before reporting accessibility results. See [Adobe PDF accessibility guidance](https://helpx.adobe.com/acrobat/using/create-verify-pdf-accessibility.html).

## Check the exported PDF

For PDF/UA audits, use `pdf-accessibility` through the [external skill catalog](../../../docs/external-agent-skills.md#build-and-content-verification). Verify machine-checkable tags and review reading order manually.

1. Open the PDF. Confirm page count and physical dimensions. Render every page and inspect margins, page breaks, table rows, code wrapping and figure captions. Review fixed-size print jobs at actual size. Keep QA renders in temporary storage.
2. In Codex Desktop, locate bundled binaries with `load_workspace_dependencies`. Run `pdfinfo "$output_pdf"` for metadata and `pdftoppm -r 150 -png "$output_pdf" "$qa_dir/page"` for previews in an existing temporary directory. Add `-gray` for print checks.
3. Select or extract a representative command and compare characters with source. Follow exported links. Check tags and reading order on a page with columns, a table or a figure. Run an available accessibility checker. Review items needing human judgment and report checks and outstanding findings.
4. For website downloads, follow the owning page's convention. For example, the [Practical AI Workflow hub](../../../content/effective-ai-course-start/index.en.md) links to a file under `static/downloads/` through `/downloads/`. Verify the page target against the delivered filename.

Use [web quality](../sos-web-quality/SKILL.md) for the linking page, this skill for PDF contents and [public file delivery](../sos-public-file-delivery/SKILL.md) when verifying a deployed download.
