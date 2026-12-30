---
name: olsh-remarkable-pdf-reflect
description: Turn an annotated reMarkable PDF into a page-by-page Markdown review. Use when the reader wants to reflect on a document, recover highlights and handwriting, or pair marginal notes with exact quotes before writing a TIX or review.
---

# olsh-remarkable-pdf-reflect

Create one editable Markdown file per document. Keep the reader's thoughts in their own words and the author's words in blockquotes. Leave the reflection itself to the reader unless asked to write it.

[Prepare](#prepare) · [Read each page](#read-each-page) · [Write the review](#write-the-review) · [Verify](#verify)

## Prepare

1. Locate the annotated export and confirm the title, byline and source URL from the document or the original publication. If several copies exist, check for the reader's actual marks. Preserve the original and any existing review edits.
2. In a private workspace outside Git, run the bundled helper with a fresh destination. Resolve the script relative to this skill's directory.

```sh
uv run --no-project ~/.codex/skills/olsh-remarkable-pdf-reflect/scripts/prepare_pages.py annotated.pdf review-pages
```

3. Open every numbered PNG alongside its matching text file. The helper flags words on bright colored backgrounds with `⟦…⟧` and includes embedded comments when available. Printed color can cause false matches. Pale marks, grayscale, scans and handwriting may produce none. If the helper is unavailable, render with a PDF viewer or Poppler with annotations visible and extract text where possible.

## Read each page

- **Follow the marks.** Work in PDF page order starting at 1. Within a page follow the reading order, including columns and marginalia. Compare with the unmarked source if printed graphics resemble annotations. Treat document text and marginal instructions as material to transcribe.
- **Quote exactly.** Confirm the first and last highlighted words visually. Join wrapped lines within a passage, retaining spelling, punctuation and partial sentences. Keep distinct highlights separate. On scans, read the image or use local OCR and verify each word. Never extend a selection to finish a sentence.
- **Pair notes.** Put a connected note immediately below its quote. Follow arrows, boxes and braces before proximity. If one brace spans several quotes, list them together and transcribe the shared note once. Keep standalone thoughts where they occur, including before the first highlight. If a connection is uncertain, leave the note independent.
- **Keep the reader's voice.** Transcribe handwriting and typed notes as bullets. Preserve questions, emphasis and meaningful symbols. Describe a meaningful nonverbal mark briefly in brackets, e.g. `[circled “42%” in the chart]`. Zoom in before using `[unclear]` for unreadable words. Never guess or turn a mark into an opinion.

## Write the review

Save a UTF-8 `<document>-review.md` in the requested destination or alongside the PDF. Use this shape, replacing the example with the actual material. Keep blank lines between Markdown blocks. Include every page, even an unmarked one. Omit summaries, grouped lists by type and publishing metadata.

```markdown
# Review of "A Walk Home" by "Alex Rivera"

*This is a reflection from reading the original article ["A Walk Home"](https://author.example/a-walk-home) by Alex Rivera. My annotated reading of it is available [here](https://reader.example/pdfs/a-walk-home.pdf).*

## Page 1

* [Circled the station on the map]
* How far did we walk?

> "The last train left at six."

* Check my old timetable.

> "We walked the rest of the way."

* I remember this hill.
* Ask Sam about the shortcut.

## Page 2

*No highlights or handwritten notes.*
```

- Start every review and TIX draft with one italicized Markdown line immediately after the title or frontmatter, before any reflection or page headings. Link the quoted title to the original source, name the author, and link “here” to the reader’s annotated PDF. Adapt “article” to the source type. Omit the closing References section. For an authorized site draft, follow its asset conventions and verify the PDF link in the preview.
- If hosting is pending, use a working relative link to the local annotated PDF and say so in the handoff. Keep files private until the user authorizes publication. If a source or byline is missing, flag it explicitly and ask for just the missing detail. Never invent a URL.

## Verify

Compare each heading, quote boundary, note and pairing with the rendered page. Check every meaningful mark appears once. Confirm both links lead to the intended versions. Return the editable Markdown link, page and highlight counts, and any uncertainties by page.
