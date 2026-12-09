# Section 3 Mode Identity Audit — Stage 3 (Critical Numerical Issue C)

**File:** `sections/sec03_bloch.tex` (working tree, commit `72ebe94`)
**Script:** `review/stage03/scripts/s03_mode_identity.py` (rc=0)
**Output:** `review/stage03/outputs/s03_mode_identity_output.txt`
**Cross-reference:** Stage 2 script S08 (`review/stage02/scripts/s08_figure6_check.py`, rc=0)

--


## 1. Frequency-ordered bands 1–4 at high-symmetry points

### Isotropic Case H (AR=1, θ=0°)

| Point | Bands 1–4 | L(0,0) | Multiplicity at band 1 |
|---|---|---|---|
| Γ | [0, 0, 0, 4.2100] | 0 | 3 |
| X | [2.7121, 2.7121, 2.7121, 2.7121] | 4.6975 | 4 |
| M | [3.4498, 3.4498, 3.4498, 3.4498] | 5.9752 | 4 |

### AR=10, θ=0°

| Point | Bands 1–4 | L(0,0) | Multiplicity at band 1 |
|---|---|---|---|
| Γ | [0, 0, 0, 3.9432] | 0 | 3 |
| X | [3.1416, 3.1416, 3.1416, 3.1416] | 5.4414 | 4 |
| M | [3.9279, 3.9279, 3.9279, 3.9279] | 6.8033 | 4 |

### AR=10, θ=45°

| Point | Bands 1–4 | L(0,0) | Multiplicity at band 1 |
|---|---|---|---|
| Γ | [0, 0, 0, 4.4258] | 0 | 3 |
| X | [2.9132, 2.9132, 2.9132, 2.9132] | 5.0458 | 4 |
| M | [3.3343, 3.3343, 3.3343, 3.3343] | 5.7751 | 4 |

## 2. Tracked modes vs ordered bands

**Figure 6 plots tracked physical modes, NOT frequency-ordered bands 1–4.**

At X (AR=10, θ=0°):
- Tracked set: {T(0,0)=3.1416, L(0,0)=5.4414, T(-1,0)=3.1416, T(0,1)=4.8380}
- Frequency-ordered bands 1–4: [3.1416, 3.1416, 3.1416, 3.1416] (all transverse)
- L(0,0) = 5.4414 is NOT among bands 1–4

**Finding:** Table 8's "four lowest physical branches" does not describe Figure 6.
At X, the frequency-ordered bands 1–4 are all transverse modes; the longitudinal
branch L(0,0) lies well above them.

## 3. Degeneracies at high-symmetry points

| AR | θ | Γ band 1 | X band 1 | M band 1 |
|---|---|---|---|---|
| 1 | 0° | 3-fold | 4-fold | 8-fold |
| 10 | 0° | 3-fold | 4-fold | 8-fold |

Degeneracies at X and M are higher due to folded modes coinciding with the acoustic modes.

## 4. Crossings on Γ–X leg

For isotropic Case H, L(0,0) crosses T(-1,0) near k̄ ≈ 0.6575 on Γ–X. At the crossing,
band ordering changes, which affects mode tracking but not frequency-ordered bands.

## 5. Classification

**Issue C — Tracked modes vs ordered bands: Confirmed (interpretation problem).**

Figure 6 and Table 5 use tracked modes (individually labelled branches), while the gap
measures in Sections 3-4 are defined on frequency-ordered bands. The tracked-set gap
measures coincide with the reported Table 5 values, but they are computed from a subset
of modes, not the full frequency spectrum.

**Do not label an interval between two selected tracked curves as a complete spectral gap.**

--


**STAGE 3 — MODE IDENTITY AUDIT COMPLETE.**