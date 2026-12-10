# Section 7 Equation Verification

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Commit:** `fd9f84b`
**Date:** 2026-12-08

---

## 1. Dispersion Relation (Eq. eq:appA_dispersion)

**Equation:** omega²(k) = (mu/rho) * k² * (1 + (1/10) * l_eff² * k²) / (1 + ell_i² * k²)

**Parameters (Case H):**
- mu = 1.0 Pa, rho = 1.0 kg/m³, c_T = sqrt(mu/rho) = 1.0 m/s
- l_eff = l_iso = 0.20 m, ell_i = 0.20 m
- a = l_eff²/10 = 0.004 m², b = ell_i² = 0.04 m²

**Verification:** Numerically evaluated at multiple k values — all consistent with the analytical formula.

| kL/pi | v_p/cT (analytical) | v_g/cT (analytical) |
|-------|---------------------|---------------------|
| 0.1   | 0.998229            | 0.994697            |
| 1.0   | 0.863285            | 0.651725            |
| 10.0  | 0.349620            | 0.287596            |
| 100.0 | 0.316588            | 0.315868            |
| 200.0 | 0.316318            | 0.316138            |

---

## 2. High-Wavenumber Asymptote (Eq. eq:appA_vp_bounded)

**Equation:** v_p,∞ = c_T * l_eff / (sqrt(10) * ell_i)

**Case H value:** v_p,∞/c_T = 0.20 / (sqrt(10) * 0.20) = 1/sqrt(10) = 0.31622777

**Verification:** Matches the numerical evaluation at kL/pi = 200 within 0.03% (0.3163179 vs 0.31622777, relative difference 0.0285%).

**Direction-dependence:** For anisotropic length tensors, l_eff = khat·L·khat depends on propagation direction, so the asymptote varies with direction.

---

## 3. No Micro-Inertia Limit (Eq. eq:appA_vp_zero)

**Equation:** v_p(k) = c_T * sqrt(1 + (1/10) * l_eff² * k²)

**At kL/pi = 200:** v_p/cT = sqrt(1 + 0.004 * (200*pi)²) = 39.7509

**Verification:** Matches the reported value of 39.75.

**Behaviour:** Unbounded as k → ∞ (grows linearly with k).

---

## 4. Phase Velocity Competition (a vs b)

**Parameters:** a = l_eff²/10 = 0.004, b = ell_i² = 0.04

**Comparison:** a - b = -0.036 < 0

**Trend:** Phase velocity decreases toward asymptote from above as k increases (saturation from below).

**General cases:**
- a < b: Saturation from below (Case H)
- a = b: Exact cancellation, v_p = c_T for all k
- a > b: Unbounded growth

---

## 5. Gradient-Energy Fraction

**Claimed values:** 0.20% at k̄=0.1, 16.49% at k̄=1.0 (from Figure 13, FEM-computed)

**Verification:** Not independently verified analytically — requires full 2D mode shapes and energy integration. Simple 1D shear estimate gives 0.0395% at k̄=0.1 and 3.80% at k̄=1.0, which differs due to 2D effects.

**Status:** Values retained as FEM-reported; not independently reproduced.

---

## 6. Dimensional Consistency

All equations verified dimensionally consistent:
- omega²: [1/s²]
- c²k²: [m²/s² * 1/m²] = [1/s²] ✓
- a k²: [m² * 1/m²] = dimensionless ✓
- b k²: [m² * 1/m²] = dimensionless ✓
- v_p: [m/s] ✓
