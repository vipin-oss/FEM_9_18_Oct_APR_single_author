# Section 3 Changes — Stage 3 (72ebe94 → final candidate)

**File:** `sections/sec03_bloch.tex`
**Baseline:** commit `72ebe94` (approved Stage 2 endpoint, Sections 1–2 locked)
**Candidate:** working tree at Stage 3 commit
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`

--


## Summary of changes

| Aspect | Before (72ebe94) | After (Stage 3) |
|---|---|---|
| Symmetry classification | "C₂v at θ=0° and 90° and C₂ otherwise" | C₄ᵥ (AR=1), C₂ᵥ axial (AR>1, θ=0°,90°), C₂ᵥ diagonal (AR>1, θ=45°), C₂ (generic) |
| Bloch derivatives | Mixed derivative phase from C¹ continuity | First derivative phase only; mixed derivative is BFS DOF |
| Steering angle label | `eq:steering_angle` (duplicates Section 2) | `eq:steering_angle_sec3` + reference to Section 2 eq:steering_angle |
| S_θ definition | No qualification on max Δ | Defined only when max_θ Δ > 0 |
| Folded spectrum | Not in Section 3 | New Eq. (eq:folded_spectrum) + Eq. (eq:folded_spectrum_dimless) + Eq. (eq:group_velocity_dimless) |
| Gap ordering | "order the eigenfrequencies" | "from the full folded spectrum" |
| Gap hierarchy | Eq. (eq:gap_hierarchy) only | Eq. (eq:gap_hierarchy) + sampled-gap inequality Δ_S ≥ Δ_D |
| Complete-gap proof | Not stated | Analytical proof: no complete gap in homogeneous Case H (C8) |
| Case H/C restriction | Folded spectrum applied to all cases | Restricted to homogeneous Case H only; Case C from Bloch eigenproblem |
| Periodic Bloch amplitude | Not explicitly defined | Explicitly defined: μ̃(x+a_α) = μ̃(x) |
| Corner translation phase | Not stated | e^{iu k·(a_1+a_2)} stated explicitly |
| Cartesian derivatives | "first derivatives" | "first Cartesian derivatives wherever those derivatives exist" |
| Wave speeds | "c_T=1 and c_L=√3" | Normalised vs dimensional speeds distinguished (c_T/c_ref, c_L/c_ref) |
| Γ–X–M–Γ contour | "not the irreducible Brillouin zone" | Even C₄ᵥ: path alone doesn't establish full-zone extrema |
| Case C symmetry | Not addressed | Verified separately: circular inclusion preserves C₄ᵥ |
| Prose | Audit-style language in places | Concise journal-quality English |

--


## Detailed changes

### 1. Symmetry classification (subsection 2.1)

**Before:** "For the isotropic square lattice, C₄ᵥ symmetry permits the path Γ–X–M–Γ.
For the orientations considered, the symmetry reduces to C₂v at θ=0° and 90° and to C₂
otherwise."

**After:** "For the homogeneous square cell, the point-group symmetry depends on the
length-tensor orientation: C₄ᵥ for AR=1, C₂ᵥ with axial reflection symmetries for AR>1
at θ=0° and 90°, C₂ᵥ with diagonal reflection symmetries for AR>1 at θ=45°, and C₂ at
generic orientations. Complete-gap measures use the full Brillouin zone; the Γ–X–M–Γ path
is a conventional comparison contour, not the irreducible Brillouin zone for lower-symmetry
cases."

**Verification:** QᵀLQ = L checked numerically for all cases (S03 script 2: PASS).

### 2. Bloch derivatives (subsection 2.1)

**Before:** Claimed C¹ continuity implies phase multipliers for mixed second derivatives.

**After:** Only first derivative phase multiplier shown. Mixed derivative ∂²μ/∂x₁∂x₂ is a BFS
nodal degree of freedom; its Bloch phase constraint is part of the discrete Bloch
representation (Section 4). C¹ continuity does not by itself guarantee existence or
continuity of second derivatives.

### 3. Steering angle label (subsection 2.3)

**Before:** `\\label{eq:steering_angle}` — duplicates Section 2's `eq:steering_angle`.

**After:** `\\label{eq:steering_angle_sec3}` with explicit reference to Eq. (eq:steering_angle)
of Section 2. No Section 2 label was modified.

### 4. S_θ definition (subsection 2.3)

**Before:** S_θ = max|∂Δ/∂θ| / max Δ without qualification.

**After:** Defined only when max_θ Δ > 0. When all signed gap values are non-positive, or
when the maximum is zero or negative, the ratio is not reported. Angular derivative
evaluated on sampled 15° grid; finite-difference estimate ≠ continuous derivative maximum.

### 5. Folded spectrum (new, after reciprocal vectors)

**Added:** Eq. (eq:folded_spectrum): ω²_α,ₘₙ(k) = c_α²\|qₘₙ\|²[1+qᵀLq/10]/[1+ℓᵢ²\|q\|²],
qₘₙ = k + Gₘₙ, Gₘₙ = (2π/L)(m,n). States reciprocal periodicity, k → -k symmetry, and
distinction between frequency-ordered bands and tracked physical modes.

### 6. Gap ordering clarification

**Before:** "At each wave vector, we order the eigenfrequencies as ω̄₁(k) ≤ ω̄₂(k) ≤ ⋯."

**After:** "At each wave vector, we order the eigenfrequencies as ω̄₁(k) ≤ ω̄₂(k) ≤ ⋯ from
the full folded spectrum."

### 7. Dimensionless folded spectrum (C6g)

**Added:** Eq. (eq:folded_spectrum_dimless): dimensionless form with K = kL/π,
Q_mn = K + 2(m,n), Q̄L = L/L², ℓ̄_i = ℓ_i/L. Plus Eq. (eq:group_velocity_dimless):
v_g/c_ref = (1/π)∇_K ω̄.

### 8. Sampled-gap inequality (C7)

**Added:** For finite sample S ⊂ continuous domain D: Δ_S ≥ Δ_D; for nested samples
S₁ ⊂ S₂ ⊂ D: Δ_S₁ ≥ Δ_S₂ ≥ Δ_D. Coarse sampling can create apparent positive gap near
unresolved crossing. Positive gap / zero touching / negative overlap are distinct.

### 9. Analytical proof of no complete gaps (C8)

**Added:** For positive directional gradient stiffness and nonnegative micro-inertia,
transverse spectrum covers all nonnegative frequencies along any direction. Folding
preserves this union. Homogeneous Case H has no complete spectral band gap. Does not
generalise to heterogeneous Case C or degenerate constitutive limits.

### 10. Case H/C restriction (C6a)

**Modified:** Folded spectrum restricted to homogeneous Case H only. Case C ordered bands
from corresponding Bloch eigenproblem, not homogeneous folded formula.

### 11. Periodic Bloch amplitude (C6c)

**Added:** Explicit definition: μ̃(x+a_α) = μ̃(x).

### 12. Corner translation phase (C6d)

**Added:** Combined corner translation by a₁+a₂ carries phase e^{iu k·(a₁+a₂)}.

### 13. Cartesian derivatives (C6e)

**Clarified:** First Cartesian derivatives wherever those derivatives exist.

### 14. Wave speeds distinguished (C6f)

**Clarified:** Normalised (c_T/c_ref=1, c_L/c_ref=√3) vs dimensional speeds
(c_T=√(μ/ρ), c_L=√((λ+2μ)/ρ)).

### 15. Γ–X–M–Γ contour clarification (C6i)

**Clarified:** Even when C₄ᵥ symmetry applies, sampling only this path does not establish
full-zone extrema. Complete-gap extrema require scanning the full Brillouin zone.

### 16. Case C symmetry (C6j)

**Added:** Case C symmetry verified separately: circular inclusion with isotropic phase
tensors preserves C₄ᵥ symmetry of cell geometry.

--


## Cross-section impact

- Sections 1–2: LOCKED, not modified.
- Section 4: References `sec:bloch` — label retained, no change needed.
- Sections 6–7: Reference `eq:delta_path`, `eq:delta_complete`, `eq:group_velocity` — labels retained, no change needed.
- Bibliography: Not modified (71 entries unchanged).
- Figures/Tables: Not modified.

--


## Decisions

- No changes to locked sections (Sections 1–2).
- No changes to bibliography, figures, tables, or numerical datasets.
- Critical Numerical Issues (A–C) recorded; Issue A resolved as sampling-dependent.
- Design-map maximum 0.0677 classified as sampling-dependent; not a converged directional gap.
- No complete band gap exists in any homogeneous Case-H configuration (Δ_complete < 0).
- Figure 8 red series = folded transverse mode, not L(X) (C10).
- Claim correction plan prepared (C11, refined in A5) — downstream corrections require author approval.
- All C1–C12 corrections and A1–A5 corrections implemented in Section 3 and Stage 3 scripts.

### A4 minor Section 3 corrections (not in Changes table above)

- Folded spectrum explicitly restricted to homogeneous Case H; Case C from Bloch eigenproblem (already in C6a)
- Angular differentiation in S_θ stated to use radians; ill-conditioning as denominator → 0 explained
- Sampling-induced sensitivity not interpreted as physical enhancement
- Steering angle requires nonzero k and v_g, differentiable branches; undefined at crossings
- Case C symmetry statement clarified for existing isotropic phase-tensor configuration

**STAGE 3 — CHANGES DOCUMENTED.**