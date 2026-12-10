# Section 6 Required Corrections

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08

---

## Items Requiring Correction in Section 6 (and related sections)

Based on Section 5 verification, the following items require correction when Section 6 is revised:

### 1. Case C Gap Width Claims

**Issue:** Historical data shows gap width decreasing from 2.5732 (4×4 mesh) to 1.9179 (64×64 mesh). Our N=16 verification shows frequencies still changing between meshes (~2-3% change from N=8 to N=16).

**Required action:** Do not claim a converged gap width. Report the gap width at each mesh with remaining uncertainty.

### 2. Homogeneous Case H "Directional Gap" Claims

**Issue:** Section 5 reports Δ_GX = 1.3×10⁻³ as a "directional separation" at AR=5, θ=0°. Our wave-vector sampling analysis confirms 0 band gaps in homogeneous Case H (max(ωₙ) < min(ωₙ₊₁) across all k-points).

**Required action:** Qualify any directional separation claim as a reduced-zone separation, not a Bragg gap. State explicitly that no complete band gap exists in the homogeneous medium.

### 3. Convergence Order

**Issue:** Section 5 claims p = 4.17 from a 3-point fit. Our verification across 4 mesh sizes shows p ≈ 3.9–4.0 for gradient-elastic configurations.

**Required action:** Update to reflect the broader verification range.

### 4. Figure and Table References

- Figure 5 (mesh convergence): Consistent with our verification — no correction needed.
- Table 4 (consistency suite): Consistent with our verification — no correction needed.
- Table tab:gap_summary (directional separations): May need qualification about reduced-zone vs Bragg gap distinction.

---

## Sections NOT to Edit Yet

Per instructions, Section 6 is not to be edited during Section 5 work. This document records required corrections for the Section 6 phase.
