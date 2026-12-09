# Stage 2 downstream items — outside Section 2, recorded not patched

The following findings from S07/S08 lie outside Section 2 and are deliberately not patched in this stage, per the agreed scope (Stage 2 touches `sections/sec02_continuum.tex` only). They are recorded here for a later stage or for a user request.

1. **`sections/sec06_results.tex` l. 21 — X-point values.** Quotes T(X) 2.915 → 2.672 and L(X) 5.050 → 4.628 for AR = 5 rotating 0°→90° (Figure 8). Exact values from S04/S07: T 2.9108 → 2.6706, L 5.0417 → 4.6256. Difference ≈ 0.004–0.002 in normalised frequency.

2. **Figure 8 (`figures/fig08_theta_sweep.pdf`, S07).**
   - Panel (a) legend: "Transverse acoustic T(X)" / "Longitudinal acoustic L(X)". Panel (b): "Branch 1 at M" / "Branch 3 at M" / "Symmetry axis θ = 45°".
   - The red series of panel (a) is branch 3 at X, not L(X); L(X) cannot be shown at θ = 0° because the y-axis ends at 4.79 (panel (a) y-range 2.75–4.75; panel (b) 3.4–3.9).
   - θ = 0° markers of both M-point series lie under the legend box of panel (b).

3. **Table 5 (`tables/tab05_gap_summary.tex`) — Δ_GX sampling residual.** Δ_GX depends on path sampling because L(0,0) crosses a folded transverse branch exactly on Γ–X (S08): isotropic +0.0406 → +0.0202 (81 samples) → +0.0001 (5121); AR 10 θ = 0° −0.0018 → −0.0231 → −0.0401; AR 10 θ = 45° +0.0043 → +0.0043 → 0.0000. Table 5's single-column Δ_GX values are therefore sampling-dependent.

4. **Table 8 (`tables/tab08_full_parameter_summary.tex`) — "four lowest physical branches".** Figure 6 plots tracked modes, not frequency-ordered bands 1–4; at X the frequency-ordered bands 1–4 are all T(X). The Figure 6 caption should name the tracked set {T(0,0), L(0,0) crossing a folded T branch, T(−1,0), T(0,1)}.

None of these four items changes Section 2; patching them is deferred to a later stage unless the user requests otherwise.
