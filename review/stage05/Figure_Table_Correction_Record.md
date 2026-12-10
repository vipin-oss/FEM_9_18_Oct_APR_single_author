# Figure and Table Correction Record

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Scope:** Section 6 figures and tables only

---

## Figure Corrections

### Figure 6: Case-H Dispersion Branches

| Item | Before | After |
|------|--------|-------|
| File | `figures/fig06_caseH_dispersion.pdf` (original) | `figures/fig06_caseH_dispersion.pdf` (regenerated) |
| Branch labeling | Implied transverse/longitudinal physical branches | Frequency-ordered bands, identities exchange at crossings |
| Text | "The two acoustic branches..." | "The plotted curves are frequency-ordered bands..." |
| Caption | Unchanged in substance | Unchanged (already states "no complete gap") |

**Regenerated:** Yes, using exact analytical folded spectrum (nmax=4).

### Figure 8: Orientation Sweep

| Item | Before | After |
|------|--------|-------|
| File | `figures/fig08_theta_sweep.pdf` (original) | `figures/fig08_theta_sweep.pdf` (regenerated) |
| Y-axis content | First four ordered eigenfrequencies | Fundamental transverse and longitudinal physical modes |
| Longitudinal branch | Misidentified (3rd ordered band, actually transverse) | Correct physical L(0,0) mode |
| Values | Transverse 2.915→2.672, Longitudinal 5.050→4.628 | Transverse 2.9108→2.6706, Longitudinal 5.0417→4.6256 |
| Caption | "first four Case-H eigenfrequencies" | "fundamental transverse and longitudinal physical modes" |

**Regenerated:** Yes, using analytical formula for physical modes.

**Verified values (AR=5, X point):**
- theta=0°: T=2.91081, L=5.04168 ✓ matches author-specified values
- theta=90°: T=2.67057, L=4.62556 ✓ matches author-specified values

### Figure 9: Aspect Ratio Sweep

| Item | Before | After |
|------|--------|-------|
| File | `figures/fig09_ar_sweep.pdf` (original) | `figures/fig09_ar_sweep.pdf` (regenerated) |
| Branch identification | Ordered bands (may mix T/L) | Fundamental transverse and longitudinal physical modes |
| Text addition | None | "frequency-ordered bands can exchange identities at crossings" |

**Regenerated:** Yes, using analytical formula for physical modes.

### Figure 10: Design Map

| Item | Before | After |
|------|--------|-------|
| File | `figures/fig10_design_map_3d.pdf` (preserved) | `figures/fig10_design_map_3d.pdf` (preserved) |
| Interpretation | Largest sampled value presented as result | Explicitly identified as sampling-resolution illustration |
| Text | "The largest Δ_GX among the 42 sampled designs..." | "The largest 41-point sampled Δ_GX... should be read as a sampling-resolution illustration..." |

**Regenerated:** No — preserved as original, with qualification in text.

### Figure 11: Polar Map

| Item | Before | After |
|------|--------|-------|
| File | `figures/fig11_polar_map_regimes.pdf` (preserved) | `figures/fig11_polar_map_regimes.pdf` (preserved) |
| Caption | "...classified by Δ_GX≤0 (pass band) and Δ_GX>0..." | "...classified by the sign of Δ_GX (non-positive or positive directional separation)" |
| Terminology | "pass band" (unsupported) | Removed |

**Regenerated:** No — preserved as original, caption corrected in text.

### Figure 12: Group-Velocity Steering

| Item | Before | After |
|------|--------|-------|
| File | `figures/fig12_ifc_wave_steering.pdf` (preserved) | `figures/fig12_ifc_wave_steering.pdf` (preserved) |
| Peak values | 1.4146° (AR=5), 2.7846° (AR=10) | Continuous: 1.4162°, 2.7940°; Sampled: 1.4146°, 2.7846° |
| Caption | Peak values without qualification | Continuous vs sampled distinguished |

**Regenerated:** No — preserved as original, caption corrected in text.

### Figure 14: Steering Sweep

| Item | Before | After |
|------|--------|-------|
| File | `figures/fig14_s7_steering_sweep.pdf` (preserved) | `figures/fig14_s7_steering_sweep.pdf` (preserved) |
| Text | Interpolation tolerance = physical accuracy | Interpolation tolerance ≠ physical angular accuracy |

**Regenerated:** No — preserved as original, text corrected.

---

## Table Corrections

### Table 5: Directional and Complete-Gap Measures (tab05_gap_summary.tex)

**Status:** Preserved unchanged. Values are representative measures; text now qualifies them as sampled, exploratory, not converged.

### Table 7: Steering Sweep (tab07_steering_sweep.tex)

**Status:** Preserved unchanged. Values are sampled maxima; text now distinguishes from continuous maxima.

---

## Figures NOT Corrected (Data Verified Correct)

| Figure | Reason |
|--------|--------|
| fig07_caseC_dispersion.pdf | Case C dispersion data correct; caption updated to "(reconstructed FEM)" |
| fig13_energy_microinertia.pdf | Not referenced in corrected text |

---

## New Figures (Additional Investigations)

None — investigation results are reported numerically (JSON/txt outputs), not as new figures, per the "at most two figures" limit. The corrected Figures 6, 8, 9 serve as the figure updates for Section 6.
