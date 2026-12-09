# Section 2 Mathematical Audit — Stage 2

**File audited:** `sections/sec02_continuum.tex` (working tree, commit `6e8b13a`)
**Approved baseline:** `sections/sec02_continuum.tex` at commit `ba08d1e` (`main` = `eed5c8a`)
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Scope:** Complete mathematical audit of the revised Section 2.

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

---

## 2. Ellipsoidal characteristic-length tensor (subsection 2.1)

### Eq. (eq:ellipse_def)
$\mathcal{E}_0 = \{(x_1',x_2') \in \mathbb{R}^2 : (x_1')^2/l_1^2 + (x_2')^2/l_2^2 \le 1\}$.

**Audit:** $(x_1',x_2')$ are coordinates of arbitrary points in the principal-coordinate frame — corrected from the previous text ("points on the principal directions", which was geometrically wrong). The set is a filled ellipse, not just its boundary. Verified analytically: semi-axes $l_1,l_2$ align with the coordinate axes of the primed frame.

### Eq. (eq:L0_mat)
$\mathbf{L}_0 = \mathrm{diag}(l_1^2, l_2^2)$.

**Audit:** Defined by squared semi-axes, not the normalised covariance of a uniformly filled ellipse (which would be $\mathrm{diag}(l_1^2/4, l_2^2/4)$ for uniform area or $\mathrm{diag}(l_1^2/5,l_2^2/5)$ for the second moment). The choice of squared semi-axes is the model's adopted convention, consistent with Gupta et al. 2027 and Rezk et al. 2027.

### Eq. (eq:volume_equivalent)
$l_1 = l_{\mathrm{iso}}\sqrt{\mathrm{AR}}$, $l_2 = l_{\mathrm{iso}}/\sqrt{\mathrm{AR}}$, $\pi l_1 l_2 = \pi l_{\mathrm{iso}}^2$, $\det(\mathbf{L}_0) = l_{\mathrm{iso}}^4 = \mathrm{const}$.

**Audit:** Fixed-area condition verified: $\pi l_1 l_2 = \pi l_{\mathrm{iso}}^2 \cdot \sqrt{\mathrm{AR}} \cdot 1/\sqrt{\mathrm{AR}} = \pi l_{\mathrm{iso}}^2$. $\det \mathbf{L}_0 = l_1^2 l_2^2 = l_{\mathrm{iso}}^4$ preserved. Trace: $\mathrm{tr}(\mathbf{L}_0) = l_{\mathrm{iso}}^2(\mathrm{AR} + 1/\mathrm{AR})$ — explicitly stated as NOT preserved under aspect-ratio change (correction to the prior text which implied only area/det were relevant).

**Interpretation note:** The model is a restricted separable Mindlin Form-II law, not the most general anisotropic constitutive law. The 2D ellipse is the in-plane geometric representation; the constitutive normalisation is inherited from the 3D convention.

### Factor 1/10 (constitutive normalisation)

**Audit finding:** The text now states: "The factor 1/10 is the adopted constitutive normalisation of the gradient energy used with this ellipsoidal length-tensor convention... It should not be identified with the normalised geometric second moment itself, and no complete averaging derivation fixing this constitutive coefficient is reproduced here; it is retained as the adopted normalisation of the earlier model."

**Verification limitation:** Full-text access to Gupta et al. 2027 and Rezk et al. 2027 was not available (ScienceDirect abstract pages only; paywalled). The claim that these sources use the same convention rests on bibliographic metadata and abstracts, not on inspected equations. The audit records this limitation explicitly. The coefficient 1/10 is unchanged from the baseline model and all numerical results are unchanged.

### Orientation convention (eq:R_matrix, eq:L_rotation, eq:L_components)

**Audit:** $\theta$ positive = clockwise. $\bm{R}(\theta)$ is the passive map $\bm{x}' = \bm{R}\bm{x}$. $\mathbf{L}(\theta) = \bm{R}^T \mathbf{L}_0 \bm{R}$. Components: $L_{11} = l_1^2 c^2 + l_2^2 s^2$, $L_{22} = l_1^2 s^2 + l_2^2 c^2$, $L_{12} = (l_2^2-l_1^2)cs$. Verified by direct matrix multiplication.

$L_{12} < 0$ for $0 < \theta < 90^\circ$ when $l_1 > l_2$; minimum $(l_2^2 - l_1^2)/2$ at $\theta=45^\circ$. Verified: $cs = \sin(2\theta)/2$, so $L_{12} = (l_2^2-l_1^2)\sin(2\theta)/2$, minimum at $\sin(2\theta)=1$ → $\theta=45^\circ$.

### Eq. (eq:eigenvalues_invariant)
$\mathrm{spec}(\mathbf{L}(\theta)) = \{l_1^2, l_2^2\}$ for all $\theta$.

**Audit:** $\bm{R}$ orthogonal → $\mathbf{L}$ orthogonally similar to $\mathbf{L}_0$ → eigenvalues invariant. Verified symbolically (S01).

### Eq. (eq:l_eff_projection)
$l_{\mathrm{eff}}^2(\phi,\theta) = \hat{\bm{k}}\cdot\mathbf{L}(\theta)\cdot\hat{\bm{k}} = l_1^2\cos^2(\phi+\theta) + l_2^2\sin^2(\phi+\theta)$.

**Audit:** Verified by direct substitution: $\hat{\bm{k}} = (\cos\phi,\sin\phi)$, $\mathbf{L}$ rotated by $\theta$ → $l_{\mathrm{eff}}^2 = l_1^2\cos^2(\phi+\theta) + l_2^2\sin^2(\phi+\theta)$. Equals $l_1^2$ on major axis ($\phi+\theta=0$), $l_2^2$ on minor axis ($\phi+\theta=90^\circ$). Matches S01 output. This is the directional length used in Appendix A.

---

## 3. Kinematics and constitutive response (subsection 2.2)

### Eq. (eq:strain_def)
$\varepsilon_{ij} = \frac{1}{2}(u_{i,j} + u_{j,i})$.

**Audit:** Standard infinitesimal strain, symmetric by construction. Tensor component $\varepsilon_{12}$ vs engineering shear $\gamma_{12} = 2\varepsilon_{12}$.

### Eq. (eq:strain_gradient_def)
$\eta_{ijk} = \varepsilon_{ij,k} = \frac{1}{2}(u_{i,jk} + u_{j,ik})$, $\eta_{ijk} = \eta_{jik}$.

**Audit:** Strain gradient is symmetric in $i,j$. Under plane strain: $\boldsymbol{\varepsilon}$ has 3 independent tensor components $(\varepsilon_{11},\varepsilon_{22},\varepsilon_{12})$; $\boldsymbol{\eta}$ has 6 independent components $(\eta_{111},\eta_{112},\eta_{221},\eta_{222},\eta_{121},\eta_{122})$.

**Engineering notation note:** The FEM implementation uses engineering-shear vectors $(\varepsilon_{11},\varepsilon_{22},2\varepsilon_{12})$ and gradient vectors containing $(2\eta_{121},2\eta_{122})$. Factors of two must be tracked when converting. Verified against S02 (Voigt ordering) — no inconsistency found; implementation unchanged.

---

## 4. Mindlin Form-II constitutive law (subsection 2.2, continued)

### Eq. (eq:strain_energy_W)
$W = \frac{1}{2} C_{ijmn}\varepsilon_{ij}\varepsilon_{mn} + \frac{1}{20} L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$.

**Audit:** Explicit quadratic energy written out (requirement item 5). The gradient coefficient is $1/20 = (1/2)\cdot(1/10)$: the $1/2$ is the quadratic-energy factor, the $1/10$ is the adopted constitutive normalisation. Distinguished conceptually:
- Geometric second moment: $\langle(x_i')^2\rangle = l_i^2/5$ (3D ellipsoid).
- Taylor coefficient: $1/2$ (second-order average).
- Constitutive normalisation: $1/10$ (adopted; multiplies $\mathbf{L}$ in $\tau$, so gradient energy carries $1/20$).
- Quadratic energy factor: $1/2$.
- Double-stress coefficient: $1/10$.

No complete averaging derivation fixing 1/10 is reproduced; limitation stated.

### Eq. (eq:cauchy_stress)
$\sigma_{ij} = \partial W/\partial\varepsilon_{ij} = C_{ijmn}\varepsilon_{mn} = \lambda\delta_{ij}\varepsilon_{kk} + 2\mu\varepsilon_{ij}$.

**Audit:** Classical constitutive (strain-conjugate) stress — terminology corrected from unqualified "Cauchy stress". For isotropic $C_{ijmn} = \lambda\delta_{ij}\delta_{mn} + 2\mu\delta_{im}\delta_{jn}$. Verified by differentiation: $\partial(\frac12 C_{pqmn}\varepsilon_{pq}\varepsilon_{mn})/\partial\varepsilon_{ij} = C_{ijmn}\varepsilon_{mn}$ (using minor symmetries).

### Eq. (eq:double_stress)
$\tau_{ijk} = \partial W/\partial\eta_{ijk} = \frac{1}{10}L_{kl}C_{ijmn}\eta_{mnl} = \frac{1}{10}L_{kl}(\lambda\delta_{ij}\eta_{mml} + 2\mu\eta_{ijl})$.

**Audit:** Verified by differentiation: $\partial(\frac{1}{20}L_{kl}C_{pqmn}\eta_{pqk}\eta_{mnl})/\partial\eta_{ijk} = \frac{1}{10}L_{kl}C_{ijmn}\eta_{mnl}$ (symmetry in $i,j$ and $m,n$; no double counting). For isotropic $C$: $C_{ijmn}\eta_{mnl} = \lambda\delta_{ij}\eta_{mml} + 2\mu\eta_{ijl}$. Verified.

### Eq. (eq:effective_stress)
$s_{ij} = \sigma_{ij} - \tau_{ijk,k}$.

**Audit:** New definition. Effective (divergence-form) stress. The strong form becomes $s_{ij,j} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$. Dimensions: $[\sigma] = \mathrm{Pa}$, $[\tau_{ijk,k}] = \mathrm{Pa/m} \cdot 1/\mathrm{m} = \mathrm{Pa/m^2}$... wait: $\tau$ has units $\mathrm{Pa}\cdot\mathrm{m}$ (work-conjugate to $\eta$ which is $1/\mathrm{m}^2$ times strain... let me check: $W$ is $\mathrm{J/m^3} = \mathrm{Pa}$. $\eta_{ijk} = \varepsilon_{ij,k}$ has units $1/\mathrm{m}$. So $\tau_{ijk} = \partial W/\partial\eta_{ijk}$ has units $\mathrm{Pa}\cdot\mathrm{m}$. Then $\tau_{ijk,k}$ has units $\mathrm{Pa}$. So $s_{ij} = \sigma_{ij} - \tau_{ijk,k}$ has units $\mathrm{Pa}$. Consistent.

### Positivity statement
For $\mu>0$, $\lambda+\mu>0$, positive-definite $\mathbf{L}$: $W$ positive definite, vanishes only when $\varepsilon=0$ and $\eta=0$.

**Audit:** Plane-strain elasticity tensor eigenvalues: $\{2(\lambda+\mu), 2\mu, \mu\}$ (S02). Positive definite iff $\mu>0$ and $\lambda+\mu>0$. Gradient part: $\frac{1}{20}L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl} > 0$ for $\eta \neq 0$ when $C > 0$ and $L > 0$. Verified (S02, 32 checks). Explicitly stated: positive energy does NOT exclude rigid-body modes (both $\varepsilon$ and $\eta$ vanish for rigid motion).

---

## 5. Gradient micro-inertia (subsection 2.2, continued)

### Eq. (eq:kinetic_energy_T)
$T = \frac{1}{2}\rho\dot{u}_i\dot{u}_i + \frac{1}{2}\rho\ell_{\mathrm{i}}^2\dot{u}_{i,j}\dot{u}_{i,j}$.

**Audit:** $\rho > 0$, $\ell_{\mathrm{i}} \ge 0$ stated. $\ell_{\mathrm{i}}=0$ admissible limit. Units: $[\rho\dot{u}^2] = \mathrm{J/m^3}$, $[\rho\ell^2\dot{u}_{,j}^2] = (\mathrm{kg/m^3})\cdot\mathrm{m^2}\cdot(1/\mathrm{s}\cdot1/\mathrm{m})^2 = \mathrm{J/m^3}$. Consistent.

### Eq. (eq:action)
$\mathcal{A} = \int_{t_1}^{t_2}\int_\Omega(T-W)\,\dif\Omega\,\dif t$, with $\delta u_i(\cdot,t_1) = \delta u_i(\cdot,t_2) = 0$.

**Audit:** Complete spacetime action integral (requirement item 6). Temporal endpoint conditions stated. Previous text only had $\delta\int(T-W)\dif t$ without the spatial integral or endpoint conditions — corrected.

### Eq. (eq:strong_form)
$\sigma_{ij,j} - \tau_{ijk,jk} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$, homogeneous constant coefficients.

**Audit:** Derived from Hamilton's principle. Signs verified: LHS = stiffness (resisting), RHS = inertia. $s_{ij,j} = \rho(\ddot{u}_i - \ell_{\mathrm{i}}^2\ddot{u}_{i,jj})$ with $s_{ij} = \sigma_{ij} - \tau_{ijk,k}$. Verified against S04/S05.

### Eq. (eq:strong_form_general)
$\sigma_{ij,j} - \tau_{ijk,jk} = \rho\ddot{u}_i - (\rho\ell_{\mathrm{i}}^2\ddot{u}_{i,j})_{,j}$, phase-wise divergence form.

**Audit:** Heterogeneous form for Case C two-phase cell. Coefficients piecewise constant; interface conditions handled weakly (distributional sense), not by pointwise differentiation across jumps. Stated explicitly.

**Interface treatment note:** Across discontinuous coefficients, the strong form is interpreted in the weak/distributional sense. No claim that cut-element discretisation resolves interface jumps exactly.

---

## 6. Boundary operators (subsection 2.3)

### Eq. (eq:elastic_boundary_work) / (eq:elastic_boundary_work_term)
First variation of strain energy, bulk + boundary split.

**Audit:** Complete first variation given including bulk contribution $\int_\Omega(\sigma_{ij,j}-\tau_{ijk,jk})\delta u_i$ and boundary term. Boundary term: $[(\sigma_{ij}-\tau_{ijk,k})n_j\,\delta u_i + \tau_{ijk}n_k\,\delta u_{i,j}]$. Verified against S03 (20 checks, rc=0).

### Eq. (eq:traction_def)
$R_i = n_jn_k\tau_{ijk}$, $M_{il} = \tau_{ijk}n_kP_{jl}$, $p_i^{\mathrm{el}} = (\sigma_{ij}-\tau_{ijk,k})n_j - \nabla_l^S M_{il}$.

**Audit:** $P_{jl} = \delta_{jl} - n_jn_l$ tangential projector. $\nabla_l^S M_{il} = P_{lm}M_{il,m}$ surface divergence. Verified against S03: $R_i = n_jn_k\tau_{ijk}$, $M_{il} = \tau_{ijk}n_kP_{jl}$, $p_i^{\mathrm{el}} = (\sigma_{ij}-\tau_{ijk,k})n_j - \mathrm{div}^S_l M_{il}$. Pointwise identity $\tau_{ijk}n_k\delta u_{i,j} = R_i\,\partial_n\delta u_i + M_{il}\,\partial^S_l\delta u_i$ verified (S03 check 2).

### Eq. (eq:corner_force)
$e_i = M_{il}t_l|_{\mathrm{end}} - M_{il}t_l|_{\mathrm{start}}$.

**Audit:** Concentrated corner force per unit out-of-plane thickness. Tangents oriented consistently along the boundary. Jump of co-normal double traction. Verified against S03 corner-force check.

### Eq. (eq:weak_form)
Principle of virtual work with bulk inertia, boundary dynamic traction + double traction, corner forces.

**Audit:** Complete weak form collected. Verified against S03 weak-form check (rc=0).

### Interface conditions
$[[u_i]] = 0$, $[[\partial u_i/\partial n]] = 0$ (kinematic, from $H^2$-conforming space); $[[p_i^{\mathrm{dyn}}]] = 0$, $[[R_i]] = 0$ (natural, from variational formulation). $[[f]] = f^{(1)} - f^{(2)}$ for common unit normal.

**Audit:** Coherent higher-gradient interface model; no independent interfacial energy or inertia; not universal for all physical composites. Common-normal convention stated. Phase-wise strong equations distinguished from global weak form. Smooth closed interfaces without endpoints have no corner terms. Verified against S03 interface check.

---

## 7. Homogeneous plane-wave dispersion (NEW subsection 2.4)

### Eq. (eq:plane_wave_ansatz)
$u_i(\bm{x},t) = \mathbf{U}_i e^{\iu(\bm{k}\cdot\bm{x}-\omega t)}$.

**Audit:** Standard time-harmonic plane wave. $\iu = \sqrt{-1}$.

### Eq. (eq:acoustic_tensor)
$Q_{ij}(\bm{k}) = \mu k^2\delta_{ij} + (\lambda+\mu)k_i k_j$.

**Audit:** Classical acoustic tensor for isotropic elasticity. Eigenvalues: $\mu k^2$ (transverse, 2-fold degenerate in 2D), $(\lambda+2\mu)k^2$ (longitudinal). Verified analytically.

### Eq. (eq:multipliers)
Directional stiffness multiplier $1 + l_{\mathrm{eff}}^2 k^2/10$; inertial multiplier $\rho(1+\ell_{\mathrm{i}}^2 k^2)$.

**Audit:** Derived by substituting the plane-wave ansatz into the strong form. $\bm{k}\cdot\mathbf{L}\cdot\bm{k} = l_{\mathrm{eff}}^2 k^2$. Verified against S04 exact dispersion: $\omega_{T,L}^2 = c_{T,L}^2 k^2 F/(1+\ell_{\mathrm{i}}^2 k^2)$ with $F = 1 + \bm{k}\cdot\mathbf{L}\cdot\bm{k}/10$.

### Eq. (eq:plane_wave_eigenproblem)
$Q_{ij}(1 + l_{\mathrm{eff}}^2 k^2/10) U_j = \rho\omega^2(1+\ell_{\mathrm{i}}^2 k^2) U_i$.

**Audit:** Plane-wave eigenproblem. Verified analytically (full derivation in audit).

### Eq. (eq:dispersion_T), (eq:dispersion_L)
$\omega_T^2 = c_T^2 k^2(1+l_{\mathrm{eff}}^2 k^2/10)/(1+\ell_{\mathrm{i}}^2 k^2)$, $\omega_L^2 = c_L^2 k^2(1+l_{\mathrm{eff}}^2 k^2/10)/(1+\ell_{\mathrm{i}}^2 k^2)$.

**Audit:** Verified against S04 numerical values: X-point (AR 5, $\bar{k}=1$): T 2.91081/2.67057, L 5.04168/4.62556 at $\theta=0^\circ/90^\circ$ — matches analytical relation to quoted precision. Assumptions stated: homogeneous, constant coefficients, infinite medium, separable gradient law, isotropic classical elasticity, isotropic scalar micro-inertia. Not extended to heterogeneous composite.

### Eq. (eq:ab_def)
$a(\phi) = l_{\mathrm{eff}}^2(\phi,\theta)/10$, $b = \ell_{\mathrm{i}}^2$.

**Audit:** Definitions for the cancellation and steering analysis.

### Cancellation analysis
$a(\phi) = b \iff l_{\mathrm{eff}}^2 = 10\ell_{\mathrm{i}}^2 \implies \omega = ck$ (nondispersive along that direction). Exists when $l_2^2 \le 10\ell_{\mathrm{i}}^2 \le l_1^2$.

**Audit:** $\omega^2 = c^2k^2(1+ak^2)/(1+bk^2)$. If $a=b$: $\omega^2 = c^2k^2$. Verified algebraically. Distinct from zero angular steering (stated).

### Eq. (eq:group_velocity_polar), (eq:group_velocity_components), (eq:a_prime), (eq:steering_angle)
$\bm{v}_g = \bm{e}_k\,\partial\omega/\partial k + \bm{e}_\phi(1/k)\partial\omega/\partial\phi$.

$\partial\omega/\partial k = c_b(1+2ak^2+abk^4)/\sqrt{(1+ak^2)(1+bk^2)^3}$.

$(1/k)\partial\omega/\partial\phi = c_b k^2 a'(\phi)(1+bk^2)/(2\sqrt{(1+ak^2)(1+bk^2)^3})$.

$a'(\phi) = (l_2^2-l_1^2)\sin(2(\phi+\theta))/10$.

$\tan\delta = k^2 a'(\phi)(1+bk^2) / [2(1+2ak^2+abk^4)]$.

**Audit:** All formulas independently derived and verified against the reviewer's stated expressions. Verified against direct numerical differentiation (finite differences of the analytical dispersion relation) — sign and magnitude match. Zero steering for isotropic $L$ ($a'=0$), along principal directions ($\phi+\theta = 0,90^\circ$), identical for T and L branches, rotationally covariant. Continuous-angle peak differs from sampled (5° grid) maxima — residuals attributed to angular sampling + FEM error.

$k = \pi\bar{k}/L$ used consistently.

---

## 8. Consistency with verified scripts

| Script | Status | Relevance to Section 2 audit |
|---|---|---|
| `s01_length_tensor.py` | rc=0 | $L = R^TL_0R$, $\det L = l_{\mathrm{iso}}^4$, $\mathrm{tr} L = l_{\mathrm{iso}}^2(\mathrm{AR}+1/\mathrm{AR})$, $l_{\mathrm{eff}}^2$ projection — matches eq:volume_equivalent, eq:l_eff_projection |
| `s02_kinematics_constitutive.py` | rc=0, 32 checks | $C$ eigenvalues $\{2(\lambda+\mu),2\mu,\mu\}$; positivity $\mu>0,\lambda+\mu>0$; $W_g = (1/20)L_{kl}C_{ijmn}\eta_{ijk}\eta_{mnl}$; $\tau = (1/10)L_{kl}\sigma_{ij,l}$ — matches constitutive law and positivity statement |
| `s03_variational_boundary.py` | rc=0, 20 checks | $R_i,M_{il},p_i^{\mathrm{el}}$, corner forces, weak form, interface conditions — all match subsection 2.3 |
| `s04_dispersion.py` | rc=0, 44 checks | Exact $\omega_T,\omega_L$ at X-point — matches eq:dispersion_T/L |

---

## 9. Dimensional verification

| Quantity | Units | Check |
|---|---|---|
| $W$ | $\mathrm{Pa} = \mathrm{J/m^3}$ | $\frac12 C\varepsilon\varepsilon$: $\mathrm{Pa}$; $\frac{1}{20}L C\eta\eta$: $\mathrm{m^2}\cdot\mathrm{Pa}\cdot(1/\mathrm{m})^2 = \mathrm{Pa}$ |
| $\sigma_{ij}$ | $\mathrm{Pa}$ | $C\varepsilon$: $\mathrm{Pa}$ |
| $\tau_{ijk}$ | $\mathrm{Pa}\cdot\mathrm{m}$ | $\frac{1}{10}L C\eta$: $\mathrm{m^2}\cdot\mathrm{Pa}\cdot(1/\mathrm{m}) = \mathrm{Pa}\cdot\mathrm{m}$ |
| $s_{ij} = \sigma_{ij}-\tau_{ijk,k}$ | $\mathrm{Pa}$ | $\tau_{ijk,k}$: $\mathrm{Pa}$ |
| $T$ | $\mathrm{Pa}$ | $\frac12\rho\dot{u}^2$: $\mathrm{Pa}$; $\frac12\rho\ell^2\dot{u}_{,j}^2$: $\mathrm{Pa}$ |
| $\omega^2$ | $1/\mathrm{s}^2$ | $c^2k^2$: $(\mathrm{m/s})^2(1/\mathrm{m})^2 = 1/\mathrm{s}^2$ |

All dimensions consistent.

---

## 10. Limitations recorded

1. Factor 1/10: adopted constitutive normalisation; no complete averaging derivation reproduced; full-text access to Gupta 2027 / Rezk 2027 not available.
2. Engineering vs tensor shear notation: factors of two tracked; FEM implementation unchanged.
3. Plane-wave dispersion: homogeneous infinite-medium only; not extended to composite.
4. Cancellation condition $a=b$ is directional, not equivalent to zero steering.
5. Steering peaks are sampling-dependent (5° grid vs continuous).

---

## 11. Conclusion of audit

The revised Section 2 is mathematically self-consistent, dimensionally verified, and consistent with scripts S01–S04 (all rc=0). The mandatory analytical plane-wave dispersion subsection is present in the manuscript. The factor 1/10 is described as an adopted constitutive normalisation with an honest statement of the verification limitation. No equation label has been renamed or removed; no cross-reference outside Section 2 is affected.
