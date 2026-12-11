# Section 8 Verification Report

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Commit:** Baseline `69a69e0`
**Date:** 2026-12-08
**Status:** Section 8 revised (minimum-change)

---

## 1. Summary of Revision Activities

| Activity | Status | Result |
|----------|--------|--------|
| B1: Homogeneous analytical and FEM results | Complete | Section rewritten to distinguish analytical from FEM |
| B2: Directional spectral separation | Complete | 0.0677 identified as sampling-dependent; 41 touching + 1 overlapping; no-complete-gap argument |
| B3: Heterogeneous composite interpretation | Complete | Reconstructed results separated from historical; no complete BZ gap claimed |
| B4: Group-velocity steering | Complete | Sampling-dependence clarified; physical vs sampling rotation distinguished |
| B5: Gradient micro-inertia | Complete | Corrected phase-velocity classification; isotropic reference qualification |
| B6: Limitations | Complete | Four limitation categories added without internal audit tone |
| B7: Minimum-change revision | Complete | Original structure preserved; only verified-findings corrections applied |

---

## 2. B1: Homogeneous Analytical and FEM Results

**Statement in manuscript:** The homogeneous constitutive model admits an exact analytical dispersion relation for both transverse and longitudinal acoustic branches. Homogeneous FEM results serve as numerical verification and benchmarking. The heterogeneous epoxy–YBCO composite provides the substantive reason for FEM beyond the homogeneous analytical solution.

**Verification:** Section 2 (Eq. eq:dispersion_T and eq:dispersion_L) provides the analytical dispersion relations. Appendix A provides the asymptotic analysis. The empirical convergence rate p=4.17 and the 32² result at the numerical floor are from the mesh convergence study in Section 5.

**Novelty claim:** The numerical method is not claimed as novel — explicitly stated in the revision.

---

## 3. B2: Directional Spectral Separation

**Corrections applied:**

| Claim | Status | Correction |
|-------|--------|------------|
| 0.0677 as converged physical gap | Removed | Identified as sampling-dependent; 81-point → 0.0186, 5121-point → 0.0003 |
| Historical Δ_complete ≤ -0.3235 as meaningful | Removed | Replaced with continuous-domain result discussion |
| No-complete-gap argument | Added | Analytical no-complete-gap argument for homogeneous medium |
| 41 touching + 1 overlapping | Added | Continuous Gamma-X investigation results included |
| Frequency-ordered vs tracked modes | Added | Explicit distinction stated |

**Key result:** No homogeneous configuration has a complete band gap. The continuous-domain investigation found 41 touching configurations and one overlapping configuration (AR=10, θ=0°) among the 42 sampled designs.

---

## 4. B3: Heterogeneous Composite Interpretation

**Reconstructed results (separate from historical):**
- Sampled separation between bands 3 and 4 narrows with mesh refinement: +801.3 rad/s at N=4 → +766.7 rad/s at N=32
- Converged width not established
- No complete Brillouin-zone gap claimed from selected wave-vector samples
- Limited YBCO inclusion anisotropy findings included
- Representative X-point displacement modes included
- Mode shapes do not infer Bragg or local-resonance mechanism
- Local X-point separations not interpreted as complete band-gap widths

**Historical results:**
- Gap-width sequence 2.5732 → 1.9179 across 4×4 through 64×64 meshes
- Different dimensional scale and normalisation from reconstructed results
- Cannot be combined in a single convergence sequence

---

## 5. B4: Group-Velocity Steering

**Verified statements:**
- Steering lobes rotate about the constant-wavenumber ring at k̄=0.5
- Local normal to constant-frequency contour (v_g = ∇_k ω) need not coincide with k
- Continuous-angle peak steering differs from sampled angular maxima
- Reported peak values are sampling-dependent
- Physical rotation of steering lobes distinguished from sampling-dependent steering measure
- No claim of angular accuracy beyond sampling resolution

---

## 6. B5: Gradient Micro-Inertia

**Phase-velocity classification (corrected):**
- a < b: Phase velocity decreases toward finite asymptote from above
- a = b: Exact cancellation, constant phase velocity
- a > b > 0: Phase velocity increases toward finite asymptote from below
- b = 0, a > 0: Phase velocity grows without bound

**Asymptote:** v_p,∞ = c_T √(a/b) = c_T l_eff/(√10 · ell_i); 0.3162278 applies to isotropic reference only

**Analytical vs FEM:** Values at k̄=200 are analytical evaluations, not FEM calculations

---

## 7. B6: Limitations

Four limitation categories included:
1. Wave-vector sampling sensitivity
2. Composite mesh and interface-integration convergence
3. Historical solver unavailability and reconstruction limitations
4. Limits of additional composite investigations

Tone: Constraints on interpretation, not an internal audit report.

---

## 8. B7: Minimum-Change Revision

**Preserved:** Original four-paragraph structure, valid scientific arguments, empirical convergence data, numerical check values.

**Corrected:** Statements affected by verified mathematical and numerical findings (sampling dependence, gap claims, phase-velocity classification, analytical vs FEM distinction).

**Consequential changes needed (not yet applied):**
- Abstract: May need to reflect corrected gap conclusions (no complete gap in homogeneous medium)
- Conclusions: May need to reflect corrected phase-velocity classification
- Appendices: Appendix A already corrected for consistency

---

## 9. Files Modified

| File | Change |
|------|--------|
| sections/sec08_discussion.tex | Full minimum-change revision per B1-B7 |

**Files NOT Modified:** All other sections, figures, tables, appendices (except Section 7 corrections already committed)

---

**Section 8 is complete and ready for independent verification.**
