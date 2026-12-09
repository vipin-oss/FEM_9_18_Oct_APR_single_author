# Section 2 Changes — Stage 2 (ba08d1e → 6e8b13a)

**File:** `sections/sec02_continuum.tex`
**Baseline:** commit `ba08d1e` (approved Stage 1 endpoint, `main` = `eed5c8a`)
**Candidate:** working tree at commit `6e8b13a`
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`

---

## Summary of changes

| Aspect | Before (ba08d1e) | After (6e8b13a) |
|---|---|---|
| Prose words | 635 | ~1,450 |
| Lines | 139 | ~250 |
| Equation labels | 20 | 25 (5 existing retained, 5 existing clarified, 15 new) |
| Citation keys | 0 | 2 (`mindlineshel1968`, `GuptaKumawatYadavMaruyamaAlmohsen2027`, `RezkKumawatLotfyYadavGupta2027`) |
| Labels renamed/removed | — | None |

---

## Detailed changes

### 1. Geometric description (eq:ellipse_def, eq:L0_mat, eq:volume_equivalent)

**Before:** "The points $(x_1',x_2')$ are on the principal directions of the ellipse." — geometrically incorrect; points of a filled ellipse are not constrained to the principal directions.

**After:** "$(x_1',x_2')$ are coordinates of arbitrary points of the ellipse in its principal-coordinate frame, not points constrained to lie on the principal directions."

**Before:** Fixed-area condition stated; only $\det(\mathbf{L}_0)$ and area noted as preserved.

**After:** Explicitly states that $\det(\mathbf{L}_0)$ and $l_1l_2$ are preserved but $\mathrm{tr}(\mathbf{L}_0) = l_{\mathrm{iso}}^2(\mathrm{AR}+1/\mathrm{AR})$ is NOT preserved under aspect-ratio change. States the model is a restricted separable Mindlin Form-II law, not the most general anisotropic constitutive law. States the 2D ellipse is the in-plane geometric representation while the constitutive normalisation is inherited from the 3D convention.

### 2. Factor 1/10 (eq:strain_energy_W context)

**Before:** Claimed the 1/10 arises from "the second-moment factor of the three-dimensional averaging domain... maintained throughout the process of the formulation" — implies the geometric second moment directly sets the constitutive coefficient.

**After:** States the 1/10 is the adopted constitutive normalisation of the gradient energy, consistent with Gupta et al. 2027 and Rezk et al. 2027. Explicitly distinguishes: geometric second moment ($\langle(x_i')^2\rangle = l_i^2/5$), Taylor coefficient ($1/2$), constitutive normalisation ($1/10$), quadratic-energy factor ($1/2$), double-stress coefficient ($1/10$). States no complete averaging derivation fixing 1/10 is reproduced; it is retained as the adopted normalisation. Honestly records the verification limitation (no full-text access to Gupta/Rezk 2027).

**Coefficient unchanged:** The value 1/10 is not modified; all numerical results unchanged.

### 3. Mindlin Form-II attribution

**Before:** "In Mindlin's Form II, the strain-energy density..." — no citation.

**After:** "In Mindlin's Form II \cite{mindlineshel1968}, ..." — citation added (key present in `references_IJES.bib`).

### 4. Strain / strain-gradient notation

**Before:** Stated $\boldsymbol{\varepsilon}$ has 3 independent components $(\varepsilon_{11},\varepsilon_{22},2\varepsilon_{12})$ and $\boldsymbol{\eta}$ has 6 $(\eta_{111},\eta_{112},\eta_{221},\eta_{222},2\eta_{121},2\eta_{122})$ — mixing tensor and engineering notation without distinction.

**After:** States $\boldsymbol{\varepsilon}$ has 3 independent tensor components $(\varepsilon_{11},\varepsilon_{22},\varepsilon_{12})$ and $\boldsymbol{\eta}$ has 6 independent tensor components $(\eta_{111},\eta_{112},\eta_{221},\eta_{222},\eta_{121},\eta_{122})$. Notes that the engineering-shear representation used in FEM lists $(\varepsilon_{11},\varepsilon_{22},2\varepsilon_{12})$ and $(2\eta_{121},2\eta_{122})$, so factors of two must be tracked. FEM implementation unchanged.

### 5. Explicit energy, stress, double stress, effective stress

**Before:** $W = \frac12\sigma_{ij}\varepsilon_{ij} + \frac12\tau_{ijk}\eta_{ijk}$ with $\sigma$ called "Cauchy stress" and $\tau_{ijk} = \frac{1}{10}L_{kl}C_{ijmn}\eta_{mnl}$.

**After:** $W = \frac12 C_{ijmn}\varepsilon_{ij}\varepsilon_{mn} + \frac{1}{20}L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$ written explicitly in terms of $C,\varepsilon,\eta,L$. $\sigma_{ij} = \partial W/\partial\varepsilon_{ij}$ (classical constitutive / strain-conjugate stress, terminology corrected). $\tau_{ijk} = \partial W/\partial\eta_{ijk}$ derived by differentiation. New eq: $s_{ij} = \sigma_{ij} - \tau_{ijk,k}$ (effective stress). All differentiation conventions on symmetric tensor spaces verified. Dimensions verified.

### 6. Hamilton's principle

**Before:** $\delta\int_{t_1}^{t_2}(T-W)\dif t = 0$ — only time integral, no spatial integral, no endpoint conditions.

**After:** $\mathcal{A} = \int_{t_1}^{t_2}\int_\Omega(T-W)\,\dif\Omega\,\dif t$ with vanishing variations at temporal endpoints $\delta u_i(\cdot,t_1) = \delta u_i(\cdot,t_2) = 0$. States derivation through temporal and spatial integration by parts. Distinguishes constant-coefficient homogeneous bulk, phase-wise bulk, and general heterogeneous divergence-form equations. States $\rho > 0$, $\ell_{\mathrm{i}} \ge 0$.

### 7. Boundary and interface operators

**Before:** Boundary operators with $R_i$, $p_i^{\mathrm{el}}$ but $p_i^{\mathrm{el}}$ used $\nabla_j^S(n_k\tau_{ijk})$ (unexpanded). Corner forces mentioned but not defined. Weak form stated but first variation not fully shown. Interface conditions stated but not derived from variational form.

**After:** Complete first variation of strain energy including bulk and boundary terms. Tangential projector $P_{jl} = \delta_{jl}-n_jn_l$ and surface divergence $\nabla_l^S M_{il} = P_{lm}M_{il,m}$ defined unambiguously. Corner force $e_i = M_{il}t_l|_{\mathrm{end}} - M_{il}t_l|_{\mathrm{start}}$ with tangent orientation convention; described as concentrated force per unit out-of-plane thickness. Weak form collected completely. Interface conditions derived: $[[u_i]]=0$, $[[\partial u_i/\partial n]]=0$ (kinematic, from $H^2$-conforming space), $[[p_i^{\mathrm{dyn}}]]=0$, $[[R_i]]=0$ (natural, variational). Coherent interface model stated; no independent interfacial energy/inertia; not universal for all composites. Common-normal convention. Smooth closed interfaces without endpoints have no corner terms. Cut-element discretisation does not claim to resolve interface jumps exactly.

### 8. NEW: Homogeneous plane-wave dispersion (subsection 2.4)

Entirely new subsection with:
- Plane-wave ansatz (eq:plane_wave_ansatz)
- Acoustic tensor $Q_{ij} = \mu k^2\delta_{ij} + (\lambda+\mu)k_i k_j$ (eq:acoustic_tensor)
- Directional stiffness and inertial multipliers (eq:multipliers)
- Plane-wave eigenproblem (eq:plane_wave_eigenproblem)
- Transverse and longitudinal dispersion relations (eq:dispersion_T, eq:dispersion_L)
- Assumptions stated (homogeneous, constant coefficients, infinite medium, separable gradient law, isotropic classical elasticity, isotropic scalar micro-inertia; not extended to composite)
- Analytical limits: classical long-wave, isotropic gradient, $\ell_{\mathrm{i}}=0$, $\ell_{\mathrm{i}}>0$ high-wave
- Dispersion cancellation: $a(\phi)=b \iff l_{\mathrm{eff}}^2 = 10\ell_{\mathrm{i}}^2 \implies \omega=ck$; existence condition $l_2^2\le 10\ell_{\mathrm{i}}^2\le l_1^2$; distinguished from zero steering
- Group velocity in polar coordinates; $\tan\delta$ formula; $a'(\phi)$; consequences (zero steering cases, identical T/L steering, rotational covariance, sampling dependence)

### 9. Model reductions (subsection 2.2, item iv)

**Before:** Four limits: classical, isotropic gradient, gradient without micro-inertia, quarter-turn covariance.

**After:** Five limits: adds "micro-inertia without gradient stiffness ($l_{\mathrm{iso}}=0$)".

### 10. Writing quality

- "higher order stiffness is reserved" → "the gradient stiffness is retained while the inertial correction is absent"
- Other awkward expressions corrected for journal-quality English
- No unnecessary textbook exposition added

---

## Labels: retained, new, removed

- Retained (unchanged): all 20 existing labels (sec:continuum, eq:ellipse_def through eq:traction_def, fig:ellipsoid_tensor)
- New: eq:effective_stress, eq:action, eq:strong_form_general, eq:elastic_boundary_work_term, eq:plane_wave_ansatz, eq:acoustic_tensor, eq:multipliers, eq:plane_wave_eigenproblem, eq:dispersion_T, eq:dispersion_L, eq:ab_def, eq:a_prime, eq:group_velocity_polar, eq:group_velocity_components, eq:steering_angle
- Removed: none

---

## Cross-section impact

Adding eq:dispersion_T/L (exact 2D homogeneous plane-wave dispersion) makes the approved Introduction statement "No general closed-form dispersion relation for the rotated tensor in two dimensions is derived here" outdated. A minimal replacement sentence is prepared in Section2_Dependency_Ledger.md for author approval. No Introduction change applied without permission.
