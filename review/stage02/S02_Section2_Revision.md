# Stage 2 record — Section 2 revision

File changed: `sections/sec02_continuum.tex` only.
Branch: `arena/7c507f8d-fem-9-18-oct-apr-single-author`, from `main` at `eed5c8a`; working tree at `ba8a681`.
Status: Targeted corrections C1–C7 complete; 10-PDF review build passes.

## Size

| Measure | Before | After |
|---|---|---|
| Prose words (review/tools/wordcount.py) | 635 | ~1,550 |
| Lines | 139 | ~300 |
| Citation keys | 0 | 3 |
| New equation labels | — | `eq:l_eff_projection`, `eq:corner_force`, `eq:weak_form`, `eq:strong_form_general`, `eq:effective_stress`, `eq:action`, `eq:strong_form_general`, `eq:elastic_boundary_work_term`, `eq:plane_wave_ansatz`, `eq:acoustic_tensor`, `eq:multipliers`, `eq:plane_wave_eigenproblem`, `eq:dispersion_T`, `eq:dispersion_L`, `eq:ab_def`, `eq:phase_velocity`, `eq:phase_velocity_derivative`, `eq:a_prime`, `eq:group_velocity_polar`, `eq:group_velocity_components`, `eq:steering_angle` |

No existing label is renamed or removed, so nothing outside Section 2 needs a cross-reference update.

## Targeted corrections applied (C1–C7)

C1 — Sign error in `eq:elastic_boundary_work`: Negative sign inserted before bulk integral in first variation of strain energy. Wording corrected from "after one integration by parts" to "after two integrations by parts". Independent regression test added. Boundary contribution, governing equations and weak formulation unchanged.

C2 — Notation collision: Branch index `b` → $\alpha\in\{T,L\}$ in $\omega_\alpha$, $c_\alpha$, $v_{\alpha,\infty}$. Scalar coefficients $a$ and $b$ retained. Applied to phase velocity, high-wavenumber limit, group-velocity equations.

C3 — Admissibility conditions: $\rho>0$ and $\ell_{\mathrm{i}}\ge0$ explicitly stated. Positive definiteness clarified; rigid-body modes acknowledged. "Four useful physical limits" → "the following limiting cases and symmetry relation" (five entries).

C4 — Constitutive normalisation (P2): Ellipsoidal models considered in Gupta 2027 and Rezk 2027; geometric second moment $\langle(x_i')^2\rangle=l_i^2/5$ distinguished from adopted constitutive normalisation $1/10$; plane-strain uses $\mathbf{L}_0$ and rotated $\mathbf{L}(\theta)$ (Eq.~\eqref{eq:L_rotation}); full tensor retained at every aspect ratio; scalar-length form at $l_1=l_2$. Both citations preserved; no claim that cited papers use exactly 1/10.

C5 — Phase-velocity monotonicity: Added $v_p = c_\alpha\sqrt{(1+ak^2)/(1+bk^2)}$ (eq:phase_velocity) and derivative (eq:phase_velocity_derivative). For $k>0$: $a>b$ increasing, $a=b$ constant, $a<b$ decreasing. Limiting cases checked.

C6 — Steering and energy-flow interpretation: Group-velocity/steering formulas preserved. Signed steering angle defined consistently. Energy-velocity/group-velocity equivalence stated for lossless homogeneous plane-wave problem (Appendix B reference). Residuals attributed to angular sampling (5° grid); unexplained residual distinguished from sampling effect. "Not to a different constitutive law" removed; FEM discretisation attribution removed.

C7 — Final concise academic editing: Redundant phrase removed. No general rewrite; no additional equations beyond C5.

## Edits applied (detailed)

1. l. 5 — missing space: `$l$.For` → `$l$. For`.
2. l. 25 — 1/10 factor: Rewritten per C4 — distinct quantities, no averaging derivation claim, L0 vs L(θ) clarification.
3. After Eq. `eq:eigenvalues_invariant` — new Eq. `eq:l_eff_projection`: directional projection of L(θ) on unit wave direction.
4. Mindlin Form-II law: added `\\cite{mindlineshel1968}` attribution.
5. Stability sentence: `3*lambda+2*mu>0` → `lambda+mu>0`, plane-strain restriction.
6. After Eq. `eq:strong_form` — new Eq. `eq:strong_form_general`: variable-rho/variable-li balance for Case C two-phase cell.
7. Boundary operators: Eq. `eq:traction_def` defines M_il and p_el_i; new Eq. `eq:corner_force`; new Eq. `eq:weak_form`; interface conditions stated.
8. C1 sign correction: `eq:elastic_boundary_work` bulk term sign corrected; "two integrations by parts" wording.
9. C2 notation collision: `b` branch index → $\alpha\in\{T,L\}$ throughout dispersion/cancellation/group-velocity discussion.
10. C3 admissibility: $\rho>0$ added; "four limits" → "five limiting cases and symmetry relation".
11. C4 literature attribution: 1/10 paragraph rewritten; L0/L(θ) clarified.
12. C5 phase-velocity monotonicity: New eq:phase_velocity and eq:phase_velocity_derivative; monotonicity conditions; limiting cases.
13. C6 steering/energy-flow: Residual attribution clarified; FEM discretisation attribution removed; "not to a different constitutive law" removed; energy-velocity equivalence added.
14. C7 editing: Redundant phrase "not points constrained to lie on the principal directions" removed.

## Cross-references outside Section 2 (unchanged, unaffected)

- `sections/sec01_intro.tex` l. 6 → `sec:continuum`.
- `sections/appB_energy_flux.tex` ll. 11, 31 → `eq:strain_energy_W`, `eq:kinetic_energy_T`, `eq:strong_form`.

## Consistency with already-verified Stage 2 scripts

- S01 (`review/stage02/scripts/s01_length_tensor.py`, rc=0): matches eq:l_eff_projection and eq:volume_equivalent.
- S02 (`.../s02_kinematics_constitutive.py`, rc=0, 32 checks): matches rewritten stability sentence and eq:double_stress.
- S03 (`.../s03_variational_boundary.py`, rc=0, 20 checks): matches boundary-operator subsection.
- S04 (`.../s04_dispersion.py`, rc=0, 44 checks): matches eq:dispersion_T/L.

## Decisions

- No `\\cite` beyond the three added; `references_IJES.bib` (71 entries) is not modified.
- Downstream items (S07/S08 findings: sec06 l.21, Figure 8, Table 5, Table 8) recorded in `S02_Downstream_Items.md`, not patched.
- Critical Numerical Issues (Issue A–D) preserved in `Critical_Numerical_Issues.md`; not marked resolved.
- Introduction consistency correction already applied (commit `8b9d78c57391479126d4c2a2eca6a5c4fe70cd00`); not modified again.
- Appendix A/B/Section 6 corrections NOT applied (awaiting author approval).

P1–P4 micro-patches applied: P1 appendix reference `app:asymptotics`→`app:energy_flux`; P2 concise normalisation wording distinguishing geometric second moment from adopted $1/10$; P3 sign-regression test script `review/stage02/sign_regression_test.py` (A=B=-2/875 exact, wrong sign rejected); P4 precision corrections (positive gradient stiffness qualification, angular sampling wording, restricted Form-II clarification).

STAGE 2 — FINAL MICRO-PATCH COMPLETE. AWAITING INDEPENDENT APPROVAL.