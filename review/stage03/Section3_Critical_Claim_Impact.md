# Section 3 Critical Claim Impact — Stage 3

**File:** `sections/sec03_bloch.tex` (working tree, commit `72ebe94`)
**Basis:** Scripts S01–S08 (Stage 2, all rc=0), S03 scripts 1–5 (Stage 3, all rc=0)

--


## 1. Claim-by-claim impact table

| Claim | Location | Affected by | Classification | Impact |
|---|---|---|---|---|
| Directional separation Δ_GX > 0 for homogeneous Case H | Section 6, Table 5, Figure 6 | Issue A (sampling) | **Sampling-dependent result** | Positive values vanish with dense sampling; not genuine spectral separations |
| Design-map maximum 0.0677 at (θ=0°, AR=7) | Section 6, Figure 10, Conclusions | Issue A (sampling) | **Unverified numerical claim** | Value = +0.0677 at 41 pts, +0.0186 at 81 pts, →0 at 5121 pts; cannot be established from continuous-domain evaluation |
| Non-monotonic AR dependence of Δ_GX | Section 6, Figure 10 | Issue A (sampling) | **Sampling-dependent result** | Apparent non-monotonicity may be sampling artifact near crossings |
| Figure 8 red series = L(X) at X | Figure 8, Section 6 | Issue B (branch identity) | **Interpretation problem** | Red series = branch 3 at X, not L(X); L(X) = √3·T(X) is above y-axis range at θ=0° |
| Section 6 quotes T(X) 2.915→2.672, L(X) 5.050→4.628 | Section 6 | Issue B (precision) | **Minor discrepancy** | Exact: T 2.91081→2.67057, L 5.04168→4.62556 (deviations 0.14–0.17%) |
| Figure 6 curves = frequency-ordered bands 1–4 | Figure 6, Table 8 | Issue C (mode identity) | **Confirmed (interpretation)** | Curves are tracked modes, not ordered bands; bands 1–4 at X are all transverse |
| No complete band gap in homogeneous Case H | Section 6, Conclusions | Issues A, C | **Confirmed** | Δ_complete < 0 for all investigated configurations; no gap in continuous domain |
| k → -k spectral symmetry | Section 3 | — | **Confirmed** | Verified numerically for all investigated configurations |
| Reciprocal periodicity of spectrum | Section 3 | — | **Confirmed** | Verified numerically (shift k by G reindexes sum) |
| Symmetry classification C₄ᵥ/C₂ᵥ/C₂ | Section 3 | — | **Corrected** | θ=45° is C₂v (diagonal), not C₂; manuscript corrected |
| C¹ continuity ⇒ mixed derivative phase multiplier | Section 3 | — | **Corrected** | C¹ continuity does not guarantee second derivatives; manuscript corrected |

## 2. Scientific decision gate

**Classification summary:**
- Confirmed defect: 0
- Sampling-dependent result: Issue A (directional separation), non-monotonic AR dependence
- Interpretation problem: Issue B (Figure 8 branch identity), Issue C (tracked vs ordered)
- Unverified numerical claim: Design-map maximum 0.0677
- No defect established: k→-k symmetry, reciprocal periodicity, nondimensionalisation

**Central claim assessment:** The directional-separation claim (Δ_GX = 0.0677 at AR=7, θ=0°)
is **not supported** by continuous-domain evaluation. The value is a crossing residual from
unresolved L(0,0)/folded-T crossings on Γ–X. With dense sampling (5121 points), Δ_GX → +0.0003.

**No complete band gap exists in any homogeneous Case-H configuration.** Δ_complete < 0
for all investigated configurations (values range from -0.3235 to -0.85).

**Recommendation:** Report the directional-separation results as sampling-dependent
path-gap estimates, not as complete gaps. The design-map maximum 0.0677 should be
described as a sampled value at 41 points, not as a continuous-domain maximum.

--


## 3. Sections affected (locked vs open)

| Section | Status | Can be modified in Stage 3? |
|---|---|---|
| Section 1 (Introduction) | LOCKED | No |
| Section 2 (Continuum) | LOCKED | No |
| Section 3 (Bloch-Floquet) | OPEN | Yes (this stage) |
| Section 4 (FEM) | LOCKED | No |
| Sections 5–9 | LOCKED | No |
| Appendices A–C | LOCKED | No |
| Bibliography | LOCKED | No |
| Figures/Tables | LOCKED | No |

Only `sections/sec03_bloch.tex` and `review/stage03/` may be modified.

--


## 4. Remaining decisions requiring author approval

1. How to present the design-map maximum 0.0677 (sampled vs continuous-domain).
2. Whether to revise Figure 6 caption to clarify "tracked modes" vs "ordered bands."
3. Whether to revise Figure 8 legend to correct "L(X)" label (red series is branch 3).
4. Whether to revise Section 6 X-point values to match exact relation.

**STAGE 3 — CRITICAL CLAIM IMPACT ASSESSMENT COMPLETE.**