# Section 6 Changes

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Scope:** Minimum-change revision of `sections/sec06_results.tex` only, plus computational directory additions.

---

## Changes to sections/sec06_results.tex

### 1. Homogeneous isotropic baseline (line 6)

**Before:** "The reference Γ–X directional width is Δ_GX=0.041."
**After:** "The reference Γ–X directional width is Δ_GX=0.041 at the coarsest 41-point sampling; this value is sampling-dependent and decreases with refinement (the continuous-domain result is touching, see Section~\ref{sec:bloch})."

**Reason:** The 41-point value is sampling-dependent, not converged. Continuous-domain result is touching.

### 2. Case-H branches distorted by anisotropy

**Before:** Described branches as physical transverse/longitudinal without qualification.
**After:** "The plotted curves are frequency-ordered bands from the exact folded spectrum. Band identities (transverse vs longitudinal) can exchange at crossings, so the bands are not labeled as physical transverse/longitudinal branches."

**Reason:** Frequency-ordered eigenvalues are not physical mode branches. Band identities exchange at crossings.

### 3. Figure 6 caption

**Before:** "(b) Isotropic reference and diagonal anisotropy (AR=10, θ=45°), which opens a narrow Γ–X reduced-zone spectral separation but no complete gap."
**After:** Same caption (no change needed — already correctly states "spectral separation but no complete gap").

**Figure regenerated:** `figures/fig06_caseH_dispersion.pdf` with frequency-ordered bands.

### 4. Aspect-ratio and orientation effects (Figure 8)

**Before:** "lowers the transverse frequency at X from 2.915 to 2.672 and the longitudinal frequency from 5.050 to 4.628"
**After:** "lowers the fundamental transverse frequency at X from 2.9108 to 2.6706 and the fundamental longitudinal frequency from 5.0417 to 4.6256"

**Reason:** Corrected values from analytical formula. Previous values were rounded/incorrect.

**Added:** "These are the physical transverse and longitudinal modes, computed from the analytical formula; they are not frequency-ordered bands (band identities can exchange at crossings)."

**Figure regenerated:** `figures/fig08_theta_sweep.pdf` with physical transverse/longitudinal modes.

**Caption changed:** From "first four Case-H eigenfrequencies" to "fundamental transverse and longitudinal physical modes."

### 5. Aspect-ratio sweep (Figure 9)

**Added:** "The curves show the fundamental transverse and longitudinal physical modes; frequency-ordered bands can exchange identities at crossings."

**Figure regenerated:** `figures/fig09_ar_sweep.pdf`.

### 6. Directional spectral separation

**Added:** "All directional separations are sampled, exploratory quantities from finite wave-vector sampling; they are not fully converged and are not Bragg gaps. The continuous-domain investigation (Section~\ref{sec:bloch}) found 41 touching configurations and one overlapping configuration (AR=10, theta=0) among the 42 sampled designs."

**Reason:** Prevents misinterpretation of sampled directional separations as converged physical gaps.

### 7. Design-map interpretation

**Before:** "The largest Δ_GX among the 42 sampled designs is 0.0677 at (θ,AR)=(0°,7)..."
**After:** "The largest 41-point sampled Δ_GX among the 42 sampled designs is 0.0677 at (θ,AR)=(0°,7). This value is sampling-dependent: refinement to 81 points reduces it to 0.0186 and to 5121 points to 0.0003; the continuous-domain result is touching... Figure~\ref{fig:design_map} should be read as a sampling-resolution illustration, not as a converged physical gap or optimisation result."

**Added:** "The orientation sensitivity S_θ is largest at AR=10 (2.34 rad⁻¹), but this value arises primarily from sampling artefacts and should not be interpreted as a physical anisotropy measure."

**Reason:** Prevents presenting sampling artefacts as physical results.

### 8. Figure 11 caption

**Before:** "classified by Δ_GX≤0 (pass band) and Δ_GX>0 (directional spectral separation)"
**After:** "classified by the sign of Δ_GX (non-positive or positive directional separation)"

**Reason:** Remove unsupported "pass-band" terminology.

### 9. Heterogeneous Case C

**Major restructuring:** Two distinct result sets reported separately:

**Reconstructed FEM results (verified):** Bands 3-4 gap sequence 801.32, 793.71, 778.36, 766.69 rad/s for 4×4, 8×8, 16×16, 32×32. Not converged.

**Historical results (not reproduced):** Gap-width sequence 2.5732, 2.2504, 2.0722, 1.9736, 1.9179. Different dimensional scale and normalisation; not interchangeable.

**Added:** Explicit statement that the two sequences cannot be combined in a single convergence sequence.

**Figure caption:** Added "(reconstructed FEM)" to clarify provenance.

### 10. Group-velocity steering

**Before:** "The peak deviation rises from 0° at AR=1 to 1.4146° at AR=5 and 2.7846° at AR=10."
**After:** "The peak deviation rises from 0° at AR=1 to continuous maxima of approximately 1.4162° at AR=5 and 2.7940° at AR=10; the corresponding 5°-sampled maxima are 1.4146° and 2.7846° respectively."

**Figure 12 caption:** Updated to distinguish continuous vs sampled maxima.

**Before:** "The fitted peaks stay within 10⁻⁵ deg of 1.4146° and 2.7846°, respectively."
**After:** "The fitted peaks stay within 10⁻⁵ deg of the sampled values. This tolerance is for the interpolation and not the actual angular accuracy; the continuous maxima differ slightly from the sampled maxima."

---

## New Computational Files

| File | Purpose |
|------|---------|
| `computational/scripts/section6_figures.py` | Generate corrected Figures 6, 8, 9 |
| `computational/scripts/section6_composite_anisotropy.py` | Investigation A: inclusion anisotropy |
| `computational/scripts/section6_mode_shapes.py` | Investigation B: band-edge mode shapes |
| `computational/outputs/section6_composite_anisotropy.{json,txt}` | Anisotropy investigation results |
| `computational/outputs/section6_mode_shapes.{json,txt}` | Mode shapes verification results |

---

## Files NOT Modified

- Sections 1–5: locked per Stage 3/4 constraints
- Section 7, abstract, conclusions: not modified (future stages)
- Figures 7, 10, 12, 14: preserved (data correct, only captions/text qualified)
- Tables: tab05_gap_summary.tex, tab07_steering_sweep.tex preserved
