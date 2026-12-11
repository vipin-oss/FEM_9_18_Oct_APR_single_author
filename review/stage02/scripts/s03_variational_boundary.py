#!/usr/bin/env python3
"""
Stage 2, script 3: variational derivation, strong form, boundary operators, corner terms,
dynamic traction, Bloch-pair cancellation and interface conditions.

Checks (all on the equations of Section 2, nothing is fitted):
  1. bulk identity   int(sigma d eps + tau d eta) = int((-sigma_,j + tau_,jk) du) + boundary work
     (Eq. eq:elastic_boundary_work) on a rectangle, by Gauss-Legendre quadrature;
  2. tangential integration by parts: R_i = n_j n_k tau_ijk, M_il = tau_ijk n_k P_jl,
     surface divergence and corner line forces (Eq. eq:traction_def);
  3. micro-inertia identity and the sign of the dynamic traction
     p_i^dyn = p_i^el + rho ell_i^2 uddot_i,j n_j, and its consistency with the
     energy flux of Appendix B;
  4. surface divergence on a curved boundary (circle): the tangential form equals the
     intrinsic one, and the naive surface divergence of n_k tau_ijk differs by kappa R_i;
  5. interface conditions for piecewise-constant coefficients with an H^2 field;
  6. Bloch-pair cancellation with the phase conventions of Sections 3-4.

Run:  PYTHONPATH=/tmp/pylibs python3 review/stage02/scripts/s03_variational_boundary.py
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
print("S03  Variational derivation, boundary operators and interface conditions")
print("=" * 78)
print(f"  python {sys.version.split()[0]}, sympy {sp.__version__}, numpy {np.__version__}")
print()

x, y = sp.symbols('x y', real=True)
X = [x, y]
rng = np.random.default_rng(7)


def poly(deg, scale=1):
    out = sp.Integer(0)
    for p in range(deg + 1):
        for q in range(deg + 1 - p):
            out += sp.Rational(int(rng.integers(-5, 6)), int(rng.integers(1, 5))) * scale**p * x**p * y**q
    return sp.expand(out)


u = [poly(4), poly(4)]
du = [poly(4), poly(4)]

A_, B_ = sp.Rational(13, 10), sp.Rational(9, 10)       # rectangle 1.3 x 0.9
lam, mu = sp.Integer(1), sp.Integer(1)
rho, ell2 = sp.Integer(1), sp.Rational(1, 25)
Lmat = sp.Matrix([[sp.Rational(13, 125), sp.Rational(-12, 125)], [sp.Rational(-12, 125), sp.Rational(13, 125)]])  # AR 5, 45 deg


def d(f, i):
    return sp.diff(f, X[i])


def d2(f, i, j):
    return sp.diff(f, X[i], X[j])


def kinematics(field):
    e = [[sp.Rational(1, 2) * (d(field[i], j) + d(field[j], i)) for j in range(2)] for i in range(2)]
    g = [[[d(e[i][j], k) for k in range(2)] for j in range(2)] for i in range(2)]
    return e, g


def C(i, j, m, n):
    return lam * (1 if i == j else 0) * (1 if m == n else 0) + mu * (
        (1 if i == m and j == n else 0) + (1 if i == n and j == m else 0))


def constitutive(e, g, lam_=lam, mu_=mu, L_=Lmat):
    s = [[sum(lam_ * (1 if i == j else 0) * e[m][m] + 2 * mu_ * e[i][j] for m in range(2)) for j in range(2)] for i in range(2)]
    t = [[[sp.Rational(1, 10) * sum(L_[k, l] * (lam_ * (1 if i == j else 0) * g[m][m][l] + 2 * mu_ * g[i][j][l])
                                 for l in range(2) for m in range(2)) for k in range(2)] for j in range(2)] for i in range(2)]
    return s, t


eps, eta = kinematics(u)
deps, deta = kinematics(du)
sig, tau = constitutive(eps, eta)
# time dependence u(x,t) = u(x) t^2  ->  udot = 2 t u, uddot = 2 u  (evaluated at t = 1)
udot = [2 * u[i] for i in range(2)]
uddot = [2 * u[i] for i in range(2)]

gx, gw = np.polynomial.legendre.leggauss(12)


def gl01(n_pts=gx, w_pts=gw):
    return 0.5 * (n_pts + 1.0), 0.5 * w_pts


def integrate_area(expr, x0, x1_, y0, y1_):
    f = sp.lambdify((x, y), expr, "numpy")
    xs, wx = gl01()
    ys, wy = gl01()
    Xg = x0 + (x1_ - x0) * xs
    Yg = y0 + (y1_ - y0) * ys
    XX, YY = np.meshgrid(Xg, Yg, indexing="ij")
    WW = np.outer(wx, wy) * (x1_ - x0) * (y1_ - y0)
    return float(np.sum(WW * f(XX, YY)))


def integrate_line(expr, p0, p1):
    """integral along the straight segment p0 -> p1 of a sympy expression in (x, y)."""
    f = sp.lambdify((x, y), expr, "numpy")
    s, w = gl01()
    length = float(sp.sqrt((p1[0] - p0[0])**2 + (p1[1] - p0[1])**2))
    xs = float(p0[0]) + (float(p1[0]) - float(p0[0])) * s
    ys = float(p0[1]) + (float(p1[1]) - float(p0[1])) * s
    return float(np.sum(w * f(xs, ys)) * length)


def nvec(i):
    return [sp.Integer(1 if j == i else 0) for j in range(2)]


def neg(v):
    return [-c for c in v]


def boundary_quantities(n):
    """A_i, R_i, M_il, divS_i, p_el_i for a constant unit normal n (straight edge)."""
    P = [[(1 if i == j else 0) - n[i] * n[j] for j in range(2)] for i in range(2)]
    A = [sum((sig[i][j] - sum(d(tau[i][j][k], k) for k in range(2))) * n[j] for j in range(2)) for i in range(2)]
    R = [sum(tau[i][j][k] * n[j] * n[k] for j in range(2) for k in range(2)) for i in range(2)]
    M = [[sum(tau[i][j][k] * n[k] * P[j][l] for j in range(2) for k in range(2)) for l in range(2)] for i in range(2)]
    divS = [sum(P[l][m] * d(M[i][l], m) for l in range(2) for m in range(2)) for i in range(2)]
    pel = [A[i] - divS[i] for i in range(2)]
    return P, A, R, M, divS, pel


# counter-clockwise traversal of the rectangle
edges = [((sp.Integer(0), sp.Integer(0)), (A_, sp.Integer(0)), neg(nvec(1))),
         ((A_, sp.Integer(0)), (A_, B_), nvec(0)),
         ((A_, B_), (sp.Integer(0), B_), nvec(1)),
         ((sp.Integer(0), B_), (sp.Integer(0), sp.Integer(0)), neg(nvec(0)))]
vertices = [(sp.Integer(0), sp.Integer(0)), (A_, sp.Integer(0)), (A_, B_), (sp.Integer(0), B_)]

print("1. Bulk identity and Eq. (eq:elastic_boundary_work) on a rectangle")
I_el = integrate_area(sum(sig[i][j] * deps[i][j] for i in range(2) for j in range(2))
                      + sum(tau[i][j][k] * deta[i][j][k] for i in range(2) for j in range(2) for k in range(2)), 0, float(A_), 0, float(B_))
I_bulk = integrate_area(sum((-sum(d(sig[i][j], j) for j in range(2)) + sum(d2(tau[i][j][k], j, k) for j in range(2) for k in range(2))) * du[i]
                             for i in range(2)), 0, float(A_), 0, float(B_))
I_bdry = 0.0
I_Q = 0.0
I_R = 0.0
I_div = 0.0
I_corner = 0.0
I_kin_bdry = 0.0
I_pel = 0.0
I_Sn = 0.0
I_pow = 0.0
I_corner_udot = 0.0
pointwise_ok = True
flux_ok = True
line_start = {}
line_end = {}
for (p0, p1, n) in edges:
    P, A, R, M, divS, pel = boundary_quantities(n)
    t = [p1[c] - p0[c] for c in range(2)]
    t = [c / sp.sqrt(sum(tc**2 for tc in t)) for c in t]
    Q = [sum(tau[i][j][k] * n[k] * d(du[i], j) for j in range(2) for k in range(2)) for i in range(2)]
    dn_du = [sum(d(du[i], j) * n[j] for j in range(2)) for i in range(2)]
    ds_du = [sum(P[l][m] * d(du[i], m) for l in range(2) for m in range(2)) for i in range(2)]
    # pointwise decomposition Q_i = R_i dn du_i + M_il dS_l du_i
    for i in range(2):
        if sp.simplify(Q[i] - R[i] * dn_du[i] - sum(M[i][l] * ds_du[i] for l in range(2))) != 0:
            pointwise_ok = False
    I_bdry += integrate_line(sum(A[i] * du[i] + Q[i] for i in range(2)), p0, p1)
    I_Q += integrate_line(sum(Q[i] for i in range(2)), p0, p1)
    I_R += integrate_line(sum(R[i] * dn_du[i] for i in range(2)), p0, p1)
    I_div += integrate_line(sum(divS[i] * du[i] for i in range(2)), p0, p1)
    I_pel += integrate_line(sum(pel[i] * du[i] for i in range(2)), p0, p1)
    I_kin_bdry += integrate_line(sum(rho * ell2 * d(uddot[i], j) * n[j] * du[i] for i in range(2) for j in range(2)), p0, p1)
    # corner line forces: +M_il t_l at the end of the edge, -M_il t_l at the start
    for i in range(2):
        line_end.setdefault(p1, []).append(sp.simplify(sum(M[i][l] * t[l] for l in range(2)).subs({x: p1[0], y: p1[1]})))
        line_start.setdefault(p0, []).append(sp.simplify(sum(M[i][l] * t[l] for l in range(2)).subs({x: p0[0], y: p0[1]})))
    # Appendix B flux: S_j n_j = -[p^dyn_i udot_i + R_i dn udot_i + M_il dS_l udot_i]
    S = [-(sum((sig[i][j] - sum(d(tau[i][j][k], k) for k in range(2))) * udot[i] for i in range(2))
               + sum(tau[i][k][j] * d(udot[i], k) for i in range(2) for k in range(2))
               + sum(rho * ell2 * udot[i] * d(uddot[i], j) for i in range(2))) for j in range(2)]
    Sn = sum(S[j] * n[j] for j in range(2))
    dn_udot = [sum(d(udot[i], j) * n[j] for j in range(2)) for i in range(2)]
    ds_udot = [[sum(P[l][m] * d(udot[i], m) for m in range(2)) for l in range(2)] for i in range(2)]
    pdyn = [pel[i] + sum(rho * ell2 * d(uddot[i], j) * n[j] for j in range(2)) for i in range(2)]
    rhs = -sum(pdyn[i] * udot[i] + R[i] * dn_udot[i] + sum(M[i][l] * ds_udot[i][l] for l in range(2))
               + divS[i] * udot[i] for i in range(2))
    if sp.simplify(Sn - rhs) != 0:
        flux_ok = False
    I_Sn += integrate_line(Sn, p0, p1)
    I_pow += integrate_line(sum(pdyn[i] * udot[i] + R[i] * dn_udot[i] for i in range(2)), p0, p1)
for V in vertices:
    for i in range(2):
        e_i = line_end[V][i] - line_start[V][i]
        I_corner += float(e_i * du[i].subs({x: V[0], y: V[1]}))
        I_corner_udot += float(e_i * udot[i].subs({x: V[0], y: V[1]}))
check("int_Omega (sigma d eps + tau d eta) = int_Omega (-sigma_,j + tau_,jk) du + int_Gamma [(sigma - tau_,k) n du + tau n d(du)]",
      abs(I_el - (I_bulk + I_bdry)) < 1e-10 * abs(I_el), f"LHS {I_el:.10f}, RHS {I_bulk + I_bdry:.10f}")
print(f"    int W variation = {I_el:.10f}; bulk {I_bulk:.10f}; boundary {I_bdry:.10f}")
print()

print("2. Tangential integration by parts, surface divergence and corner forces")
check("pointwise: tau_ijk n_k du_i,j = R_i dn(du_i) + M_il dS_l(du_i) with R_i = n_j n_k tau_ijk, M_il = tau_ijk n_k P_jl",
      pointwise_ok)
check("int_Gamma tau_ijk n_k du_i,j = int_Gamma [R_i dn(du_i) - (divS_l M_il) du_i] + sum_corners e_i du_i",
      abs(I_Q - (I_R - I_div + I_corner)) < 1e-10 * abs(I_Q), f"LHS {I_Q:.10f}, RHS {I_R - I_div + I_corner:.10f}")
check("p_i^el = (sigma_ij - tau_ijk,k) n_j - divS_l M_il inserted in Eq. (eq:elastic_boundary_work) reproduces the boundary work",
      abs(I_bdry - (I_pel + I_R + I_corner)) < 1e-10 * abs(I_bdry), f"boundary {I_bdry:.10f}, p^el + R + corners {I_pel + I_R + I_corner:.10f}")
print(f"    int R dn(du) = {I_R:.10f}; int divS(M) du = {I_div:.10f}; corner sum = {I_corner:.10f}")
print("    Corner line force: e_i = M_il t_l at the end of an edge minus M_il t_l at the start of the next edge,")
print("    i.e. the jump of the co-normal double traction across a corner.")
print()

print("3. Micro-inertia identity, dynamic traction and Appendix B")
I_kin = integrate_area(sum(rho * uddot[i] * du[i] for i in range(2))
                       + sum(rho * ell2 * d(uddot[i], j) * d(du[i], j) for i in range(2) for j in range(2)),
                       0, float(A_), 0, float(B_))
I_kin_bulk = integrate_area(sum((rho * uddot[i] - sum(d(rho * ell2 * d(uddot[i], j), j) for j in range(2))) * du[i] for i in range(2)),
                            0, float(A_), 0, float(B_))
check("int_Omega [rho uddot_i du_i + rho ell^2 uddot_i,j du_i,j] = int_Omega [rho uddot_i - (rho ell^2 uddot_i,j)_,j] du_i "
      "+ int_Gamma rho ell^2 uddot_i,j n_j du_i",
      abs(I_kin - (I_kin_bulk + I_kin_bdry)) < 1e-10 * abs(I_kin), f"LHS {I_kin:.10f}, RHS {I_kin_bulk + I_kin_bdry:.10f}")
# weak form: int delta W - int (rho uddot du + rho ell^2 uddot_,j du_,j) = 0  ->  coefficient of du_i on the boundary is
#   p^el_i + rho ell^2 uddot_i,j n_j  (with the sign of Eq. eq:traction_def)
I_pdyn = 0.0
for (p0, p1, n) in edges:
    P, A, R, M, divS, pel = boundary_quantities(n)
    pdyn = [pel[i] + sum(rho * ell2 * d(uddot[i], j) * n[j] for j in range(2)) for i in range(2)]
    I_pdyn += integrate_line(sum(pdyn[i] * du[i] for i in range(2)), p0, p1)
# Hamilton's principle: delta int (T - W) dt = 0 with delta u = 0 at t1, t2 gives
#   int delta W + int (rho uddot_i du_i + rho ell^2 uddot_i,j du_i,j) = 0   (sign of the inertia terms is plus)
lhs = I_el + I_kin
rhs = I_bulk + I_kin_bulk + I_pdyn + I_R + I_corner
check("weak form int delta W + int (rho uddot du + rho ell^2 uddot_,j du_,j) = int_Gamma [p^dyn_i du_i + R_i dn du_i] + corners "
      "+ bulk, with p^dyn_i = p^el_i + rho ell^2 uddot_i,j n_j (sign as printed)", abs(lhs - rhs) < 1e-10 * abs(lhs),
      f"LHS {lhs:.10f}, RHS {rhs:.10f}")
lhs_wrong = I_el - I_kin
rhs_wrong = I_bulk - I_kin_bulk + I_pdyn + I_R + I_corner
check("the opposite sign of the micro-inertia boundary term (p^el - rho ell^2 uddot_i,j n_j) does NOT satisfy the weak form",
      abs(lhs_wrong - rhs_wrong) > 1e-6 * abs(lhs_wrong), f"mismatch {abs(lhs_wrong - rhs_wrong):.6f}")
check("Appendix B flux on the boundary, pointwise: S_j n_j = -[p^dyn_i udot_i + R_i dn(udot_i) + divS_l(M_il udot_i)]", flux_ok)
check("Appendix B flux, integrated: int_Gamma S_j n_j = -int_Gamma [p^dyn_i udot_i + R_i dn(udot_i)] - sum_corners e_i udot_i",
      abs(I_Sn + I_pow + I_corner_udot) < 1e-10 * abs(I_Sn), f"int S.n = {I_Sn:.10f}, -(power + corners) = {-(I_pow + I_corner_udot):.10f}")
print("    The natural boundary quantity work-conjugate to u_i is p^dyn = p^el + rho ell^2 uddot_i,j n_j.")
print("    With the opposite sign convention (traction defined as minus the coefficient of du_i in delta(T - W)) the")
print("    same statement reads -p^dyn; the printed form is consistent with the flux of Appendix B.")
print()

print("4. Surface divergence on a curved boundary (circle of radius r0)")
r0 = sp.Rational(3, 2)
th = sp.symbols('theta', real=True)
xc, yc = r0 * sp.cos(th), r0 * sp.sin(th)
nc = [sp.cos(th), sp.sin(th)]
tc = [-sp.sin(th), sp.cos(th)]
Pc = [[(1 if i == j else 0) - nc[i] * nc[j] for j in range(2)] for i in range(2)]
subs_c = {x: xc, y: yc}
tau_c = [[[sp.simplify(tau[i][j][k].subs(subs_c)) for k in range(2)] for j in range(2)] for i in range(2)]
Mc = [[sp.simplify(sum(tau_c[i][j][k] * nc[k] * Pc[j][l] for j in range(2) for k in range(2))) for l in range(2)] for i in range(2)]
Rc = [sp.simplify(sum(tau_c[i][j][k] * nc[j] * nc[k] for j in range(2) for k in range(2))) for i in range(2)]
divS_c = [sp.simplify(sp.diff(sum(Mc[i][l] * tc[l] for l in range(2)), th) / r0) for i in range(2)]
du_c = [du[i].subs(subs_c) for i in range(2)]
dS_du_c = [sp.simplify(sum(Pc[l][m] * d(du[i], m).subs(subs_c) for l in range(2) for m in range(2))) for i in range(2)]
wc = [sp.simplify(sum(Mc[i][l] * tc[l] for l in range(2))) for i in range(2)]          # M_il t_l
dth_du = [sp.diff(du_c[i], th) for i in range(2)]
# dS_l(du_i) = t_l (1/r0) d_theta(du_i) and ds = r0 dtheta
f_left = sp.lambdify(th, sum(wc[i] * dth_du[i] for i in range(2)), "numpy")
f_right = sp.lambdify(th, -sum(divS_c[i] * du_c[i] for i in range(2)) * r0, "numpy")
f_dS = sp.lambdify(th, [sum(Pc[l][m] * d(du[i], m).subs(subs_c) for l in range(2) for m in range(2)) for i in range(2)], "numpy")
f_td = sp.lambdify(th, [tc[l] * dth_du[i] / r0 for i in range(2) for l in range(2)], "numpy")
gq, gwq = np.polynomial.legendre.leggauss(96)
thq = np.pi * (gq + 1.0)
wq = np.pi * gwq
lhs_c = float(np.sum(wq * f_left(thq)))
rhs_c = float(np.sum(wq * f_right(thq)))
check("closed curved boundary: int_Gamma M_il dS_l(du_i) = -int_Gamma (divS_l M_il) du_i  (no corner terms)",
      abs(lhs_c - rhs_c) < 1e-9 * max(abs(lhs_c), 1.0), f"LHS {lhs_c:.10f}, RHS {rhs_c:.10f}")
# naive surface divergence of the full vector n_k tau_ijk
rr = sp.sqrt(x**2 + y**2)
n_ext = [x / rr, y / rr]
P_ext = [[(1 if i == j else 0) - n_ext[i] * n_ext[j] for j in range(2)] for i in range(2)]
V = [sum(n_ext[k] * tau[i][j][k] for k in range(2)) for i in range(2) for j in range(2)]
V = [[sum(n_ext[k] * tau[i][j][k] for k in range(2)) for j in range(2)] for i in range(2)]
naive = [sum(P_ext[j][l] * d(V[i][j], l) for j in range(2) for l in range(2)) for i in range(2)]
diff_naive = [sp.simplify(naive[i].subs(subs_c) - divS_c[i] - Rc[i] / r0) for i in range(2)]
f_naive = sp.lambdify(th, [v.subs(subs_c) for v in naive], "numpy")
f_divS = sp.lambdify(th, divS_c, "numpy")
f_R = sp.lambdify(th, Rc, "numpy")
th_test = np.linspace(0.1, 2 * np.pi - 0.1, 37)
naive_vals = np.array(f_naive(th_test)).reshape(2, -1)
divS_vals = np.array(f_divS(th_test)).reshape(2, -1)
R_vals = np.array(f_R(th_test)).reshape(2, -1)
kappa = 1.0 / float(r0)
max_naive = float(np.max(np.abs(naive_vals - divS_vals - kappa * R_vals)))
check("naive surface divergence P_jl d_l(n_k tau_ijk) differs from divS_l M_il by kappa R_i (kappa = 1/r0)",
      max_naive < 1e-12, f"max |naive - divS - kappa R| = {max_naive:.2e}")
dS_vals = np.array(f_dS(th_test)).reshape(2, -1)
td_vals = np.array(f_td(th_test)).reshape(4, -1)
check("dS_l(du_i) = t_l (1/r0) d_theta(du_i) on the circle",
      float(np.max(np.abs(dS_vals - td_vals.reshape(2, 2, -1).sum(axis=1)))) < 1e-12)
print("    The printed shorthand divS_j(n_k tau_ijk) must therefore be read as the surface divergence of the")
print("    tangential part, divS_l M_il with M_il = tau_ijk n_k P_jl.  The revision writes M_il explicitly.")
print()

print("5. Interface conditions for piecewise-constant coefficients (vertical interface x = c)")
c_ = sp.Rational(1, 2)
phases = [(sp.Integer(0), c_, sp.Integer(1), sp.Integer(1), sp.Integer(1), sp.Rational(1, 25),
           sp.Matrix([[sp.Rational(1, 5), sp.Integer(0)], [sp.Integer(0), sp.Rational(1, 125)]])),      # AR 5, theta 0
          (c_, A_, sp.Integer(3), sp.Integer(2), sp.Integer(2), sp.Rational(1, 5),
           sp.Matrix([[sp.Rational(13, 125), sp.Rational(-12, 125)], [sp.Rational(-12, 125), sp.Rational(13, 125)]]))]
# test function vanishing with its gradient on the outer boundary
du_i = [sp.expand(x**2 * (A_ - x)**2 * y**2 * (B_ - y)**2 * (1 + 2 * x - 3 * y + x * y)),
        sp.expand(x**2 * (A_ - x)**2 * y**2 * (B_ - y)**2 * (2 - x + 4 * y - 2 * x * y))]
deps_i, deta_i = kinematics(du_i)
nI = nvec(0)
PI = [[(1 if i == j else 0) - nI[i] * nI[j] for j in range(2)] for i in range(2)]
LHS = 0.0
BULK = 0.0
jump_p = [sp.Integer(0), sp.Integer(0)]
jump_R = [sp.Integer(0), sp.Integer(0)]
for (xa, xb, lam_p, mu_p, rho_p, ell_p, L_p) in phases:
    s_p, t_p = constitutive(eps, eta, lam_p, mu_p, L_p)
    expr_p = (sum(s_p[i][j] * deps_i[i][j] for i in range(2) for j in range(2))
              + sum(t_p[i][j][k] * deta_i[i][j][k] for i in range(2) for j in range(2) for k in range(2))
              + sum(rho_p * uddot[i] * du_i[i] for i in range(2))
              + sum(rho_p * ell_p * d(uddot[i], j) * d(du_i[i], j) for i in range(2) for j in range(2)))
    LHS += integrate_area(expr_p, float(xa), float(xb), 0, float(B_))
    BULK += integrate_area(sum((-sum(d(s_p[i][j], j) for j in range(2)) + sum(d2(t_p[i][j][k], j, k) for j in range(2) for k in range(2))
                                + rho_p * uddot[i] - sum(d(rho_p * ell_p * d(uddot[i], j), j) for j in range(2))) * du_i[i]
                               for i in range(2)), float(xa), float(xb), 0, float(B_))
    M_p = [[sum(t_p[i][j][k] * nI[k] * PI[j][l] for j in range(2) for k in range(2)) for l in range(2)] for i in range(2)]
    divS_p = [sum(PI[l][m] * d(M_p[i][l], m) for l in range(2) for m in range(2)) for i in range(2)]
    A_p = [sum((s_p[i][j] - sum(d(t_p[i][j][k], k) for k in range(2))) * nI[j] for j in range(2)) for i in range(2)]
    pdyn_p = [A_p[i] - divS_p[i] + sum(rho_p * ell_p * d(uddot[i], j) * nI[j] for j in range(2)) for i in range(2)]
    R_p = [sum(t_p[i][j][k] * nI[j] * nI[k] for j in range(2) for k in range(2)) for i in range(2)]
    sgn = 1 if xa == 0 else -1
    for i in range(2):
        jump_p[i] += sgn * pdyn_p[i]
        jump_R[i] += sgn * R_p[i]
# With the common normal n = +e1 the two one-sided boundary terms add to
#   int_I [ (p1 - p2) du + (R1 - R2) dn(du) + (M1 - M2):dS(du) ];
# the last term is a tangential divergence and integrates to zero because du and grad du vanish on the outer boundary.
I_int = integrate_line(sum(jump_p[i] * du_i[i] for i in range(2)), (c_, sp.Integer(0)), (c_, B_)) \
        + integrate_line(sum(jump_R[i] * d(du_i[i], 0) for i in range(2)), (c_, sp.Integer(0)), (c_, B_))
check("weak form with piecewise-constant coefficients: LHS = bulk + int_I [[p^dyn]] du + int_I [[R]] dn(du) "
      "with [[f]] = f^(1) - f^(2) and the common normal n = +e1", abs(LHS - (BULK + I_int)) < 1e-9 * abs(LHS),
      f"LHS {LHS:.10f}, bulk + interface {BULK + I_int:.10f}")
I_int_wrong = -I_int
check("the opposite sign of the interface terms does NOT satisfy the weak form",
      abs(LHS - (BULK + I_int_wrong)) > 1e-6 * abs(LHS), f"mismatch {abs(LHS - (BULK + I_int_wrong)):.6f}")
print("    With a common normal n the natural interface conditions are [[R_i]] = 0 and [[p^dyn_i]] = 0;")
print("    the H^2-conforming space enforces [[u]] = 0 and [[dn u]] = 0.  The printed Section 2 does not state them.")
print()

print("6. Bloch-pair cancellation (phase conventions of Sections 3-4)")
xs, t_ = sp.symbols('xs t', real=True)
kk, om, Lc = sp.symbols('k omega L', real=True, positive=True)
I_ = sp.I
utilde = sp.cos(2 * sp.pi * xs / Lc) + 2
uB = utilde * sp.exp(I_ * (kk * xs - om * t_))
sigB = mu * sp.diff(uB, xs)
tauB = ell2 / 10 * sp.diff(sigB, xs)
uddotB = sp.diff(uB, t_, 2)
pB = sigB - sp.diff(tauB, xs) + rho * ell2 * sp.diff(uddotB, xs)
RB = tauB
check("traction with the outward normal: p^dyn(L) = -exp(i k L) p^dyn(0)  (Bloch phase and normal reversal)",
      sp.simplify(pB.subs(xs, Lc) + sp.exp(I_ * kk * Lc) * (-pB.subs(xs, 0))) == 0)
check("double traction: R(L) = exp(i k L) R(0)  (no sign change)", sp.simplify(RB.subs(xs, Lc) - sp.exp(I_ * kk * Lc) * RB.subs(xs, 0)) == 0)
duB = (sp.sin(2 * sp.pi * xs / Lc) + 3) * sp.exp(-I_ * kk * xs)
check("test trace with the conjugate phase: du(L) = exp(-i k L) du(0)",
      sp.simplify(duB.subs(xs, Lc) - sp.exp(-I_ * kk * Lc) * duB.subs(xs, 0)) == 0)
check("normal derivative of the test trace: dn du(L) = -exp(-i k L) dn du(0)",
      sp.simplify(sp.diff(duB, xs).subs(xs, Lc) + sp.exp(-I_ * kk * Lc) * (-sp.diff(duB, xs).subs(xs, 0))) == 0)
check("paired-face work of the traction cancels: p^dyn(L) du(L) + p^dyn(0) du(0) = 0",
      sp.simplify(pB.subs(xs, Lc) * duB.subs(xs, Lc) + (-pB.subs(xs, 0)) * duB.subs(xs, 0)) == 0)
check("paired-face work of the double traction cancels: R(L) dn du(L) + R(0) dn du(0) = 0",
      sp.simplify(RB.subs(xs, Lc) * sp.diff(duB, xs).subs(xs, Lc) + RB.subs(xs, 0) * (-sp.diff(duB, xs).subs(xs, 0))) == 0)
print("    With the same phase for trial and test functions the reduced matrices T^H K T are Hermitian;")
print("    the cancellation above is the boundary-term statement in the conjugate-phase convention used in Section 4.")
print()

print("=" * 78)
print("S03 verdict:", "ALL CHECKS PASS" if not FAIL else f"{len(FAIL)} CHECK(S) FAILED: {FAIL}")
print("=" * 78)
sys.exit(1 if FAIL else 0)
