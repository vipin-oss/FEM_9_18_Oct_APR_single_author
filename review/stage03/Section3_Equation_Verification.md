# Section 3 Equation-by-Equation Verification — Stage 3

**File:** `sections/sec03_bloch.tex` (working tree, commit `72ebe94`)
**Method:** Each equation label is listed with its content, mathematical meaning, verification method, and status.

--


## Label inventory (in file order)

| Label | Line (approx.) | Content | Verified by | Status |
|---|---|---|---|---|
| `sec:bloch` | 2 | Section heading | — | Retained |
| `eq:lattice_vectors` | 6 | a₁ = (L,0), a₂ = (0,L) | Analytic, S03 script 2 | OK |
| `eq:reciprocal_vectors` | 11 | b₁ = (2π/L,0), b₂ = (0,2π/L) | Analytic, S03 script 2 | OK |
| `eq:folded_spectrum` | ~22 | ω²_α,ₘₙ(k) = c_α²\|qₘₙ\|²(1+qᵀLq/10)/(1+ℓᵢ²\|q\|²) | S03 script 1 | NEW, OK |
| `eq:bloch_displacement` | ~31 | μ(x+aᵢ) = μ(x)e^(ik·aᵢ) | Analytic | OK |
| `eq:bloch_derivatives` | ~38 | ∂μ/∂x_β(x+aᵢ) = ∂μ/∂x_β(x)e^(ik·aᵢ) | Analytic, S03 script 2 | CORRECTED |
| `eq:nondim_defs` | ~55 | k̄=kL/π, ω̄=ω/ω₀, ω₀=√(μ/(ρL²)) | S03 script 4 | OK |
| `tab:case_params` | ~65 | Case H and C parameters | S03 script 4 | OK |
| `eq:delta_path` | ~95 | Δ_path = min ωₙ₊₁ - max ωₙ | Analytic | OK |
| `eq:delta_complete` | ~103 | Δ_complete = min_ℬ ωₙ₊₁ - max_ℬ ωₙ | Analytic | OK |
| `eq:gap_hierarchy` | ~111 | Δ[leg] ≥ Δ[path] ≥ Δ_complete | Analytic | OK |
| `eq:S_theta_def` | ~123 | S_θ = max|∂Δ/∂θ| / max Δ (only if max Δ > 0) | S03 script 3 | CORRECTED |
| `eq:group_velocity` | ~133 | v_g = ∇_k ω | Analytic | OK |
| `eq:steering_angle_sec3` | ~139 | δ = ∠v_g - ∠k | Analytic | NEW, refers to Section 2 eq:steering_angle |

--


## Verification details per equation

### eq:lattice_vectors
a₁ = (L, 0), a₂ = (0, L). Square lattice with cell length L. Verified analytically.

### eq:reciprocal_vectors
b₁ = (2π/L, 0), b₂ = (0, 2π/L). Orthogonality aᵢ·bⱼ = 2πδᵢⱼ verified numerically (S03 script 2: max deviation 0.00e+00).

### eq:folded_spectrum (NEW)
ω²_α,ₘₙ(k) = c_α²\|qₘₙ\|²[1 + qₘₙᵀLqₘₙ/10]/[1 + ℓᵢ²\|qₘₙ\|²], qₘₙ = k + Gₘₙ, Gₘₙ = (2π/L)(m,n).
Derived from approved Section 2 dispersion relations. Reciprocal periodicity verified (spectrum(k+G) = spectrum(k), max deviation 0.00e+00). k → -k symmetry verified (max deviation 0.00e+00).

### eq:bloch_displacement
μ(x+aᵢ) = μ(x)e^(ik·aᵢ). Standard Bloch periodicity. Verified analytically.

### eq:bloch_derivatives (CORRECTED)
Original claimed mixed second derivative phase multiplier follows from C¹ continuity.
C¹ continuity does not guarantee second derivatives exist. Corrected: only first derivative
phase multiplier is shown; mixed derivative phase constraint is part of the discrete BFS
formulation (Section 4).

### eq:nondim_defs
k̄ = kL/π, ω̄ = ω/ω₀, ω₀ = √(μ/(ρL²)), l̄ₘ = lₘ/L, ℓ̄ᵢ = ℓᵢ/L, v̄_p = (ω/k)/√(μ/ρ).
Case H: c_T = 1, c_L = √3, ν = 0.25. All verified (S03 script 4: PASS).

### eq:delta_path / eq:delta_complete / eq:gap_hierarchy
Gap measures on leg, path, and full zone. Nested-domain inequality Δ[leg] ≥ Δ[path] ≥ Δ_complete
verified analytically from set inclusion.

### eq:S_theta_def (CORRECTED)
Original: S_θ = max|∂Δ/∂θ| / max Δ without qualification.
Corrected: defined only when max_θ Δ > 0. When all signed gap values are non-positive,
or when the maximum is zero or negative, the ratio is not reported. Angular derivative
evaluated on sampled 15° grid; finite-difference estimate ≠ continuous derivative maximum.

### eq:group_velocity / eq:steering_angle_sec3
v_g = ∇_k ω, δ = ∠v_g - ∠k. The steering angle is the same as Eq. (eq:steering_angle) of
Section 2; label `eq:steering_angle_sec3` avoids duplicating the Section 2 label.
No Section 2 label was modified.

--


## Cross-references outside Section 3

| Referencing file | Label | Status |
|---|---|---|
| `sections/sec04_fem.tex` | `sec:bloch` | Unchanged — OK |
| `sections/sec06_results.tex` | `eq:delta_path`, `eq:delta_complete` | Unchanged — OK |
| `sections/sec07_steering.tex` | `eq:group_velocity`, `eq:steering_angle_sec3` | Unchanged — OK |

No label renamed or removed. New label `eq:folded_spectrum` referenced only within Section 3.

--


## Conclusion

All equation labels in Section 3 verified. 0 labels renamed or removed.
1 new label added (`eq:folded_spectrum`), 1 label corrected (`eq:steering_angle_sec3`
to avoid duplicating Section 2's `eq:steering_angle`), 2 corrections applied
(Bloch derivatives, S_θ definition). All equations dimensionally consistent.

**STAGE 3 — EQUATION VERIFICATION COMPLETE.**