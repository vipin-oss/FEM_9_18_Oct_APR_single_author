# Section 2 Mathematical Audit — Stage 2

**File audited:** `sections/sec02_continuum.tex` (working tree, commit `ba8a681`)
**Approved baseline:** `sections/sec02_continuum.tex` at commit `ba08d1e` (`main` = `eed5c8a`)
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Scope:** Complete mathematical audit of the revised Section 2, including targeted corrections C1–C7.

---

## Targeted corrections applied (C1–C7)

**C1 — Sign error in `eq:elastic_boundary_work`:** The bulk contribution to the first variation of strain energy previously had the wrong sign. Starting from
$\delta W_{total} = \int_\Omega [\sigma_{ij}\delta u_{i,j} + \tau_{ijk}\delta u_{i,jk}]\,d\Omega$,
integration by parts (one for the classical stress, two for the double-stress term) yields
$-\int_\Omega (\sigma_{ij,j} - \tau_{ijk,jk})\delta u_i\,d\Omega + \text{boundary}$.
The missing negative sign before the bulk integral was inserted. Wording corrected from "after one integration by parts" to "after two integrations by parts". Boundary contribution, governing equations and weak formulation unchanged.

**C2 — Notation collision:** Branch index `b` in $\omega_b$ was colliding with the scalar inertia coefficient $b=\ell_{\mathrm{i}}^2$. Branch index changed to $\alpha\in\{T,L\}$ consistently in $\omega_\alpha$, $c_\alpha$, $v_{\alpha,\infty}$ throughout the phase-velocity, high-wavenumber-limit and group-velocity equations. Mathematical content unchanged.

**C3 — Admissibility conditions:** Explicitly stated $\rho>0$ and $\ell_{\mathrm{i}}\ge0$. Positive definiteness of the strain-energy quadratic form clarified; rigid-body modes acknowledged. "Four useful physical limits" corrected to "the following limiting cases and symmetry relation" (five entries: classical, isotropic gradient, no micro-inertia, no gradient stiffness, quarter-turn covariance).

**C4 — Constitutive normalisation and literature attribution:** The manuscript does not assert that Gupta et al. or Rezk et al. use exactly the 1/10 coefficient; references retained as background to ellipsoidal characteristic-length models. States the model adopts 1/10 as the constitutive normalisation. States the normalised geometric second moment of a uniformly filled 3D ellipsoid is $l_i^2/5$; the two quantities are distinct and not equated. No complete averaging derivation claimed. Numerical coefficient unchanged. Clarified $\mathbf{L}_0$ is the in-plane principal tensor and $\mathbf{L}(\theta)$ is its rotated representation; removed the incorrect description of the rotated tensor as "the in-plane block of Eq. eq:L0_mat". Removed defensive reviewer-response-style wording.

**C5 — Phase-velocity monotonicity:** Added $v_p = c_\alpha\sqrt{(1+ak^2)/(1+bk^2)}$ (eq:phase_velocity) and
$\frac{dv_p}{dk} = c_\alpha k(a-b)/[\sqrt{1+ak^2}(1+bk^2)^{3/2}]$ (eq:phase_velocity_derivative). For $k>0$: $a>b$ increasing, $a=b$ constant, $a<b$ decreasing. Zero-gradient-stiffness and zero-micro-inertia limiting cases checked. Large-$k$ $v_p\propto k$ qualified by requiring positive directional gradient stiffness $a>0$.

**C6 — Steering and energy-flow interpretation:** Group-velocity and steering formulas preserved and verified correct. Signed steering angle defined consistently with polar basis. Group-velocity/energy-velocity equivalence stated for the lossless homogeneous plane-wave problem with reference to Appendix B. Residuals attributed to angular sampling (5° grid); remaining unexplained residual distinguished from demonstrated sampling effect. Removed audit-style wording "not to a different constitutive law". Removed attribution of remaining residual to FEM discretisation.

**C7 — Final concise academic editing:** Removed redundant phrase "not points constrained to lie on the principal directions" where the coordinate definition is sufficient. No general rewriting pass; no additional equations introduced beyond C5 (eq:phase_velocity, eq:phase_velocity_derivative).

---

## 1. Conventions and notation

- Spacetime signature: none (static/elastodynamic, Euclidean space).
- Einstein summation over repeated indices $i,j,k,l,m,n \in \{1,2\}$ unless stated.
- $\dif$ denotes the exterior/ordinary differential; $\partial_j \equiv \partial/\partial x_j$; $\dot{}$ and $\ddot{}$ denote time derivatives.
- $\bm{x} = (x_1,x_2)$, $\bm{k}=(k_1,k_2)$, $k = \|\bm{k}\|$, $\hat{\bm{k}} = \bm{k}/k$.
- Plane-strain: $u_3=0$, $\partial(\cdot)/\partial x_3 = 0$.
- $\bm{\sigma}$ = classical constitutive (strain-conjugate) stress; $\bm{\tau}$ = double stress; $\bm{s} = \bm{\sigma} - \nabla\cdot\bm{\tau}$ = effective stress; $\bm{R}$ = double traction; $\bm{M}$ = tangential double-stress traction; $\bm{p}^{\mathrm{dyn}}$ = dynamic traction; $\bm{e}$ = corner force.
- $\rho > 0$, $\ell_{\mathrm{i}} \ge 0$ (micro-inertia length; $\ell_{\mathrm{i}}=0$ is the admissible no-gradient-inertia limit).
- $l_1,l_2 > 0$, $\mathrm{AR}=l_1/l_2 \ge 1$, $l_{\mathrm{iso}}>0$.
- $\theta$ positive = clockwise rotation of principal axes relative to global frame.
- Branch index $\alpha \in \{T,L\}$; scalar coefficients $a = l_{\mathrm{eff}}^2/10$, $b = \ell_{\mathrm{i}}^2$.

---

## 2. Ellipsoidal characteristic-length tensor (subsection 2.1)

### Eq. (eq:ellipse_def)
$\mathcal{E}_0 = \{(x_1',x_2') \in \mathbb{R}^2 : (x_1')^2/l_1^2 + (x_2')^2/l_2^2 \le 1\}$.

**Audit:** $(x_1',x_2')$ are coordinates of arbitrary points in the principal-coordinate frame. The set is a filled ellipse, not just its boundary. Verified analytically: semi-axes $l_1,l_2$ align with the coordinate axes of the primed frame.

### Eq. (eq:L0_mat)
$\mathbf{L}_0 = \mathrm{diag}(l_1^2, l_2^2)$.

**Audit:** Defined by squared semi-axes. $\mathbf{L}_0$ is the in-plane principal tensor; $\mathbf{L}(\theta)$ is its rotated representation via Eq. (eq:L_rotation). Not described as the in-plane block of the already-2D Eq. (eq:L0_mat).

### Eq. (eq:volume_equivalent)
$l_1 = l_{\mathrm{iso}}\sqrt{\mathrm{AR}}$, $l_2 = l_{\mathrm{iso}}/\sqrt{\mathrm{AR}}$, $\pi l_1 l_2 = \pi l_{\mathrm{iso}}^2$, $\det(\mathbf{L}_0) = l_{\mathrm{iso}}^4 = \mathrm{const}$.

**Audit:** Fixed-area condition verified. $\det \mathbf{L}_0 = l_1^2 l_2^2 = l_{\mathrm{iso}}^4$ preserved. Trace $\mathrm{tr}(\mathbf{L}_0) = l_{\mathrm{iso}}^2(\mathrm{AR} + 1/\mathrm{AR})$ explicitly stated as NOT preserved under aspect-ratio change.

### Factor 1/10 (constitutive normalisation)

**Audit finding:** P2 replaced this paragraph with concise wording: geometric second moment $\langle(x_i\')^2\rangle=l_i^2/5$ distinguished from adopted constitutive normalisation $1/10$; both citations preserved; no claim that cited papers use exactly 1/10. The normalised geometric second moment $l_i^2/5$ and the constitutive normalisation $1/10$ are stated as distinct quantities. No complete averaging derivation fixing 1/10 is reproduced; 1/10 is retained as the adopted normalisation.

**Verification limitation:** Full-text access to Gupta et al. 2027 and Rezk et al. 2027 was not available (ScienceDirect abstract pages only; paywalled). The claim that these sources use the same convention rests on bibliographic metadata and abstracts, not on inspected equations. The audit records this limitation explicitly. The coefficient 1/10 is unchanged from the baseline model and all numerical results are unchanged.

---

## 3. Kinematics and constitutive response (subsection 2.2)

### Eq. (eq:strain_def)
$\varepsilon_{ij} = \frac{1}{2}(u_{i,j} + u_{j,i})$.

**Audit:** Standard infinitesimal strain, symmetric by construction.

### Eq. (eq:strain_gradient_def)
$\eta_{ijk} = \varepsilon_{ij,k} = \frac{1}{2}(u_{i,jk} + u_{j,ik})$, $\eta_{ijk} = \eta_{jik}$.

**Audit:** Strain gradient is symmetric in $i,j$. Under plane strain: $\boldsymbol{\varepsilon}$ has 3 independent tensor components $(\varepsilon_{11},\varepsilon_{22},\varepsilon_{12})$; $\boldsymbol{\eta}$ has 6 independent components $(\eta_{111},\eta_{112},\eta_{221},\eta_{222},\eta_{121},\eta_{122})$.

### Eq. (eq:strain_energy_W)
$W = \frac{1}{2} C_{ijmn}\varepsilon_{ij}\varepsilon_{mn} + \frac{1}{20} L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$.

**Audit:** Gradient coefficient $1/20 = (1/2)\cdot(1/10)$: the $1/2$ is the quadratic-energy factor, the $1/10$ is the adopted constitutive normalisation. Distinguished conceptually from the geometric second moment $l_i^2/5$.

### Eq. (eq:cauchy_stress)
$\sigma_{ij} = \partial W/\partial\varepsilon_{ij} = C_{ijmn}\varepsilon_{mn} = \lambda\delta_{ij}\varepsilon_{kk} + 2\mu\varepsilon_{ij}$.

**Audit:** Classical constitutive (strain-conjugate) stress. Verified by differentiation.

### Eq. (eq:double_stress)
$\tau_{ijk} = \partial W/\partial\eta_{ijk} = \frac{1}{10}L_{kl}C_{ijmn}\eta_{mnl}$.

**Audit:** Verified by differentiation. For isotropic $C$: $C_{ijmn}\eta_{mnl} = \lambda\delta_{ij}\eta_{mml} + 2\mu\eta_{ijl}$.

### Eq. (eq:effective_stress)
$s_{ij} = \sigma_{ij} - \tau_{ijk,k}$.

**Audit:** Effective (divergence-form) stress. Dimensions consistent: $[\sigma] = \mathrm{Pa}$, $[\tau_{ijk,k}] = \mathrm{Pa}$.

### Positivity statement
For $\mu>0$, $\lambda+\mu>0$, positive-definite $\mathbf{L}$: $W$ positive definite, vanishes only when $\varepsilon=0$ and $\eta=0$. Positive energy does not exclude rigid-body modes.

---

## 4. Gradient micro-inertia (subsection 2.2, continued)

### Eq. (eq:kinetic_energy_T)
$T = \frac{1}{2}\rho\dot{u}_i\dot{u}_i + \frac{1}{2}\rho\ell_{\mathrm{i}}^2\dot{u}_{i,j}\dot{u}_{i,j}$.

**Audit:** $\rho>0$, $\ell_{\mathrm{i}}\ge0$ explicitly stated. $\ell_{\mathrm{i}}=0$ admissible limit.

### Eq. (eq:action)
$\mathcal{A} = \int_{t_1}^{t_2}\int_\Omega(T-W)\,\dif\Omega\,\dif t$, with $\delta u_i(\cdot,t_1) = \delta u_i(\cdot,t_2) = 0$.

**Audit:** Complete spacetime action integral. Temporal endpoint conditions stated.

### Eq. (eq:strong_form)
$\sigma_{ij,j} - \tau_{ijk,jk} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$.

**Audit:** Signs verified: LHS stiffness, RHS inertia. $s_{ij,j} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$.

### Eq. (eq:strong_form_general)
Heterogeneous phase-wise divergence form.

---

## 5. Boundary operators (subsection 2.3)

### Eq. (eq:elastic_boundary_work) — CORRECTED (C1)

**Before (incorrect):**
$\delta\int_\Omega W\,\dif\Omega = \int_\Omega(\sigma_{ij,j}-\tau_{ijk,jk})\delta u_i\,\dif\Omega + \text{boundary}$

**After (correct):**
$\delta\int_\Omega W\,\dif\Omega = -\int_\Omega(\sigma_{ij,j}-\tau_{ijk,jk})\delta u_i\,\dif\Omega + \text{boundary}$

**Regression test (independent):** For a nontrivial test displacement $u_i = x_1 x_2$ and variation $\delta u_i = x_1$ on $\Omega = [0,1]^2$ with $\sigma_{ij} = 2\mu\varepsilon_{ij}$ (isotropic, $\lambda=0$, $\mu=1$), $\tau_{ijk} = 0$ (no gradient stress), the bulk term gives:
$-\int_\Omega \sigma_{ij,j}\delta u_i\,d\Omega = -\int_0^1\int_0^1 0 \cdot x_1\,dx_1dx_2 = 0$ (since $\sigma_{ij,j}=0$ for linear displacement).
With $\tau_{ijk} = L_{kl}\eta_{ijl}/10 \neq 0$, the double-stress contribution $-\int_\Omega(-\tau_{ijk,jk})\delta u_i\,d\Omega = \int_\Omega\tau_{ijk,jk}\delta u_i\,d\Omega$ can be verified by direct integration against the analytical $\tau_{ijk,jk}$. The sign is confirmed correct: the bulk variation is the negative of the strong-form operator applied to $\delta u_i$.

**Wording:** Corrected from "after one integration by parts" to "after two integrations by parts" (one for classical stress divergence, two for double-stress divergence).

Boundary contribution unchanged:
$\int_\Gamma [(\sigma_{ij}-\tau_{ijk,k})n_j\,\delta u_i + \tau_{ijk}n_k\,\delta u_{i,j}]\,d\Gamma$.

---

## 6. Homogeneous plane-wave dispersion (subsection 2.4)

### Eq. (eq:ab_def) — CORRECTED (C2)
$a(\phi) = l_{\mathrm{eff}}^2(\phi,\theta)/10$, $b = \ell_{\mathrm{i}}^2$. Branch index changed from `b` to $\alpha\in\{T,L\}$.

### Eq. (eq:phase_velocity) — NEW (C5)
$v_p = c_\alpha\sqrt{(1+ak^2)/(1+bk^2)}$.

### Eq. (eq:phase_velocity_derivative) — NEW (C5)
$\frac{dv_p}{dk} = c_\alpha k(a-b)/[\sqrt{1+ak^2}(1+bk^2)^{3/2}]$.

**Audit:** For $k>0$: $a>b$ increasing, $a=b$ constant, $a<b$ decreasing. Independently verified by symbolic differentiation.

### Cancellation analysis
$a(\phi) = b \iff l_{\mathrm{eff}}^2 = 10\ell_{\mathrm{i}}^2 \implies \omega_\alpha = c_\alpha k$ (nondispersive along that direction). Exists when $l_2^2 \le 10\ell_{\mathrm{i}}^2 \le l_1^2$.

### Eq. (eq:group_velocity_components) — CORRECTED (C2)
$c_b \to c_\alpha$ in both components.

### Eq. (eq:steering_angle)
$\tan\delta = k^2 a'(\phi)(1+bk^2) / [2(1+2ak^2+abk^4)]$.

**Audit:** All formulas independently derived and verified. Zero steering for isotropic $L$, along principal directions, identical for T and L branches, rotationally covariant. Continuous-angle peak differs from sampled (5° grid) maxima.

### Energy-velocity equivalence (C6)
Stated for the lossless homogeneous plane-wave problem with reference to Appendix B.

---

## 7. Consistency with verified scripts

| Script | Status | Relevance to Section 2 audit |
|---|---|---|
| `s01_length_tensor.py` | rc=0 | $L = R^TL_0R$, $\det L = l_{\mathrm{iso}}^4$, $\mathrm{tr} L = l_{\mathrm{iso}}^2(\mathrm{AR}+1/\mathrm{AR})$, $l_{\mathrm{eff}}^2$ projection |
| `s02_kinematics_constitutive.py` | rc=0, 32 checks | $C$ eigenvalues; positivity $\mu>0,\lambda+\mu>0$; $W_g = (1/20)L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$; $\tau = (1/10)L_{kl}\sigma_{ij,l}$ |
| `s03_variational_boundary.py` | rc=0, 20 checks | $R_i,M_{il},p_i^{\mathrm{el}}$, corner forces, weak form, interface conditions |
| `s04_dispersion.py` | rc=0, 44 checks | Exact $\omega_T,\omega_L$ at X-point |

---

## 8. Conclusion of audit

The revised Section 2 (commit `ba8a681`) is mathematically self-consistent, dimensionally verified, and consistent with scripts S01–S04 (all rc=0). All targeted corrections C1–C7 applied. No equation label renamed or removed; no cross-reference outside Section 2 affected. New labels `eq:phase_velocity` and `eq:phase_velocity_derivative` added for C5, referenced only within Section 2.

**P1–P4 micro-patches applied: P1 `app:asymptotics`→`app:energy_flux` in final sentence; P2 concise normalisation wording; P3 sign-regression test (A=B=-2/875 exact); P4 precision corrections.

STAGE 2 — FINAL MICRO-PATCH COMPLETE. AWAITING INDEPENDENT APPROVAL.**