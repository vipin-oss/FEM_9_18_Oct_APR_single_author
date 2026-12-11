# Critical Numerical Issues — Stage 2 (Issues A–D)

**Source:** Independent reviewer's mandatory Stage 2 completion instructions.
**Basis:** Scripts S07/S08 (rc=0), S04/S06 (rc=0), and the Stage 2 key results.
**Status:** Recorded for investigation. No numerical results or manuscript sections (other than sec02) modified without author approval.

---

## Issue A — Directional separation and reciprocal-path sampling

### Observation
S08 reproduced Figure 6 from `figures/fig06_caseH_dispersion.pdf` and found that the directional separation $\Delta_{GX}$ depends on path sampling because $L(0,0)$ crosses a folded transverse branch exactly on $\Gamma$–$X$:

| Case | 41 samples | 81 samples | 5121 samples |
|---|---|---|---|
| Isotropic | +0.0406 | +0.0202 | +0.0001 |
| AR 10, $\theta=0^\circ$ | −0.0018 | −0.0231 | −0.0401 |
| AR 10, $\theta=45^\circ$ | +0.0043 | +0.0043 | 0.0000 |

The design-map maximum 0.0677 at $(0^\circ, \mathrm{AR}=7)$ is reproduced with the isotropic tracked set: 41 samples +0.0677, 81 samples +0.0186.

### Scientific question
Do the reported positive separations arise from unresolved crossings, finite sampling, tracked-mode definitions, or genuine spectral separation?

### Required investigation
1. Use the exact analytical homogeneous spectrum (eq:dispersion_T/L from Section 2) as a reliable reference.
2. Identify the exact definition of each gap metric ($\Delta_{GX}$, $\Delta_{\mathrm{path}}$, $\Delta_{\mathrm{complete}}$).
3. Investigate continuous extrema or crossing-aware adaptive sampling.
4. Determine whether crossings of $L(0,0)$ with folded transverse branches on $\Gamma$–$X$ invalidate the positive separations.

### Classification (pending verification)
- Sampling-dependent result: strongly suspected for the isotropic case (+0.0406 → +0.0001 as samples increase).
- Tracked-mode definition issue: Figure 6 plots tracked modes, not frequency-ordered bands 1–4 (Issue C).
- Confirmed defect: not yet established.
- No defect established: not yet established.

### Potential impact
Abstract, Introduction, design maps, results, discussion, conclusions may be affected if the maximum 0.0677 or non-monotonicity claims are sampling artifacts.

---

## Issue B — Figure 8 longitudinal branch identification

### Observation
S07 found that panel (a) of `figures/fig08_theta_sweep.pdf`:
- Legend reads "Transverse acoustic T(X)" / "Longitudinal acoustic L(X)".
- The red series is branch 3 at X with multiplicity (4.51587, 4.22855, 4.15996, 4.33833, 4.69277, 4.65460, 4.57119), NOT $L(X) = \sqrt{3}\,T(X) = 5.04168 \dots 4.62556$.
- The y-axis ends at 4.79 (panel (a) y-range 2.75–4.75), so $L(X)$ cannot be shown at $\theta=0^\circ$.
- The legend label "L(X)" is inconsistent with the plotted data (they coincide only at $\theta=75^\circ$).
- Panel (b) legend: "Branch 1 at M" / "Branch 3 at M" / "Symmetry axis $\theta=45^\circ$".
- $\theta=0^\circ$ markers of both M-point series lie under the legend box of panel (b).

### Scientific question
Is the appropriate correction relabelling, regenerating the figure, or revising the physical interpretation?

### Required investigation
1. Independently verify the plotted data, polarisation, and reciprocal-lattice branch identity from the PDF.
2. Determine what physical branch the red series actually represents.
3. Record all affected numerical values and manuscript claims.

### Classification (pending verification)
- Interpretation problem: strongly suspected (label "L(X)" does not match plotted branch).
- Relabelling needed: likely, but must establish scientific meaning first.
- Confirmed defect: not yet established.

### Potential impact
Section 6 (Figure 8 discussion), Table 5 values, and any claims about the longitudinal branch behavior are affected.

---

## Issue C — Tracked modes versus ordered bands

### Observation
S08 found that in each panel/case of Figure 6, the four curves are tracked modes, NOT frequency-ordered bands 1–4. At $X$, the frequency-ordered bands 1–4 are all $T(X)$. Table 8's "four lowest physical branches" does not describe Figure 6.

### Scientific question
Were the band-gap calculations performed using ordered bands, tracked branches, or a mixture?

### Required investigation
1. Inspect the available implementation or reproduce the relevant calculation independently.
2. Verify the distinction between the four tracked curves and the four lowest frequency-ordered bands.
3. Determine whether gap metrics use ordered bands or tracked modes.

### Classification (pending verification)
- Interpretation problem: confirmed that Figure 6 plots tracked modes.
- Unverified numerical claim: whether gap calculations used ordered or tracked bands.
- No defect established: not yet established.

### Potential impact
Table 5, Table 8, design maps, and gap-related conclusions may be affected.

---

## Issue D — Potential impact on scientific conclusions

### Claims to assess

| Claim | Potentially affected by | Classification |
|---|---|---|
| Directional reduced-zone separation | Issue A (sampling) | Sampling-dependent result suspected |
| Non-monotonic AR dependence | Issue A (sampling) | Sampling-dependent result suspected |
| Maximum separation 0.0677 at $(0^\circ, \mathrm{AR}=7)$ | Issues A, C | Unverified numerical claim |
| Orientation sensitivity | Issue B (branch identity) | Interpretation problem suspected |
| Longitudinal and transverse branches | Issue B | Interpretation problem suspected |
| Complete band-gap claims | Issues A, C | No complete gap found (stated); may need requalification |

### Required action
Classify each issue as: confirmed defect / sampling-dependent result / interpretation problem / unverified numerical claim / no defect established.

### Decision rule
If a central scientific claim is invalidated, report it clearly and request an author decision. Do not modify numerical results or other manuscript sections without author approval.

---

## Ledger status

| Issue | Status | Next step |
|---|---|---|
| A | Recorded | Investigate with exact analytical spectrum; crossing-aware sampling |
| B | Recorded | Verify branch identity from Figure 8 PDF; determine correction |
| C | Recorded | Inspect implementation; verify gap metric definition |
| D | Recorded | Classify impact on each claim after A–C resolved |

No changes applied to `sections/sec06_results.tex`, `sections/sec08_discussion.tex`, `sections/sec09_conclusions.tex`, tables, or figures.
