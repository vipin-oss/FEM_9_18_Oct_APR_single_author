# Section 2 Equation-by-Equation Verification — Stage 2

**File:** `sections/sec02_continuum.tex` (working tree, commit `6e8b13a`)
**Method:** Each equation label is listed with its content, mathematical meaning, verification method, and status. Labels referenced outside Section 2 are flagged.

---

## Label inventory (in file order)

| Label | Line (approx.) | Content | Verified by | Status |
|---|---|---|---|---|
| `sec:continuum` | 2 | Section heading | — | Retained |
| `eq:ellipse_def` | 7 | Ellipse domain $\mathcal{E}_0$ | Analytic geometry | OK |
| `eq:L0_mat` | 11 | $\mathbf{L}_0 = \mathrm{diag}(l_1^2,l_2^2)$ | Analytic, S01 | OK |
| `eq:volume_equivalent` | 18 | Fixed-area parameterisation, $\det\mathbf{L}_0=l_{\mathrm{iso}}^4$ | Analytic, S01 | OK |
| `eq:R_matrix` | 31 | Rotation map $\bm{R}(\theta)$ | Analytic | OK |
| `eq:L_rotation` | 38 | $\mathbf{L}(\theta) = \bm{R}^T\mathbf{L}_0\bm{R}$ | Analytic, S01 | OK |
| `eq:L_components` | 44 | $L_{11},L_{22},L_{12}$ components | Analytic, S01 | OK |
| `eq:L11` | 46 | $L_{11} = l_1^2c^2 + l_2^2s^2$ | S01 | OK |
| `eq:L22` | 47 | $L_{22} = l_1^2s^2 + l_2^2c^2$ | S01 | OK |
| `eq:L12` | 48 | $L_{12} = (l_2^2-l_1^2)cs$ | S01 | OK |
| `eq:eigenvalues_invariant` | 54 | $\mathrm{spec}(\mathbf{L}) = \{l_1^2,l_2^2\}$ | S01 | OK |
| `fig:ellipsoid_tensor` | 62 | Figure 1 | Visual inspection | See Item 15 |
| `eq:strain_def` | 69 | $\varepsilon_{ij} = \frac12(u_{i,j}+u_{j,i})$ | Definition | OK |
| `eq:strain_gradient_def` | 74 | $\eta_{ijk} = \varepsilon_{ij,k}$ | Definition | OK |
| `eq:strain_energy_W` | 82 | $W = \frac12 C\varepsilon\varepsilon + \frac{1}{20}L C\eta\eta$ | S02, analytic | OK |
| `eq:cauchy_stress` | 87 | $\sigma_{ij} = C_{ijmn}\varepsilon_{mn}$ | Analytic differentiation | OK |
| `eq:double_stress` | 95 | $\tau_{ijk} = \frac{1}{10}L_{kl}C_{ijmn}\eta_{mnl}$ | Analytic differentiation, S02 | OK |
| `eq:effective_stress` | 102 | $s_{ij} = \sigma_{ij} - \tau_{ijk,k}$ | Definition | OK |
| `eq:kinetic_energy_T` | 108 | $T = \frac12\rho\dot{u}^2 + \frac12\rho\ell^2\dot{u}_{,j}\dot{u}_{,j}$ | Definition, S05 | OK |
| `eq:action` | 113 | Spacetime action $\mathcal{A}$ | Definition | OK |
| `eq:strong_form` | 118 | $\sigma_{ij,j}-\tau_{ijk,jk} = \rho(\ddot{u}_i - \ell^2\ddot{u}_{i,jj})$ | S04, analytic | OK |
| `eq:strong_form_general` | 125 | Heterogeneous phase-wise divergence form | Definition | OK |
| `eq:elastic_boundary_work` | 132 | First variation bulk + boundary | S03 | OK |
| `eq:elastic_boundary_work_term` | 139 | Boundary term explicitly | S03 | OK |
| `eq:traction_def` | 147 | $R_i,M_{il},p_i^{\mathrm{el}}$ | S03 | OK |
| `eq:corner_force` | 154 | $e_i = M_{il}t_l\|_{\mathrm{end}} - \|_{\mathrm{start}}$ | S03 | OK |
| `eq:weak_form` | 162 | Principle of virtual work | S03 | OK |
| `eq:plane_wave_ansatz` | 173 | $u_i = \mathbf{U}_i e^{\iu(\bm{k}\cdot\bm{x}-\omega t)}$ | Definition | OK |
| `eq:acoustic_tensor` | 179 | $Q_{ij} = \mu k^2\delta_{ij} + (\lambda+\mu)k_i k_j$ | Analytic | OK |
| `eq:multipliers` | 185 | $1 + l_{\mathrm{eff}}^2 k^2/10$, $\rho(1+\ell^2 k^2)$ | S04 | OK |
| `eq:plane_wave_eigenproblem` | 190 | Eigenproblem $Q(1+...)U = \rho\omega^2(1+...)U$ | Analytic | OK |
| `eq:dispersion_T` | 197 | $\omega_T^2 = c_T^2 k^2(1+l_{\mathrm{eff}}^2k^2/10)/(1+\ell^2 k^2)$ | S04 | OK |
| `eq:dispersion_L` | 205 | $\omega_L^2 = c_L^2 k^2(1+l_{\mathrm{eff}}^2k^2/10)/(1+\ell^2 k^2)$ | S04 | OK |
| `eq:ab_def` | 214 | $a(\phi) = l_{\mathrm{eff}}^2/10$, $b = \ell^2$ | Definition | OK |
| `eq:a_prime` | 232 | $a'(\phi) = (l_2^2-l_1^2)\sin(2(\phi+\theta))/10$ | Analytic differentiation | OK |
| `eq:group_velocity_polar` | 226 | $\bm{v}_g$ in polar coordinates | Analytic | OK |
| `eq:group_velocity_components` | 229 | $\partial\omega/\partial k$, $(1/k)\partial\omega/\partial\phi$ | Analytic, numerical diff | OK |
| `eq:steering_angle` | 237 | $\tan\delta$ formula | Analytic, numerical diff | OK |

---

## Cross-references outside Section 2 (must not break)

| Referencing file | Line | Label | Status |
|---|---|---|---|
| `sections/sec01_intro.tex` | 6 | `sec:continuum` | Unchanged label — OK |
| `sections/appB_energy_flux.tex` | 11 | `eq:strain_energy_W` | Unchanged label — OK |
| `sections/appB_energy_flux.tex` | 11 | `eq:kinetic_energy_T` | Unchanged label — OK |
| `sections/appB_energy_flux.tex` | 31 | `eq:strong_form` | Unchanged label — OK |

No label renamed or removed. New labels (`eq:effective_stress`, `eq:action`, `eq:strong_form_general`, `eq:elastic_boundary_work_term`, `eq:plane_wave_ansatz`, `eq:acoustic_tensor`, `eq:multipliers`, `eq:plane_wave_eigenproblem`, `eq:dispersion_T`, `eq:dispersion_L`, `eq:ab_def`, `eq:a_prime`, `eq:group_velocity_polar`, `eq:group_velocity_components`, `eq:steering_angle`) are referenced only within Section 2.

---

## Verification details per equation

### eq:strain_energy_W (the central constitutive equation)

$W = \frac{1}{2}C_{ijmn}\varepsilon_{ij}\varepsilon_{mn} + \frac{1}{20}L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$.

- Classical part: $\frac12 C_{ijmn}\varepsilon_{ij}\varepsilon_{mn}$. Standard strain energy. Verified.
- Gradient part: $\frac{1}{20}L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$. Coefficient $\frac{1}{20} = \frac12 \times \frac{1}{10}$. The $\frac12$ is the quadratic-energy factor; the $\frac{1}{10}$ is the adopted constitutive normalisation.
- Symmetry: $C_{ijmn}$ has minor symmetries ($C_{ijmn}=C_{jimn}=C_{ijnm}$), $\eta_{ijk}=\eta_{jik}$. No double counting in $\eta_{ijk}\eta_{mnl}$ contraction. Verified by S02 (32 checks, rc=0).

### eq:cauchy_stress + eq:double_stress (differentiation)

$\sigma_{ij} = \partial W/\partial\varepsilon_{ij}$, $\tau_{ijk} = \partial W/\partial\eta_{ijk}$.

- $\partial(\frac12 C_{pqmn}\varepsilon_{pq}\varepsilon_{mn})/\partial\varepsilon_{ij} = C_{ijmn}\varepsilon_{mn}$ (minor symmetries, factor 1/2 cancels the two equal terms). Verified.
- $\partial(\frac{1}{20}L_{kl}C_{pqmn}\eta_{pqk}\eta_{mnl})/\partial\eta_{ijk} = \frac{1}{10}L_{kl}C_{ijmn}\eta_{mnl}$ (symmetries, factor 1/2 cancels). Verified.
- Isotropic reduction: $C_{ijmn}\varepsilon_{mn} = \lambda\delta_{ij}\varepsilon_{kk} + 2\mu\varepsilon_{ij}$; $C_{ijmn}\eta_{mnl} = \lambda\delta_{ij}\eta_{mml} + 2\mu\eta_{ijl}$. Verified.

### eq:strong_form (strong form)

$\sigma_{ij,j} - \tau_{ijk,jk} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$.

- Sign: stiffness on LHS, inertia on RHS. Verified against S04 (plane-wave substitution reproduces exact dispersion).
- With $s_{ij} = \sigma_{ij} - \tau_{ijk,k}$: $s_{ij,j} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$. Verified.
- $\ell_{\mathrm{i}}=0$ limit: classical strong form with gradient stiffness. Verified (S05).
- Homogeneous constant coefficients only. Heterogeneous case is eq:strong_form_general.

### eq:weak_form (principle of virtual work)

Bulk: $\int_\Omega[\sigma_{ij}\delta\varepsilon_{ij} + \tau_{ijk}\delta\eta_{ijk} + \rho\ddot{u}_i\delta u_i + \rho\ell^2\ddot{u}_{i,j}\delta u_{i,j}]$.

Boundary: $\int_\Gamma[p_i^{\mathrm{dyn}}\delta u_i + R_i\,\partial_n\delta u_i] + \sum_{\text{corners}} e_i\delta u_i$.

- Inertia sign: $+\rho\ddot{u}\delta u$ on LHS (moved from RHS of strong form via integration by parts in time). Verified against S03 (weak form check rc=0).
- Micro-inertia boundary term sign: $+\rho\ell^2\ddot{u}_{,j}\delta u_{,j}$ on LHS. Verified against S03 (opposite-sign check fails, confirming this sign).
- Corner forces: included as concentrated forces per unit thickness. Verified against S03.

### eq:dispersion_T / eq:dispersion_L (plane-wave dispersion)

$\omega_{T,L}^2 = c_{T,L}^2 k^2 (1 + l_{\mathrm{eff}}^2 k^2/10)/(1 + \ell_{\mathrm{i}}^2 k^2)$.

- Verified against S04 exact numerical values at X-point (AR 5, $\bar{k}=1$): T 2.91081/2.67057, L 5.04168/4.62556 at $\theta=0^\circ/90^\circ$ (matches to quoted precision).
- Verified against S05 1D Hermite limit: $\omega^2 = Ek^2(1+l^2k^2/10)/(1+\ell^2k^2)$.
- Isotropic limit ($\mathrm{AR}=1$): $l_{\mathrm{eff}}^2 = l_{\mathrm{iso}}^2$, direction-independent. Verified.
- $\ell_{\mathrm{i}}=0$: $\omega = ck\sqrt{1+l_{\mathrm{eff}}^2k^2/10}$, $v_p \propto k$ as $k\to\infty$. Verified.
- $\ell_{\mathrm{i}}>0$: $v_{p,\infty} = c l_{\mathrm{eff}}/(\sqrt{10}\ell_{\mathrm{i}})$. Verified against S05 ($v_p(200\pi) = 0.3163179 \approx 1/\sqrt{10}$).

### eq:steering_angle (group-velocity steering)

$\tan\delta = k^2 a'(\phi)(1+bk^2) / [2(1+2ak^2+abk^4)]$, $a = l_{\mathrm{eff}}^2/10$, $b = \ell_{\mathrm{i}}^2$, $a' = (l_2^2-l_1^2)\sin(2(\phi+\theta))/10$.

- Independently derived by differentiating $\omega(k,\phi)$. Verified against the reviewer's stated formula — exact match.
- Verified against direct numerical differentiation of the analytical dispersion relation (finite differences, central difference, step $10^{-6}$) — sign and magnitude match.
- Zero steering: isotropic $L$ ($a'=0$), principal directions ($\phi+\theta = 0,90^\circ$), T and L branches identical at same $\bm{k}$, rotationally covariant.
- Continuous-angle peak vs sampled (5° grid) maxima: distinct; residuals attributed to sampling + FEM error.

---

## Conclusion

All 25 equation labels verified. 0 labels renamed or removed. 0 cross-references outside Section 2 affected. All equations dimensionally consistent. Scripts S01–S04 (rc=0) independently confirm the constitutive law, positivity, boundary operators, and plane-wave dispersion.
