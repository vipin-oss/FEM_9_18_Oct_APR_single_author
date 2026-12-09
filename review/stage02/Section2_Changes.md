# Section 2 Changes — Stage 2 (ba08d1e → 94a8a76)

**File:** `sections/sec02_continuum.tex`
**Baseline:** commit `ba08d1e` (approved Stage 1 endpoint, `main` = `eed5c8a`)
**Candidate:** working tree at commit `94a8a76`
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`

---

## Summary of changes

| Aspect | Before (ba08d1e) | After (94a8a76) |
|---|---|---|
| Prose words | 635 | ~1,550 |
| Lines | 139 | ~300 |
| Equation labels | 20 | 27 (5 existing retained, 5 existing clarified, 17 new incl. 2 from C5) |
| Citation keys | 0 | 3 (`mindlineshel1968`, `GuptaKumawatYadavMaruyamaAlmohsen2027`, `RezkKumawatLotfyYadavGupta2027`) |
| Labels renamed/removed | — | None |

---

## Targeted corrections applied (C1–C7)

### C1 — Sign error in `eq:elastic_boundary_work`
The bulk contribution to the first variation of strain energy had the wrong sign. Starting from
$\delta W_{total} = \int_\Omega[\sigma_{ij}\delta u_{i,j} + \tau_{ijk}\delta u_{i,jk}]\,d\Omega$,
integration by parts (one for classical stress, two for double-stress) gives
$-\int_\Omega(\sigma_{ij,j} - \tau_{ijk,jk})\delta u_i\,d\Omega + \text{boundary}$.
The missing negative sign before the bulk integral was inserted. Wording corrected from "after one integration by parts" to "after two integrations by parts". Boundary contribution, governing equations and weak formulation unchanged. Independent regression test added (test displacement $u_i=x_1x_2$, variation $\delta u_i=x_1$ on $\Omega=[0,1]^2$).

### C2 — Notation collision
Branch index `b` in $\omega_b$ colliding with scalar inertia coefficient $b=\ell_{\mathrm{i}}^2$ resolved by changing branch index to $\alpha\in\{T,L\}$. Applied consistently to $\omega_\alpha$, $c_\alpha$, $v_{\alpha,\infty}$ in phase-velocity, high-wavenumber-limit and group-velocity equations. Mathematical content unchanged.

### C3 — Admissibility conditions
Explicitly stated $\rho>0$ and $\ell_{\mathrm{i}}\ge0$. Positive definiteness of the strain-energy quadratic form clarified; rigid-body modes acknowledged. "Four useful physical limits" corrected to "the following limiting cases and symmetry relation" (five entries: classical elasticity, isotropic gradient elasticity, gradient without micro-inertia, micro-inertia without gradient stiffness, quarter-turn covariance).

### C4 — Constitutive normalisation and literature attribution
The manuscript does NOT assert that Gupta et al. or Rezk et al. use exactly the 1/10 coefficient (primary-source equations not inspected). References retained as background to ellipsoidal characteristic-length models. States the model adopts 1/10 as the constitutive normalisation. States the normalised geometric second moment of a uniformly filled 3D ellipsoid is $l_i^2/5$; the two quantities are distinct and not equated. No complete averaging derivation claimed. Numerical coefficient unchanged. Clarified $\mathbf{L}_0$ is the in-plane principal tensor and $\mathbf{L}(\theta)$ is its rotated representation; removed incorrect description of rotated tensor as "the in-plane block of Eq. eq:L0_mat". Removed defensive reviewer-response-style wording.

### C5 — Phase-velocity monotonicity
Added $v_p = c_\alpha\sqrt{(1+ak^2)/(1+bk^2)}$ (eq:phase_velocity) and
$\frac{dv_p}{dk} = c_\alpha k(a-b)/[\sqrt{1+ak^2}(1+bk^2)^{3/2}]$ (eq:phase_velocity_derivative).
For $k>0$: $a>b$ increasing, $a=b$ constant, $a<b$ decreasing. Zero-gradient-stiffness and zero-micro-inertia limiting cases checked. Large-$k$ $v_p\propto k$ qualified by requiring positive directional gradient stiffness $a>0$.

### C6 — Steering and energy-flow interpretation
Group-velocity and steering formulas preserved and verified correct. Signed steering angle defined consistently with polar basis. Group-velocity/energy-velocity equivalence stated for the lossless homogeneous plane-wave problem with reference to Appendix B. Residuals attributed to angular sampling (5° grid); remaining unexplained residual distinguished from demonstrated sampling effect. Removed audit-style wording "not to a different constitutive law". Removed attribution of remaining residual to FEM discretisation.

### C7 — Final concise academic editing
Removed redundant phrase "not points constrained to lie on the principal directions" where the coordinate definition is sufficient. No general rewriting pass; no additional equations introduced beyond C5 (eq:phase_velocity, eq:phase_velocity_derivative).

---

## Detailed changes

### 1. Geometric description (eq:ellipse_def, eq:L0_mat, eq:volume_equivalent)
**Before:** "The points $(x_1',x_2')$ are on the principal directions of the ellipse." — geometrically incorrect.
**After:** "$(x_1',x_2')$ are coordinates of arbitrary points of the ellipse in its principal-coordinate frame." (redundant "not points constrained..." phrase removed per C7)
**After:** Explicitly states $\det(\mathbf{L}_0)$ and $l_1l_2$ preserved but $\mathrm{tr}(\mathbf{L}_0) = l_{\mathrm{iso}}^2(\mathrm{AR}+1/\mathrm{AR})$ NOT preserved. States model is restricted separable Mindlin Form-II, not most general anisotropic law.

### 2. Factor 1/10 (eq:strain_energy_W context)
**Before:** Claimed 1/10 arises from second-moment factor, implies geometric moment directly sets constitutive coefficient.
**After:** States 1/10 is adopted constitutive normalisation, as used in Gupta 2027 and Rezk 2027 (background only, not equation-verified). Distinguishes geometric second moment ($l_i^2/5$), Taylor coefficient ($1/2$), constitutive normalisation ($1/10$), quadratic-energy factor ($1/2$), double-stress coefficient ($1/10$). No complete averaging derivation; 1/10 retained as adopted normalisation.
**Coefficient unchanged:** 1/10 not modified; all numerical results unchanged.

### 3. Mindlin Form-II attribution
**Before:** No citation.
**After:** `\\cite{mindlineshel1968}` added.

### 4. Strain / strain-gradient notation
Tensor components stated explicitly; engineering-shear representation noted separately with factor-of-two warning. FEM implementation unchanged.

### 5. Explicit energy, stress, double stress, effective stress
$W$ written explicitly in terms of $C,\varepsilon,\eta,L$. $\sigma_{ij} = \partial W/\partial\varepsilon_{ij}$ (classical constitutive stress). $\tau_{ijk} = \partial W/\partial\eta_{ijk}$ derived. New eq: $s_{ij} = \sigma_{ij} - \tau_{ijk,k}$ (effective stress).

### 6. Gradient micro-inertia
$\rho>0$ explicitly stated (C3). $\ell_{\mathrm{i}}\ge0$ stated.

### 7. Hamilton's principle
$\mathcal{A} = \int_{t_1}^{t_2}\int_\Omega(T-W)\,\dif\Omega\,\dif t$ with vanishing variations at temporal endpoints.

### 8. Boundary operators (C1 sign correction)
**Before:** $\delta\int_\Omega W\,\dif\Omega = \int_\Omega(\sigma_{ij,j}-\tau_{ijk,jk})\delta u_i\,\dif\Omega + \text{boundary}$ (wrong sign)
**After:** $\delta\int_\Omega W\,\dif\Omega = -\int_\Omega(\sigma_{ij,j}-\tau_{ijk,jk})\delta u_i\,\dif\Omega + \text{boundary}$ (correct)
Wording: "after one integration by parts" → "after two integrations by parts".

### 9. Model reductions
**Before:** Four limits listed.
**After:** Five limiting cases and symmetry relation listed (C3 count correction).

### 10. NEW: Homogeneous plane-wave dispersion (subsection 2.4)
Plane-wave ansatz, acoustic tensor, multipliers, eigenproblem, T/L dispersion relations, assumptions, analytical limits, phase-velocity monotonicity (C5), dispersion cancellation, group velocity, steering angle, energy-velocity equivalence (C6).

### 11. Writing quality
Removed redundant phrases. No unnecessary repetition. No general rewriting pass.

---

## Labels: retained, new, removed

- Retained (unchanged): all 20 existing labels
- New: eq:effective_stress, eq:action, eq:strong_form_general, eq:elastic_boundary_work_term, eq:plane_wave_ansatz, eq:acoustic_tensor, eq:multipliers, eq:plane_wave_eigenproblem, eq:dispersion_T, eq:dispersion_L, eq:ab_def, eq:phase_velocity, eq:phase_velocity_derivative, eq:a_prime, eq:group_velocity_polar, eq:group_velocity_components, eq:steering_angle
- Removed: none

---

## Cross-section impact

Adding eq:dispersion_T/L (exact 2D homogeneous plane-wave dispersion) makes the approved Introduction statement "No general closed-form dispersion relation for the rotated tensor in two dimensions is derived here" outdated. A minimal replacement sentence is prepared in Section2_Dependency_Ledger.md for author approval. No Introduction change applied without permission.

---

## Downstream items

Downstream items found by S07/S08 (Section 6 X-point values, Figure 8 legend/y-range, Table 5 Δ_GX sampling residual, Table 8 "four lowest physical branches") are recorded in `S02_Downstream_Items.md`, not patched here, per scope.