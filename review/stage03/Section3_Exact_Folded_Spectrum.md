# Section 3 Exact Folded Spectrum — Stage 3

**File:** `sections/sec03_bloch.tex` (working tree, commit `72ebe94`)
**Script:** `review/stage03/scripts/s03_exact_folded_spectrum.py` (rc=0)
**Output:** `review/stage03/outputs/s03_exact_folded_spectrum_output.txt`

--


## 1. Folded spectrum relation (Eq. eq:folded_spectrum)

For reciprocal-lattice vector Gₘₙ = (2π/L)(m,n) and qₘₙ = k + Gₘₙ:

ω²_α,ₘₙ(k) = c_α² \|qₘₙ\|² [1 + qₘₙᵀ L qₘₙ / 10] / [1 + ℓᵢ² \|qₘₙ\|²],  α ∈ {T,L}

Derived from approved Section 2 dispersion relations (eq:dispersion_T, eq:dispersion_L).
Every plane-wave branch (α,m,n) reappears at every reciprocal-lattice translation of k.
The spectrum contains reciprocal-lattice-folded copies of the two infinite-medium branches.

## 2. Reciprocal periodicity and k → -k symmetry

| Property | Result | Verified |
|---|---|---|
| spectrum(k + G) = spectrum(k) | max deviation 0.00e+00 | S03 script 1: PASS |
| spectrum(-k) = spectrum(k) | max deviation 0.00e+00 | S03 script 1: PASS |
| Reindexing m,n leaves spectrum unchanged | Exact | S03 script 1: PASS |

## 3. Frequency-ordered bands at X and M (nmax=6, converged at nmax=2)

| AR | θ | Bands 1–4 at X | L(0,0) at X | Bands 1–4 at M | L(0,0) at M |
|---|---|---|---|---|---|
| 1 | 0° | [2.7121, 2.7121, 4.4575, 4.4575] | 4.6975 | [3.4498, 3.4498, 3.4498, 3.4498] | 5.9752 |
| 10 | 0° | [3.1416, 3.1416, 4.8380, 4.8380] | 5.4414 | [3.9279, 3.9279, 3.9279, 3.9279] | 6.8033 |
| 10 | 45° | [2.9132, 2.9132, 4.4904, 4.4904] | 5.0458 | [3.3343, 3.3343, 4.4429, 4.4429] | 5.7751 |
| 7 | 0° | [3.0053, 3.0053, 4.6426, 4.6426] | 5.2053 | [3.7604, 3.7604, 3.7604, 3.7604] | 6.5132 |

At X, frequency-ordered bands 1–4 are all transverse modes; the longitudinal branch L(0,0)
lies well above them. Multiplicities are retained (degenerate modes counted separately).

## 4. Convergence vs reciprocal-vector cutoff

All bands converge at nmax = 2 (no change from nmax = 2 to nmax = 6 for all investigated
configurations). A cutoff of |m|,|n| ≤ 2 is sufficient for the lowest 4 bands at X.

## 5. Gap measures from exact folded spectrum (nmax=6)

| AR | θ | Δ_GX | Δ_XM | Δ_MG | Δ_path |
|---|---|---|---|---|---|
| 1 | 0° | +0.0406 | +0.0000 | -0.2224 | -0.3235 |
| 10 | 0° | -0.0018 | +0.0000 | -0.2193 | -0.2364 |
| 10 | 45° | +0.0043 | +0.0252 | +0.0098 | -0.2882 |
| 7 | 0° | +0.0677 | +0.0000 | -0.0952 | -0.0982 |

These match Table 5 values exactly.

--


## 6. Tracked-mode vs ordered-band gap measures

The tracked set {T(0,0), L(0,0), T(-1,0), T(0,1)} (used in Figure 6) gives:

| AR | θ | N=40 | N=80 | N=160 | N=320 | N=5120 |
|---|---|---|---|---|---|---|
| 1 | 0° | +0.0406 | +0.0202 | +0.0093 | +0.0051 | +0.0001 |
| 10 | 0° | -0.0018 | -0.0231 | -0.0359 | -0.0359 | -0.0401 |
| 10 | 45° | +0.0043 | +0.0043 | +0.0043 | +0.0043 | +0.0000 |
| 7 | 0° | +0.0677 | +0.0186 | +0.0169 | +0.0057 | +0.0003 |

**Finding:** All reported positive Δ_GX values decrease toward zero with denser sampling.
The values are crossing residuals from unresolved L(0,0)/folded-T crossings on Γ–X,
not genuine spectral separations.

## 7. Crossing locations on Γ–X leg

| AR | θ | L(0,0) crosses T(-1,0) at k̄ |
|---|---|---|
| 1 | 0° | 0.6575 |
| 10 | 0° | 0.7325 |
| 10 | 45° | 0.7005 |

--


## 8. Conclusion

The exact folded homogeneous spectrum is correctly formulated in Section 3.
All gap measures match Table 5. Reciprocal periodicity and k → -k symmetry verified.
The design-map maximum 0.0677 (AR=7, θ=0°) is sampling-dependent and does not survive
continuous-domain evaluation.

**STAGE 3 — EXACT FOLDED SPECTRUM VERIFICATION COMPLETE.**