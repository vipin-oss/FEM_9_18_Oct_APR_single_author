# Stage 2 build record

**Script:** `review/stage02/build_stage02.sh` (rewritten; Stage 1's `review/build_review.sh` is the reference).
**Toolchain:** TinyTeX (TeX Live 2024) at `$TINYTEX_ROOT=/tmp/tiny/ei1039-uji-master/.TinyTeX`; local additions `tex/latex/elsarticle`, `fonts/{tfm,type1}/txfonts`, and the `newtxmath.sty` `\\Bbbk` override (documented in `review/Introduction_Audit.md`). `SOURCE_DATE_EPOCH=1796749520` (2026-12-08T17:05:20Z), `FORCE_SOURCE_DATE=1`, for deterministic PDF timestamps and running-footer date.
**Python:** system Python with `PYTHONPATH=/tmp/pylibs` (numpy 2.4.6, sympy 1.14.0, mpmath 1.3.0) and `PYTHONPATH=/tmp/pdftools` (PyMuPDF via `fitz`) for verification.

## Ten PDFs produced

| # | PDF | Source |
|---|---|---|
| 1 | `Manuscript_OLD_Stage2.pdf` | Full manuscript at approved Stage 1 commit `ba08d1e` (sections/ from git archive) |
| 2 | `Manuscript_NEW_Stage2.pdf` | Full manuscript, ONLY `sections/sec02_continuum.tex` changed (working tree at `ba8a681`) |
| 3 | `Section2_OLD.pdf` | Standalone Section 2 from `ba08d1e` |
| 4 | `Section2_NEW.pdf` | Standalone Section 2 from working tree at `ba8a681` (C1–C7 corrections applied) |
| 5 | `Section2_COMPARE.pdf` | Old vs new Section 2 side-by-side comparison |
| 6 | `S02_Section2_Revision.pdf` | `review/stage02/S02_Section2_Revision.md` |
| 7 | `S02_Dependency_Map.pdf` | `review/stage02/S02_Dependency_Map.md` |
| 8 | `S02_Key_Results.pdf` | `review/stage02/S02_Key_Results.md` |
| 9 | `S02_Downstream_Items.pdf` | `review/stage02/S02_Downstream_Items.md` |
| 10 | `S02_Build_Record.pdf` | `review/stage02/S02_Build_Record.md` |

PDFs 6–10 are rendered from the five markdown records through a minimal markdown→LaTeX converter bundled in the build script, then compiled with the same pdflatex as the manuscript. All ten PDFs are copied into `review/stage02/`; PDF 2 is additionally copied to `review/Manuscript_NEW_Stage2.pdf` mirroring Stage 1's `review/Manuscript_NEW_Stage1.pdf`.

## Build steps

1. `compile()` helper: `pdflatex -interaction=nonstopmode`, then `bibtex` if `\\bibdata` is present in the aux, then two more `pdflatex` passes; reports rc, LaTeX errors (`^!`), undefined citations, undefined references, and page count from `p3.log`. All passes run unconditionally; judged by log content only.
2. Manuscripts: copy `sections/`, `figures/`, `tables/`, `references_IJES.bib`, `02_Blinded_Manuscript_IJES.tex` into scratch trees under `review/stage02/build/` and compile (preamble copied verbatim from the main file up to `\\begin{document}`).
3. Section 2 standalone: extract `sections/sec02_continuum.tex` from OLD (git archive at `ba08d1e`) and NEW (working tree); wrap in standalone preamble with `bm`, `graphicx`, `enumitem`, manuscript macros (`\\bmx`, `\\bmk`, `\\bmu`, `\\bmv`, `\\bmK`, `\\bmM`, `\\bmB`, `\\bmR`, `\\bmT`, `\\bmC`, `\\barw`, `\\bark`, `\\ellbar`, `\\dif`, `\\iu`, `\\tablebodyfont`, `\\bmhead`), bibliography support, and `\\label{app:asymptotics}` dummy; compile.
4. Comparison: diff-based side-by-side of OLD and NEW Section 2 source.
5. Records: each markdown file converted to LaTeX and compiled with article preamble.
6. Verification: every PDF must compile with rc=0, zero `^!` errors, zero undefined citations, zero undefined references; a nonzero result aborts with exit code 1.
7. Deliverables listed with sha256; committed source `sections/sec02_continuum.tex` compared byte-for-byte with source used in the build.

## Status

Overall PASS (script `build_stage02.sh` rc=0). All ten PDFs compile with zero LaTeX errors, zero undefined citations and zero undefined references, built with TinyTeX at fixed `SOURCE_DATE_EPOCH=1796749520`. P1–P4 micro-patches applied to `sections/sec02_continuum.tex`; all 10 PDFs regenerated from corrected source.

**Section 2 standalone builds:**
- `Section2_OLD.pdf`: 3 pages, rc=0, 0 errors, 0 undefined citations, 0 undefined references
- `Section2_NEW.pdf`: 6 pages, rc=0, 0 errors, 0 undefined citations, 0 undefined references
- `Section2_COMPARE.pdf`: 9 pages, rc=0, 0 errors, 0 undefined citations, 0 undefined references

**C1 verification:** The negative sign in `eq:elastic_boundary_work` bulk term renders correctly in `Section2_NEW.pdf` (checked via pdftotext output).

**Manuscript builds:**
- `Manuscript_OLD_Stage2.pdf`: 34 pages, rc=0
- `Manuscript_NEW_Stage2.pdf`: 37 pages, rc=0

## Deliverables

All ten PDFs are committed under `review/stage02/`. The build directory `review/stage02/build/` contains intermediate logs and is not committed.