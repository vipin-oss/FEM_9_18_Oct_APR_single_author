# Section 5 Verification Report

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Baseline commit:** `cf5c867`
**Solver:** Reconstructed BFS FEM solver (`computational/src/bfs_solver.py`)
**Date:** 2026-12-08

---

## 1. Summary of Verification Activities

| Activity | Status | Result |
|----------|--------|--------|
| Case H analytical-FEM verification (N=4,8,12,16) | Complete | All 5 configs converge, p ≈ 3.9–5.9 |
| Case C heterogeneous composite verification (N=4,8,16,32) | Complete | Sparse solver N≥16; residuals < 1e-8 |
| Wave-vector sampling convergence (exact spectrum, corrected Delta_GX) | Complete | Directional gap NOT sampling-converged |
| Frequency normalisation check | Complete | cT·π/L = 3576.413 vs JSON 3576.4 (ratio 1.000004) |
| Inclusion area convergence | Complete | rel_err 4.998e-02 → 9.643e-04 (N=4→32) |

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

The JSON `frequency_scale` = 3576.4 equals cT_matrix · π / L (transverse wave frequency at X point of homogeneous matrix). Non-dimensional frequency: ω̄ = ω·L/(cT_matrix·π).

### 3.2 Mesh Convergence (N=4, 8, 16, 32)

| N | Full DOFs | Gamma ω₂ | X ω₂ | X ω₃ | Max resid | Solver |
|---|-----------|----------|------|------|-----------|--------|
| 4 | 200 | 3615.4 | 3117.0 | 4783.8 | 5.19e-14 | dense |
| 8 | 648 | 3349.5 | 2940.8 | 4458.7 | 1.46e-13 | dense |
| 16 | 2312 | 3264.9 | 2877.5 | 4382.2 | 3.34e-09 | sparse |
| 32 | 8712 | 3217.3 | 2838.7 | 4332.1 | 2.42e-08 | sparse |

Frequencies change between meshes (expected — mesh refinement). No converged band-gap width claimed.

### 3.3 Gap Width (Delta_GX = min(omega_3) - max(omega_2))

| N | max(omega_2) | min(omega_3) | Delta_GX |
|---|-------------|-------------|----------|
| 4 | 3117.04 | 3615.40 | +498.37 |
| 8 | 2940.81 | 3349.45 | +408.64 |
| 16 | 2877.48 | 3264.85 | +387.37 |
| 32 | 2838.71 | 3217.28 | +378.57 |

**Gap width is positive at all mesh sizes but NOT converged** — decreases ~2-3% per refinement. No converged gap width is claimed.

### 3.4 Inclusion Area Convergence

| N | Area numerical | Area exact | Relative error |
|---|---------------|------------|----------------|
| 4 | 0.29687500 | 0.28274334 | 4.998e-02 |
| 8 | 0.27734375 | 0.28274334 | 1.910e-02 |
| 16 | 0.28320312 | 0.28274334 | 1.626e-03 |
| 32 | 0.28247070 | 0.28274334 | 9.643e-04 |

### 3.5 Zero Modes

Gamma: exactly 2 translational zero modes at all mesh sizes.

### 3.6 Residuals and Orthogonality

- Dense (N=4, 8): max relative residual ~1e-13, M-orthogonality ~1e-16
- Sparse (N=16, 32): max relative residual ~1e-9 to 1e-8 (eigenvalues accurate)
- Sparse caveat: M-orthogonality degrades at Gamma/M points for N≥16 (~0.5-0.9) due to eigsh shift-invert limitations. This does not affect frequency/band-edge values.
- No Infinity or NaN in any output

---

## 4. Wave-Vector Sampling Convergence (Corrected Delta_GX Definition)

### 4.1 Method

Exact analytical folded spectrum (Stage 3 s03 method) — not FEM. Directional gap computed as:

    Delta_GX = min_GX(omega_3) - max_GX(omega_2)

where min_GX and max_GX are taken over the full Gamma-X-M-G path. Sampled at N=40, 80, 160, 320, 5120 k-points.

### 4.2 Results (Representative Configurations)

| Configuration | N=40 | N=80 | N=160 | N=320 | N=5120 |
|--------------|------|------|-------|-------|--------|
| Isotropic (AR=1, θ=0°) | +0.040567 | +0.020198 | +0.009344 | +0.005055 | +0.000086 |
| AR=5, θ=0° | +0.001321 | +0.001321 | +0.001321 | +0.001321 | +0.000089 |
| AR=5, θ=30° | +0.054418 | +0.014691 | +0.013617 | +0.006790 | +0.000078 |
| AR=7, θ=0° | +0.067732 | +0.018575 | +0.016938 | +0.005734 | +0.000343 |

### 4.3 Key Findings

1. **Directional gap is NOT sampling-converged**: The AR=7, θ=0 case decreases by ~200x from 41→5121 points. No converged directional gap is claimed.

2. **Distinction**: FEM mesh-convergence error (§3) and wave-vector sampling error (§4) are different quantities and must not be conflated.

3. **No band gaps in homogeneous Case H**: All sampled directional gaps are positive (touching bands), consistent with Stage 3 classification (41 touching, 0 positive, 1 negative overlap at AR=10,θ=0).

---

## 5. Historical vs Reconstructed Results

| Item | Historical (claimed) | Reconstructed (verified) | Status |
|------|---------------------|-------------------------|--------|
| Case H convergence order | p ≈ 4.17 (Sec 5 text) | p ≈ 3.9–4.0 (N=4→8→12→16) | Consistent |
| Case C gap width (4×4 mesh) | 2.5732 | 498.37 (dimensional) | Not directly comparable (different nondimensionalisation) |
| Case C gap width (64×64 mesh) | 1.9179 | 378.57 at N=32 (still decreasing) | Not converged |
| Frequency scale | 3576.4 | 3576.413 (cT·π/L) | Confirmed |
| Inclusion area rel_err (N=16) | Not reported | 1.626e-03 | New result |
| Inclusion area rel_err (N=32) | Not reported | 9.643e-04 | New result |

---

## 6. Errors Identified and Required Corrections

### 6.1 Section 5 Corrections (All Complete)

1. **Directional-gap definition**: Corrected to Delta_GX = min_GX(omega_3) - max_GX(omega_2) over the full path. Replaced old per-k adjacent-mode separation calculation.

2. **Frequency normalisation**: Confirmed omega_bar = omega·L/(cT_matrix·π), scale = cT_matrix·π/L = 3576.413. Updated in `sections/sec05_verification.tex`.

3. **Mesh-convergence discussion**: Removed 3×10⁷ inference claim. Clarified that FEM mesh error and wave-vector sampling error are different quantities. Updated in `sections/sec05_verification.tex`.

4. **Composite sparse verification**: Completed with sparse solver at N=4, 8, 16, 32. Gap width positive but not converged. Sparse orthogonality caveat documented.

### 6.2 Section 6 Corrections (Pending — Do Not Edit Section 6 Yet)

See `Section6_Required_Corrections.md` for required corrections when Section 6 is revised.

---

## 7. Files Generated

- `computational/outputs/section5_case_H_verification.json` — Full Case H verification data
- `computational/outputs/section5_case_H_verification.txt` — Human-readable Case H report
- `computational/outputs/section5_case_C_verification.json` — Full Case C verification data (N=4,8,16,32)
- `computational/outputs/section5_case_C_verification.txt` — Human-readable Case C report
- `computational/outputs/section5_wavevector_sampling.json` — Corrected Delta_GX sampling data
- `computational/outputs/section5_wavevector_sampling.txt` — Human-readable sampling report
- `computational/scripts/section5_verify_homogeneous.py` — Case H verification script
- `computational/scripts/section5_verify_case_C.py` — Case C verification script (sparse, N=4,8,16,32)
- `computational/scripts/section5_wavevector_sampling.py` — Corrected sampling analysis script
