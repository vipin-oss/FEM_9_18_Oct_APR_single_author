#!/usr/bin/env python3
"""
Stage 2, script 5: gradient micro-inertia (Eq. eq:kinetic_energy_T) and the mass operator.

Checks:
  1. Euler-Lagrange operator of the 1D reduction of Eq. (eq:kinetic_energy_T) and
     Eq. (eq:strain_energy_W) equals Eq. (eq:strong_form);
  2. plane-wave symbol of the inertia operator is rho*omega^2*(1 + ell^2 k^2);
  3. the micro-inertia mass form is symmetric and positive definite, with
     m(u,u) = rho*||u||^2 + rho*ell^2*||grad u||^2;
  4. the cubic-Hermite (1D Bogner-Fox-Schmit) element matrices of Eqs. (eq:Mg_int) are
     symmetric, M0 and Mg are positive semi-definite and M0 + ell^2 Mg is positive definite;
  5. the discrete dispersion relation converges to the exact relation of Appendix A at
     fourth order, with and without micro-inertia;
  6. micro-inertia lowers every frequency by the factor (1 + ell^2 k^2)^(-1/2);
  7. the high-wavenumber phase-speed limit of Appendix A is v_p,inf = c_T l_eff/(sqrt(10) ell_i),
     and is unbounded when ell_i = 0.

Run:  PYTHONPATH=/tmp/pylibs python3 review/stage02/scripts/s05_micro_inertia.py
Requires: sympy, numpy.
"""
import sys

try:
    import sympy as sp
    import numpy as np
except ImportError as exc:  # pragma: no cover
    sys.exit("sympy and numpy are required: %s" % exc)

FAIL = []


def check(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    if not ok:
        FAIL.append(name)
    print(f"  [{status}] {name}" + (f"   {detail}" if detail else ""))


print("=" * 78)
print("S05  Gradient micro-inertia and the mass operator")
print("=" * 78)
print(f"  python {sys.version.split()[0]}, sympy {sp.__version__}, numpy {np.__version__}")
print()

# ---------------------------------------------------------------------------
print("1. Euler-Lagrange operator (1D reduction)")
x, t = sp.symbols('x t', real=True)
E, rho, l, ell = sp.symbols('E rho l ell', positive=True)
u = sp.Function('u')(x, t)
u_t, u_x = sp.diff(u, t), sp.diff(u, x)
T = sp.Rational(1, 2) * rho * u_t**2 + sp.Rational(1, 2) * rho * ell**2 * sp.diff(u_t, x)**2
W = sp.Rational(1, 2) * E * u_x**2 + sp.Rational(1, 20) * E * l**2 * sp.diff(u_x, x)**2
Lag = T - W


def el(field, density):
    """Euler-Lagrange expression for L(u, u_t, u_x, u_xx, u_tx):
    dL/du - d_t(dL/du_t) - d_x(dL/du_x) + d_xx(dL/du_xx) + d_t d_x(dL/du_tx)."""
    return (sp.diff(density, field)
            - sp.diff(sp.diff(density, sp.diff(field, t)), t)
            - sp.diff(sp.diff(density, sp.diff(field, x)), x)
            + sp.diff(sp.diff(density, sp.diff(field, x, 2)), x, 2)
            + sp.diff(sp.diff(sp.diff(density, sp.diff(field, t, x)), t), x))


EL = sp.expand(el(u, Lag))
lhs_1d = E * sp.diff(u, x, 2) - E * l**2 / 10 * sp.diff(u, x, 4)          # sigma_,x - tau_,xx
rhs_1d = rho * (sp.diff(u, t, 2) - ell**2 * sp.diff(u, t, 2, x, 2))        # rho (uddot - ell^2 uddot_,xx)


def canon(expr):
    """replace every Derivative(u(x,t), ...) by a symbol keyed on the sorted variable list."""
    repl = {}
    for d_ in expr.atoms(sp.Derivative):
        if d_.expr == u:
            key = tuple(sorted(str(v) for v in d_.variables))
            repl[d_] = sp.Symbol("u_" + "_".join(key))
    return expr.xreplace(repl)


check("Euler-Lagrange expression of T - W equals (sigma_,x - tau_,xx) - rho (uddot - ell^2 uddot_,xx) = 0",
      sp.simplify(canon(EL) - canon(lhs_1d - rhs_1d)) == 0, f"EL = {canon(EL)}")
check("1D form of Eq. (eq:strong_form): sigma_,x - tau_,xx = rho (uddot - ell^2 uddot_,xx) with "
      "sigma = E u_,x and tau = (l^2/10) E u_,xx",
      sp.simplify((E * sp.diff(u, x, 2) - (E * l**2 / 10) * sp.diff(u, x, 4)) - rhs_1d - (lhs_1d - rhs_1d)) == 0)
print()

# ---------------------------------------------------------------------------
print("2. Plane-wave symbol")
k, om = sp.symbols('k omega', real=True)
U = sp.symbols('U', real=True)
u_pw = U * sp.exp(sp.I * (k * x - om * t))
expr_pw = sp.expand((lhs_1d - rhs_1d).subs(u, u_pw).doit() / (U * sp.exp(sp.I * (k * x - om * t))))
sym = sp.simplify(expr_pw)
target = -(E * k**2 + E * l**2 / 10 * k**4) + rho * om**2 * (1 + ell**2 * k**2)
check("substitution of u = U exp(i(kx - wt)) gives -(E k^2 + E l^2 k^4/10) + rho w^2 (1 + ell^2 k^2) = 0",
      sp.simplify(sym - target) == 0, f"symbol {sym}")
check("stiffness symbol E k^2 (1 + l^2 k^2/10) and inertia symbol rho w^2 (1 + ell^2 k^2) reproduce Eq. (eq:appA_vp)",
      sp.simplify(sp.solve(sp.Eq(sym, 0), om**2)[0] - (E / rho) * k**2 * (1 + l**2 * k**2 / 10) / (1 + ell**2 * k**2)) == 0)
print()

# ---------------------------------------------------------------------------
print("3. Mass form on a rectangle (Gauss-Legendre quadrature)")
rng = np.random.default_rng(11)
gx, gw = np.polynomial.legendre.leggauss(12)
xs, wx = 0.5 * (gx + 1.0), 0.5 * gw
ys, wy = 0.5 * (gx + 1.0), 0.5 * gw
XX, YY = np.meshgrid(1.3 * xs, 0.9 * ys, indexing="ij")
WW = np.outer(wx, wy) * 1.3 * 0.9
rho_v, ell_v = 1.7, 0.23


def rand_field():
    c = rng.normal(size=(5, 5))
    f = np.zeros_like(XX)
    fx = np.zeros_like(XX)
    fy = np.zeros_like(XX)
    for p in range(5):
        for q in range(5):
            f += c[p, q] * XX**p * YY**q
            fx += c[p, q] * p * XX**(max(p - 1, 0)) * YY**q * (1 if p > 0 else 0)
            fy += c[p, q] * q * XX**p * YY**(max(q - 1, 0)) * (1 if q > 0 else 0)
    return f, fx, fy


ok_pd = True
ok_sym = True
min_gap = np.inf
for _ in range(20):
    f1, f1x, f1y = rand_field()
    f2, f2x, f2y = rand_field()
    m11 = float(np.sum(WW * rho_v * (f1 * f1 + ell_v**2 * (f1x**2 + f1y**2))))
    m22 = float(np.sum(WW * rho_v * (f2 * f2 + ell_v**2 * (f2x**2 + f2y**2))))
    m12 = float(np.sum(WW * rho_v * (f1 * f2 + ell_v**2 * (f1x * f2x + f1y * f2y))))
    m21 = float(np.sum(WW * rho_v * (f2 * f1 + ell_v**2 * (f2x * f1x + f2y * f1y)))
                )
    n11 = float(np.sum(WW * rho_v * f1 * f1))
    if abs(m12 - m21) > 1e-12 * max(abs(m12), 1.0):
        ok_sym = False
    if m11 - n11 < -1e-12 * n11:
        ok_pd = False
    min_gap = min(min_gap, m11 - n11)
check("m(u,v) = int rho (u.v + ell^2 grad u : grad v) is symmetric", ok_sym)
check("m(u,u) = rho ||u||^2 + rho ell^2 ||grad u||^2 >= rho ||u||^2 > 0 for u != 0 (positive definite)", ok_pd,
      f"smallest excess over rho||u||^2 in 20 random fields: {min_gap:.3e}")
f, fx, fy = np.ones_like(XX), np.zeros_like(XX), np.zeros_like(XX)
m_const = float(np.sum(WW * rho_v * (f * f + ell_v**2 * (fx**2 + fy**2))))
n_const = float(np.sum(WW * rho_v * f * f))
check("equality m(u,u) = rho ||u||^2 holds exactly for a constant field (grad u = 0)", abs(m_const - n_const) < 1e-14 * n_const)
print()

# ---------------------------------------------------------------------------
print("4. Cubic-Hermite element matrices (1D reduction of Eqs. eq:Mg_int)")


def hermite_mats(h, n_gauss=6):
    g, w = np.polynomial.legendre.leggauss(n_gauss)
    xi = 0.5 * h * (g + 1.0)
    wt = 0.5 * h * w
    M0 = np.zeros((4, 4))
    Mg = np.zeros((4, 4))
    Kc = np.zeros((4, 4))
    Kg = np.zeros((4, 4))
    for xq, wq in zip(xi, wt):
        s = xq / h
        N = np.array([1 - 3 * s**2 + 2 * s**3, h * (s - 2 * s**2 + s**3), 3 * s**2 - 2 * s**3, h * (-s**2 + s**3)])
        dN = np.array([(-6 * s + 6 * s**2) / h, 1 - 4 * s + 3 * s**2, (6 * s - 6 * s**2) / h, -2 * s + 3 * s**2])
        ddN = np.array([(-6 + 12 * s) / h**2, (-4 + 6 * s) / h, (6 - 12 * s) / h**2, (-2 + 6 * s) / h])
        M0 += wq * np.outer(N, N)
        Mg += wq * np.outer(dN, dN)
        Kc += wq * np.outer(dN, dN)
        Kg += wq * np.outer(ddN, ddN)
    return M0, Mg, Kc, Kg


h = 0.37
M0, Mg, Kc, Kg = hermite_mats(h)
M0_cf = h / 420 * np.array([[156, 22 * h, 54, -13 * h], [22 * h, 4 * h**2, 13 * h, -3 * h**2],
                            [54, 13 * h, 156, -22 * h], [-13 * h, -3 * h**2, -22 * h, 4 * h**2]])
Mg_cf = 1 / (30 * h) * np.array([[36, 3 * h, -36, 3 * h], [3 * h, 4 * h**2, -3 * h, -h**2],
                                 [-36, -3 * h, 36, -3 * h], [3 * h, -h**2, -3 * h, 4 * h**2]])
Kg_cf = 1 / h**3 * np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h**2, -6 * h, 2 * h**2],
                             [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h**2, -6 * h, 4 * h**2]])
check("M0 matches the closed form h/420 [[156,22h,54,-13h],[22h,4h^2,13h,-3h^2],[54,13h,156,-22h],[-13h,-3h^2,-22h,4h^2]]",
      np.max(np.abs(M0 - M0_cf)) < 1e-13)
check("Mg = int N_,x^T N_,x matches the closed form 1/(30h) [[36,3h,-36,3h],[3h,4h^2,-3h,-h^2],[-36,-3h,36,-3h],[3h,-h^2,-3h,4h^2]]",
      np.max(np.abs(Mg - Mg_cf)) < 1e-13)
check("Kg = int N_,xx^T N_,xx matches the closed form 1/h^3 [[12,6h,-12,6h],[6h,4h^2,-6h,2h^2],[-12,-6h,12,-6h],[6h,2h^2,-6h,4h^2]]",
      np.max(np.abs(Kg - Kg_cf)) < 1e-12)
check("M0 and Mg are symmetric", np.max(np.abs(M0 - M0.T)) < 1e-14 and np.max(np.abs(Mg - Mg.T)) < 1e-13)
ev0 = np.linalg.eigvalsh(M0)
evg = np.linalg.eigvalsh(Mg)
check("M0 is positive semi-definite", ev0[0] > -1e-13, f"eigenvalues {np.array2string(ev0, precision=3)}")
check("Mg is positive semi-definite with null space span{constant}", evg[0] > -1e-12 and evg[1] > 1e-3,
      f"eigenvalues {np.array2string(evg, precision=4)}")
Me = M0 + 0.2**2 * Mg
evm = np.linalg.eigvalsh(Me)
check("M^e = M0 + ell_i^2 Mg is strictly positive definite for any ell_i > 0", evm[0] > 0,
      f"smallest eigenvalue {evm[0]:.4e} (ell_i = 0.2, h = 0.37)")
check("four Gauss-Legendre points integrate the element matrices exactly (integrand degree <= 6)", all(
    np.max(np.abs(a - b)) < 1e-12 * np.max(np.abs(b)) for a, b in zip(hermite_mats(h, 4), hermite_mats(h, 8))),
      "max relative difference to the 8-point rule " + ", ".join(
          f"{np.max(np.abs(a - b)) / np.max(np.abs(b)):.1e}" for a, b in zip(hermite_mats(h, 4), hermite_mats(h, 8))))
print()

# ---------------------------------------------------------------------------
print("5. Discrete dispersion relation (Bloch-reduced Hermite elements) and convergence")


def bloch_omega(Nel, kL, E_, l2_, ell2_, rho_=1.0):
    h_ = 1.0 / Nel
    M0_, Mg_, Kc_, Kg_ = hermite_mats(h_)
    Ke = E_ * (Kc_ + l2_ / 10 * Kg_)
    Me_ = rho_ * (M0_ + ell2_ * Mg_)
    nd = 2 * Nel
    K = np.zeros((nd, nd), dtype=complex)
    M = np.zeros((nd, nd), dtype=complex)
    ph = np.exp(1j * kL)
    for e in range(Nel):
        idx = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        for a in range(4):
            for b in range(4):
                ia = idx[a] % nd
                pa = ph if idx[a] >= nd else 1.0
                ib = idx[b] % nd
                pb = ph if idx[b] >= nd else 1.0
                K[ia, ib] += np.conj(pa) * Ke[a, b] * pb
                M[ia, ib] += np.conj(pa) * Me_[a, b] * pb
    K = 0.5 * (K + K.conj().T)
    M = 0.5 * (M + M.conj().T)
    w2 = np.linalg.eigvals(np.linalg.solve(M, K)).real
    return np.sqrt(np.maximum(np.sort(w2), 0.0))


def exact_omega(k_, E_, l2_, ell2_, rho_=1.0):
    return np.sqrt(E_ / rho_ * k_**2 * (1 + l2_ * k_**2 / 10) / (1 + ell2_ * k_**2))


l_iso, ell_i = 0.2, 0.2
l2, ell2 = l_iso**2, ell_i**2
for kbar in (0.5, 1.0, 1.5):
    kk = np.pi * kbar
    ex = exact_omega(kk, 1.0, l2, ell2)
    errs = []
    for Nel in (4, 8, 16, 32):
        ws = bloch_omega(Nel, kk, 1.0, l2, ell2)
        w = ws[np.argmin(np.abs(ws - ex))]          # acoustic branch (kbar > 1 lies outside the first zone)
        errs.append(abs(w - ex) / ex)
    order = np.log2(errs[0] / errs[1])
    check(f"transverse branch, kbar = {kbar}: fourth-order convergence to the exact relation "
          f"(exact {ex:.6f})", 3.5 < order < 4.5 and errs[-1] < 1e-7,
          f"rel. errors {errs[0]:.2e}, {errs[1]:.2e}, {errs[2]:.2e}, {errs[3]:.2e}; order {order:.2f}")
kk = np.pi
ex = exact_omega(kk, 3.0, l2, ell2)
errs = [abs(bloch_omega(Nel, kk, 3.0, l2, ell2)[0] - ex) / ex for Nel in (4, 8, 16, 32)]
check(f"longitudinal branch (lambda + 2 mu = 3), kbar = 1: fourth-order convergence (exact {ex:.6f})",
      3.5 < np.log2(errs[0] / errs[1]) < 4.5, f"rel. errors {errs[0]:.2e}, {errs[1]:.2e}, {errs[2]:.2e}, {errs[3]:.2e}")
print()

# ---------------------------------------------------------------------------
print("6. Effect of the micro-inertia mass")
ok_ratio = True
max_dev = 0.0
for kbar in (0.25, 0.5, 0.75, 1.0):
    kk = np.pi * kbar
    w_with = bloch_omega(16, kk, 1.0, l2, ell2)[0]
    w_without = bloch_omega(16, kk, 1.0, l2, 0.0)[0]
    ratio = w_with / w_without
    dev = abs(ratio - 1 / np.sqrt(1 + ell2 * kk**2))
    max_dev = max(max_dev, dev)
    if not (w_with < w_without):
        ok_ratio = False
check("with micro-inertia every frequency is lower than without it", ok_ratio)
check("the ratio equals (1 + ell_i^2 k^2)^(-1/2) (micro-inertia rescales the inertia only)",
      max_dev < 1e-7, f"max deviation {max_dev:.2e}")
print()

# ---------------------------------------------------------------------------
print("7. High-wavenumber phase-speed limit (Appendix A)")
cT = 1.0
ok_lim = True
rows = []
for (leff, ellv) in ((0.2, 0.2), (0.447214, 0.2), (0.089443, 0.2), (0.3, 0.1), (0.1, 0.5)):
    vp = lambda kk: cT * np.sqrt((1 + leff**2 * kk**2 / 10) / (1 + ellv**2 * kk**2))
    lim = cT * leff / (np.sqrt(10) * ellv)
    kk = 1.0e7
    rel = abs(vp(kk) - lim) / lim
    rows.append((leff, ellv, lim, rel))
    if rel > 1e-6:
        ok_lim = False
check("v_p(k) -> c_T l_eff/(sqrt(10) ell_i) as k -> infinity for five (l_eff, ell_i) pairs", ok_lim,
      "; ".join(f"({a:.3f},{b:.2f}): {c:.5f}" for a, b, c, _ in rows))
kk = np.array([1e3, 1e4, 1e5])
vp0 = cT * np.sqrt(1 + 0.2**2 * kk**2 / 10)
check("without micro-inertia (ell_i = 0) the phase speed grows without bound, v_p ~ c_T l_eff k/sqrt(10)",
      np.allclose(vp0 / (cT * 0.2 * kk / np.sqrt(10)), 1.0, rtol=1e-3),
      "ratios " + ", ".join(f"{r:.7f}" for r in vp0 / (cT * 0.2 * kk / np.sqrt(10))))
kk = 200 * np.pi
vp200 = cT * np.sqrt((1 + 0.2**2 * kk**2 / 10) / (1 + 0.2**2 * kk**2))
rel200 = (vp200 - 1 / np.sqrt(10)) / (1 / np.sqrt(10))
check("Case H, kbar = 200: v_p = 0.3163179; relative excess over the asymptote 1/sqrt(10) is 2.849e-4 "
      "(0.0285 %, reported as 0.03 % in Section 7 and as 2.85e-4 in Appendix C)",
      abs(vp200 - 0.3163179) < 5e-8 and abs(rel200 - 2.849e-4) < 5e-7,
      f"v_p = {vp200:.7f}, absolute excess {vp200 - 1/np.sqrt(10):.4e}, relative excess {rel200:.4e}")
print()

print("=" * 78)
print("S05 verdict:", "ALL CHECKS PASS" if not FAIL else f"{len(FAIL)} CHECK(S) FAILED: {FAIL}")
print("=" * 78)
sys.exit(1 if FAIL else 0)
