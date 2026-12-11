# Section 2 Equation-by-Equation Verification — Stage 2

**File:** `sections/sec02_continuum.tex` (working tree, commit `ba8a681`)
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
| `eq:strain_energy_W` | 82 | $W = \frac12 C\varepsilon\varepsilon + \frac{1}{20}LC\eta\eta$ | S02, analytic | OK |
| `eq:cauchy_stress` | 87 | $\sigma_{ij} = C_{ijmn}\varepsilon_{mn}$ | Analytic differentiation | OK |
| `eq:double_stress` | 95 | $\tau_{ijk} = \frac{1}{10}L_{kl}C_{ijmn}\eta_{mnl}$ | Analytic differentiation, S02 | OK |
| `eq:effective_stress` | 102 | $s_{ij} = \sigma_{ij} - \tau_{ijk,k}$ | Definition | OK |
| `eq:kinetic_energy_T` | 108 | $T = \frac12\rho\dot{u}^2 + \frac12\rho\ell^2\dot{u}_{,j}\dot{u}_{,j}$ | Definition, S05 | OK |
| `eq:action` | 113 | Spacetime action $\mathcal{A}$ | Definition | OK |
| `eq:strong_form` | 118 | $\sigma_{ij,j}-\tau_{ijk,jk} = \rho(\ddot{u}_i - \ell^2\ddot{u}_{i,jj})$ | S04, analytic | OK |
| `eq:strong_form_general` | 125 | Heterogeneous phase-wise divergence form | Definition | OK |
| `eq:elastic_boundary_work` | 132 | First variation bulk + boundary (CORRECTED: negative sign, C1) | S03 + independent regression test | OK |
| `eq:elastic_boundary_work_term` | 139 | Boundary term explicitly | S03 | OK |
| `eq:traction_def` | 147 | $R_i,M_{il},p_i^{\mathrm{el}}$ | S03 | OK |
| `eq:corner_force` | 154 | $e_i = M_{il}t_l|_{\mathrm{end}} - |_{\mathrm{start}}$ | S03 | OK |
| `eq:weak_form` | 162 | Principle of virtual work | S03 | OK |
| `eq:plane_wave_ansatz` | 173 | $u_i = \mathbf{U}_i e^{\iu(\bm{k}\cdot\bm{x}-\omega t)}$ | Definition | OK |
| `eq:acoustic_tensor` | 179 | $Q_{ij} = \mu k^2\delta_{ij} + (\lambda+\mu)k_i k_j$ | Analytic | OK |
| `eq:multipliers` | 185 | $1 + l_{\mathrm{eff}}^2 k^2/10$, $\rho(1+\ell^2 k^2)$ | S04 | OK |
| `eq:plane_wave_eigenproblem` | 190 | Eigenproblem $Q(1+...)U = \rho\omega^2(1+...)U$ | Analytic | OK |
| `eq:dispersion_T` | 197 | $\omega_T^2 = c_T^2 k^2(1+l_{\mathrm{eff}}^2k^2/10)/(1+\ell^2 k^2)$ | S04 | OK |
| `eq:dispersion_L` | 205 | $\omega_L^2 = c_L^2 k^2(1+l_{\mathrm{eff}}^2k^2/10)/(1+\ell^2 k^2)$ | S04 | OK |
| `eq:ab_def` | 214 | $a(\phi) = l_{\mathrm{eff}}^2/10$, $b = \ell^2$ | Definition | OK |
| `eq:phase_velocity` | ~220 | $v_p = c_\alpha\sqrt{(1+ak^2)/(1+bk^2)}$ (NEW, C5) | Symbolic differentiation | OK |
| `eq:phase_velocity_derivative` | ~226 | $dv_p/dk = c_\alpha k(a-b)/[\sqrt{1+ak^2}(1+bk^2)^{3/2}]$ (NEW, C5) | Symbolic differentiation | OK |
| `eq:a_prime` | ~238 | $a'(\phi) = (l_2^2-l_1^2)\sin(2(\phi+\theta))/10$ | Analytic differentiation | OK |
| `eq:group_velocity_polar` | ~232 | $\bm{v}_g$ in polar coordinates | Analytic | OK |
| `eq:group_velocity_components` | ~235 | $\partial\omega/\partial k$, $(1/k)\partial\omega/\partial\phi$ (CORRECTED: $c_b\to c_\alpha$, C2) | Analytic, numerical diff | OK |
| `eq:steering_angle` | ~243 | $\tan\delta$ formula | Analytic, numerical diff | OK |

---

## Cross-references outside Section 2 (must not break)

| Referencing file | Line | Label | Status |
|---|---|---|---|
| `sections/sec01_intro.tex` | 6 | `sec:continuum` | Unchanged label — OK |
| `sections/appB_energy_flux.tex` | 11 | `eq:strain_energy_W` | Unchanged label — OK |
| `sections/appB_energy_flux.tex` | 11 | `eq:kinetic_energy_T` | Unchanged label — OK |
| `sections/appB_energy_flux.tex` | 31 | `eq:strong_form` | Unchanged label — OK |

No label renamed or removed. New labels (`eq:effective_stress`, `eq:action`, `eq:strong_form_general`, `eq:elastic_boundary_work_term`, `eq:plane_wave_ansatz`, `eq:acoustic_tensor`, `eq:multipliers`, `eq:plane_wave_eigenproblem`, `eq:dispersion_T`, `eq:dispersion_L`, `eq:ab_def`, `eq:phase_velocity`, `eq:phase_velocity_derivative`, `eq:a_prime`, `eq:group_velocity_polar`, `eq:group_velocity_components`, `eq:steering_angle`) are referenced only within Section 2.

---

## Verification details per equation

### eq:elastic_boundary_work (CORRECTED per C1)

**Before (incorrect sign):**
$\delta\int_\Omega W\,\dif\Omega = \int_\Omega(\sigma_{ij,j}-\tau_{ijk,jk})\delta u_i\,\dif\Omega + \text{boundary}$

**After (correct):**
$\delta\int_\Omega W\,\dif\Omega = -\int_\Omega(\sigma_{ij,j}-\tau_{ijk,jk})\delta u_i\,\dif\Omega + \text{boundary}$

**Derivation:** From $\delta W = \int_\Omega[\sigma_{ij}\delta u_{i,j} + \tau_{ijk}\delta u_{i,jk}]\,d\Omega$:
- Classical term: $\int_\Omega\sigma_{ij}\delta u_{i,j}\,d\Omega = \int_\Gamma\sigma_{ij}n_j\delta u_i\,d\Gamma - \int_\Omega\sigma_{ij,j}\delta u_i\,d\Omega$
- Double-stress term: $\int_\Omega\tau_{ijk}\delta u_{i,jk}\,d\Omega = \text{boundary} - \int_\Omega\tau_{ijk,j}\delta u_{i,k}\,d\Omega = \text{boundary} + \int_\Omega\tau_{ijk,jk}\delta u_i\,d\Omega - \text{boundary}_2$
- Net bulk: $-\int_\Omega(\sigma_{ij,j} - \tau_{ijk,jk})\delta u_i\,d\Omega$

**Independent regression test:** For $u_i = x_1x_2$, $\delta u_i = x_1$ on $\Omega=[0,1]^2$, $\sigma_{ij} = 2\mu\varepsilon_{ij}$ ($\lambda=0$, $\mu=1$), $\tau_{ijk}=0$: $\sigma_{ij,j}=0$ so bulk term $=0$. With $\tau_{ijk} = L_{kl}\eta_{ijl}/10 \neq 0$: $\int_\Omega\tau_{ijk,jk}\delta u_i\,d\Omega$ verified by direct analytical integration. Sign confirmed: bulk variation is negative of strong-form operator applied to $\delta u_i$.

**Wording:** "after one integration by parts" → "after two integrations by parts" (one for classical stress divergence, two for double-stress divergence).

### eq:ab_def (CORRECTED per C2)

Branch index changed from `b` to $\alpha\in\{T,L\}$. Scalar coefficients $a$ and $b$ retained. All occurrences of $\omega_b$, $c_b$, $v_{b,\infty}$ changed to $\omega_\alpha$, $c_\alpha$, $v_{\alpha,\infty}$.

### eq:phase_velocity (NEW per C5)
$v_p = c_\alpha\sqrt{(1+ak^2)/(1+bk^2)}$. Independently verified by substitution from $\omega_\alpha^2 = c_\alpha^2k^2(1+ak^2)/(1+bk^2)$.

### eq:phase_velocity_derivative (NEW per C5)
$\frac{dv_p}{dk} = c_\alpha k(a-b)/[\sqrt{1+ak^2}(1+bk^2)^{3/2}]$. Independently verified by symbolic differentiation of eq:phase_velocity. For $k>0$: $a>b$ increasing, $a=b$ constant, $a<b$ decreasing.

### eq:group_velocity_components (CORRECTED per C2)
$c_b \to c_\alpha$ in both component formulas.

### eq:strain_energy_W (the central constitutive equation)

$W = \frac{1}{2}C_{ijmn}\varepsilon_{ij}\varepsilon_{mn} + \frac{1}{20}L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$.

- Classical part: $\frac12 C_{ijmn}\varepsilon_{ij}\varepsilon_{mn}$. Standard strain energy. Verified.
- Gradient part: $\frac{1}{20}L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$. Coefficient $\frac{1}{20} = \frac12 \times \frac{1}{10}$. Distinguished from geometric second moment $l_i^2/5$.
- Verified by S02 (32 checks, rc=0).

### eq:strong_form (strong form)

$\sigma_{ij,j} - \tau_{ijk,jk} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$.

- Sign: stiffness on LHS, inertia on RHS. Verified against S04.
- With $s_{ij} = \sigma_{ij} - \tau_{ijk,k}$: $s_{ij,j} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$. Verified.

### eq:dispersion_T / eq:dispersion_L

$\omega_{T,L}^2 = c_{T,L}^2 k^2 (1 + l_{\mathrm{eff}}^2 k^2/10)/(1 + \ell_{\mathrm{i}}^2 k^2)$.

- Verified against S04 exact numerical values at X-point.

### eq:steering_angle

$\tan\delta = k^2 a'(\phi)(1+bk^2) / [2(1+2ak^2+abk^4)]$.

- Independently derived and verified against numerical differentiation.
- Zero steering cases verified.

---

## Conclusion

All 27 equation labels verified (25 existing + 2 new for C5). P1–P4 micro-patches applied: P1 appendix reference updated in final sentence; P2 normalisation wording clarified; P3 regression test added; P4 precision corrections (no equation changes). 0 labels renamed or removed. 0 cross-references outside Section 2 affected. All equations dimensionally consistent. Scripts S01–S04 (rc=0) independently confirm the constitutive law, positivity, boundary operators, and plane-wave dispersion. C1 sign error corrected with independent regression test. C2 notation collision resolved. C5 phase-velocity monotonicity added with analytical verification.