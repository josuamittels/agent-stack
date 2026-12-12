---
name: "research-export"
description: "Markdown/PDF delivery, the bundled A4 academic template, conversion prerequisites, source-free cover metadata and PDF verification."
version: "2.0.1"
created: "2026-10-30"
updated: "2026-12-12"
author:
  - "Josua Mittelstaedt"
references:
  - "Pandoc"
  - "The Document Foundation"
  - "Fontconfig"
type: "reference"
status: "stable"
---

# Research export requirements

Read before final delivery. Research produces a Markdown (.md) file by default, or a PDF when requested. Produce both only when requested. Use compiled report.md as the canonical input. Chat supplies the artifact link and material limits; it is not a third report format. Keep intermediate Word files private to conversion.

## Markdown delivery

Deliver compiled report.md directly when its local images can remain alongside it. When moving the report into an output folder, run the Markdown export so it copies supported local images into a companion asset folder and rewrites their paths. Keep that folder with the document.

The illustrative command below runs from the repository root; substitute the actual project paths:

```sh
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" export --input /private/tmp/research-project/report.md --format md --output /private/tmp/research-project/output/report.md --project /private/tmp/research-project
```

## PDF template and conversion

PDF uses [the bundled styling document](../templates/pdf-reference.docx), generated from the source-free [layout specification](../templates/pdf-layout.json). The template provides A4 portrait pages (210 × 297 mm), 25 mm margins, 12 pt EB Garamond body text, 1.3× line spacing, justified paragraphs, a 12.7 mm first-line indent after the opening paragraph, centered 12 pt bold main headings, left-aligned subordinate headings, a separate cover with a centered 14 pt title, smaller captions/notes, tables spanning the full text width with proportional column widths, and lower-right page numbers. The cover has no visible number; subsequent pages retain physical page numbering. Each major report section begins on a new page. Paragraph, manuscript and citation standards remain owned by Write and its academic guide.

The template was rebuilt from blank components to retain only a generalized visual system. It contains no source report text, bibliography, identity, institutional declaration, contact information, comments, data, charts, images or hidden source objects. Do not retain or require an original reference document in a research project.

The exporter uses the leading # report title for the cover and shifts body headings one level for the Word intermediary. The Markdown manuscript stays unchanged. Optional cover details come only from the current project through --pdf-metadata. The JSON accepts subtitle, author, affiliation and date as plain strings; omit unknown values. Do not infer the human author from the device owner, invent an institution, insert a stored contact address, copy a declaration, or claim that a person wrote AI-generated text. Methods still describes the actual workflow and versions.

Example metadata structure, with illustrative generic values:

```json
{
  "subtitle": "Evidence synthesis",
  "date": "2026-12-12"
}
```

Use the host dependency lookup to resolve its bundled LibreOffice executable. Ensure EB Garamond is available to that converter, including regular, bold and italic faces. On a Fontconfig-based host whose converter cannot see installed fonts, pass one or more local font directories with --font-dir. This creates a temporary process-local configuration and cache; it does not install fonts or change global settings. Use a small directory of the required local fonts where practical. The helper records font input hashes and rejects a PDF in which EB Garamond was substituted. Inspect additional-script and mathematical glyphs separately.

```text
python "$AGENT_STACK_ROOT/skills/research/scripts/research.py" export --input <project>/report.md --format pdf --output <project>/output/report.pdf --project <project> --soffice <host-resolved-bundled-soffice> --font-dir <local-font-directory> --pdf-metadata <project>/pdf-metadata.json
```

Omit --pdf-metadata when there are no optional cover details. Omit --font-dir when the converter already resolves the family correctly. PDF follows Pandoc → temporary DOCX with the bundled template and generated cover → bundled LibreOffice → PDF. The conversion uses an isolated LibreOffice profile and cleans up temporary files. Python 3.10+, Pandoc, the host's bundled LibreOffice, pypdf and the required fonts are prerequisites. Do not download fonts, install converters, switch backends or substitute typography automatically. A missing prerequisite leaves PDF incomplete; retain the compiled Markdown and report the exact limit.

The template is an owned source resource, not a document to fill with report prose. To deliberately change its styling, edit pdf-layout.json and rebuild pdf-reference.docx with scripts/build_pdf_template.py using the available Pandoc executable. Keep the two files synchronized. Runtime export always uses the bundled reference; the former --reference-doc override and public Word/LaTeX export formats are removed.

## Supported content and failure behavior

Use Markdown headings, ordinary text, lists, links, footnotes, Pandoc tables, math and local PNG/JPEG images. Retain captions and alt text. Images resolve relative to the input Markdown and are checked before conversion. PDF embeds supported images. Raw HTML/TeX, remote/data/file-URL images, unfilled placeholders, missing images and unsupported image types fail explicitly. Convert required vector or other assets separately through an authorized tool. Mathematical Markdown is supported; raw TeX blocks are not. Ordinary HTTPS reference links remain links and are not downloaded.

For standalone Markdown containing citation keys, pass --bibliography with a local CSL JSON array and --style apa or a local CSL path. Already compiled report.md needs neither option. A bibliography supplied without unresolved keys is rejected to avoid duplicate reference generation. Unknown citation keys block conversion.

The helper asks Pandoc to fail on warnings, checks document signatures, retains Word table/math/image structures, verifies PDF A4 geometry and checks the rendered font names. These mechanical checks do not establish mathematical equivalence, complete semantic preservation or good page layout.

## Visual and content verification

Render every PDF page to an image and inspect it before delivery. Check the cover, title wrapping, page numbering, heading hierarchy, section transitions, body alignment, glyphs, equations, tables, figure visibility, captions, notes, citation locators and references. Compare order and distinctive content against report.md. Fix clipping, overlap, missing material or substituted glyphs and re-export; do not remove supported research content merely to fit a page.

If rendering is unavailable, report visual verification as pending/unverified. After actual inspection, update the matching exports.json entry with visual_review complete and a nonempty visual_review_evidence list identifying inspected images and observed results. Keep input/output hashes unchanged. Regeneration resets the review to pending. Standalone exports keep the same review annotation in their .receipt.json companion.

## Provenance and limits

Receipts record manuscript/output/asset hashes, backend and tool versions, content features, template/layout/optional metadata hashes, supplied font hashes, page geometry, detected font names and review state. Re-export after any relevant input changes. The final project validator rejects changed template, cover or font inputs recorded in a PDF receipt. A receipt is not a scientific or writing-quality verdict.

The [Pandoc manual](https://pandoc.org/MANUAL.html) and [Fontconfig configuration reference](https://www.freedesktop.org/software/fontconfig/fontconfig-user.html) are primary technical fallbacks. Routine commands remain owned by the [CLI reference](cli.md).
