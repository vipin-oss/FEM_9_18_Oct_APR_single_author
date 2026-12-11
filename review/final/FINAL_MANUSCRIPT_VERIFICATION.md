# Final Manuscript Verification

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Commit:** `7c99fef` (baseline), final commit pending
**Date:** 2026-12-08
**Status:** Final manuscript complete, awaiting independent verification

---

## 1. Manuscript Files Verified

| File | Status | Notes |
|------|--------|-------|
| `01_Title_Page_IJES.tex` | Verified | Title, author, ORCID, funding, competing interest |
| `02_Blinded_Manuscript_IJES.tex` | Verified | Abstract revised, all sections included, appendices, bibliography |
| `03_Cover_Letter_IJES.tex` | Verified | Consistent with final scientific claims |
| `references_IJES.bib` | Verified | Papargyri-Beskou DOI fixed (see below) |
| `sections/sec01_*.tex` through `sec09_*.tex` | Verified | All sections present and corrected |
| `sections/appA_*.tex` through `appC_*.tex` | Verified | All appendices present |
| `figures/*.pdf` | Verified | All 15 figures present |
| `tables/*.tex` | Verified | All 8 tables present |

---

## 2. Corrected Bibliography Entry

**Entry:** `papargyribeskou2009`

**Before (incorrect):**
- Journal: International Journal of Solids and Structures
- Volume: 46, Number: 10, Pages: 2151–2159, Year: 2009
- DOI: 10.1016/j.ijsolstr.2009.01.024 (actually Li & Ren concrete damage paper)

**After (corrected):**
- Journal: Structural Engineering and Mechanics
- Volume: 15, Number: 6, Pages: 705–716, Year: 2003
- DOI: 10.12989/sem.2003.15.6.705

**Evidence:** Verified via web search — DOI 10.1016/j.ijsolstr.2009.01.024 belongs to Li & Ren (2009) "Stochastic damage model for concrete based on energy equivalent strain," not Papargyri-Beskou & Beskos.

---

## 3. Cross-Manuscript Consistency Check

### Superseded claims removed/corrected:

| Claim | Location | Correction |
|-------|----------|------------|
| 0.0677 as converged physical gap | Sec 6, 8, 9, Abstract | Identified as sampling-dependent; 81-pt → 0.0186, 5121-pt → 0.0003 |
| Complete composite band gap | Sec 6, 8, 9, Abstract | Converged width not established; no complete BZ gap claimed |
| 0.3162 as universal phase-speed limit | Sec 7, 8, 9, Abstract | Qualified as isotropic reference only; longitudinal branch included |
| FEM calculations at k̄=200 | Sec 7, 8, App A | Explicitly stated as analytical evaluations, not FEM |
| "not as an internal audit" | Sec 8 | Removed; discussion reads as scientific journal article |
| Transverse-branch exclusivity | Sec 7, App A | Longitudinal branch included with corresponding classical wave speed |

### Claims preserved as correct:

| Claim | Location | Verification |
|-------|----------|--------------|
| Analytical dispersion relation | Sec 2, App A | Verified numerically |
| Conforming BFS element | Sec 4 | 140 unit tests pass |
| No complete gap in homogeneous medium | Sec 6, 8, 9 | 41 touching + 1 overlapping in continuous domain |
| Steering maxima | Tab 07, Sec 8, 9 | Continuous: 2.7940° (AR=10); 5°-sampled: 2.7846° |
| Micro-inertia asymptote | Sec 7, App A | 0.3162278 for isotropic reference |
| Case C band separation narrows | Sec 6, 8, 9 | +801.3 rad/s (N=4) → +766.7 rad/s (N=32) |

---

## 4. Figure and Table References

All `\ref{}` targets verified to exist. All `\label{}` targets verified to be referenced. No undefined references detected by inspection.

---

## 5. PDF Compilation

**Status:** Blocked — no LaTeX/pdflatex available in environment.

**Required:** TeX Live with elsarticle class, bibtex, newtxtext/newtxmath packages.

**Overleaf-ready package:** `01_Manuscript_Overleaf.zip` includes complete manuscript with title page, blinded manuscript, cover letter, all sections, figures, tables, references, and appendices.

---

## 6. Known Limitations (from manuscript)

- Wave-vector sampling sensitivity
- Composite mesh and interface-integration convergence
- Historical solver unavailability and reconstruction limitations
- Limits of additional composite investigations
- Linear, local, isothermal, two-dimensional model; no dissipation, nonlinear effects, piezoelectric coupling, or 3D polarisation modes

---

**Manuscript is complete and internally consistent. Awaiting independent verification and author approval.**
