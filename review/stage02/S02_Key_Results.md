# Stage 2 key results — exact figures carried into the stage records

Source: review/stage02/outputs/s01…s08_*_output.txt (all scripts rc=0).

## Section 2 revision (targeted corrections C1–C7)

- `sections/sec02_continuum.tex`: 635 -> ~1,550 prose words; 139 -> ~300 lines; 3 new citation keys (`mindlineshel1968`, `GuptaKumawatYadavMaruyamaAlmohsen2027`, `RezkKumawatLotfyYadavGupta2027`).
- No label renamed; no cross-reference outside Section 2 affected.
- New subsection 2.4 "Homogeneous plane-wave dispersion and energy-flow direction" added with exact analytical dispersion relation, limits, cancellation, phase-velocity monotonicity, and group-velocity/steering derivation.
- C1: Sign error in eq:elastic_boundary_work corrected (negative sign before bulk integral; "two integrations by parts" wording). Independent regression test added.
- C2: Branch index b → α∈{T,L} in ω_α, c_α, v_{α,∞}. Mathematical content unchanged.
- C3: ρ>0 and ℓ_i≥0 explicitly stated. "Four useful physical limits" → "five limiting cases and symmetry relation".
- C4: 1/10 as adopted constitutive normalisation; Gupta/Rezk as background only; l_i²/5 and 1/10 distinct; L₀ = in-plane principal tensor, L(θ) = rotated representation.
- C5: Added v_p = c_α√((1+ak²)/(1+bk²)) and dv_p/dk formula; monotonicity conditions for k>0.
- C6: Steering/energy-flow wording clarified; FEM discretisation attribution removed; "not to a different constitutive law" removed; energy-velocity equivalence stated.
- C7: Redundant phrase removed; no general rewrite.

## Scripts S01–S03 (Section 2 verification)

- S01 (3.887 s): `L = R^T L0 R` with `L11 = l1^2 c^2 + l2^2 s^2`, `L22 = l1^2 s^2 + l2^2 c^2`, `L12 = (l2^2 - l1^2) c s`; `det L = l_iso^4`; `tr L = l_iso^2 (AR + 1/AR)`; `l_eff^2 = l1^2 cos^2(phi+theta) + l2^2 sin^2(phi+theta)`; second moments 1/6 (1D), 1/8 (2D ellipse), 1/10 (3D ellipsoid); energy coefficient 1/20 a separate constitutive choice.
- S02 (32 checks): plane-strain C eigenvalues {2(lambda+mu), 2 mu, mu}; sharp plane-strain positivity mu>0, lambda+mu>0; `W_g = (1/20) L_kl C_ijmn eta_ijl eta_mnk`; `tau = (1/10) L_kl sigma_ij,l`; micro-inertia mass carries no 1/10 and no L.
- S03 (20 checks, ~18 s): `R_i = n_j n_k tau_ijk`, `M_il = tau_ijk n_k P_jl`, corner forces `e_i = <<M_il t_l>>`, weak form Eq. `eq:weak_form`, interface conditions [[p_dyn]] = [[R]] = 0 with [[u]] = [[dn u]] = 0; paired-face Bloch work cancels; Appendix B flux integrated form.

## Scripts S04–S06 (dispersion / micro-inertia / folded spectrum)

- S04 (44 checks): exact `omega_bar_T = 1.164855389328913` (16×16 FEM error 4.64e-11). X-point (AR 5, k_bar = 1): T 2.91081 / 2.67057, L 5.04168 / 4.62556 at theta = 0 deg / 90 deg. Steering peaks are 5-deg-grid maxima (AR 5: 1.414628 deg at psi=45 deg vs continuous 1.416204 deg at 46.352 deg; AR 10: 2.784618 deg at psi=50 deg vs 2.794048 deg at 47.663 deg).
- S05 (24 checks): `li = 0` -> `v_p ~ c_T l_eff k / sqrt(10)`; `v_p(200*pi) = 0.3163179` (2.8491e-4 relative excess over 1/sqrt(10) ~= 0.3162278).
- S06 (24 checks, ~8 s): homogeneous cell — five lowest eigenvalues match sorted plane-wave `omega(k + G_n)` to 5.80e-7 (N=64); two-phase cell bands: k_bar=0.3 -> 0.74132300 / 4.84446548; 0.6 -> 1.37467970 / 4.60525633; 0.9 -> 1.73892690 / 4.41372956.

## Figure 8 (S07, rc=0, 10 checks, 3 findings)

Data reproduced by the Section 2 relation; max deviations 3.7e-6 (blue), 3.8e-5 (red), 7.8e-6 (green), 6.3e-6 (magenta); tolerance 1e-4.
- (1) theta = 0 deg markers of both M-point series lie under panel (b)'s legend box.
- (2) Panel (a) red series is branch 3 at X with multiplicity (4.51587, 4.22855, 4.15996, 4.33833, 4.69277, 4.65460, 4.57119), not L(X) = sqrt(3) T(X) = 5.04168 ... 4.62556; the y-axis ends at 4.79 so L(X) cannot be shown at theta = 0 deg, and the legend label "L(X)" is inconsistent with the plotted data (they coincide only at theta = 75 deg).
- (3) sec06 l. 21 quotes T(X) 2.915 -> 2.672 and L(X) 5.050 -> 4.628 vs exact 2.9108 -> 2.6706 and 5.0417 -> 4.6256.

Exact M-point values (branch 1 / branch 3 at theta = 0, 15, 30, 45 deg): 3.64616/3.64616, 3.49992/3.78677, 3.38886/3.88647, 3.34729/3.92233. Legend "T(X)" = branch 1.

## Figure 6 (S08, rc=0, 22 checks, 8 findings)

Frequencies at Gamma / X / M:
- Isotropic: 0 x2, 4.210 x2 / 2.712 x2, 4.457 x2 / 3.450 x4; L(0,0) at X = 4.697, at M = 5.975.
- AR 10, theta = 0 deg: 0 x2, 3.943 x2 / 3.142 x2, 4.838 x2 / 3.928 x4; L(0,0) at X = 5.441, at M = 6.803.
- AR 10, theta = 45 deg: 0 x2, 4.426 x2 / 2.913 x2, 4.490 x2 / 3.334 x2, 4.443 x2; L(0,0) at X = 5.046, at M = 5.775.

Delta_GX depends on path sampling (L(0,0) crosses a folded transverse branch on Gamma-X):
- Isotropic: +0.0406 -> +0.0202 (81 samples) -> +0.0001 (5121 samples), crossing at k = 0.6578*pi/L, omega = 3.336.
- AR 10, theta = 0 deg: −0.0018 -> −0.0231 -> −0.0401, crossing L(0,0)/T(−1,0) at 0.7321*pi/L, omega = 3.983.
- AR 10, theta = 45 deg: +0.0043 -> +0.0043 -> 0.0000, crossing at 0.7006*pi/L, omega = 3.656.
Design-map maximum 0.0677 at (0 deg, AR 7) reproduced with the isotropic tracked set: 41 samples +0.0677, 81 samples +0.0186.

Table 5 values from the plotted branches: Delta_GX/Delta_path = +0.0406/−0.3235 (isotropic), −0.0018/−0.2364 (AR 10, 0 deg), +0.0043/−0.2882 (AR 10, 45 deg); Delta_XM = 0 for isotropic and AR 10 theta = 0 deg.

In each panel/case the four curves are tracked modes, not frequency-ordered bands 1–4 (at X the frequency-ordered bands 1–4 are all T(X)); Table 8's "four lowest physical branches" does not describe Figure 6.

## Downstream items found by S07/S08 (recorded, not patched in Stage 2)

See `S02_Downstream_Items.md`.