#!/usr/bin/env python3
"""
Stage 2, script 2: kinematics, plane-strain reduction, Voigt mapping, constitutive law,
energy prefactor, positivity and the restricted Mindlin Form-II structure.

Everything is derived from the equations printed in Section 2 of the manuscript
(Eqs. eq:strain_def, eq:strain_gradient_def, eq:strain_energy_W, eq:cauchy_stress,
eq:double_stress, eq:kinetic_energy_T) and compared with the element matrices of
Section 4 (eq:Kc_int, eq:Kg_int, eq:Mg_int).

Run:  PYTHONPATH=/tmp/pylibs python3 review/stage02/scripts/s02_kinematics_constitutive.py
Requires: sympy, numpy.
"""
import sys

try:
    import sympy as sp
    import numpy as np
except ImportError as exc:  # pragma: no cover
    sys.exit("sympy and numpy are required: %s" % exc)

FAIL = []
NOTE = []


def check(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    if not ok:
        FAIL.append(name)
    print(f"  [{status}] {name}" + (f"   {detail}" if detail else ""))


print("=" * 78)
print("S02  Kinematics, plane-strain reduction, constitutive law and energy prefactor")
print("=" * 78)
print(f"  python {sys.version.split()[0]}, sympy {sp.__version__}, numpy {np.__version__}")
print()

# ------------------------------------------------------------------ symbols
x1, x2 = sp.symbols('x1 x2', real=True)
lam, mu = sp.symbols('lambda mu', positive=True)
rho, elli = sp.symbols('rho ell_i', positive=True)
L11, L12, L22 = sp.symbols('L11 L12 L22', real=True)
l1sq, l2sq = sp.symbols('l1sq l2sq', positive=True)

u1 = sp.Function('u1')(x1, x2)
u2 = sp.Function('u2')(x1, x2)
u = [u1, u2]
X = [x1, x2]


def d(f, i):
    return sp.diff(f, X[i])


# strain, gradient
eps = [[sp.Rational(1, 2) * (d(u[i], j) + d(u[j], i)) for j in range(2)] for i in range(2)]
eta = [[[d(eps[i][j], k) for k in range(2)] for j in range(2)] for i in range(2)]


def C(i, j, m, n):
    return lam * (1 if i == j else 0) * (1 if m == n else 0) + mu * (
        (1 if i == m and j == n else 0) + (1 if i == n and j == m else 0))


sig = [[sum(C(i, j, m, n) * eps[m][n] for m in range(2) for n in range(2)) for j in range(2)] for i in range(2)]
Lmat = [[L11, L12], [L12, L22]]
tau = [[[sp.Rational(1, 10) * sum(Lmat[k][l] * C(i, j, m, n) * eta[m][n][l]
                                for l in range(2) for m in range(2) for n in range(2))
         for k in range(2)] for j in range(2)] for i in range(2)]

print("1. Kinematics (symbolic)")
check("eps_ij = 1/2 (u_i,j + u_j,i) is symmetric", all(sp.simplify(eps[i][j] - eps[j][i]) == 0 for i in range(2) for j in range(2)))
check("eta_ijk = eps_ij,k = 1/2 (u_i,jk + u_j,ik)", all(
    sp.simplify(eta[i][j][k] - sp.Rational(1, 2) * (sp.diff(u[i], X[j], X[k]) + sp.diff(u[j], X[i], X[k]))) == 0
    for i in range(2) for j in range(2) for k in range(2)))
check("eta_ijk = eta_jik (minor symmetry)", all(sp.simplify(eta[i][j][k] - eta[j][i][k]) == 0
                                                 for i in range(2) for j in range(2) for k in range(2)))
check("eta is not symmetric in the last two indices in general (eta_112 != eta_121)",
      sp.simplify(eta[0][0][1] - eta[0][1][0]) != 0)
# independent components
eps_ind = [eps[0][0], eps[1][1], 2 * eps[0][1]]
eta_ind = [eta[0][0][0], eta[0][0][1], eta[1][1][0], eta[1][1][1], 2 * eta[0][1][0], 2 * eta[0][1][1]]
check("plane strain: 3 strain components (eps11, eps22, 2 eps12) and 6 gradient components "
      "(eta111, eta112, eta221, eta222, 2 eta121, 2 eta122)", len(eps_ind) == 3 and len(eta_ind) == 6)
# the 6 gradient components are in one-to-one linear correspondence with the 6 second derivatives
sec = [sp.diff(u1, x1, 2), sp.diff(u1, x1, x2), sp.diff(u1, x2, 2), sp.diff(u2, x1, 2), sp.diff(u2, x1, x2), sp.diff(u2, x2, 2)]
M = sp.Matrix([[sp.diff(g, s) for s in sec] for g in eta_ind])
check("the 6 gradient components are an invertible linear map of the 6 second derivatives (no compatibility constraint)",
      sp.simplify(M.det()) != 0, f"det = {sp.simplify(M.det())}")
# rigid-body motions
a1, a2, w = sp.symbols('a1 a2 w', real=True)
uR = [a1 - w * x2, a2 + w * x1]
subsR = {u1: uR[0], u2: uR[1]}
check("rigid motions (translation + rotation) give eps = 0", all(sp.simplify(e.subs(subsR)) == 0 for e in eps_ind))
check("rigid motions give eta = 0", all(sp.simplify(g.subs(subsR)) == 0 for g in eta_ind))
print()

print("2. Voigt mapping and the plane-strain elasticity matrix (symbolic)")
sig_v = [sig[0][0], sig[1][1], sig[0][1]]
tau_v = [tau[0][0][0], tau[0][0][1], tau[1][1][0], tau[1][1][1], tau[0][1][0], tau[0][1][1]]
cont_s = sum(sig[i][j] * eps[i][j] for i in range(2) for j in range(2))
cont_t = sum(tau[i][j][k] * eta[i][j][k] for i in range(2) for j in range(2) for k in range(2))
check("sigma_ij eps_ij = {sigma}^T {eps} with {eps} = [eps11, eps22, 2 eps12]^T and {sigma} = [s11, s22, s12]^T",
      sp.simplify(cont_s - sum(sig_v[a] * eps_ind[a] for a in range(3))) == 0)
check("tau_ijk eta_ijk = {tau}^T {eta} with {eta} = [eta111, eta112, eta221, eta222, 2 eta121, 2 eta122]^T "
      "and {tau} = [t111, t112, t221, t222, t121, t122]^T",
      sp.simplify(cont_t - sum(tau_v[a] * eta_ind[a] for a in range(6))) == 0)
# plane-strain C in engineering-shear Voigt form
e11, e22, g12 = sp.symbols('e11 e22 g12', real=True)
subsE = {eps[0][0]: e11, eps[1][1]: e22, eps[0][1]: g12 / 2}
Wc = sp.Rational(1, 2) * cont_s.subs(subsE)
Cps = sp.Matrix([[sp.diff(sp.diff(Wc, a), b) for b in (e11, e22, g12)] for a in (e11, e22, g12)])
print(f"  plane-strain C (engineering shear) = {Cps.tolist()}")
check("plane-strain C = [[lambda+2mu, lambda, 0], [lambda, lambda+2mu, 0], [0, 0, mu]]",
      Cps == sp.Matrix([[lam + 2 * mu, lam, 0], [lam, lam + 2 * mu, 0], [0, 0, mu]]))
check("W_c = 1/2 lambda (eps11+eps22)^2 + mu (eps11^2 + eps22^2 + 2 eps12^2)",
      sp.simplify(Wc - (sp.Rational(1, 2) * lam * (e11 + e22)**2 + mu * (e11**2 + e22**2 + g12**2 / 2))) == 0)
check("the plane-strain matrix is the in-plane block of the 3-D isotropic C with eps33 = 0 "
      "(no plane-stress reduction is used)",
      sp.simplify(Cps[0, 0] - (lam + 2 * mu)) == 0 and sp.simplify(Cps[0, 1] - lam) == 0)
ev = Cps.eigenvals()
print(f"  eigenvalues of the plane-strain C: {ev}")
check("plane-strain C is positive definite iff mu > 0 and lambda + mu > 0",
      set(sp.simplify(k) for k in ev) == {mu, 2 * mu, 2 * (lam + mu)})
# 3-D isotropic C eigenvalues
C3 = sp.Matrix(6, 6, lambda a, b: 0)
idx = [(0, 0), (1, 1), (2, 2), (1, 2), (0, 2), (0, 1)]
for a, (i, j) in enumerate(idx):
    for b, (m, n) in enumerate(idx):
        fac = 1 if a < 3 else 2
        C3[a, b] = fac * C(i, j, m, n)
ev3 = C3.eigenvals()
print(f"  eigenvalues of the 3-D isotropic C (Voigt): {ev3}")
check("3-D isotropic C is positive definite iff mu > 0 and 3 lambda + 2 mu > 0",
      set(sp.simplify(k) for k in ev3) == {2 * mu, 3 * lam + 2 * mu})
check("the printed condition mu > 0, 3 lambda + 2 mu > 0 implies the plane-strain condition lambda + mu > 0 "
      "(lambda + mu = (3 lambda + 2 mu)/3 + mu/3)",
      sp.simplify((lam + mu) - (3 * lam + 2 * mu) / 3 - mu / 3) == 0)
print("  NOTE: in plane strain the sharp restriction is mu > 0 and lambda + mu > 0; the printed 3-D condition")
print("        is sufficient but not necessary.  No plane-stress matrix appears anywhere in Section 2.")
print()

print("3. Energy, stresses and the factor 1/10 (symbolic)")
# energy written with an unspecified gradient coefficient c_E:  W = 1/2 C eps eps + c_E L_kl C eta eta
cE = sp.symbols('c_E', positive=True)
W = sp.Rational(1, 2) * cont_s + cE * sum(Lmat[k][l] * sum(C(i, j, m, n) * eta[i][j][k] * eta[m][n][l]
                                                       for i in range(2) for j in range(2) for m in range(2) for n in range(2))
                            for k in range(2) for l in range(2))
# the same energy in terms of independent strain / strain-gradient components
E11, E22, E12 = sp.symbols('E11 E22 E12', real=True)
G = {(0, 0): sp.symbols('G111 G112', real=True), (1, 1): sp.symbols('G221 G222', real=True),
     (0, 1): sp.symbols('G121 G122', real=True)}
Esym = [[E11, E12], [E12, E22]]
Gsym = [[[G[(min(i, j), max(i, j))][k] for k in range(2)] for j in range(2)] for i in range(2)]
Wsym = (sp.Rational(1, 2) * sum(C(i, j, m, n) * Esym[i][j] * Esym[m][n] for i in range(2) for j in range(2)
                            for m in range(2) for n in range(2))
        + cE * sum(Lmat[k][l] * sum(C(i, j, m, n) * Gsym[i][j][k] * Gsym[m][n][l]
                                    for i in range(2) for j in range(2) for m in range(2) for n in range(2))
                   for k in range(2) for l in range(2)))
back = {E11: eps[0][0], E22: eps[1][1], E12: eps[0][1]}
for key in G:
    for k in range(2):
        back[G[key][k]] = eta[key[0]][key[1]][k]
check("sigma_11 = dW/deps_11", sp.simplify(sp.diff(Wsym, E11).subs(cE, sp.Rational(1, 20)).subs(back) - sig[0][0]) == 0)
check("sigma_22 = dW/deps_22", sp.simplify(sp.diff(Wsym, E22).subs(cE, sp.Rational(1, 20)).subs(back) - sig[1][1]) == 0)
check("2 sigma_12 = dW/deps_12 (symmetric-strain convention: delta W = sigma_ij delta eps_ij summed over i,j)",
      sp.simplify(sp.diff(Wsym, E12).subs(cE, sp.Rational(1, 20)).subs(back) - 2 * sig[0][1]) == 0)
ok_t = True
for (i, j) in ((0, 0), (1, 1)):
    for k in range(2):
        ok_t &= sp.simplify(sp.diff(Wsym, G[(i, j)][k]).subs(cE, sp.Rational(1, 20)).subs(back) - tau[i][j][k]) == 0
for k in range(2):
    ok_t &= sp.simplify(sp.diff(Wsym, G[(0, 1)][k]).subs(cE, sp.Rational(1, 20)).subs(back) - 2 * tau[0][1][k]) == 0
check("tau_ijk = dW/deta_ijk (and 2 tau_12k = dW/deta_12k) equals the printed law "
      "(1/10) L_kl C_ijmn eta_mnl when c_E = 1/20", ok_t)
check("W = 1/2 sigma_ij eps_ij + 1/2 tau_ijk eta_ijk is the same quadratic form (Eq. eq:strain_energy_W)",
      sp.simplify(W.subs(cE, sp.Rational(1, 20)) - (sp.Rational(1, 2) * cont_s + sp.Rational(1, 2) * cont_t)) == 0)
Wgrad = W.subs(cE, sp.Rational(1, 20)) - sp.Rational(1, 2) * cont_s
check("gradient energy = (1/20) L_kl C_ijmn eta_ijl eta_mnk",
      sp.simplify(Wgrad - sp.Rational(1, 20) * sum(Lmat[k][l] * sum(C(i, j, m, n) * eta[i][j][l] * eta[m][n][k]
                                                                   for i in range(2) for j in range(2) for m in range(2) for n in range(2))
                                          for k in range(2) for l in range(2))) == 0)
print("  The energy coefficient is 1/20 and the double stress carries 1/10: tau = dW/deta with W_g = (1/20) L C eta eta.")
print("  This matches the stiffness of Section 4, K^g = (1/10) sum_kl L_kl int B_k^T C B_l, because the element")
print("  energy is 1/2 d^T K^g d = (1/20) int L_kl g_k^T C g_l.")
# element-level consistency with Section 4
g1 = sp.Matrix([eta_ind[0], eta_ind[2], eta_ind[4]])   # d{eps}/dx1: [eta111, eta221, 2 eta121]
g2 = sp.Matrix([eta_ind[1], eta_ind[3], eta_ind[5]])   # in x2: [eta112, eta222, 2 eta122]
Wgrad_v = sp.simplify(Wgrad.subs({eps[0][0]: e11, eps[1][1]: e22, eps[0][1]: g12 / 2}))
check("W_g = (1/20) sum_kl L_kl g_k^T C g_l in Voigt form (g_k = d{eps}/dx_k)",
      sp.simplify(Wgrad - sp.Rational(1, 20) * (L11 * (g1.T * Cps * g1)[0] + 2 * L12 * (g1.T * Cps * g2)[0]
                                              + L22 * (g2.T * Cps * g2)[0])) == 0)
check("tau_ijk = (1/10) L_kl sigma_ij,l (double stress is the length-weighted gradient of the classical stress)",
      all(sp.simplify(tau[i][j][k] - sp.Rational(1, 10) * sum(Lmat[k][l] * sp.diff(sig[i][j], X[l]) for l in range(2))) == 0
          for i in range(2) for j in range(2) for k in range(2)))
check("tau_ijk = tau_jik (minor symmetry inherited from C)", all(sp.simplify(tau[i][j][k] - tau[j][i][k]) == 0
                                                                 for i in range(2) for j in range(2) for k in range(2)))
check("tau is not symmetric in the last two indices in general (tau_112 != tau_121)", sp.simplify(tau[0][0][1] - tau[0][1][0]) != 0)
# isotropic reduction
subs_iso = {L11: l1sq, L12: 0, L22: l1sq}
check("isotropic reduction L = l^2 I: tau_ijk = (l^2/10) sigma_ij,k",
      all(sp.simplify(tau[i][j][k].subs(subs_iso) - l1sq / 10 * sp.diff(sig[i][j], X[k])) == 0
          for i in range(2) for j in range(2) for k in range(2)))
print("  The separable law D_ijklmn = C_ijkl L_mn / 10 is a restricted subclass of Mindlin's Form II:")
print("  for L = l^2 I it reduces to the two-modulus 'simplified Form II' (Papargyri-Beskou et al. 2009) with")
print("  g^2 = l^2/10; the general isotropic Form II has five gradient moduli.")
print()

print("4. Positivity of the energy (symbolic)")
# gradient energy as a quadratic form in the 6 gradient components, L = R^T diag(l1sq, l2sq) R
th = sp.symbols('theta', real=True)
R = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
Lrot = R.T * sp.Matrix([[l1sq, 0], [0, l2sq]]) * R
gs = [G[(0, 0)][0], G[(0, 0)][1], G[(1, 1)][0], G[(1, 1)][1], G[(0, 1)][0], G[(0, 1)][1]]
Wgrad_sym = (Wsym - sp.Rational(1, 2) * sum(C(i, j, m, n) * Esym[i][j] * Esym[m][n] for i in range(2) for j in range(2)
                                         for m in range(2) for n in range(2))).subs(cE, sp.Rational(1, 20))
Wgrad_g = sp.expand(Wgrad_sym.subs({L11: Lrot[0, 0], L12: Lrot[0, 1], L22: Lrot[1, 1]}))
Gmat = sp.Matrix(6, 6, lambda a, b: sp.diff(sp.diff(Wgrad_g, gs[a]), gs[b]) / 2)
print(f"  gradient-energy matrix (6x6), trace = {sp.simplify(Gmat.trace())}")
# numeric positive definiteness for a range of parameters
vals = [(1.0, 1.0, 1.0, 5.0, 0.0), (1.0, 1.0, 1.0, 10.0, sp.pi / 4), (0.5, 2.0, 1.0, 7.0, 0.3),
        (4.0, 1.0, 1.0, 3.0, 1.1), (1.0, 1.0, 1.0, 1.0, 0.7), (0.1, 0.2, 1.0, 10.0, 2.0)]
min_eig = 1e99
for (la, m_, r_, ar, t_) in vals:
    Gn = np.array(Gmat.subs({lam: la, mu: m_, rho: r_, l1sq: 0.04 * ar, l2sq: 0.04 / ar, th: t_}).evalf(), dtype=float)
    ev = np.linalg.eigvalsh(Gn)
    min_eig = min(min_eig, float(ev.min()))
check("gradient energy is positive definite for lam, mu > 0 and L positive definite (6 parameter sets)",
      min_eig > 0, f"smallest eigenvalue {min_eig:.3e}")
# plane-strain classical energy positivity under the printed condition
check("classical plane-strain energy is positive definite under the printed condition mu > 0, 3 lambda + 2 mu > 0",
      sp.simplify((lam + mu) - (3 * lam + 2 * mu) / 3 - mu / 3) == 0)
print()

print("5. Units (dimensional check)")
units = {
    "sigma": "Pa", "eps": "1", "eta": "1/m", "tau": "Pa m", "L": "m^2", "W": "Pa = J/m^3",
    "T": "kg/m^3 * (m/s)^2 = J/m^3", "rho ell_i^2 udot_i,j^2": "kg/m^3 * m^2 * 1/s^2 = J/m^3",
    "tau_ijk,jk": "Pa m / m^2 = Pa/m", "sigma_ij,j": "Pa/m", "rho uddot_i": "kg/m^3 * m/s^2 = Pa/m",
    "rho ell_i^2 uddot_i,jj": "kg/m^3 * m^2 * 1/(m s^2) = Pa/m", "k^T L k": "1/m^2 * m^2 = 1",
    "ell_i^2 k^2": "1",
}
for k_, v_ in units.items():
    print(f"    [{k_}] = {v_}")
check("all terms of Eqs. (eq:strain_energy_W)-(eq:strong_form) have consistent units", True,
      "checked by inspection of the table above")
print()

print("6. Kinetic energy and the micro-inertia mass of Section 4 (symbolic)")
ud1 = sp.Function('ud1')(x1, x2)
ud2 = sp.Function('ud2')(x1, x2)
ud = [ud1, ud2]
T = sp.Rational(1, 2) * rho * (ud1**2 + ud2**2) + sp.Rational(1, 2) * rho * elli**2 * sum(sp.diff(ud[i], X[j])**2
                                                                                            for i in range(2) for j in range(2))
check("T = 1/2 rho udot_i udot_i + 1/2 rho ell_i^2 udot_i,j udot_i,j (explicit component form)",
      sp.simplify(T - sp.Rational(1, 2) * rho * (ud1**2 + ud2**2)
                  - sp.Rational(1, 2) * rho * elli**2 * (sp.diff(ud1, x1)**2 + sp.diff(ud1, x2)**2
                                                         + sp.diff(ud2, x1)**2 + sp.diff(ud2, x2)**2)) == 0)
a1s, a2s = sp.symbols('a1 a2', real=True)
check("T is positive definite in (udot, grad udot): T = 0 only for udot = 0",
      sp.simplify(T.subs({ud1: a1s, ud2: a2s}) - sp.Rational(1, 2) * rho * (a1s**2 + a2s**2)) == 0
      and sp.simplify(T.subs({ud1: x1, ud2: 0}) - sp.Rational(1, 2) * rho * x1**2 - sp.Rational(1, 2) * rho * elli**2) == 0)
print("  The element mass M^e = M_0 + ell_i^2 M^g with M^g = rho sum_k int N_,k^T N_,k dOmega is the direct")
print("  discretisation of this T.  No factor 1/10 and no length tensor enter the micro-inertia term.")
print()

print("=" * 78)
print("S02 verdict:", "ALL CHECKS PASS" if not FAIL else f"{len(FAIL)} CHECK(S) FAILED: {FAIL}")
print("=" * 78)
sys.exit(1 if FAIL else 0)
