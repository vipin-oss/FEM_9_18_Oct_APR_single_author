# Section 7 Verification Report

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Commit:** `fd9f84b`
**Date:** 2026-12-08
**Status:** Section 7 verified and corrected

---

## 1. Summary of Verification Activities

| Activity | Status | Result |
|----------|--------|--------|
| B1: Analytical dispersion relation verification | Complete | All equations verified numerically |
| B2: High-wavenumber asymptote verification | Complete | sqrt(a/b) = 0.31622777 = 1/sqrt(10) |
| B3: Numerical results verification | Complete | v_p/cT = 0.3163179 at kL/pi=200 (MI); 39.7509 (no MI) |
| B4: Gradient stiffness vs micro-inertia competition | Complete | a=0.004 < b=0.04, phase velocity decreases toward asymptote from above |
| B5: Figures and tables verification | Complete | Figure 13 preserved; references verified |

---

## 2. B1: Analytical Dispersion Relation Verified

**Dispersion relation:** omega_alpha² = c_alpha² k² (1 + a k²)/(1 + b k²)

where:
- a = l_eff²/10 = 0.004 (for Case H, l_eff = l_iso = 0.20)
- b = ell_i² = 0.04 (for Case H, ell_i = 0.20)
- c_T = sqrt(mu/rho) = 1.0
- c_L = sqrt((lambda + 2*mu)/rho) = sqrt(3) ≈ 1.732

**Phase velocity:** v_p(k) = c_T * sqrt((1 + a k²)/(1 + b k²))

**Group velocity:** v_g(k) = d(omega)/dk, verified analytically

**Dimensional consistency:** All terms in the dispersion relation are dimensionless inside the square root; c_T has units of velocity.

**Verification:** Numerically evaluated at kL/pi = 0.1, 1.0, 10.0, 100.0, 200.0 — all values consistent with the analytical formula.

---

## 3. B2: High-Wavenumber Asymptote Verified

**Analytical limit:** lim(k→∞) v_p/c_T = sqrt(a/b) = sqrt(0.004/0.04) = 0.31622777

**Equals:** 1/sqrt(10) ≈ 0.31622777 ✓

**Applicability:** This value applies to the isotropic Case H reference (l_eff = l_iso = 0.20, ell_i = 0.20). For anisotropic orientations, l_eff = khat·L·khat depends on propagation direction, so the asymptote is direction-dependent.

**Without micro-inertia (ell_i = 0, b = 0):** Phase velocity grows without bound as k → ∞, verified analytically.

---

## 4. B3: Numerical Results Verified

| Quantity | Claimed Value | Verified Value | Match |
|----------|--------------|----------------|-------|
| v_p/cT at kL/pi=200 (with MI) | 0.3163 | 0.3163179 | ✓ |
| Asymptote v_p/cT | 0.3162 | 0.31622777 | ✓ |
| v_p/cT at kL/pi=200 (no MI) | 39.75 | 39.7509 | ✓ |
| Relative difference at kL/pi=200 | 0.03% | 0.0285% | ✓ |

**Analytical vs FEM distinction:** The values at kL/pi=200 are analytical evaluations from Eq. (eq:appA_vp), NOT finite-element results. A 16×16 FEM mesh cannot resolve kL/pi=200. This is now explicitly stated in both Section 7 and Appendix A.

---

## 5. B4: Gradient Stiffness vs Micro-Inertia Competition

**Parameters:** a = 0.004, b = 0.04, so a - b = -0.036 < 0

**Trend:** Phase velocity decreases toward its asymptote from above as k increases (saturation from above).

**General cases:**
- a < b: Phase velocity decreases toward asymptote from above
- a = b: Exact cancellation, phase velocity constant at c_T for all k
- a > b > 0: Phase velocity increases toward its finite asymptote from below

**Anisotropy:** l_eff = khat·L·khat depends on propagation direction, so the asymptote c_T * l_eff/(sqrt(10) * ell_i) is direction-dependent for anisotropic length tensors.

---

## 6. B5: Figures and Tables Verified

| Figure/Table | Status | Notes |
|--------------|--------|-------|
| fig13_energy_microinertia.pdf | Preserved | Gradient-energy fraction and phase velocity plots |
| Table tab:case_params | Referenced | Provides l_eff and ell_i values |
| Appendix app:asymptotics | Corrected | Clarified analytical vs FEM |

**Gradient-energy fraction:** 0.20% at k̄=0.1 to 16.49% at k̄=1.0 — these are FEM-computed values from Figure 13; not independently verified analytically (require full 2D mode shapes).

---

## 7. Corrections Made

### Section 7 (sections/sec07_steering.tex)

1. **Clarified analytical vs FEM:** Changed "computed phase speed" to "evaluating the dispersion relation" for kL/pi=200 values. Explicitly stated these are analytical evaluations, not FEM results.

2. **Added precise values:** v_p = 0.3163179 (with MI), v_p ≈ 39.7509 (without MI) at kL/pi=200.

3. **Added a-b competition:** New paragraph explaining the sign of the phase-velocity trend depends on a - b, with cases for a < b, a = b, a > b.

4. **Notation:** Uses k̄ = kL/pi consistently (already consistent in original).

### Appendix A (sections/appA_asymptotics.tex)

1. **Clarified analytical vs FEM:** Changed "finite-element phase velocity at k̄ = 200" to "Evaluating the dispersion relation... gives v̄_p = 0.3163179". Explicitly stated no 16×16 FEM mesh can resolve k̄=200.

---

## 8. Files Modified

| File | Change |
|------|--------|
| sections/sec07_steering.tex | Clarified analytical vs FEM, added a-b competition, precise values |
| sections/appA_asymptotics.tex | Clarified analytical evaluation vs FEM claim |

---

## 9. Consequential Changes for Future Stages

None identified — Section 7 corrections are self-contained.

---

**Section 7 is complete and committed. Awaiting independent verification and author approval.**
