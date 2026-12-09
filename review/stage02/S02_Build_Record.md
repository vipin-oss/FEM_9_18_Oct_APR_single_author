# Stage 2 build record

**Script:** `review/stage02/build_stage02.sh` (new; Stage 1's `review/build_review.sh` is the reference).
**Toolchain:** TinyTeX (TeX Live 2024) at `$TINYTEX_ROOT=/tmp/tiny/ei1039-uji-master/.TinyTeX`; local additions `tex/latex/elsarticle`, `fonts/{tfm,type1}/txfonts`, and the `newtxmath.sty` `\Bbbk` override (documented in `review/Introduction_Audit.md`). `SOURCE_DATE_EPOCH=1796749520` (2026-12-08T17:05:20Z), `FORCE_SOURCE_DATE=1`, for deterministic PDF timestamps and running-footer date.
**Python:** system Python with `PYTHONPATH=/tmp/pylibs` (numpy 2.4.6, sympy 1.14.0, mpmath 1.3.0) and `PYTHONPATH=/tmp/pdftools` (PyMuPDF via `fitz`) for verification.

## Six PDFs produced

| # | PDF | Source |
|---|---|---|
| 1 | `Manuscript_NEW_Stage2.pdf` | Full manuscript, ONLY `sections/sec02_continuum.tex` changed (working tree) |
| 2 | `S02_Section2_Revision.pdf` | `review/stage02/S02_Section2_Revision.md` |
| 3 | `S02_Dependency_Map.pdf` | `review/stage02/S02_Dependency_Map.md` |
| 4 | `S02_Key_Results.pdf` | `review/stage02/S02_Key_Results.md` |
| 5 | `S02_Downstream_Items.pdf` | `review/stage02/S02_Downstream_Items.md` |
| 6 | `S02_Build_Record.pdf` | `review/stage02/S02_Build_Record.md` |

PDFs 2–6 are rendered from the five markdown records through a minimal markdown→LaTeX converter bundled in the build script, then compiled with the same pdflatex as the manuscript. All six PDFs are copied into `review/stage02/`; PDF 1 is additionally copied to `review/Manuscript_NEW_Stage2.pdf` mirroring Stage 1's `review/Manuscript_NEW_Stage1.pdf`.

## Build steps

1. `compile()` helper: `pdflatex -interaction=nonstopmode`, then `bibtex` if `\bibdata` is present in the aux, then two more `pdflatex` passes; reports rc, LaTeX errors (`^!`), undefined citations, undefined references, and page count from `p3.log`.
2. Manuscript: copy working-tree `sections/`, `figures/`, `tables/`, `references_IJES.bib`, `02_Blinded_Manuscript_IJES.tex` into a scratch tree under `review/stage02/build/` and compile (same preamble copied verbatim from the main file up to `\begin{document}`; no font/margin/spacing change).
3. Records: each markdown file is converted to LaTeX (headings, bold, inline code, itemised lists, simple tables, paragraphs) and compiled with a small article preamble (11pt, article class, newtx, booktabs, amsmath).
4. Verification: every PDF must compile with rc=0, zero `^!` errors, zero undefined citations, zero undefined references; a nonzero result aborts with exit code 1.
5. Deliverables are listed with sha256; the committed source `sections/sec02_continuum.tex` is compared byte-for-byte with the source used in the build.

## Status

Overall PASS (script `build_stage02.sh` rc=0). All six PDFs compile with zero LaTeX errors, zero undefined citations and zero undefined references, built with TinyTeX at fixed `SOURCE_DATE_EPOCH=1796749520`:

| PDF | Pages |
|---|---|
| `Manuscript_NEW_Stage2.pdf` | 34 |
| `S02_Section2_Revision.pdf` | 2 |
| `S02_Dependency_Map.pdf` | 2 |
| `S02_Key_Results.pdf` | 2 |
| `S02_Downstream_Items.pdf` | 1 |
| `S02_Build_Record.pdf` | 1 |

`Manuscript_NEW_Stage2.pdf` is additionally copied to `review/Manuscript_NEW_Stage2.pdf`, mirroring Stage 1's `review/Manuscript_NEW_Stage1.pdf`. Per-PDF rc and page counts are printed by the script on every run.
