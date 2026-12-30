# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf>=1.24"]
# ///
"""Render private review evidence and flag possible highlights in the page text."""

import argparse
from pathlib import Path

import pymupdf as pdf


def tinted(image, rect):
    """Estimate whether a word sits on a bright colored background.

    How:
    1. Sample the interior so a neighboring highlight rarely crosses the threshold.
    2. Require several bright, saturated pixels to discount ink and antialiasing.
    """
    hits = 0
    for i in range(1, 6):
        x = int(rect.x0 + rect.width * i / 6)
        for j in (1, 4, 7):
            y = int(rect.y0 + rect.height * j / 8)
            if 0 <= x < image.width and 0 <= y < image.height:
                rgb = image.pixel(x, y)
                hits += max(rgb) >= 180 and max(rgb) - min(rgb) >= 40
    return hits >= 6


def page_text(page, image, zoom):
    """Mark candidate runs and include any embedded text comments.

    How:
    1. Transform PDF word bounds into the rotated, rendered page.
    2. Merge consecutive tinted words on each line inside double brackets.
    3. Retain text comments separately for visual placement by the reviewer.
    """
    transform = page.rotation_matrix * zoom
    lines = {}
    for x0, y0, x1, y1, word, block, line, _ in page.get_text("words"):
        bounds = pdf.Rect(x0, y0, x1, y1) * transform
        if tinted(image, bounds):
            word = f"⟦{word}⟧"
        lines.setdefault((block, line), []).append(word)

    for words in lines.values():
        yield " ".join(words).replace("⟧ ⟦", " ")
    if not lines:
        yield "[No extractable words. Read the page image.]"
    for annotation in page.annots():
        comment = annotation.info.get("content")
        if comment:
            box = (annotation.rect * transform).irect
            yield f"[{annotation.type[1]} at pixel {box.x0}, {box.y0}] {comment}"


def main():
    """Prepare paired PNG and UTF-8 evidence files in a fresh directory.

    How:
    1. Reject unreadable or locked input before creating the destination.
    2. Render one page at a time with visible annotations.
    3. Save the image and its matching text using one-based page numbers.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    parser.add_argument("output", type=Path, help="New private directory")
    parser.add_argument("--pixels", type=int, default=2200, help="Longest page side")
    args = parser.parse_args()
    if not 600 <= args.pixels <= 6000:
        parser.error("--pixels must be between 600 and 6000")
    with pdf.open(args.pdf) as document:
        if not document.is_pdf or document.needs_pass or not document.page_count:
            parser.error("Provide an unlocked PDF with at least one page.")
        if args.output.exists():
            parser.error("Choose a new output directory to preserve previous work.")
        args.output.mkdir(mode=0o700, parents=True)
        for page in document:
            scale = args.pixels / max(page.rect.width, page.rect.height)
            zoom = pdf.Matrix(scale, scale)
            image = page.get_pixmap(matrix=zoom, annots=True)
            base = args.output / f"page-{page.number + 1:04d}"
            image.save(str(base.with_suffix(".png")))
            text = "\n".join(page_text(page, image, zoom))
            base.with_suffix(".txt").write_text(text + "\n", encoding="utf-8")
        print(f"✅ Prepared {document.page_count} pages in {args.output}")


if __name__ == "__main__":
    main()
