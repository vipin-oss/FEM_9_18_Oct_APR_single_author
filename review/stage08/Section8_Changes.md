# Section 8 Changes

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Scope:** Minimum-change revision of `sections/sec08_discussion.tex`

---

## Paragraph 1: Homogeneous Analytical and FEM Results (B1)

**Before:** "The directionality of the separations in Case~H are due to the anisotropic gradient stiffness of a homogeneous continuum..."

**After:** Rewritten to open with the analytical dispersion relation for both transverse and longitudinal branches. Homogeneous FEM serves as numerical verification/benchmarking. Heterogeneous epoxy–YBCO composite is the substantive reason for FEM. Numerical method not claimed as novel.

**Reason:** B1 requires distinguishing analytical from FEM results and not overstating numerical novelty.

---

## Paragraph 1: Directional Spectral Separation (B2)

**Before:** Claimed Δ_complete ≤ -0.3235 as a negative complete-gap measure; presented 42 configurations as a finite design grid without sampling sensitivity discussion.

**After:** 0.0677 identified as sampling-dependent (81-point → 0.0186, 5121-point → 0.0003, continuous-domain touching). 41 touching + 1 overlapping configuration (AR=10, θ=0°) included. Analytical no-complete-gap argument for homogeneous medium stated. Frequency-ordered bands distinguished from tracked physical modes.

**Reason:** B2 requires correcting gap claims and discussing sampling sensitivity.

---

## Paragraph 2: Group-Velocity Steering (B4)

**Before:** "Their maximum angular deviation is not significantly affected."

**After:** Clarified that continuous-angle peak differs from sampled angular maxima. Reported peak values are sampling-dependent. Physical rotation distinguished from sampling-dependent measure. No angular accuracy claim beyond sampling resolution.

**Reason:** B4 requires distinguishing physical rotation from sampling artifacts and avoiding unsupported accuracy claims.

---

## Paragraph 3: Heterogeneous Composite (B3)

**Before:** "Bands 3 and 4 stay separated over the sampled Brillouin zone. The complete-gap width falls from 2.5732 on the 4×4 mesh to 1.9179 on the 64×64 mesh."

**After:** Reconstructed composite results discussed separately from historical dataset. Bands 3-4 separation narrows with mesh refinement (+801.3 → +766.7 rad/s). Converged width not established. No complete BZ gap claimed. YBCO anisotropy and X-point modes included. Mode shapes don't infer Bragg/local-resonance mechanism. Local X-point separations not complete gap widths. Historical sequence noted as different scale/normalisation.

**Reason:** B3 requires separating reconstructed from historical results and avoiding overclaiming.

---

## Paragraph 4: Numerical Checks and Micro-Inertia (B5)

**Before:** "For the transverse-branch asymptotics, the micro-inertia term is equal to the gradient-stiffness term, and provides a finite phase speed at high wavenumber. The other branches are not included in this result."

**After:** Corrected phase-velocity classification (a<b, a=b, a>b>0, b=0). Finite asymptote depends on ratio of gradient stiffness to micro-inertia. 0.3162278 specific to isotropic reference. Values at k̄=200 are analytical evaluations, not FEM calculations.

**Reason:** B5 requires corrected classification and analytical-vs-FEM distinction.

---

## Paragraph 5: Limitations (B6)

**Before:** Final paragraph listed model assumptions (linear, local, isothermal, 2D, no dissipation/nonlinear/piezoelectric/3D polarisation).

**After:** Same assumptions retained. Four limitation categories added: wave-vector sampling sensitivity, composite mesh and interface-integration convergence, historical solver unavailability and reconstruction limitations, limits of additional composite investigations. Explicitly stated these are constraints on interpretation, not an internal audit.

**Reason:** B6 requires honest limitation discussion without audit-report tone.

---

## Consequential Changes for Future Stages

| Section | Needed Change | Status |
|---------|--------------|--------|
| Abstract | May need to reflect no-complete-gap conclusion for homogeneous medium | Not applied |
| Conclusions | May need to reflect corrected phase-velocity classification | Not applied |
| Appendices | Appendix A already corrected for Section 7 consistency | Applied |

**Minimum-change policy:** Only Section 8 modified. No changes to locked Sections 1–6. No changes to abstract, conclusions, or appendices at this stage.
