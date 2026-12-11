# Section 3 Scientific Claim Correction Plan — Stage 3 (C11, A5)

**Basis:** Corrected exact folded spectrum (C1), 42-configuration investigation (C4-A1), crossing analysis (C3), analytical proof (C8), cutoff certification (C5-A2)

--


## 1. Claims requiring correction

| Claim | Location | Status | Correction needed |
|---|---|---|---|
| Design-map maximum $\Delta_{GX}=0.0677$ at (AR=7, $\theta=0^\circ$) | Section 6, Figure 10, Conclusions | **Sampling artifact** | Do NOT retain as converged physical directional gap. Continuous-domain gap = 0 (touching at L(0,0)/T(-1,0) crossing). Recharacterize as coarse-grid folding residual. |
| Non-monotonic AR dependence of $\Delta_{GX}$ | Section 6, Figure 10 | **Sampling artifact** | Does not survive continuous-domain evaluation; all continuous gaps are zero-width touching |
| Figure 6 curves = frequency-ordered bands 1–4 | Figure 6, Section 6 | **Incorrect** | Curves are tracked physical modes, not ordered bands. Bands 1–4 at X are all transverse. |
| Figure 8 red series = L(X) | Figure 8 panel (a) | **Pending verification** | Must verify whether Figure 8 plots a frequency-ordered branch or a consistently tracked physical mode before assigning corrected identity. Currently identified as folded transverse mode (branch 3), not L(X). |
| Section 6 X-point values T(X)=2.915→2.672, L(X)=5.050→4.628 | Section 6 | **Minor discrepancy** | Exact: T 2.91081→2.67057, L 5.04168→4.62556 (0.14–0.17% deviation) |
| "No complete band gap" in homogeneous Case H | Section 6, Conclusions | **Confirmed** | Supported by analytical proof (C8) and continuous-domain evaluation (Delta_continuous = 0) |
| $\Delta_{GX}>0$ for isotropic Case H | Table 5 | **Sampling artifact** | +0.0406 at 41 pts → +0.0001 at 5121 pts → 0 continuous |
| Orientation sensitivity $S_\theta$ | Table 5, Section 6 | **Ill-conditioned** | Denominator max $\Delta \le 0$ for most configurations; ill-conditioned as denominator → 0; sampling-induced sensitivity not physical enhancement |

## 2. Claim-by-claim correction plan

### Abstract
- Remove or qualify the claim of directional gap enhancement; state that observed separations are reduced-zone folding residuals, not physical band gaps
- State that continuous-domain gap between bands 2–3 on Gamma–X is zero-width touching

### Introduction
- No change needed (Introduction does not make gap-width claims)

### Section 6 (Results)
- Replace "directional spectral separation" with "sampled reduced-zone separation"
- Distinguish genuine folded-spectrum overlap (negative signed gap, physically meaningful) from sampling-induced positive separation (artifact near unresolved crossing)
- Add note that $\Delta_{GX}$ values are sampling-dependent near L(0,0)/folded-T crossings
- Update X-point values to match exact relation
- Clarify Figure 6 plots tracked modes, not ordered bands

### Discussion
- Reframe: directional dispersion and steering are the main physical results; gap-like separations are folding artifacts
- Remove claim of non-monotonic AR dependence as a physical effect
- Distinguish sampled vs continuous maximum steering angles

### Conclusions
- Remove "largest sampled value is $\Delta_{GX}=0.0677$" as a principal result
- Replace with: "No complete band gap is found in homogeneous Case H; directional separations are reduced-zone folding effects; continuous-domain gap is zero-width touching"
- Emphasize: energy-flow steering, micro-inertia high-wavenumber cap (isotropic reference only), analytical folded-spectrum verification

### Tables and Figures
- Table 5: Add footnote that $\Delta_{GX}$ is sampling-dependent; continuous-domain value = 0
- Figure 6: Caption should say "tracked physical modes" not "bands"
- Figure 8: Verify branch identity (ordered vs tracked) before correcting legend; do not label red series as "L(X)"
- Figure 10: Caption should say "sampled design response" not "design response"

## 3. Recommended replacement emphasis

Based on verified results:
1. **Directional dispersion** — anisotropic phase velocity from rotated length tensor (verified analytically)
2. **Energy-flow steering** — group velocity deviation; distinguish sampled vs continuous maximum steering angles
3. **Micro-inertia high-wavenumber cap** — finite transverse phase-speed limit $\bar{v}_{T,\infty}=1/\sqrt{10}\approx0.3162$, restricted to the isotropic reference configuration (AR=1)
4. **Analytical folded spectrum** — exact homogeneous spectrum with reciprocal-lattice folding (verified)
5. **No complete gap in homogeneous Case H** — analytical proof (C8); continuous-domain bands 2–3 touch at L(0,0)/T(-1,0) crossing

## 4. What NOT to claim

- Do not claim novelty for the sampling-finding without literature support
- Do not claim 0.0677 as a converged directional gap
- Do not claim non-monotonic AR dependence as a physical effect
- Do not describe all signed reduced-zone overlaps as numerical artifacts; distinguish genuine folded-spectrum overlap from sampling-induced positive separation
- Do not extend the 0.3162 high-wavenumber cap beyond the isotropic reference configuration
- Do not generalise the no-complete-gap result to heterogeneous Case C
- Do not assign Figure 8 red-series identity without verifying ordered-vs-tracked branch distinction

## 5. Approval required

All downstream corrections (Sections 6–9, Abstract, Conclusions, tables, figures) require explicit author approval before application.

--


**STAGE 3 — CLAIM CORRECTION PLAN UPDATED (A5).**