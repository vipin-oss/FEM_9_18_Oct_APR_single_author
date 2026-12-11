# Composite Results Verification (Case C)

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Geometry:** Epoxy–YBCO periodic cell, r0/L=0.30, filling fraction 28.27%

---

## 1. Material Constants (Verified)

| Parameter | Matrix (Epoxy) | Inclusion (YBCO) | Source |
|-----------|---------------|------------------|--------|
| rho (kg/m³) | 1142.0 | 6333.0 | case_C.json |
| mu (Pa) | 1.48e9 | 37.0e9 | case_C.json |
| lambda (Pa) | 4.57e9 | 95.0e9 | case_C.json |
| l_iso/L | 0.10 | 0.10 | case_C.json |
| ell_i/L | 0.20 | 0.20 | case_C.json |
| cT (m/s) | 1138.41 | — | computed: sqrt(mu/rho) |
| cT·π/L (rad/s) | 3576.41 | — | Case C frequency scale |

**Frequency scale:** omega_bar_C = omega · L / (cT_matrix · π). Differs from Sections 3–4 convention (omega_bar = omega · L / cT) by factor of π.

---

## 2. Length-Tensor and Micro-Inertia Parameters

- Matrix: isotropic length tensor (AR=1), l_iso=0.10 m, ell_i=0.20 m
- Inclusion: isotropic length tensor (AR=1), l_iso=0.10 m, ell_i=0.20 m
- Both phases use the same constitutive model (isotropic_C_eng)
- No phase-dependent anisotropy in the base Case C model

---

## 3. Frequency Normalisation (Verified)

| Quantity | Value |
|----------|-------|
| cT_matrix | 1138.4077 m/s |
| cT · π / L | 3576.4131 rad/s |
| JSON frequency_scale | 3576.4 rad/s |
| Ratio computed/JSON | 1.000004 |

**Conclusion:** Frequency scale verified. Case C uses omega_bar_C = omega · L / (cT · π), distinct from Sections 3–4 convention.

---

## 4. Band Pair (Verified)

**Composite band gap of interest: Bands 3–4 (1-indexed), NOT Bands 2–3.**

- Bands 2–3: Negative (overlap) at all mesh sizes — do NOT form a gap
- Bands 3–4: Positive at all mesh sizes, but narrowing with refinement

---

## 5. Integration Scheme (Verified)

- Sub-cell Gauss sampling on Cartesian mesh for cut circular interface
- N_GAUSS = 4, N_SUB = 4
- Inclusion area convergence: rel_err 4.998e-02 (N=4) → 9.643e-04 (N=32)

---

## 6. Wave-Vector Sampling Domain

**Case H (homogeneous):** Gamma-X-M-Gamma path, verified via exact analytical folded spectrum.

**Case C (composite):** The gap width reported is the sampled dimensional separation between Bands 3–4 over the Brillouin-zone sample points used in the FEM calculation. No claim of complete Brillouin-zone gap based only on boundary-path sampling.

---

## 7. Reconstructed FEM Results (Verified)

| Mesh | N_DOFS | omega_3_bar (X) | omega_4_bar (X) | Gap (omega_bar) | Gap (rad/s) | ZᴴMZ dev | Max rel residual |
|------|--------|-----------------|-----------------|-----------------|-------------|----------|------------------|
| 4×4 | 200 | 1.2253 | 1.4430 | +0.5433 | +801.32 | 4.44e-16 | 5.19e-14 |
| 8×8 | 648 | — | — | +0.5382 | +793.71 | 6.66e-16 | 1.45e-13 |
| 16×16 | 2312 | 1.2253 | 1.4430 | +0.5279 | +778.36 | 2.19e-09 | 4.56e-10 |
| 32×32 | 8712 | — | — | +0.5200 | +766.69 | 1.42e-07 | 8.10e-08 |

**Gap trend:** Narrows from +801.32 to +766.69 rad/s (~4.3% reduction). Not converged. No converged gap width claimed.

**Consistency with abstract:** "a gap between Bands 3 and 4 is visible on each computed mesh, but this gap gets narrower." ✓

---

## 8. Historical Results (Not Independently Reproduced)

| Mesh | Gap width (historical) | Notes |
|------|----------------------|-------|
| 4×4 | 2.5732 | Different scale/normalisation |
| 8×8 | 2.2504 | — |
| 16×16 | 2.0722 | — |
| 32×32 | 1.9736 | — |
| 64×64 | 1.9179 | — |

**Key finding:** Historical values are on a different dimensional scale and use a different normalisation than the reconstructed results. The two sequences CANNOT be combined in a single convergence sequence.

**Historical gap vs inclusion radius:** At 4×4 mesh, increasing r0/L from 0.20 to 0.30 widens gap from 0.8288 (16.61%) to 2.5732 (43.94%); narrows to 2.4426 (37.00%) at r0/L=0.40.

---

## 9. Discrepancy Investigation

**Checked:** Material constants ✓, length-tensor parameters ✓, frequency normalisation ✓, band pair ✓, integration scheme ✓, wave-vector sampling domain ✓.

**Conclusion:** The discrepancy between historical and reconstructed results is NOT caused by normalisation alone. The historical results use a different solver (unavailable), different dimensional scaling, and possibly different gap definition (full Brillouin zone vs sampled path). The results are independent datasets.

**Action:** Historical and reconstructed results are clearly distinguished in the manuscript. Neither is presented as a reproduction of the other.

---

## 10. No Complete Brillouin-Zone Gap Claim

The manuscript does NOT claim a complete Brillouin-zone gap based on selected wave vectors or boundary-path sampling only. The Case C gap is reported as a sampled Bands 3–4 separation, with explicit qualification that it has not converged.

---

## 11. Files

| File | Contents |
|------|----------|
| `computational/outputs/section5_case_C_verification.{json,txt}` | Original Case C verification (N=4,8,16,32) |
| `computational/outputs/section6_composite_anisotropy.{json,txt}` | Anisotropy investigation (Investigation A) |
| `computational/outputs/section6_mode_shapes.{json,txt}` | Mode shapes verification (Investigation B) |
| `computational/inputs/case_C.json` | Case C input parameters (preserved) |
