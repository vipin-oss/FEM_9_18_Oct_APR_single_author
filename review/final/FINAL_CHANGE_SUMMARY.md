# Final Change Summary

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Scope:** Sections 7–9, Abstract, Bibliography

---

## 1. Section 7 Corrections (A1-A4)

### A1: Phase-velocity classification corrected
**File:** `sections/sec07_steering.tex`
- `a > b > 0`: phase velocity increases toward finite asymptote from below (was "increases without bound")
- `a < b`: phase velocity decreases toward asymptote from above (removed "saturation from below" contradiction)
- Longitudinal branch included (removed transverse-branch exclusivity)

### A2: Gradient-energy fraction notation corrected
**File:** `sections/sec07_steering.tex`
- Dimensional form: `Wg/(Wc+Wg) = a k²/(1+a k²)` with `a = l_eff²/10`
- Non-dimensional form: `Wg/(Wc+Wg) = π² ā k̄²/(1+π² ā k̄²)` with `ā = a/L²`
- Figure 13(a) identified as AR=5 major-axis configuration
- Figure 13(b) identified as isotropic reference (subject to historical parameter evidence)
- Isotropic reference values: 0.0395% at k̄=0.1, 3.7981% at k̄=1.0

### A3: Appendix A consistency corrections
**File:** `sections/appA_asymptotics.tex`
- 1/10 factor: "adopted normalisation factor, distinct from geometric second moment"
- Unbounded phase velocity qualified as requiring positive gradient stiffness (a > 0)
- 0.3162278 clarified as applying to isotropic reference parameters
- Longitudinal branch included; transverse exclusivity removed

### A4: Section 6 closure verified
- fig15_caseC_mode_shapes.pdf identical in figures/ and computational/figures/ (same MD5)
- Reconstruction script section6_mode_shapes_figure.py committed and tracked

---

## 2. Section 8 Corrections (minor closure)

**File:** `sections/sec08_discussion.tex`
- Historical p=4.17 distinguished from reconstructed-solver verification
- Not all numerical checks claimed as independently reproduced (energy-flux and transfer-matrix are)
- Removed "not as an internal audit" phrase
- Original four-paragraph structure preserved

---

## 3. Section 9 — Conclusions Revision

**File:** `sections/sec09_conclusions.tex`
- Retained original itemised structure (6 items)
- All findings updated to reflect verified results:
  - Exact analytical dispersion for transverse and longitudinal waves
  - BFS benchmarked against homogeneous analytical solution
  - Length-tensor anisotropy modifies dispersion and group-velocity direction
  - 0.0677 is sampling-dependent, not converged physical gap
  - 41 touching + 1 overlapping configuration among 42 designs
  - No complete band gap in homogeneous medium
  - Continuous steering max AR=10 ≈ 2.7940°; 5°-sampled ≈ 2.7846°
  - Composite Bands 3–4 separation narrows with refinement; converged width not established
  - Inclusion-phase anisotropy modifies X-point separation; not complete gap optimisation
  - Micro-inertia asymptote when b > 0; 0.3162278 for isotropic reference

---

## 4. Abstract Revision

**File:** `02_Blinded_Manuscript_IJES.tex`
- Removed: converged directional-gap maximum of 0.0677
- Removed: complete composite band-gap establishment
- Removed: universal high-wavenumber saturation at 0.3162
- Removed: unverified numerical optimisation or angular accuracy
- Communicates: direction-dependent strain-gradient elasticity, exact homogeneous dispersion, conforming BFS formulation, sampling-sensitive separations, heterogeneous composite application, limited inclusion anisotropy and micro-inertia findings

---

## 5. Bibliography Fix

**File:** `references_IJES.bib`
- Entry `papargyribeskou2009`: DOI 10.1016/j.ijsolstr.2009.01.024 was a concrete damage paper by Li & Ren
- Corrected to: Structural Engineering and Mechanics, 15(6), 705–716 (2003), DOI: 10.12989/sem.2003.15.6.705

---

## 6. Deliverables Created

| Deliverable | Path |
|-------------|------|
| Section 7 review reports | `review/stage07/` |
| Section 8 review reports | `review/stage08/` |
| Final review reports | `review/final/` |
| Overleaf-ready ZIP (Sec 7+8) | `section8_manuscript_overleaf.zip` |
| Final manuscript ZIP | `01_Manuscript_Overleaf.zip` |
| FEM source code ZIP | `02_Complete_FEM_Source_Code.zip` |
| Research backup ZIP | `03_Complete_Research_Backup.zip` |
| FEM source code ZIP (earlier) | `fem_source_code.zip` |

---

---

## 7. Release Corrections

### Appendix B: Energy flux terminology
**File:** `sections/appB_energy_flux.tex`
- "mean stored energy" → "total cycle-averaged mechanical energy" (2 instances)

### Appendix C: Historical gap qualification
**File:** `sections/appC_extended_checks.tex`
- Historical Case-C complete-gap estimates explicitly qualified as unrecovered historical data on a different dimensional scale from reconstructed results

### Cover letter consistency
**File:** `03_Cover_Letter_IJES.tex`
- Steering maximum updated to 2.7940° continuous (AR=10) / 2.7846° 5°-sampled
- "gap" → "band separation" for composite

---

## 8. Files NOT Modified (per constraints)

- Sections 1–6: Not modified beyond explicitly authorised Figure 15 preservation
- Section 9: Not started before this stage (now complete)
- Main branch: Not merged into
- No new physical models, materials, or geometries added
