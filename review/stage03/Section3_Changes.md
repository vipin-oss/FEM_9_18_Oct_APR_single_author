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
| Folded spectrum | Not in Section 3 | New Eq. (eq:folded_spectrum) added |
| Gap ordering | "order the eigenfrequencies" | "from the full folded spectrum" |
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

--


## Cross-section impact

- Sections 1–2: LOCKED, not modified.
- Section 4: References `sec:bloch` — label retained, no change needed.
- Sections 6–7: Reference `eq:delta_path`, `eq:delta_complete`, `eq:group_velocity` — labels retained, no change needed.
- Bibliography: Not modified (71 entries unchanged).
- Figures/Tables: Not modified.

--


## Decisions

- No changes to locked sections.
- No changes to bibliography, figures, tables, or numerical datasets.
- Critical Numerical Issues (A–D) recorded but not resolved by manuscript changes alone.
- Design-map maximum 0.0677 classified as sampling-dependent; recommendation recorded in
  Section3_Critical_Claim_Impact.md.

**STAGE 3 — CHANGES DOCUMENTED.**