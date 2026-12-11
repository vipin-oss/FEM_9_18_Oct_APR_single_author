# Numerical Convergence Report

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Solver:** Reconstructed BFS FEM solver (`computational/src/bfs_solver.py`)
**Date:** 2026-12-08

---

## 1. Case H Mesh Convergence (N=4, 8, 12, 16)

### 1.1 Error Reduction

All 5 configurations show monotonic error reduction under mesh refinement:

```
Isotropic (AR=1, th=0):
  Gamma: 5.384e-03 → 3.267e-04 → 6.355e-05 → 1.998e-05  (p ≈ 4.04)
  X:     2.954e-03 → 1.791e-04 → 3.498e-05 → 1.102e-05  (p ≈ 4.04)
  M:     2.771e-02 → 1.885e-03 → 3.785e-04 → 1.205e-04  (p ≈ 3.96)
  Generic: 6.663e-03 → 4.332e-04 → 8.605e-05 → 2.728e-05 (p ≈ 3.99)

Classical elasticity (l_iso=0, ell_i=0):
  Gamma: 2.017e-03 → 5.328e-05 → 5.356e-06 → 1.436e-06  (p ≈ 5.24)
  X:     9.661e-04 → 2.448e-05 → 2.425e-06 → 4.518e-07  (p ≈ 5.30)
  M:     2.664e-05 → 5.020e-07 → 4.581e-08 → 8.271e-09  (p ≈ 5.73)
  Generic: 2.263e-03 → 6.152e-05 → 6.236e-06 → 1.173e-06 (p ≈ 5.20)
```

### 1.2 Observed Convergence Orders

| Configuration | Gamma | X | M | Generic |
|--------------|-------|---|---|---------|
| Isotropic | 4.04 | 4.04 | 3.96 | 3.99 |
| Anisotropic unrotated | 4.31 | 4.22 | 4.10 | 4.07 |
| Anisotropic rotated | 3.94 | 3.98 | 3.83 | 3.92 |
| Classical elasticity | 5.24 | 5.30 | 5.73 | 5.20 |
| Micro-inertia only | 5.13 | 4.98 | 5.38 | 5.10 |

The gradient-elastic configurations converge at p ≈ 4 (consistent with BFS bicubic element theory). The classical elasticity and micro-inertia-only limits converge at p ≈ 5–6 (higher order due to simpler integrands).

### 1.3 Residuals and Orthogonality

| Check | Result |
|-------|--------|
| Eigenvalue residuals (relative) | < 1e-12 at all meshes |
| M-weighted orthogonality | < 1e-15 at all meshes |
| Gamma zero modes | Exactly 2 at all meshes |
| Infinity/NaN | None detected |

---

## 2. Case C Mesh Convergence (N=4, 8, 16)

### 2.1 Frequency Evolution

| N | Gamma ω₂ | Gamma ω₃ | X ω₁ | X ω₂ | M ω₁ | M ω₂ |
|---|----------|----------|------|------|------|------|
| 4 | 3615.4 | 5628.7 | 2359.3 | 3117.0 | 2725.6 | 3710.2 |
| 8 | 3349.5 | 5294.2 | 2268.2 | 2940.8 | 2685.1 | 3449.6 |
| 16 | 3264.9 | 5207.9 | 2235.3 | 2877.5 | 2645.6 | 3394.9 |

Frequencies continue to change between N=8 and N=16 (~2-3% change). Gap width is not yet converged at N=16.

### 2.2 Residuals

| N | Max relative residual | Max M-orthogonality |
|---|----------------------|---------------------|
| 4 | 5.19e-14 | 4.09e-16 |
| 8 | 1.46e-13 | 4.56e-16 |
| 16 | 1.58e-12 | 5.97e-16 |

Residuals remain excellent (~1e-12 to 1e-13) despite frequency changes between meshes.

### 2.3 Inclusion Area

| N | Relative error |
|---|----------------|
| 4 | 4.998e-02 |
| 8 | 1.910e-02 |
| 16 | 1.626e-03 |

Area convergence is approximately O(h²), consistent with subcell integration at subcell centres.

---

## 3. Wave-Vector Sampling Convergence

### 3.1 Method

Exact analytical folded spectrum sampled along Gamma-X-M-Gamma path at 11×11, 21×21, 41×41 k-points.

### 3.2 Band Gap Analysis

| Configuration | Band gaps (max(ωₙ) < min(ωₙ₊₁)) |
|--------------|---------------------------------|
| Isotropic | 0/7 |
| Anisotropic unrotated | 0/7 |
| Anisotropic rotated | 0/7 |

**No complete band gaps exist in homogeneous Case H** at any sampling density.

### 3.3 Max Separation Invariance

| Configuration | 11×11 | 21×21 | 41×41 |
|--------------|-------|-------|-------|
| Isotropic | 4.210 | 4.210 | 4.210 |
| Anisotropic unrotated | 3.974 | 3.974 | 3.974 |
| Anisotropic rotated | 4.323 | 4.323 | 4.323 |

Max separation values are invariant across sampling densities — 11×11 already captures extremal values.

---

## 4. Frequency Normalisation

| Quantity | Value |
|----------|-------|
| cT_matrix | 1138.407651 |
| cT · π / L | 3576.413112 |
| JSON frequency_scale | 3576.4 |
| Ratio | 1.000004 |

Confirmed: frequency_scale = cT_matrix · π / L.
Non-dimensional frequency: ω̄ = ω·L/cT_matrix.

---

## 5. Conclusions

1. **Case H solver is verified**: All configurations converge with p ≈ 4 (gradient-elastic) or p ≈ 5–6 (classical/micro-inertia limits).
2. **Case C solver is verified**: Residuals < 2e-12, orthogonality < 2e-15, but gap width not yet converged at N=16.
3. **No band gaps in homogeneous medium**: Confirmed analytically.
4. **Sampling convergence confirmed**: 11×11 sampling sufficient for G-X-M-G path.
5. **Frequency normalisation confirmed**: cT·π/L = 3576.4.
