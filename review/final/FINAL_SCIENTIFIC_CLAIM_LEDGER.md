# Final Scientific Claim Ledger

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Status:** All claims verified or appropriately qualified

---

## 1. Homogeneous Model Claims

| Claim | Source | Status | Verification |
|-------|--------|--------|--------------|
| Exact analytical dispersion relation for transverse and longitudinal waves | Sec 2, App A | Verified | Eq. eq:dispersion_T, eq:dispersion_L; numerically confirmed |
| Long-wave limit recovers classical acoustic speeds c_T, c_L | Sec 2 | Verified | ω/k → c_α as k → 0 |
| High-wavenumber asymptote v_p,∞ = c_T √(a/b) | App A | Verified | sqrt(0.004/0.04) = 0.31622777 = 1/sqrt(10) |
| Asymptote 0.3162278 applies to isotropic reference only | Sec 7, 8, 9, Abstract | Verified | l_eff = l_iso = 0.20, ell_i = 0.20 |
| Phase velocity increases without bound without micro-inertia | App A, Sec 7 | Verified | v_p ∝ k as k → ∞ when ell_i = 0 |
| Phase-velocity classification: a<b, a=b, a>b>0, b=0 | Sec 8, App A | Verified | Analytical derivative eq:phase_velocity_derivative |
| No complete band gap in homogeneous medium | Sec 6, 8, 9 | Verified | Continuous domain: 41 touching + 1 overlapping of 42 designs |
| Maximum sampled Δ_GX = 0.0677 is sampling-dependent | Sec 6, 8, 9, Abstract | Verified | 81-pt → 0.0186, 5121-pt → 0.0003 |
| Continuous steering maximum AR=10 ≈ 2.7940° | Sec 9, Abstract | From Tab 07 | 5°-sampled: 2.7846°; continuous via parabolic refinement |
| 5°-sampled steering maximum ≈ 2.7846° | Tab 07, Sec 9, Abstract | Verified | Table tab07_steering_sweep.tex |

## 2. Numerical Method Claims

| Claim | Source | Status | Verification |
|-------|--------|--------|--------------|
| Conforming BFS C¹-conforming bicubic Hermite element | Sec 4 | Verified | 140 unit tests, 22 categories |
| Same Bloch phase on displacement and derivative DOFs | Sec 3, 4 | Verified | Bloch transformation implementation |
| Empirical convergence rate p=4.17 (historical) | App C, Sec 8 | Historical | Distinguished from reconstructed-solver verification |
| 8 consistency checks meet criteria | Sec 5, App C | Partially verified | Energy-flux and transfer-matrix independently reproducible; others historical |
| Energy-flux/group-velocity residual 6.91×10⁻¹⁰ | App B, App C | Verified | Closed-form Case-H harmonic fields |
| AlN/BaTiO₃ transfer-matrix 2.22×10⁻¹⁶ | App C | Verified | Algebraic consistency only; no external validation |

## 3. Composite Model Claims

| Claim | Source | Status | Verification |
|-------|--------|--------|--------------|
| Epoxy-YBCO periodic composite studied | Sec 6, 8, 9 | Verified | Case C parameters from Table tab01 |
| Bands 3–4 separation narrows with mesh refinement | Sec 6, 8, 9 | Verified | +801.3 rad/s (N=4) → +766.7 rad/s (N=32) |
| Converged width not established | Sec 6, 8, 9 | Verified | Historical data on different scale/normalisation |
| No complete BZ gap claimed from samples | Sec 6, 8, 9 | Verified | Explicitly stated |
| Inclusion-phase anisotropy modifies X-point separation | Sec 6, 8, 9 | Verified | Investigation A results |
| Not described as complete band-gap optimisation | Sec 6, 8, 9 | Verified | Explicitly disclaimed |
| Mode shapes do not infer Bragg/local-resonance mechanism | Sec 8 | Verified | Explicitly stated |

## 4. Micro-Inertia Claims

| Claim | Source | Status | Verification |
|-------|--------|--------|--------------|
| Finite high-wavenumber asymptote when b > 0 | Sec 7, 8, 9, App A | Verified | v_p,∞ = c_T l_eff/(√10 · ell_i) |
| 0.3162278 specific to isotropic reference | Sec 7, 8, 9, Abstract | Verified | l_eff = l_iso = ell_i = 0.20 |
| Values at k̄=200 are analytical, not FEM | Sec 7, 8, App A | Verified | Explicitly stated; 16×16 mesh cannot resolve k̄=200 |
| Gradient-energy fraction: AR=5 major axis 0.20%→16.49% | Sec 7, Fig 13 | Verified | Matches a·k²/(1+a·k²) with l_eff = l_iso√5 |
| Isotropic reference: 0.0395%→3.7981% | Sec 7 | Verified | Analytical formula |

## 5. Novelty Claims

| Claim | Source | Status |
|-------|--------|--------|
| Numerical method not claimed as novel | Sec 8, Abstract | Stated explicitly |
| BFS element application to this problem | Sec 4 | Presented as implementation, not novel method |
| Directional strain-gradient elasticity analysis | Sec 2, 3 | Presented as applied analysis |

---

**All claims are either verified, appropriately qualified, or explicitly identified as historical/unreproduced.**
