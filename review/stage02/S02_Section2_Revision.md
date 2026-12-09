# Stage 2 record — Section 2 revision

**File changed:** `sections/sec02_continuum.tex` only.
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`, from `main` at `eed5c8a`; working tree at `ba08d1e` plus this edit.
**Status:** edit complete; Stage 1 (`sections/sec01_intro.tex`) locked and pushed.

## Size

| Measure | Before | After |
|---|---|---|
| Prose words (review/tools/wordcount.py) | 635 | 1492 |
| Lines | 139 | ~250 |
| Citation keys | 0 | 3 |
| New equation labels | — | `eq:l_eff_projection`, `eq:corner_force`, `eq:weak_form`, `eq:strong_form_general`, `eq:effective_stress`, `eq:action`, `eq:strong_form_general`, `eq:elastic_boundary_work_term`, `eq:plane_wave_ansatz`, `eq:acoustic_tensor`, `eq:multipliers`, `eq:plane_wave_eigenproblem`, `eq:dispersion_T`, `eq:dispersion_L`, `eq:ab_def`, `eq:a_prime`, `eq:group_velocity_polar`, `eq:group_velocity_components`, `eq:steering_angle` |

No existing label is renamed or removed, so nothing outside Section 2 needs a cross-reference update.

## Edits applied

1. **l. 5 — missing space:** `$l$.For` → `$l$. For`.

2. **l. 25 — 1/10 factor:** the sentence "the scalar-length form used ... at l1=l2" is replaced. The 1/10 is the ellipsoid second-moment factor: for a uniformly filled 3-D ellipsoid, <(xi')^2> = li^2/5 along a principal axis and the Taylor factor 1/2 of a second-order average gives 1/10. It multiplies L in the double stress (Eq. `eq:double_stress`), so the gradient part of Eq. `eq:strain_energy_W` carries 1/20; the same convention is used with an ellipsoidal length tensor in Gupta et al. 2027 and Rezk et al. 2027. The plane-strain reduction keeps this 3-D factor, with L the in-plane block of Eq. `eq:L0_mat`. The constitutive law and the element stiffness use the full tensor L(theta) at every aspect ratio; the scalar-length form is its special case l1=l2.

3. **After Eq. `eq:eigenvalues_invariant` — new Eq. `eq:l_eff_projection`:** directional projection of L(theta) on a unit wave direction k-hat = (cos phi, sin phi):

   l_eff^2(phi,theta) = k-hat.L(theta).k-hat = l_1^2 cos^2(phi+theta) + l_2^2 sin^2(phi+theta)

   equals l_1^2 along the major axis and l_2^2 along the minor axis; the directional length used in Appendix A.

4. **Mindlin Form-II law:** added `\cite{mindlineshel1968}` attribution (key present in `references_IJES.bib`; bibliography otherwise untouched).

5. **Stability sentence:** `3*lambda+2*mu>0` → `lambda+mu>0`, stated as the plane-strain restriction implied by the 3-D condition; sharp plane-strain positivity is mu>0, lambda+mu>0 (script S02, 32 checks, rc=0).

6. **After Eq. `eq:strong_form` — new Eq. `eq:strong_form_general`:** variable-rho / variable-li balance

   sigma_ij,j - tau_ijk,jk = rho u_ddot_i - (rho li^2 u_ddot_i,j)_,j

   for the two-phase Case C cell; reduces to Eq. `eq:strong_form` for constant rho and li.

7. **Boundary operators:** Eq. `eq:traction_def` now defines M_il = tau_ijk n_k P_jl (P tangential projector) and p_el_i = (sigma_ij - tau_ijk,k) n_j - divS_l M_il; new Eq. `eq:corner_force` gives the corner line force e_i = <<M_il t_l>>; new Eq. `eq:weak_form` collects bulk and boundary terms into the principle of virtual work; interface conditions stated as [[u]] = [[dn u]] = [[p_dyn]] = [[R]] = 0 with [[f]] = f^(1) - f^(2) for a common normal. All match script S03 (20 checks, rc=0).

## Cross-references outside Section 2 (unchanged, unaffected)

- `sections/sec01_intro.tex` l. 6 → `sec:continuum`.
- `sections/appB_energy_flux.tex` ll. 11, 31 → `eq:strain_energy_W`, `eq:kinetic_energy_T`, `eq:strong_form`.

## Consistency with already-verified Stage 2 scripts

- S01 (`review/stage02/scripts/s01_length_tensor.py`, rc=0): `L = R^T L0 R` components, `det L = l_iso^4`, `tr L = l_iso^2(AR + 1/AR)`, `l_eff^2 = l_1^2 cos^2(phi+theta) + l_2^2 sin^2(phi+theta)` — matches new Eq. `eq:l_eff_projection` and Eq. `eq:volume_equivalent`.
- S02 (`.../s02_kinematics_constitutive.py`, rc=0, 32 checks): plane-strain C eigenvalues {2(mu+lambda), 2 mu, mu}; positivity mu>0, lambda+mu>0; `W_g = (1/20) L_kl C_ijmn eta_ijl eta_mnk`; `tau = (1/10) L_kl sigma_ij,l` — matches rewritten stability sentence and Eq. `eq:double_stress`.
- S03 (`.../s03_variational_boundary.py`, rc=0, 20 checks): `R_i = n_j n_k tau_ijk`, `M_il = tau_ijk n_k P_jl`, `p_el_i = (sigma_ij - tau_ijk,k) n_j - divS_l M_il`, corner forces `e_i = <<M_il t_l>>`, weak form Eq. `eq:weak_form`, interface conditions [[p_dyn]] = [[R]] = 0 with [[u]] = [[dn u]] = 0 from the H^2-conforming space — all match the rewritten boundary-operator subsection.
- `sections/appA_asymptotics.tex` (unmodified): `l_eff^2 = k-hat.L.k-hat` with the 1/10 factor from the 3-D ellipsoid second moment — consistent with new Eq. `eq:l_eff_projection`; no change needed.

## Decisions

- No `\cite` beyond the three added; `references_IJES.bib` (71 entries) is not modified.
- Candidate literature keys `mindlin1964`, `MindlinTiersten1962`, `Mindlin1965` remain uncited in Section 2; the Section 1 literature discussion already carries them.
- Downstream items found by S07/S08 (Section 6 X-point values, Figure 8 legend/y-range, Table 5 Delta_GX sampling residual, Table 8 "four lowest physical branches") are recorded in `S02_Downstream_Items.md`, not patched here, unless the user asks.
