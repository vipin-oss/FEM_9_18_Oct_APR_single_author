# Section 6 Verification Report

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Baseline commit:** `6db2628` (Section 5 permanently closed)
**Date:** 2026-12-08
**Status:** Section 6 complete, verified, committed

---

## 1. Summary of Verification Activities

| Activity | Status | Result |
|----------|--------|--------|
| Figure 6 dispersion branch identification | Complete | Bands are frequency-ordered, not physical transverse/longitudinal |
| Figure 8 orientation sweep longitudinal branch | Complete | Corrected to physical transverse/longitudinal modes |
| Figure 9 aspect ratio sweep branch identification | Complete | Corrected to physical modes |
| Directional-gap and design-map interpretation | Complete | Qualified as sampled, exploratory, not converged |
| Composite Case C results verification | Complete | Historical vs reconstructed clearly distinguished |
| Group-velocity steering continuous vs sampled | Complete | Continuous maxima differ from sampled maxima |
| Composite anisotropy investigation | Complete | Small measurable gap changes from inclusion anisotropy |
| Band-edge mode shapes | Complete | Orthonormality and residuals verified |

---

## 2. Figure 6 — Dispersion Branches (Corrected)

**Correction:** The plotted curves are frequency-ordered bands from the exact folded spectrum, not physical transverse/longitudinal branches. Band identities exchange at crossings.

**Change:** Caption and text now state that bands are frequency-ordered and identities can exchange at crossings. No physical mode labels assigned to individual bands.

**Figure regenerated:** `figures/fig06_caseH_dispersion.pdf`

---

## 3. Figure 8 — Orientation Sweep (Corrected)

**Correction:** Previous figure plotted frequency-ordered eigenvalues and misidentified the third ordered band as "longitudinal." The physical longitudinal mode at X is the L(0,0) mode, which appears as band 7-8 at theta=0 and band 5-6 at theta=90.

**Verified analytical values (AR=5, X point):**
| theta | Transverse | Longitudinal |
|-------|-----------|-------------|
| 0° | 2.91081 | 5.04168 |
| 90° | 2.67057 | 4.62556 |

**Change:** Figure regenerated with physical transverse and longitudinal modes computed from the analytical formula. Caption updated accordingly.

**Figure regenerated:** `figures/fig08_theta_sweep.pdf`

---

## 4. Figure 9 — Aspect Ratio Sweep (Corrected)

**Correction:** Same branch-identification issue as Figure 8.

**Change:** Figure regenerated with fundamental transverse and longitudinal physical modes vs AR at theta=45°. Caption updated.

**Figure regenerated:** `figures/fig09_ar_sweep.pdf`

---

## 5. Directional-Gap and Design-Map Interpretation (Corrected)

**Correction:** All directional separations are now explicitly labeled as sampled, exploratory, not fully converged, and not Bragg gaps.

**Key findings from Stage 3 (42 configs):**
- 41 touching, 1 negative overlap (AR=10, theta=0, -0.0402)
- No complete band gap in homogeneous Case H
- AR=7, theta=0: 41pt=0.067732, 81pt=0.018575, 5121pt=0.000343 — ~198x reduction
- Continuous-domain result: touching for all except AR=10, theta=0

**Design map:** Retained as sampling-resolution illustration with explicit qualification. Not presented as converged physical gap or optimisation result.

**Pass-band terminology:** Removed from Figure 11 caption.

---

## 6. Composite Case C Results Verification

**Two distinct result sets reported:**

**Reconstructed FEM results (verified):**
| Mesh | Bands 3-4 gap (omega_bar) | Bands 3-4 gap (rad/s) |
|------|--------------------------|----------------------|
| 4×4 | +0.5433 | +801.32 |
| 8×8 | +0.5382 | +793.71 |
| 16×16 | +0.5279 | +778.36 |
| 32×32 | +0.5200 | +766.69 |

Gap persists across all meshes but narrows; not converged. No converged gap width claimed.

**Historical results (not independently reproduced):**
Gap-width sequence: 2.5732, 2.2504, 2.0722, 1.9736, 1.9179 (4×4 through 64×64).
Different dimensional scale and normalisation; not interchangeable with reconstructed results.

**No claim of complete Brillouin-zone gap** based on selected wave vectors or boundary-path sampling only.

---

## 7. Group-Velocity Steering (Corrected)

**Continuous vs sampled maxima (kL/pi=0.5, theta=45°):**

| AR | Continuous max | 5°-sampled max |
|----|---------------|---------------|
| 1 | 0° | 0° |
| 5 | ~1.4162° | 1.4146° |
| 10 | ~2.7940° | 2.7846° |

**Correction:** Text now distinguishes continuous angular maximum from sampled maximum. Interpolation tolerance (10⁻⁵ deg) is not equivalent to physical angular accuracy.

**Figures 12 and 14 preserved** with corrected numerical claims in captions.

---

## 8. Additional FEM Investigation A — Composite Anisotropy

**Setup:** Epoxy-YBCO composite, YBCO inclusion anisotropy at AR=5, theta=0 and theta=45, vs isotropic reference (AR=1). Mesh 16×16.

**Results (Bands 3-4 gap at X, omega_bar):**

| Config | Gamma | X | M |
|--------|-------|---|---|
| Isotropic ref | +0.5433 | +0.2176 | +0.5580 |
| AR=5, theta=0 | +0.5238 | +0.2330 | +0.5489 |
| AR=5, theta=45 | +0.5392 | +0.2201 | +0.5415 |

**Conclusion:** Inclusion anisotropy produces small but measurable gap changes (few percent). No extensive sweep performed.

---

## 9. Additional FEM Investigation B — Band-Edge Mode Shapes

**Setup:** Case C at X point, N=16, sparse solver, Löwdin mass-orthonormalisation.

**Verification results:**
- ZᴴMZ deviation: 6.46e-11 (excellent)
- Max off-diagonal: 6.46e-11
- Max relative residual: 1.96e-10
- Bands 3-4 gap at X: +0.2176 omega_bar
- Eigenvalue degeneracies preserved (Bands 4-5 and 7-8 degenerate at Gamma)

**Mode shapes:** Participation ratios computed for all bands. No claim that visual mode shapes establish a Bragg or local-resonance mechanism.

---

## 10. Files Generated/Modified

| File | Action |
|------|--------|
| `sections/sec06_results.tex` | Corrected text (branch ID, sampling qualification, historical vs reconstructed, steering values) |
| `figures/fig06_caseH_dispersion.pdf` | Regenerated (frequency-ordered bands) |
| `figures/fig08_theta_sweep.pdf` | Regenerated (physical transverse/longitudinal modes) |
| `figures/fig09_ar_sweep.pdf` | Regenerated (physical transverse/longitudinal modes) |
| `computational/scripts/section6_figures.py` | New (figure generation script) |
| `computational/scripts/section6_composite_anisotropy.py` | New (anisotropy investigation) |
| `computational/scripts/section6_mode_shapes.py` | New (mode shapes investigation) |
| `computational/outputs/section6_composite_anisotropy.{json,txt}` | New |
| `computational/outputs/section6_mode_shapes.{json,txt}` | New |

---

## 11. Consequential Changes Recorded (Future Stages)

- **Abstract:** May need qualification about sampled vs converged directional gaps
- **Section 7 (Discussion):** Should reference the sampling-sensitivity findings from Section 6
- **Conclusions:** Should not claim converged band gaps or physical optimisation from sampled data
- **Appendices:** Appendix on numerical checks should include sampling-sensitivity note

---

**Section 6 is complete and committed. Awaiting independent verification and author approval.**
