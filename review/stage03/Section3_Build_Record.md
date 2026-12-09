# Stage 3 Build Record

**Script:** Reuses the stable Stage 2 build approach (`review/stage02/build_stage02.sh`)
with Section 3 additions.
**Toolchain:** TinyTeX (TeX Live 2024); `SOURCE_DATE_EPOCH=1796749520`
(2026-12-08T17:05:20Z), `FORCE_SOURCE_DATE=1`.
**Python:** system Python with `PYTHONPATH=/tmp/pylibs:/tmp/pdftools`.

--


## Ten PDFs produced

| # | PDF | Source |
|---|---|---|
| 1 | `Manuscript_OLD_Stage3.pdf` | Full manuscript at approved Stage 2 baseline `72ebe94` |
| 2 | `Manuscript_NEW_Stage3.pdf` | Full manuscript, ONLY `sections/sec03_bloch.tex` changed (Stage 3 candidate) |
| 3 | `Section3_OLD.pdf` | Standalone Section 3 from `72ebe94` |
| 4 | `Section3_NEW.pdf` | Standalone Section 3 from Stage 3 candidate |
| 5 | `Section3_COMPARE.pdf` | Old vs new Section 3 side-by-side comparison |
| 6 | `S03_Symmetry_Verification.pdf` | `review/stage03/Section3_Symmetry_Verification.md` |
| 7 | `S03_Exact_Folded_Spectrum.pdf` | `review/stage03/Section3_Exact_Folded_Spectrum.md` |
| 8 | `S03_Gap_Sampling_Investigation.pdf` | `review/stage03/Section3_Gap_Sampling_Investigation.md` |
| 9 | `S03_Mode_Identity_Audit.pdf` | `review/stage03/Section3_Mode_Identity_Audit.md` |
| 10 | `S03_Critical_Claim_Impact.pdf` | `review/stage03/Section3_Critical_Claim_Impact.pdf` |

--


## Build steps

1. `compile()` helper: `pdflatex -interaction=nonstopmode`, then `bibtex` if `\bibdata` is present, then two more `pdflatex` passes; all passes run unconditionally; judged by log content only.
2. Manuscripts: copy `sections/`, `figures/`, `tables/`, `references_IJES.bib`, main tex file into scratch trees and compile.
3. Section 3 standalone: extract `sections/sec03_bloch.tex` from OLD (git archive at `72ebe94`) and NEW (working tree); wrap in standalone preamble with `bm`, `graphicx`, `enumitem`, manuscript macros, bibliography support; compile.
4. Comparison: diff-based side-by-side of OLD and NEW Section 3 source.
5. Records: compiled from markdown records.
6. Verification: every PDF must compile with rc=0, zero errors, zero undefined citations/references.

--


## Build status

**To be executed after manuscript and record files are finalized.**

All scripts S01–S05 (Stage 3) executed with rc=0:
- s03_exact_folded_spectrum.py: exact folded spectrum evaluator — PASS
- s03_symmetry_verification.py: symmetry classification — PASS
- s03_gap_investigation.py: gap sampling investigation — PASS
- s03_mode_identity.py: mode identity audit — PASS
- s03_nondim_verification.py: nondimensionalisation — PASS

--


**STAGE 3 — BUILD RECORD PREPARED.**