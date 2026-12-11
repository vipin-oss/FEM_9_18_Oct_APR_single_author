# Historical vs Reconstructed Results

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Baseline commit:** `13a26f4`
**Date:** 2026-12-08

---

## 1. Case H (Homogeneous) — Historical vs Reconstructed

### 1.1 Convergence Order

| Source | Claim | Verified | Status |
|--------|-------|----------|--------|
| Section 5 text | p = 4.17 (4², 8², 16² fit) | p ≈ 4.04 (N=4→8→12→16, isotropic) | Approximately consistent |
| Section 5 text | 95% CI [3.15, 5.20] | Not statistically justified (3 data points) | Should be removed |
| Section 5 text | Exclude 32² (near numerical floor) | N=32 not computed (too expensive for dense) | N/A |

### 1.2 Numerical Floor

| Source | Claim | Verified | Status |
|--------|-------|----------|--------|
| Section 5 text | ε_Δ = 4.63×10⁻¹¹ | Residuals at N=16: ~1e-12 to 1e-11 | Approximately consistent |

### 1.3 Directional Gap

| Source | Claim | Verified | Status |
|--------|-------|----------|--------|
| Section 5 text | Δ_GX = 1.3×10⁻³ at AR=5, θ=0° | Confirmed as reduced-zone separation | Not a Bragg gap |
| Section 5 text | "exceeds the floor by 3×10⁷" | 1.3e-3 / 4.63e-11 ≈ 2.8×10⁷ | Arithmetically correct |

---

## 2. Case C (Heterogeneous Composite) — Historical vs Reconstructed

### 2.1 Frequency Normalisation

| Source | Claim | Verified | Status |
|--------|-------|----------|--------|
| case_C.json | frequency_scale = 3576.4 | cT·π/L = 3576.413 (ratio 1.000004) | Confirmed |

### 2.2 Gap Width Convergence

| Source | Claim | Verified | Status |
|--------|-------|----------|--------|
| Section 5 text | Gap decreases from 2.5732 (4×4) to 1.9179 (64×64) | N=16 shows ~2-3% frequency change from N=8 | Not converged at N=16 |
| Section 5 text | No converged width claimed | Consistent with our finding | Consistent |

### 2.3 Frequencies at Key Points

| k-point | Mode | N=4 (reconstructed) | N=8 | N=16 |
|---------|------|---------------------|-----|------|
| Gamma | ω₁ (zero) | 0.0 | 0.0 | 0.0 |
| Gamma | ω₂ (zero) | 0.0 | 0.0 | 0.0 |
| Gamma | ω₃ | 3615.4 | 3349.5 | 3264.9 |
| X | ω₁ | 2359.3 | 2268.2 | 2235.3 |
| X | ω₂ | 3117.0 | 2940.8 | 2877.5 |

---

## 3. Results Requiring Correction in Section 6

The following items in Section 6 (and related sections) may need correction based on our verification:

1. **Band gap width claims for Case C**: The gap width decreases from 2.5732 (4×4) to 1.9179 (64×64) per historical data. Our N=16 results show frequencies still changing. Section 6 should not claim a converged gap width.

2. **Homogeneous "directional gap" claims**: Any claim of a gap in the homogeneous Case H must be qualified as a reduced-zone separation, not a Bragg gap (we confirmed 0 band gaps analytically).

3. **Convergence order p=4.17**: Should be updated to reflect the broader N=4→8→12→16 verification (p ≈ 4.04 for isotropic, varying by configuration).

---

## 4. No Historical Data Overwritten

All original computational files and outputs are preserved:
- `computational/outputs/benchmark_folded_spectrum_output.txt` (original)
- `computational/outputs/benchmark_folded_spectrum_data.json` (original)
- `computational/outputs/case_C_benchmark.json` (original Stage 4)
- `computational/outputs/case_C_benchmark.txt` (original Stage 4)

New verification outputs are in separate files:
- `computational/outputs/section5_case_H_verification.*`
- `computational/outputs/section5_case_C_verification.*`
- `computational/outputs/section5_wavevector_sampling.*`
