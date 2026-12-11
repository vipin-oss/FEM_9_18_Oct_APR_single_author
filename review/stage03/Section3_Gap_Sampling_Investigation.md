# Section 3 Gap Sampling Investigation — Stage 3 (Critical Numerical Issue A)

**File:** `sections/sec03_bloch.tex` (working tree, commit `72ebe94`)
**Script:** `review/stage03/scripts/s03_gap_investigation.py` (rc=0)
**Output:** `review/stage03/outputs/s03_gap_investigation_output.txt`

--


## 1. Reported values (Stage 2) vs exact folded spectrum

| Case | 41 pts (reported) | 41 pts (exact) | 81 pts (reported) | 81 pts (exact) | 5121 pts (reported) | 5121 pts (exact) |
|---|---|---|---|---|---|---|
| Isotropic (AR=1, θ=0°) | +0.0406 | +0.040567 | +0.0202 | +0.020198 | +0.0001 | +0.000086 |
| AR=10, θ=0° | -0.0018 | -0.001849 | -0.0231 | -0.023096 | -0.0401 | -0.040108 |
| AR=10, θ=45° | +0.0043 | +0.004277 | +0.0043 | +0.004277 | ~0.0000 | +0.000039 |
| AR=7, θ=0° (design max) | +0.0677 | +0.067732 | +0.0186 | +0.018575 | — | +0.000343 |

All exact values match reported values to within 5×10⁻⁵.

## 2. Sampling-density dependence (tracked-set Δ_GX)

### Isotropic (AR=1, θ=0°)
N=40: +0.0406, N=80: +0.0202, N=160: +0.0093, N=320: +0.0051, N=5120: +0.0001
→ Δ_GX → 0 as sampling increases

### AR=10, θ=0°
N=40: -0.0018, N=80: -0.0231, N=160: -0.0359, N=320: -0.0359, N=5120: -0.0401
→ Δ_GX becomes more negative (band 2 max at single sample near crossing)

### AR=10, θ=45°
N=40: +0.0043, N=80: +0.0043, N=160: +0.0043, N=320: +0.0043, N=5120: +0.0000
→ Δ_GX → 0 with dense sampling

### Design map maximum (AR=7, θ=0°)
N=40: +0.0677, N=80: +0.0186, N=160: +0.0169, N=320: +0.0057, N=5120: +0.0003
→ Reported maximum 0.0677 does not survive continuous-domain evaluation

## 3. Root cause

The longitudinal branch L(0,0) crosses folded transverse branches exactly on Γ–X:

| AR | θ | Crossing k̄ |
|---|---|---|
| 1 | 0° | 0.6575 |
| 10 | 0° | 0.7325 |
| 10 | 45° | 0.7005 |

At these crossings, band 2 attains its maximum on a single sample. The positive Δ_GX
is a residual of the unresolved crossing, not a genuine spectral separation.

## 4. Classification

**Issue A — Directional separation Δ_GX sampling dependence: Sampling-dependent result.**

All reported positive Δ_GX values are artifacts of insufficient path sampling near
L(0,0)/folded-T crossings. No complete band gap exists in any homogeneous Case-H
configuration.

**The central directional-separation claim (0.0677 at AR=7, θ=0°) cannot be established
from continuous-domain evaluation.**

--


**STAGE 3 — GAP SAMPLING INVESTIGATION COMPLETE.**