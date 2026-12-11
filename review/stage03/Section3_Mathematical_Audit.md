# Section 3 Mathematical Audit — Stage 3

**File audited:** `sections/sec03_bloch.tex` (working tree, commit `72ebe94`)
**Approved baseline:** `sections/sec02_continuum.tex` at commit `72ebe94` (Sections 1–2 locked)
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Scope:** Complete mathematical audit of the revised Section 3, including Bloch–Floquet formulation,
folded spectrum, symmetry classification, gap measures, and steering.

--


## 1. Lattice and reciprocal space (verified)

| Quantity | Value | Verified by |
|---|---|---|
| Direct lattice vectors | a₁ = (L, 0), a₂ = (0, L) | Analytic, S03 script 2 |
| Reciprocal lattice vectors | b₁ = (2π/L, 0), b₂ = (0, 2π/L) | Analytic, S03 script 2 |
| Orthogonality | aᵢ·bⱼ = 2πδᵢⱼ | S03 script 2: PASS |
| First Brillouin zone | [-π/L, π/L]² | Analytic |
| Γ point | (0, 0) | Analytic |
| X point | (π/L, 0) | Analytic |
| Y point | (0, π/L) | Analytic |
| M point | (π/L, π/L) | Analytic |

The Γ–X–M–Γ contour is a conventional comparison path, not the irreducible Brillouin zone
for lower-symmetry cases. Complete-gap measures use the full Brillouin zone.

## 2. Symmetry classification (verified via QᵀLQ = L)

| Case | Point group | Symmetry operations | Verified |
|---|---|---|---|
| AR = 1 | C₄ᵥ | All rotations/reflections of square | S03 script 2: PASS |
| AR > 1, θ = 0° | C₂ᵥ (axial) | σₓ, σ_y, C₂ | S03 script 2: PASS |
| AR > 1, θ = 90° | C₂ᵥ (axial) | σₓ, σ_y, C₂ | S03 script 2: PASS |
| AR > 1, θ = 45° | C₂ᵥ (diagonal) | σ_diag, σ_anti-diag, C₂ | S03 script 2: PASS |
| AR > 1, generic θ | C₂ | C₂ only (180° rotation) | S03 script 2: PASS |

**Correction applied to manuscript:** The original text stated "C₂v at θ=0° and 90° and C₂ otherwise."
This is incorrect at θ = 45°, where the symmetry is C₂v with diagonal reflection symmetries,
not C₂. The manuscript now reads: "C₂v with diagonal reflection symmetries for AR>1 at θ=45°,
and C₂ at generic orientations."

Case C (circular inclusion, isotropic phases): C₄ᵥ symmetry of the cell geometry is preserved.
Case C does not inherit Case H's orientation-dependent symmetry reduction.

**k → -k symmetry:** spectrum(k) = spectrum(-k) for all verified configurations
(time-reversal / reciprocity of a real conservative system). S03 script 2: PASS.

## 3. Bloch–Floquet conditions (verified)

The displacement Bloch condition μ(x+aᵢ) = μ(x)e^(ik·aᵢ) is correctly stated.
Differentiating gives the same phase multiplier for first derivatives.

**Correction applied to manuscript:** The original text claimed that C¹ continuity guarantees
phase multipliers for mixed second derivatives. C¹ continuity does not by itself guarantee
the existence or continuity of second derivatives. The mixed derivative ∂²μ/∂x₁∂x₂ is a BFS
nodal degree of freedom, and its Bloch phase constraint is part of the discrete Bloch
representation (Section 4), not a consequence of C¹ continuity alone.

## 4. Exact folded homogeneous spectrum (verified)

For reciprocal-lattice vector Gₘₙ = (2π/L)(m,n) and qₘₙ = k + Gₘₙ:

ω²_α,ₘₙ(k) = c_α² |qₘₙ|² [1 + qₘₙᵀ L qₘₙ / 10] / [1 + ℓᵢ² |qₘₙ|²],  α ∈ {T,L}

This relation is included in Section 3 as Eq. (eq:folded_spectrum). Reciprocal periodicity
(shift k by G reindexes the sum) and k → -k symmetry are verified (S03 script 1: PASS).

Frequency-ordered bands are obtained by sorting all folded frequencies at each k, retaining
multiplicities. These are distinct from individually tracked physical modes (α,m,n).

## 5. Gap measures (verified)

| Measure | Definition | Sets nested? |
|---|---|---|
| Leg gap Δ[leg] | min_leg ωₙ₊₁ - max_leg ωₙ | Yes |
| Path gap Δ_path | min_path ωₙ₊₁ - max_path ωₙ | Yes |
| Complete gap Δ_complete | min_ℬ ωₙ₊₁ - max_ℬ ωₙ | Yes |

Nested-domain inequality: Δ[leg] ≥ Δ[path] ≥ Δ_complete. Verified analytically.

**Correction applied to manuscript:** S_θ is now defined only when max_θ Δ > 0.
When all signed gap values are non-positive, or when the maximum is zero or negative,
the ratio is not defined as a conventional positive sensitivity and is not reported.

## 6. Steering angle label (corrected)

Section 3 previously defined `eq:steering_angle`, which duplicates the label already
defined in Section 2 (eq:steering_angle). The manuscript now restates the definition
with label `eq:steering_angle_sec3` and explicitly refers to Eq. (eq:steering_angle)
of Section 2. No Section 2 label was modified.

--


## 7. Nondimensionalisation (verified)

| Quantity | Formula | Case H value | Verified |
|---|---|---|---|
| ω₀ | √(μ/(ρL²)) | 1.0 rad/s | S03 script 4: PASS |
| k̄ | kL/π | — | S03 script 4: PASS |
| ω̄ | ω/ω₀ | — | S03 script 4: PASS |
| c_T/c_ref | √(μ/ρ) | 1.0 | S03 script 4: PASS |
| c_L/c_ref | √((λ+2μ)/μ) | √3 ≈ 1.73205 | S03 script 4: PASS |
| ν | λ/(2(λ+μ)) | 0.25 | S03 script 4: PASS |
| l̄_iso | l_iso/L | 0.20 | S03 script 4: PASS |
| ℓ̄ᵢ | ℓᵢ/L | 0.20 | S03 script 4: PASS |

Case C scales verified against Table 1: c_t,m = 1138.4 m/s, ω₀,C = 3576.4 rad/s,
χ_μ = 25.0, χ_ρ = 5.546, filling fraction = 28.27%. All PASS.

--


## 8. Ordered bands vs tracked modes (Issue C — verified)

Figure 6 plots **tracked physical modes**, not frequency-ordered bands 1–4.

At X for isotropic Case H:
- Frequency-ordered bands 1–4: [2.7121, 2.7121, 2.7121, 2.7121] (all transverse)
- Longitudinal branch L(0,0): 4.6975 (well above bands 1–4)
- Tracked set in Figure 6: {T(0,0), L(0,0), T(-1,0), T(0,1)}

**Finding:** Table 8's "four lowest physical branches" does not describe Figure 6.
The gap measures in Table 5 are computed from the plotted tracked modes (sorted at
each sample), which differs from ordering the full frequency spectrum.

--


## 9. Critical Numerical Issues — classification

| Issue | Classification | Evidence |
|---|---|---|
| A — Directional separation Δ_GX sampling dependence | **Sampling-dependent result** | S03 script 3: Isotropic +0.0406 (41pt) → +0.0001 (5121pt); AR=10 θ=0: -0.0018 → -0.0401; AR=10 θ=45: +0.0043 → +0.0000. Cause: unresolved L(0,0)/folded-T crossings on Γ–X. |
| B — Figure 8 red series = branch 3, not L(X) | **Interpretation problem** | S07 (Stage 2): max deviation from L(X) = 0.786. Figure y-axis ends at 4.79, so L(X) cannot be shown at θ=0°. |
| C — Tracked modes vs ordered bands | **Confirmed (interpretation)** | S08 (Stage 2): Figure 6 curves are tracked modes, not frequency-ordered bands 1–4. |
| D — Impact on conclusions | **Pending** | No complete gap in homogeneous Case H confirmed. Central directional-separation claim (0.0677) is sampling-dependent. |

--


## 10. Design map maximum 0.0677 (Issue A — verified)

| Sampling | Δ_GX at (θ=0°, AR=7) |
|---|---|
| 41 points (N=40) | +0.067732 |
| 81 points (N=80) | +0.018575 |
| 160 points (N=160) | +0.016938 |
| 320 points (N=320) | +0.005734 |
| 5121 points (N=5120) | +0.000343 |

**Assessment:** The reported value 0.0677 survives only at the coarsest sampling (41 points).
With denser sampling it rapidly decreases toward zero. The value is a crossing residual,
not a genuine spectral separation. The central claim of a non-monotonic aspect-ratio
dependence with maximum 0.0677 cannot be established from continuous-domain evaluation.

--


## 11. Conclusion

The mathematical formulation of Section 3 is complete and self-consistent. All targeted
corrections (symmetry classification, Bloch derivatives, S_θ definition, folded spectrum
relation, steering-angle label) are applied. The critical numerical issues are classified:
Issue A is sampling-dependent, Issue B is an interpretation problem, Issue C is confirmed,
Issue D is pending. The central directional-separation claim (0.0677) is not supported by
continuous-domain evaluation and should be reported as a sampling artifact.

**STAGE 3 — MATHEMATICAL AUDIT COMPLETE. AWAITING INDEPENDENT AUDIT AND AUTHOR APPROVAL.**