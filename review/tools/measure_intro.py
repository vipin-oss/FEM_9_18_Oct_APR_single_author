#!/usr/bin/env python3
"""Measure the compiled length of the Introduction in a rendered PDF.

The length is measured, not assumed: the script locates the bold heading
``1. Introduction`` and the heading of the following section (or, in the
standalone documents, the ``BIBLIOGRAPHY ONLY`` banner), takes the bottom of
the last text line above that marker, and expresses the distance between the
top of the heading and the bottom of that line in units of the typeset
text-area height of the page.  The running footer and page number of the
elsarticle preprint layout lie below the text area and are excluded.

No font size, margin, line spacing or paragraph spacing is altered anywhere in
the build; this script only reads the compiled file.

Usage:  python3 measure_intro.py PDF [PDF ...]
        (requires PyMuPDF; on this sandbox PYTHONPATH=/tmp/pdftools)
"""
import re
import sys

import pymupdf

# geometry of the manuscript: \usepackage[a4paper,margin=1in]{geometry}
MARGIN_PT = 72.0
HEADING_RE = re.compile(r"^\s*1\.?\s+Introduction\s*$")
NEXT_HEADING_RE = re.compile(r"^\s*2\.\s+\S")
BANNER = "BIBLIOGRAPHY ONLY"
FOOTER_RE = re.compile(r"Preprint submitted to|^\s*December\b|^\s*\d{4}\s*$")


def lines(doc):
    """Text lines as (page index, bbox, text, max size, fonts)."""
    out = []
    for pno, page in enumerate(doc):
        for block in page.get_text("dict")["blocks"]:
            if block.get("type") != 0:
                continue
            for ln in block["lines"]:
                text = "".join(s["text"] for s in ln["spans"])
                if text.strip():
                    out.append((pno, ln["bbox"], text,
                                max(s["size"] for s in ln["spans"]),
                                " ".join(s["font"] for s in ln["spans"])))
    return out


def measure(path):
    doc = pymupdf.open(path)
    H = doc[0].rect.height
    top, bottom = MARGIN_PT, H - MARGIN_PT
    text_h = bottom - top
    ls = lines(doc)

    start = None
    for pno, bbox, t, size, fonts in ls:
        if HEADING_RE.match(t) and "Bold" in fonts:
            start = (pno, bbox)
            break
    if start is None:
        doc.close()
        raise SystemExit(f"{path}: the heading '1. Introduction' was not found")

    nxt = None
    for pno, bbox, t, size, fonts in ls:
        if pno < start[0] or (pno == start[0] and bbox[1] <= start[1][1]):
            continue
        if (NEXT_HEADING_RE.match(t) and "Bold" in fonts) or BANNER in t:
            nxt = (pno, bbox)
            break
    if nxt is None:
        doc.close()
        raise SystemExit(f"{path}: the following section heading or banner was not found")

    # bottom of the last text line before the marker and inside the text area.
    # The marker may sit at the top of a fresh page (the standalone documents
    # end with a \clearpage), in which case the last line is on the page before.
    end = None
    for pno, bbox, t, size, fonts in ls:
        if pno > nxt[0] or (pno == nxt[0] and bbox[3] > nxt[1][1]):
            continue
        if pno < start[0] or (pno == start[0] and bbox[1] < start[1][1]):
            continue
        if bbox[1] < top or bbox[3] > bottom + 4 or FOOTER_RE.search(t):
            continue
        if end is None or (pno, bbox[3]) > (end[0], end[1][3]):
            end = (pno, bbox)
    if end is None:
        end = (nxt[0], (0.0, top, 0.0, top))
    doc.close()

    p0, y0 = start[0], start[1][1]
    p1, y1 = end[0], end[1][3]
    occupied = (bottom - y0) + (p1 - p0 - 1) * text_h + (y1 - top)
    return {
        "path": path, "text_area_pt": text_h,
        "start_page": p0 + 1, "start_y": y0, "end_page": p1 + 1, "end_y": y1,
        "marker_page": nxt[0] + 1,
        "occupied_pt": occupied, "pages": occupied / text_h,
        "start_fraction": (y0 - top) / text_h,
        "end_fraction": (y1 - top) / text_h,
    }


def main(paths):
    for p in paths:
        m = measure(p)
        print(f"{m['path']}")
        print(f"  text-area height      = {m['text_area_pt']:.2f} pt "
              f"(A4, 1 in margins; not altered)")
        print(f"  heading on page {m['start_page']} at y = {m['start_y']:.1f} pt "
              f"({100 * m['start_fraction']:.1f} % down the text area)")
        print(f"  last line ends on page {m['end_page']} at y = {m['end_y']:.1f} pt "
              f"({100 * m['end_fraction']:.1f} % down the text area)")
        print(f"  next heading / banner on page {m['marker_page']}")
        print(f"  Introduction length   = {m['occupied_pt']:.1f} pt "
              f"= {m['pages']:.3f} text-area pages")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
