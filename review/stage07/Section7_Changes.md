# Section 7 Changes

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Commit:** `fd9f84b`
**Date:** 2026-12-08
**Scope:** Minimum-change revision of `sections/sec07_steering.tex` and `sections/appA_asymptotics.tex`

---

## Changes to sections/sec07_steering.tex

### 1. Clarified analytical vs FEM for kL/pi = 200 values

**Before:** "The computed phase speed for micro-inertia is 0.3163 at k̄=200 that is within 0.03% of this asymptote. Without micro-inertia, the analytical branch relation is unbounded, and the computed phase speed reaches 39.75 at k̄=200."

**After:** "Evaluating the dispersion relation Eq.~(eq:appA_vp) at k̄=200 gives v̄_p = 0.3163179, within 0.03% of the asymptote. This is an analytical evaluation, not a finite-element result; a 16×16 FEM mesh cannot resolve k̄=200. Without micro-inertia, the analytical branch relation is unbounded, and evaluating Eq.~(eq:appA_vp_zero) at k̄=200 gives v̄_p ≈ 39.7509."

**Reason:** Prevents misrepresenting analytical evaluations as FEM results. A 16×16 mesh cannot resolve kL/pi = 200.

### 2. Added gradient stiffness vs micro-inertia competition

**Added:** New paragraph explaining that the sign of the phase-velocity trend depends on a - b where a = l_eff²/10 and b = ell_i². For Case H, a = 0.004 < b = 0.04, so saturation from above. When a = b, exact cancellation. When a > b > 0, phase velocity increases toward its finite asymptote from below. The asymptote is direction-dependent for anisotropic orientations.

**Reason:** Addresses B4 requirement to verify the competition between gradient stiffness and micro-inertia.

---

## Changes to sections/appA_asymptotics.tex

### 1. Clarified analytical vs FEM

**Before:** "As verified numerically in Section~\ref{sec:microinertia}, the finite-element phase velocity at k̄ = 200 reaches v̄_p = 0.3163, matching the analytical limit within 0.03%."

**After:** "Evaluating the dispersion relation Eq.~(eq:appA_vp) at k̄ = 200 gives v̄_p = 0.3163179, matching the analytical limit within 0.03%. This is an analytical evaluation; no finite-element mesh can resolve k̄ = 200 with a 16×16 discretisation."

**Reason:** Corrects the false claim that the kL/pi = 200 value came from a finite-element calculation.

---

## Files NOT Modified

- Figure 13 (fig13_energy_microinertia.pdf) — preserved as-is
- Table tab:case_params — referenced but not modified
- All other sections — not modified per minimum-change policy

---

## Consequential Changes for Future Stages

None identified — Section 7 corrections are self-contained.
