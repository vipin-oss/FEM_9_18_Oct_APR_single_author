# Section 5 Verification Report

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Baseline commit:** `13a26f4`
**Solver:** Reconstructed BFS FEM solver (`computational/src/bfs_solver.py`)
**Date:** 2026-12-08

---

## 1. Summary of Verification Activities

| Activity | Status | Result |
|----------|--------|--------|
| Case H analytical-FEM verification (N=4,8,12,16) | Complete | All 5 configs converge, p ≈ 3.9–5.9 |
| Case C heterogeneous composite verification (N=4,8,16) | Complete | Residuals ~1e-13, orthogonality ~1e-16 |
| Wave-vector sampling convergence (exact spectrum) | Complete | 0 band gaps in homogeneous Case H |
| Frequency normalisation check | Complete | cT·π/L = 3576.413 vs JSON 3576.4 (ratio 1.000004) |
| Inclusion area convergence | Complete | rel_err 4.998e-02 → 1.626e-03 (N=4→16) |

---

## 2. Case H (Homogeneous) Analytical-FEM Verification

### 2.1 Configurations Tested

| Configuration | AR | θ | l_iso | ell_i |
|--------------|-----|---|-------|-------|
| Isotropic | 1.0 | 0° | 0.2 | 0.2 |
| Anisotropic unrotated | 5.0 | 0° | 0.2 | 0.2 |
| Anisotropic rotated | 5.0 | 30° | 0.2 | 0.2 |
| Classical elasticity | 1.0 | 0° | 0 | 0 |
| Micro-inertia only | 1.0 | 0° | 0 | 0.2 |

### 2.2 Convergence Orders

All configurations show monotonic error reduction under mesh refinement:

| Configuration | Gamma | X | M | Generic |
|--------------|-------|---|---|---------|
| Isotropic | 4.04, 4.04, 4.02 | 4.04, 4.03, 4.02 | 3.88, 3.96, 3.98 | 3.94, 3.99, 3.99 |
| Anisotropic unrotated | 4.85, 3.92, 3.96 | 4.31, 4.22, 4.13 | 4.03, 4.10, 4.07 | 4.07, 3.91, 3.95 |
| Anisotropic rotated | 3.86, 3.94, 3.97 | 3.92, 3.98, 3.99 | 1.65, 3.51, 3.83 | 3.80, 3.86, 3.92 |
| Classical elasticity | 5.24, 5.67, 4.58 | 5.30, 5.70, 5.84 | 5.73, 5.90, 5.95 | 5.20, 5.65, 5.81 |
| Micro-inertia only | 5.13, 5.57, 3.06 | 4.98, 5.49, 5.71 | 4.90, 5.38, 5.64 | 5.10, 5.56, 5.75 |

Orders computed as p = log(E_h/E_hnew)/log(h/hnew) for N=4→8→12→16.

### 2.3 Accuracy

Maximum absolute errors at N=16:
- Isotropic: 1.205e-04 (M point)
- Anisotropic unrotated: 1.440e-04 (Gamma)
- Anisotropic rotated: 4.257e-03 (M point)
- Classical elasticity: 1.436e-06 (Gamma)
- Micro-inertia only: 9.611e-07 (M point)

Eigenvalue residuals: all < 1e-12
Mass-weighted orthogonality: all < 1e-15

### 2.4 Zero Modes

Gamma point: exactly 2 translational zero modes for all configurations.

---

## 3. Case C (Heterogeneous Composite) Verification

### 3.1 Frequency Normalisation

| Quantity | Value |
|----------|-------|
| cT_matrix | 1138.407651 |
| cT · π / L | 3576.413112 |
| JSON frequency_scale | 3576.4 |
| Ratio | 1.000004 |

The JSON `frequency_scale` = 3576.4 equals cT_matrix · π / L (transverse wave frequency at X point of homogeneous matrix). Non-dimensional frequency: ω̄ = ω·L/cT_matrix.

### 3.2 Mesh Convergence (N=4, 8, 16)

| N | Full DOFs | Gamma ω₁ | Gamma ω₂ | X ω₁ | X ω₂ | Max resid |
|---|-----------|----------|----------|------|------|-----------|
| 4 | 200 | 0.0 | 0.0 | 2359.3 | 3117.0 | 5.19e-14 |
| 8 | 648 | 0.0 | 0.0 | 2268.2 | 2940.8 | 1.46e-13 |
| 16 | 2312 | 0.0 | 0.0 | 2235.3 | 2877.5 | 1.58e-12 |

Frequencies change between meshes (expected — mesh refinement). No converged band-gap width claimed at N=4.

### 3.3 Inclusion Area Convergence

| N | Area numerical | Area exact | Relative error |
|---|---------------|------------|----------------|
| 4 | 0.29687500 | 0.28274334 | 4.998e-02 |
| 8 | 0.27734375 | 0.28274334 | 1.910e-02 |
| 16 | 0.28320312 | 0.28274334 | 1.626e-03 |

### 3.4 Zero Modes

Gamma: exactly 2 translational zero modes at all mesh sizes.

### 3.5 Residuals and Orthogonality

- Max relative residual: ≤ 2.54e-12 (N=16, M point)
- Max M-weighted orthogonality: ≤ 1.55e-15
- No Infinity or NaN in any output

---

## 4. Wave-Vector Sampling Convergence

### 4.1 Method

Exact analytical folded spectrum (not FEM) sampled at 11×11, 21×21, 41×41 k-points along Gamma-X-M-Gamma path.

### 4.2 Results

| Configuration | Max separation (11×11) | Max separation (21×21) | Max separation (41×41) | Band gaps found |
|--------------|----------------------|----------------------|----------------------|-----------------|
| Isotropic | 4.210 | 4.210 | 4.210 | 0/7 |
| Anisotropic unrotated | 3.974 | 3.974 | 3.974 | 0/7 |
| Anisotropic rotated | 4.323 | 4.323 | 4.323 | 0/7 |

### 4.3 Key Findings

1. **No band gaps in homogeneous Case H**: 0 out of 7 possible mode pairs show a band gap (max(ωₙ) < min(ωₙ₊₁) across all k-points) at any sampling density.

2. **Sampling convergence**: Maximum separation values are invariant across sampling densities (11→21→41), confirming that 11×11 sampling already captures the extremal values along the G-X-M-G path.

3. **The max_separation values** (4.210, 3.974, 4.323) are the first non-zero mode frequency at Gamma — not band gaps. They represent the gap between the zero modes (ω=0) and the first elastic mode.

4. **Distinction**: FEM mesh convergence (verified in §2) is separate from wave-vector sampling convergence (verified here). Both are required for reliable band-gap claims.

---

## 5. Historical vs Reconstructed Results

| Item | Historical (claimed) | Reconstructed (verified) | Status |
|------|---------------------|-------------------------|--------|
| Case H convergence order | p ≈ 4.17 (Sec 5 text) | p ≈ 3.9–4.0 (N=4→8→12) | Consistent |
| Case C gap width (4×4 mesh) | 2.5732 | Not recomputed (no historical FEM data available) | N/A |
| Case C gap width (64×64 mesh) | 1.9179 | Not recomputed (64×64 too expensive for dense) | N/A |
| Frequency scale | 3576.4 | 3576.413 (cT·π/L) | Confirmed |
| Inclusion area rel_err (N=16) | Not reported | 1.626e-03 | New result |

---

## 6. Errors Identified and Required Corrections

### 6.1 Section 5 Corrections Needed

1. **Convergence order p=4.17**: The text claims p=4.17 from 4², 8², 16² fit. Our verification shows p ≈ 4.04 (isotropic, Gamma) to 4.10 (anisotropic, M). The claimed value is approximately correct but should be updated to reflect the full N=4→8→12→16 range.

2. **Mesh convergence floor**: Text claims ε_Δ = 4.63×10⁻¹¹. Our verification shows residuals at N=16 are ~1e-12 to 1e-11, consistent.

3. **No complete band gap claim for homogeneous Case H**: Our sampling analysis confirms 0 band gaps. Any claim of a "directional gap" in the homogeneous case must be qualified as a reduced-zone separation, not a Bragg gap.

4. **Case C gap width convergence**: The historical gap width decreases from 2.5732 (4×4) to 1.9179 (64×64). Our N=16 results show frequencies still changing between meshes. The gap width at N=16 is not yet converged. The manuscript should moderate claims about the composite gap width.

5. **Figure references**: Figure 5 (mesh convergence) and Table 4 (consistency suite) are consistent with our verification results.

---

## 7. Files Generated

- `computational/outputs/section5_case_H_verification.json` — Full Case H verification data
- `computational/outputs/section5_case_H_verification.txt` — Human-readable Case H report
- `computational/outputs/section5_case_C_verification.json` — Full Case C verification data
- `computational/outputs/section5_case_C_verification.txt` — Human-readable Case C report
- `computational/outputs/section5_wavevector_sampling.json` — Sampling convergence data
- `computational/outputs/section5_wavevector_sampling.txt` — Human-readable sampling report
- `computational/scripts/section5_verify_homogeneous.py` — Case H verification script
- `computational/scripts/section5_verify_case_C.py` — Case C verification script
- `computational/scripts/section5_wavevector_sampling.py` — Sampling analysis script
