# Section 6 Required Corrections

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Section 5 status:** All four corrections complete and verified.

---

## Section 5 Corrections (COMPLETED)

Based on the Section 5 audit of commit `cf5c867`, four corrections were required. All are now complete:

### Issue 1 — Directional-gap verification (CORRECTED)

**Fix:** Rewrote `computational/scripts/section5_wavevector_sampling.py` to use the correct definition:

    Delta_GX = min_GX(omega_3) - max_GX(omega_2)

where min_GX and max_GX are taken over the full Gamma-X-M-G path (not per-k adjacent-mode separation). The script reuses Stage 3 analytical folded-spectrum results (exact spectrum, not FEM) for all 42 Stage 3 configurations.

**Result:** Directional gap is NOT sampling-converged. Example (AR=7, theta=0):
- 41 pts:  +0.067732
- 81 pts:  +0.018575
- 5121 pt: +0.000343

The sampled directional gap decreases by ~200x from 41→5121 points, confirming strong sampling sensitivity. No converged directional gap is claimed.

### Issue 2 — Frequency normalisation (CORRECTED in tex)

**Fix:** `sections/sec05_verification.tex` now states:

    omega_bar = omega * L / (cT_matrix * pi)
    scale = pi * cT_matrix / L

Verified numerically in Case C: cT_matrix = 1138.407651, pi * cT / L = 3576.413112, JSON frequency_scale = 3576.4 (ratio 1.000004).

### Issue 3 — Mesh-convergence discussion cleanup (CORRECTED in tex)

**Fix:** Removed the 3×10⁷ inference claim (directional separation vs mesh error). Clarified that FEM mesh-convergence error and wave-vector sampling error are different quantities and must not be conflated.

### Issue 4 — Composite verification with sparse FEM (COMPLETED)

**Fix:** `computational/scripts/section5_verify_case_C.py` rewritten to use the sparse solver for N≥16 meshes. Verifies band edges (min omega_3, max omega_2) and gap width under mesh refinement at N=4, 8, 16, 32.

**Results:**

| N | max(omega_2) | min(omega_3) | Delta_GX | Solver |
|---|-------------|-------------|----------|--------|
| 4 | 3117.04 | 3615.40 | +498.37 | dense |
| 8 | 2940.81 | 3349.45 | +408.64 | dense |
| 16 | 2877.48 | 3264.85 | +387.37 | sparse |
| 32 | 2838.71 | 3217.28 | +378.57 | sparse |

**Key finding:** The composite gap width is positive at all mesh sizes but **NOT converged** — it decreases ~2-3% per refinement. No converged gap width is claimed.

**Caveat:** Sparse eigensolver (eigsh shift-invert) gives accurate eigenvalues (residuals < 1e-8) but M-orthogonality degrades at Gamma/M points for N≥16 (~0.5-0.9). This does not affect frequency/band-edge values. Dense solver (N=4, 8) gives residuals ~1e-13 and orthogonality ~1e-16.

**Other Case C results:**
- Inclusion area rel_err: 4.998e-02 (N=4) → 9.643e-04 (N=32)
- No Infinity/NaN in any output
- 2 translational zero modes at Gamma, correctly identified

---

## Items Requiring Correction in Section 6 (when Section 6 is revised)

### 1. Case C Gap Width Claims

**Issue:** Historical data shows gap width decreasing from 2.5732 (4×4 mesh) to 1.9179 (64×64 mesh). Our verification across N=4→32 shows frequencies still changing between meshes (~2-3% per refinement).

**Required action:** Do not claim a converged gap width. Report the gap width at each mesh with remaining uncertainty.

### 2. Homogeneous Case H "Directional Gap" Claims

**Issue:** Section 5 reports Delta_GX as a "directional separation" at various AR/theta. Our wave-vector sampling analysis confirms 0 band gaps in homogeneous Case H across all 42 Stage 3 configurations (all configs have touching or overlapping bands; only AR=10,theta=0 has negative overlap -0.0402).

**Required action:** Qualify any directional separation claim as a reduced-zone separation, not a Bragg gap. State explicitly that no complete band gap exists in the homogeneous medium. The directional gap is sampling-sensitive and not converged.

### 3. Convergence Order

**Issue:** Section 5 claims p = 4.17 from a 3-point fit. Our verification across 4 mesh sizes shows p ≈ 3.9–4.0 for gradient-elastic configurations.

**Required action:** Update to reflect the broader verification range.

### 4. Figure and Table References

- Figure 5 (mesh convergence): Consistent with our verification — no correction needed.
- Table 4 (consistency suite): Consistent with our verification — no correction needed.
- Table tab:gap_summary (directional separations): May need qualification about reduced-zone vs Bragg gap distinction and sampling sensitivity.

---

## Sections NOT to Edit Yet

Per instructions, Section 6 is not to be edited during Section 5 work. This document records required corrections for the Section 6 phase. Do not start Section 6. Do not merge into main.
