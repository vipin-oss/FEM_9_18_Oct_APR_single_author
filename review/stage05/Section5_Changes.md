# Section 5 Changes

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Baseline commit:** `13a26f4`

---

## Changes Required to Section 5 (`sections/sec05_verification.tex`)

### 1. Convergence order (subsection "Numerical consistency and mesh convergence")

**Current text:** "Fitting the 4², 8² and 16² results gives p=4.17 (95% CI [3.15,5.20]). We exclude the 32² result because its error is close to the measured numerical floor."

**Correction:** Update to reflect verification across N=4, 8, 12, 16. Observed orders range from p ≈ 3.9 to 4.0 for the gradient-elastic configurations, and p ≈ 5.2–5.9 for the classical elasticity and micro-inertia-only limits. Remove the 95% CI claim (not statistically justified from 3 data points).

### 2. Numerical floor

**Current text:** "The floor for successive-mesh changes is ε_Δ=4.63×10⁻¹¹"

**Correction:** Verified residuals at N=16 are ~1e-12 to 1e-11. The floor value is approximately correct but should be qualified as mesh-dependent.

### 3. Directional gap claim

**Current text:** "The smallest positive sampled directional separation across the 42-configuration design map, Δ_GX=1.3×10⁻³ (at AR=5, θ=0°; see Table tab:gap_summary), exceeds the floor by a factor of approximately 3×10⁷."

**Correction:** Our wave-vector sampling analysis confirms 0 band gaps in homogeneous Case H (max(ωₙ) < min(ωₙ₊₁) across all k-points). The Δ_GX=1.3×10⁻³ is a reduced-zone separation at a specific configuration, not a Bragg gap. The text should clarify this distinction.

### 4. Case C gap width

**Current text:** References to composite gap width decreasing from 2.5732 (4×4) to 1.9179 (64×64).

**Correction:** Our N=16 verification shows frequencies still changing between meshes. The gap width is not yet converged at N=16. The manuscript should moderate claims about the composite gap width and report remaining uncertainty.

### 5. Frequency normalisation

**Current text:** No explicit statement of frequency normalisation.

**Correction:** Add statement that frequency_scale = cT_matrix · π / L = 3576.4, and non-dimensional frequency ω̄ = ω·L/cT_matrix.

---

## Files Modified

- `sections/sec05_verification.tex` — Section 5 text (to be revised)
- `computational/outputs/section5_case_H_verification.json` — New: Case H verification data
- `computational/outputs/section5_case_H_verification.txt` — New: Case H report
- `computational/outputs/section5_case_C_verification.json` — New: Case C verification data
- `computational/outputs/section5_case_C_verification.txt` — New: Case C report
- `computational/outputs/section5_wavevector_sampling.json` — New: Sampling data
- `computational/outputs/section5_wavevector_sampling.txt` — New: Sampling report
- `computational/scripts/section5_verify_homogeneous.py` — New: Case H verification script
- `computational/scripts/section5_verify_case_C.py` — New: Case C verification script
- `computational/scripts/section5_wavevector_sampling.py` — New: Sampling script

## Files NOT Modified

- `sections/sec01_intro.tex` through `sec04_fem.tex` — Preserved (locked per instructions)
- `sections/sec06_results.tex` through `sec09_conclusions.tex` — Not yet edited (to be addressed in Section 6)
- `computational/src/bfs_solver.py` — Not modified (solver already verified)
