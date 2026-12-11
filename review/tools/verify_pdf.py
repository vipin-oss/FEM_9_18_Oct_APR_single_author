#!/usr/bin/env python3
"""Verification of the five Stage-1 review PDFs.

For every PDF this script checks, from the rendered file alone:

  * page count;
  * for the two standalone Introduction PDFs, the page on which the
    ``BIBLIOGRAPHY ONLY`` banner appears, so that the Introduction page range
    is measured rather than assumed;
  * that the prose of the corresponding LaTeX source is present, by splitting
    the source into prose chunks (mathematics, citations, labels and command
    names removed) and locating each chunk in the normalised PDF text;
  * that no unresolved reference (``??``) is rendered;
  * that the baseline-only and revision-only passages occur in the expected
    PDF and in no other, i.e. the two renderings really differ where the two
    sources differ.

Usage:  python3 verify_pdf.py REPO_ROOT
        (requires PyMuPDF; on this sandbox PYTHONPATH=/tmp/pdftools)
"""
import os
import re
import sys
import unicodedata

import pymupdf

# The elsarticle preprint running footer is two lines (journal line + date).
FOOTER = re.compile(r"^\s*Preprint submitted to[^\n]*\n[^\n]*\d{4}\s*\n?", re.I | re.M)
PAGENUM = re.compile(r"^\s*\d+\s*$", re.M)
DISPLAY_ENVS = ("equation", "align", "gather", "multline", "eqnarray",
                "flalign", "alignat")


def page_texts(path):
    doc = pymupdf.open(path)
    pages = [p.get_text() for p in doc]
    doc.close()
    return pages


def clean_page(text):
    text = FOOTER.sub(" ", text)
    text = PAGENUM.sub(" ", text)
    return text


def normalize(s):
    """Whitespace/hyphen-tolerant normalisation, hyphenated breaks -> space."""
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"-\s*\n\s*", " ", s)          # hyphenated line breaks
    s = re.sub(r"[^0-9A-Za-z]+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def normalize_collapsed(s):
    """Same, but a hyphenated line break is removed rather than replaced by a
    space, so that a word broken as ``nonlo-\ncal`` reads ``nonlocal``."""
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"-\s*\n\s*", "", s)
    s = re.sub(r"[^0-9A-Za-z]+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def source_chunks(tex, min_tokens=6):
    """Prose chunks of a LaTeX source that must appear verbatim in the PDF."""
    t = re.sub(r"(?<!\\)%.*", "", tex)
    t = re.sub(r"\\\[.*?\\\]", " | ", t, flags=re.S)
    t = re.sub(r"\$\$.*?\$\$", " | ", t, flags=re.S)
    for env in DISPLAY_ENVS:
        t = re.sub(r"\\begin\{" + env + r"\*?\}.*?\\end\{" + env + r"\*?\}",
                   " | ", t, flags=re.S)
    t = re.sub(r"(?<!\\)\$.*?(?<!\\)\$", " | ", t, flags=re.S)
    t = re.sub(r"\\cite[a-zA-Z]*\s*(?:\[[^\]]*\])*\s*\{[^}]*\}", " | ", t)
    t = re.sub(r"\\(?:ref|eqref|label)\{[^}]*\}", " | ", t)
    t = re.sub(r"\\section\*?\{[^}]*\}", " | ", t)
    t = re.sub(r"\\[A-Za-z@]+\*?", " ", t)
    t = re.sub(r"\\[^A-Za-z@]", " ", t)
    t = re.sub(r"[{}~]", " ", t)
    chunks = []
    for part in t.split("|"):
        toks = normalize(part).split()
        if len(toks) >= min_tokens:
            chunks.append(" ".join(toks))
    return chunks


def locate(chunk, hay, hay_collapsed=None):
    """'found', 'split' (first and last 6 tokens present) or 'missing'.

    A word broken across a line or page with a hyphen may or may not keep its
    hyphen in the source, so the chunk is also matched, with optional inter-word
    spaces, against the text in which hyphenated breaks were closed up.
    """
    if chunk in hay:
        return "found"
    toks = chunk.split()
    if hay_collapsed is not None:
        pat = re.compile(r" ?".join(re.escape(t) for t in toks))
        if pat.search(hay_collapsed):
            return "found"
    if len(toks) >= 12 and " ".join(toks[:6]) in hay and " ".join(toks[-6:]) in hay:
        return "split"
    return "missing"


def present(chunk, hay, hay_collapsed):
    return chunk is not None and locate(chunk, hay, hay_collapsed) == "found"


# cross-references resolved by review/tools/xref_stub.tex in the standalone
# documents (in the full manuscript they come from the real labels)
STUB = {"sec:continuum": "section 2",
        "sec:verification": "section 5",
        "app:asymptotics": "appendix a",
        "app:energy_flux": "appendix b"}


def xref_check(tex, hay):
    """Every label used by the source must render with its stub number, and a
    label the source does not use must not leak into the rendering."""
    ok, notes = True, []
    for lab, rendered in STUB.items():
        used = ("\\ref{%s}" % lab) in tex
        shown = rendered in hay
        ok = ok and (used == shown)
        notes.append(f"{rendered}{'' if shown else ' not'} rendered"
                     f"{'' if used else ' (unused)'}")
    return "cross-refs: " + ", ".join(notes), ok


def check(name, pages, chunks, expect_banner=False, extra=()):
    ok = True
    norm_pages = [normalize(clean_page(p)) for p in pages]
    hay = " ".join(norm_pages)
    hay_c = " ".join(normalize_collapsed(clean_page(p)) for p in pages)
    found = split = missing = 0
    miss_examples = []
    for c in chunks:
        r = locate(c, hay, hay_c)
        if r == "found":
            found += 1
        elif r == "split":
            split += 1
        else:
            missing += 1
            if len(miss_examples) < 3:
                miss_examples.append(c[:70])
    unresolved = any("??" in clean_page(p) for p in pages)   # raw text: '?' is stripped by normalize()
    line = f"  {name}: pages={len(pages)}"
    if expect_banner:
        banner = next((i + 1 for i, p in enumerate(pages)
                       if "BIBLIOGRAPHY ONLY" in p), None)
        line += f" introduction=1-{banner - 1 if banner else '?'} bibliography={banner}-{len(pages)}" \
                if banner else " introduction=? (banner not found)"
        ok = ok and banner is not None
    line += (f" source chunks: found={found} split={split} missing={missing}"
             f"; unresolved '??'={unresolved}")
    for label, cond in extra:
        line += f"; {label}={cond}"
        ok = ok and cond
    ok = ok and missing == 0 and not unresolved
    print(line + "; " + ("PASS" if ok else "FAIL"))
    for m in miss_examples:
        print(f"      missing chunk: {m!r}")
    return ok, hay, hay_c


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else "."
    out = os.path.join(repo, "review")
    old_tex = open(os.path.join(out, "build", "intro_old.tex"), encoding="utf-8").read()
    r3_tex = open(os.path.join(out, "build", "intro_r3.tex"), encoding="utf-8").read()
    new_tex = open(os.path.join(out, "build", "intro_new.tex"), encoding="utf-8").read()
    old_chunks, new_chunks = source_chunks(old_tex), source_chunks(new_tex)
    r3_chunks = source_chunks(r3_tex)

    # passages that exist in one source only (witnesses that the PDFs differ)
    old_only = sorted(set(old_chunks) - set(new_chunks), key=len, reverse=True)
    new_only = sorted(set(new_chunks) - set(old_chunks), key=len, reverse=True)
    w_old = old_only[0] if old_only else None
    w_new = new_only[0] if new_only else None
    r3_only = sorted(set(r3_chunks) - set(new_chunks), key=len, reverse=True)
    w_r3 = r3_only[0] if r3_only else None

    print("---- PDF verification ----")
    results = {}

    pages = page_texts(os.path.join(out, "Introduction_OLD.pdf"))
    hay = " ".join(normalize(clean_page(p)) for p in pages)
    hay_c = " ".join(normalize_collapsed(clean_page(p)) for p in pages)
    extra = [("baseline-only passage present", present(w_old, hay, hay_c)),
             ("revision-only passage absent", not present(w_new, hay, hay_c)),
             xref_check(old_tex, hay)]
    results["Introduction_OLD.pdf"] = check("Introduction_OLD.pdf", pages, old_chunks,
                                            expect_banner=True, extra=extra)

    pages = page_texts(os.path.join(out, "Introduction_NEW.pdf"))
    hay = " ".join(normalize(clean_page(p)) for p in pages)
    hay_c = " ".join(normalize_collapsed(clean_page(p)) for p in pages)
    extra = [("revision-only passage present", present(w_new, hay, hay_c)),
             ("baseline-only passage absent", not present(w_old, hay, hay_c)),
             xref_check(new_tex, hay)]
    results["Introduction_NEW.pdf"] = check("Introduction_NEW.pdf", pages, new_chunks,
                                            expect_banner=True, extra=extra)

    pages = page_texts(os.path.join(out, "Introduction_COMPARE.pdf"))
    results["Introduction_COMPARE.pdf"] = check("Introduction_COMPARE.pdf", pages,
                                                old_chunks + new_chunks)

    pages = page_texts(os.path.join(out, "Introduction_R3_vs_Final.pdf"))
    hay = " ".join(normalize(clean_page(p)) for p in pages)
    hay_c = " ".join(normalize_collapsed(clean_page(p)) for p in pages)
    extra = [("round-3-only passage present", present(w_r3, hay, hay_c)),
             ("revision-only passage present", present(w_new, hay, hay_c)),
             xref_check(new_tex, hay)]
    results["Introduction_R3_vs_Final.pdf"] = check("Introduction_R3_vs_Final.pdf", pages,
                                                    r3_chunks + new_chunks, extra=extra)

    pages = page_texts(os.path.join(out, "Manuscript_OLD.pdf"))
    results["Manuscript_OLD.pdf"] = check("Manuscript_OLD.pdf", pages, old_chunks)

    pages = page_texts(os.path.join(out, "Manuscript_NEW_Stage1.pdf"))
    results["Manuscript_NEW_Stage1.pdf"] = check("Manuscript_NEW_Stage1.pdf", pages, new_chunks)

    ok = all(v[0] for v in results.values())
    print("  overall: " + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
