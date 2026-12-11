# Section 6 Required Corrections

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Section 5 status:** All four corrections complete, verified, and committed.

---

## Section 5 Corrections (COMPLETED — committed at 854d9f8 plus local fixes)

### Issue 1 — Directional-gap verification (CORRECTED)

**Fix:** Corrected to `Delta_GX = min_GX(omega_3) - max_GX(omega_2)` over the full Gamma-X-M-Gamma path, reusing Stage 3 analytical folded-spectrum results.

**Result:** Directional gap is NOT sampling-converged (AR=7, theta=0: 41pt=+0.067732 → 5121pt=+0.000343, ~198x reduction). On Gamma-X only, Delta_GX is positive (touching); on the full path, it is negative (overlap). No converged directional gap claimed.

### Issue 2 — Frequency normalisation (CORRECTED in tex)

**Fix:** `sections/sec05_verification.tex` now uses `bar{omega}_C = omega * L / (pi * cT_matrix)` for Case C, explicitly distinguished from `bar{omega} = omega * L / cT` used in Sections 3–4. Related by a factor of pi, never conflated.

**Verified:** cT_matrix = 1138.407651, pi * cT / L = 3576.413112, JSON frequency_scale = 3576.4 (ratio 1.000004).

### Issue 3 — Mesh-convergence discussion cleanup (CORRECTED in tex)

**Fix:** Removed unsupported sampling inference about absence of complete homogeneous gap. Replaced with reference to Section 3 analytical argument ("directional separations are reduced-zone quantities, not Bragg gaps"). Clarified that FEM mesh error and wave-vector sampling error are different quantities.

### Issue 4 — Composite verification with sparse FEM (CORRECTED)

**Two sub-issues fixed:**

**(a) Sparse eigenvector orthogonality:** ZᴴMZ deviation was 0.5–0.9 at N≥16 (unacceptable). Fixed by Löwdin symmetric orthogonalization post-processing within degenerate eigenvalue clusters. After correction:
- N=4, 8 (dense): ZᴴMZ dev ~1e-16
- N=16 (sparse): ZᴴMZ dev ~1e-9 to 1e-11
- N=32 (sparse): ZᴴMZ dev ~1e-7 to 1e-11
- All residuals < 1e-7, no Inf/NaN, eigenvalue multiplicities preserved.

**(b) Correct band identification:** The composite gap is between Bands 3 and 4 (1-indexed), not Bands 2 and 3.

**Results: Delta_GX = min(omega_4) - max(omega_3) over Gamma-X-M-Gamma:**

| N | max(ω₃) | min(ω₄) | Delta_GX |
|---|---------|---------|----------|
| 4 | 4783.79 | 5585.11 | +801.32 |
| 8 | 4458.74 | 5252.45 | +793.71 |
| 16 | 4382.25 | 5160.61 | +778.36 |
| 32 | 4332.07 | 5098.76 | +766.69 |

Gap is positive but NOT converged — narrows with refinement. No converged gap width claimed. Consistent with abstract: "this gap gets narrower."

Subcell refinement at N=16: n_sub=4 vs n_sub=8 changes frequencies by ~0.2–0.3%.

### Issue 3 — Stage 3 Evidence Reuse (CORRECTED)

**Fix:** Wavevector sampling script now reads Stage 3 CSV (`s03_gap_42_configs.csv`) directly instead of hard-coding claims.

**Corrected claims:**
- 41 touching, 1 negative overlap (AR=10, theta=0, -0.0402) — NOT "all 42 configs have zero gap"
- nmax_converged varies: nmax=2, 4, 6, 8 — NOT "smallest certified nmax=2" for all
- All 42 configs cutoff-certified
- Distinguishes Gamma-X segment from full Gamma-X-M-Gamma path
- Conservative analytical reciprocal-vector cutoff bound computed for each configuration

---

## Items Requiring Correction in Section 6 (when Section 6 is revised)

### 1. Case C Gap Width Claims

**Issue:** Historical data shows gap width decreasing. Our verification across N=4→32 shows Bands 3-4 gap narrowing from +801.3 to +766.7 (still positive, not converged).

**Required action:** Do not claim a converged gap width. Report the gap width at each mesh with remaining uncertainty. Use Bands 3-4 (not Bands 2-3).

### 2. Homogeneous Case H "Directional Gap" Claims

**Issue:** Section 5 reports Delta_GX as a "directional separation." Stage 3 confirms 41 touching + 1 negative overlap among 42 configs.

**Required action:** Qualify any directional separation claim as a reduced-zone quantity, not a Bragg gap. State explicitly that no complete band gap exists in the homogeneous medium (per Section 3 analytical argument).

### 3. Convergence Order

**Issue:** Section 5 claims p = 4.17 from a 3-point fit. Our verification across 4 mesh sizes shows p ≈ 3.9–4.0 for gradient-elastic configurations.

**Required action:** Update to reflect the broader verification range.

### 4. Figure and Table References

- Figure 5 (mesh convergence): Consistent with our verification — no correction needed.
- Table 4 (consistency suite): Consistent with our verification — no correction needed.
- Table tab:gap_summary (directional separations): May need qualification about reduced-zone vs Bragg gap distinction and sampling sensitivity.
- Table tab:case_parameters: Uses `omega_{0,C} = pi c_{t,m}/L` — consistent with Section 5 Case-C normalization.

---

## Sections NOT to Edit Yet

Per instructions, Section 6 is not to be edited during Section 5 work. This document records required corrections for the Section 6 phase. Do not start Section 6. Do not merge into main.
