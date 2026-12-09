# Section 2 dependency map — Stage 2

**Scope:** `sections/sec02_continuum.tex` is the only file edited in Stage 2.

## Labels in Section 2 (all retained; none renamed)

`sec:continuum` (l. 2), `eq:ellipse_def` (8), `eq:L0_mat` (13), `eq:volume_equivalent` (23), `eq:R_matrix` (31), `eq:L_rotation` (40), `eq:L_components` (44; `eq:L11`/`eq:L22`/`eq:L12` 46–48), `eq:eigenvalues_invariant` (54), `fig:ellipsoid_tensor` (62), `eq:strain_def` (69), `eq:strain_gradient_def` (74), `eq:strain_energy_W` (82), `eq:cauchy_stress` (87), `eq:double_stress` (95), `eq:kinetic_energy_T` (103), `eq:strong_form` (108), `eq:strong_form_general` (new), `eq:elastic_boundary_work` (129), `eq:traction_def` (137), `eq:l_eff_projection` (new), `eq:corner_force` (new), `eq:weak_form` (new).

## Labels referenced outside Section 2 (unaffected — no update needed)

- `sections/sec01_intro.tex` l. 6 → `sec:continuum`.
- `sections/appB_energy_flux.tex` l. 11 → `eq:strain_energy_W`, `eq:kinetic_energy_T`.
- `sections/appB_energy_flux.tex` l. 31 → `eq:strong_form`.

New labels `eq:l_eff_projection`, `eq:corner_force`, `eq:weak_form`, `eq:strong_form_general` are referenced only inside Section 2 (`eq:l_eff_projection` references `app:asymptotics`, which exists).

## External inputs read by Section 2

- `figures/fig01_ellipsoid_tensor.pdf` — read-only input (Fig. `eq:fig:ellipsoid_tensor`).
- `tables/tab01_case_parameters.tex` — Case C parameters referenced from Section 6 and Appendix C, not from Section 2.
- `references_IJES.bib` — 71 entries, unmodified; three keys cited from Section 2 after the revision: `mindlineshel1968`, `GuptaKumawatYadavMaruyamaAlmohsen2027`, `RezkKumawatLotfyYadavGupta2027` (all present).

## Scripts that verify Section 2 content (rc=0)

- `review/stage02/scripts/s01_length_tensor.py` — length-tensor rotation, determinant, trace, `l_eff` projection.
- `review/stage02/scripts/s02_kinematics_constitutive.py` — elasticity tensor, positivity, energy/double-stress factors.
- `review/stage02/scripts/s03_variational_boundary.py` — boundary operators, corner forces, weak form, interface conditions.

## Downstream consumers of Section 2 (read-only for Stage 2)

- `sections/sec03_bloch.tex` — plane-wave dispersion from the strong form; `sec:continuum` not cited there.
- `sections/sec04_fem.tex` — element stiffness uses `L_kl` at sec04 l. 48 (`K^g = (1/10) sum_k sum_l L_kl (B^g_k)^T C B^g_l`); Bloch phase cancellation l. 82.
- `sections/sec06_results.tex` — X-point values at l. 21 (downstream discrepancy recorded in `S02_Downstream_Items.md`).
- `sections/appB_energy_flux.tex` — energy flux from `eq:strain_energy_W`, `eq:kinetic_energy_T`, `eq:strong_form`.
- `sections/sec01_intro.tex` — cites `sec:continuum` l. 6.

## Notation note

`li` (micro-inertia length) and `l_iso`/`l1`/`l2` (gradient lengths) are independent; Section 2 does not define per-phase lengths. `l_eff` is directional (`eq:l_eff_projection`) and is the length entering Appendix A's high-wavenumber limit `v_p,inf = c_T l_eff / (sqrt(10) li)`.
