# Section 2 dependency map — Stage 2

**Scope:** `sections/sec02_continuum.tex` is the only file edited in Stage 2.
**Candidate commit:** `94a8a76` (branch `arena/7c507f8d-fem-9-18-oct-apr-single-author`).

## Labels in Section 2 (all retained; none renamed)

`sec:continuum` (l. 2), `eq:ellipse_def`, `eq:L0_mat`, `eq:volume_equivalent`, `eq:R_matrix`, `eq:L_rotation`, `eq:L_components` (`eq:L11`/`eq:L22`/`eq:L12`), `eq:eigenvalues_invariant`, `fig:ellipsoid_tensor`, `eq:strain_def`, `eq:strain_gradient_def`, `eq:strain_energy_W`, `eq:cauchy_stress`, `eq:double_stress`, `eq:kinetic_energy_T`, `eq:strong_form`, `eq:strong_form_general`, `eq:effective_stress`, `eq:action`, `eq:elastic_boundary_work`, `eq:elastic_boundary_work_term`, `eq:traction_def`, `eq:corner_force`, `eq:weak_form`, `eq:l_eff_projection`, `eq:plane_wave_ansatz`, `eq:acoustic_tensor`, `eq:multipliers`, `eq:plane_wave_eigenproblem`, `eq:dispersion_T`, `eq:dispersion_L`, `eq:ab_def`, `eq:phase_velocity`, `eq:phase_velocity_derivative`, `eq:a_prime`, `eq:group_velocity_polar`, `eq:group_velocity_components`, `eq:steering_angle`.

## Labels referenced outside Section 2 (unaffected — no update needed)

- `sections/sec01_intro.tex` l. 6 → `sec:continuum`.
- `sections/appB_energy_flux.tex` l. 11 → `eq:strain_energy_W`, `eq:kinetic_energy_T`.
- `sections/appB_energy_flux.tex` l. 31 → `eq:strong_form`.

New labels `eq:l_eff_projection`, `eq:corner_force`, `eq:weak_form`, `eq:strong_form_general`, `eq:phase_velocity`, `eq:phase_velocity_derivative` are referenced only inside Section 2 (`eq:l_eff_projection` references `app:asymptotics`, which exists).

## External inputs read by Section 2

- `figures/fig01_ellipsoid_tensor.pdf` — read-only input (Fig. `eq:fig:ellipsoid_tensor`).
- `tables/tab01_case_parameters.tex` — Case C parameters referenced from Section 6 and Appendix C, not from Section 2.
- `references_IJES.bib` — 71 entries, unmodified; three keys cited from Section 2 after the revision: `mindlineshel1968`, `GuptaKumawatYadavMaruyamaAlmohsen2027`, `RezkKumawatLotfyYadavGupta2027` (all present).

## Scripts that verify Section 2 content (rc=0)

- `review/stage02/scripts/s01_length_tensor.py` — length-tensor rotation, determinant, trace, `l_eff` projection.
- `review/stage02/scripts/s02_kinematics_constitutive.py` — elasticity tensor, positivity, energy/double-stress factors.
- `review/stage02/scripts/s03_variational_boundary.py` — boundary operators, corner forces, weak form, interface conditions.
- `review/stage02/scripts/s04_dispersion.py` — plane-wave dispersion at X-point.

## Downstream consumers of Section 2 (read-only for Stage 2)

- `sections/sec03_bloch.tex` — plane-wave dispersion from the strong form; `sec:continuum` not cited there.
- `sections/sec04_fem.tex` — element stiffness uses `L_kl` at sec04 l. 48 (`K^g = (1/10) sum_k sum_l L_kl (B^g_k)^T C B^g_l`); Bloch phase cancellation l. 82.
- `sections/sec06_results.tex` — X-point values at l. 21 (downstream discrepancy recorded in `S02_Downstream_Items.md`).
- `sections/appB_energy_flux.tex` — energy flux from `eq:strain_energy_W`, `eq:kinetic_energy_T`, `eq:strong_form`.
- `sections/sec01_intro.tex` — cites `sec:continuum` l. 6.

## Notation note

`li` (micro-inertia length) and `l_iso`/`l1`/`l2` (gradient lengths) are independent; Section 2 does not define per-phase lengths. `l_eff` is directional (`eq:l_eff_projection`) and is the length entering Appendix A's high-wavenumber limit `v_p,inf = c_T l_eff / (sqrt(10) li)`. Branch index is `α∈{T,L}`; scalar coefficients are `a = l_eff²/10` and `b = ℓ_i²`.

## Dependency summary

| Dependency | File | Section | Action required | Approval needed? |
|---|---|---|---|---|
| Introduction sentence | `sections/sec01_intro.tex` | ¶9 last sentence | Replace outdated closed-form statement | Yes |
| Appendix A factor 1/10 | `sections/appA_asymptotics.tex` | Throughout | Reword to "adopted constitutive normalisation" | Yes |
| Appendix A FEM attribution | `sections/appA_asymptotics.tex` | `k̄=200` | Clarify provenance | Yes |
| Appendix B homogeneous/heterogeneous | `sections/appB_energy_flux.tex` | Eq. references | Clarify distinction | Yes |
| Section 6 gap wording | `sections/sec06_results.tex` | Throughout | Review against Critical_Numerical_Issues | Yes |

No dependency change applied outside `sections/sec02_continuum.tex` and `review/stage02/`.