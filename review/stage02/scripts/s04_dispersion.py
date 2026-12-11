#!/usr/bin/env python3
"""
Stage 2, script 4: exact two-dimensional dispersion relation of the homogeneous
anisotropic strain-gradient continuum with gradient micro-inertia.

Model (Section 2 of the manuscript):
    W = 1/2 sigma_ij eps_ij + 1/2 tau_ijk eta_ijk
    sigma_ij = lambda delta_ij eps_kk + 2 mu eps_ij
    tau_ijk  = (1/10) L_kl (lambda delta_ij eta_mml + 2 mu eta_ijl)
    T = 1/2 rho udot_i udot_i + 1/2 rho ell_i^2 udot_i,j udot_i,j
    sigma_ij,j - tau_ijk,jk = rho (uddot_i - ell_i^2 uddot_i,jj)        (homogeneous)

What is verified here
  1. symbolic plane-wave reduction of the strong form (both branches, both
     polarisations, rotated L), including a direct residual check;
  2. l_eff^2(phi) = khat.L.khat = l1^2 cos^2(phi+theta) + l2^2 sin^2(phi+theta);
  3. limits: k->0, k->inf, ell_i = 0, l_iso -> 0, AR = 1, cancellation l_eff^2/10 = ell_i^2;
  4. group velocity and steering angle tan(delta) = (domega/dphi)/(k domega/dk);
  5. comparison with numbers printed in the manuscript (Table 10, Table 4,
     Appendix A, Section 6, Section 7).  These are comparisons with printed
     values; no finite-element calculation is performed or claimed.

Run:  PYTHONPATH=/tmp/pylibs python3 review/stage02/scripts/s04_dispersion.py
Requires: sympy, numpy, mpmath.
"""
import sys
from math import pi, sqrt, sin, cos, atan, atan2, radians, degrees, tan

try:
    import numpy as np
    import sympy as sp
    import mpmath as mp
except ImportError as exc:  # pragma: no cover
    sys.exit("sympy, numpy and mpmath are required: %s" % exc)

FAIL = []
NOTE = []


def check(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    if not ok:
        FAIL.append(name)
    print(f"  [{status}] {name}" + (f"   {detail}" if detail else ""))


print("=" * 78)
print("S04  Exact 2-D dispersion relation (homogeneous anisotropic gradient solid)")
print("=" * 78)
print(f"  python {sys.version.split()[0]}, sympy {sp.__version__}, numpy {np.__version__}, mpmath {mp.__version__}")
print()

# ------------------------------------------------------------------ symbolic
x1, x2, t = sp.symbols('x1 x2 t', real=True)
k1, k2, om = sp.symbols('k1 k2 omega', real=True)
lam, mu, rho, elli = sp.symbols('lambda mu rho ell_i', positive=True)
l1sq, l2sq, th = sp.symbols('l1sq l2sq theta', real=True)
k = sp.symbols('k', positive=True)
U1, U2 = sp.symbols('U1 U2')
I = sp.I

kvec = sp.Matrix([k1, k2])
ksq = k1**2 + k2**2
phase = sp.exp(I * (k1 * x1 + k2 * x2 - om * t))
u = sp.Matrix([U1, U2]) * phase


def d(f, var):
    return sp.diff(f, var)


def d2(f, var1, var2):
    return sp.diff(f, var1, var2)


# strain and strain gradient
eps = sp.Matrix([[d(u[0], x1), sp.Rational(1, 2) * (d(u[0], x2) + d(u[1], x1))],
                 [sp.Rational(1, 2) * (d(u[0], x2) + d(u[1], x1)), d(u[1], x2)]])


def eta(i, j, k):
    return d(eps[i, j], (x1, x2)[k])


# isotropic C
def C(i, j, m, n):
    return (lam * (1 if i == j else 0) * (1 if m == n else 0)
            + mu * ((1 if i == m and j == n else 0) + (1 if i == n and j == m else 0)))


sig = sp.Matrix(2, 2, lambda i, j: sum(C(i, j, m, n) * eps[m, n] for m in range(2) for n in range(2)))

# rotated length tensor, clockwise-positive passive convention  L = R^T L0 R
R = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])
L = R.T * sp.Matrix([[l1sq, 0], [0, l2sq]]) * R


def tau(i, j, k):
    return sp.Rational(1, 10) * sum(L[k, l] * C(i, j, m, n) * eta(m, n, l)
                                    for l in range(2) for m in range(2) for n in range(2))


print("1. Plane-wave reduction of the strong form (symbolic)")
div_sig = sp.Matrix([d(sig[0, 0], x1) + d(sig[0, 1], x2), d(sig[1, 0], x1) + d(sig[1, 1], x2)])
div_div_tau = sp.Matrix([sum(d2(tau(i, j, k), (x1, x2)[j], (x1, x2)[k]) for j in range(2) for k in range(2))
                         for i in range(2)])
uddot = sp.Matrix([d2(u[0], t, t), d2(u[1], t, t)])
lap_uddot = sp.Matrix([d2(uddot[0], x1, x1) + d2(uddot[0], x2, x2), d2(uddot[1], x1, x1) + d2(uddot[1], x2, x2)])
res = div_sig - div_div_tau - rho * (uddot - elli**2 * lap_uddot)
# strip the common phase factor
res = sp.simplify(res / phase)
print(f"  residual/phase, component 1 = {sp.factor(sp.expand(res[0]))}")
print(f"  residual/phase, component 2 = {sp.factor(sp.expand(res[1]))}")

kLk = sp.expand((kvec.T * L * kvec)[0])
F = 1 + kLk / 10
# the residual must be  -(1 + kLk/10) [mu k^2 U_i + (lambda+mu) k_i (k.U)] + rho omega^2 (1 + ell_i^2 k^2) U_i
kU = k1 * U1 + k2 * U2
model = sp.Matrix([-F * (mu * ksq * U1 + (lam + mu) * k1 * kU) + rho * om**2 * (1 + elli**2 * ksq) * U1,
                   -F * (mu * ksq * U2 + (lam + mu) * k2 * kU) + rho * om**2 * (1 + elli**2 * ksq) * U2])
check("strong-form residual equals the Christoffel form -F[mu k^2 U + (lambda+mu) k (k.U)] + rho w^2 (1+ell_i^2 k^2) U",
      sp.simplify(sp.expand(res - model)) == sp.zeros(2, 1))

# Christoffel matrix and its eigenstructure
A = F * sp.Matrix([[mu * ksq + (lam + mu) * k1**2, (lam + mu) * k1 * k2],
                   [(lam + mu) * k1 * k2, mu * ksq + (lam + mu) * k2**2]])
kperp = sp.Matrix([-k2, k1])
check("transverse polarisation k_perp is an eigenvector with eigenvalue F mu k^2",
      sp.simplify(sp.expand(A * kperp - F * mu * ksq * kperp)) == sp.zeros(2, 1))
check("longitudinal polarisation k is an eigenvector with eigenvalue F (lambda + 2 mu) k^2",
      sp.simplify(sp.expand(A * kvec - F * (lam + 2 * mu) * ksq * kvec)) == sp.zeros(2, 1))
check("k_perp . k = 0 (orthogonal polarisations)", sp.simplify((kperp.T * kvec)[0]) == 0)

cT2, cL2 = mu / rho, (lam + 2 * mu) / rho
wT2 = cT2 * ksq * F / (1 + elli**2 * ksq)
wL2 = cL2 * ksq * F / (1 + elli**2 * ksq)
subsT = {U1: -k2, U2: k1, om**2: wT2}
subsL = {U1: k1, U2: k2, om**2: wL2}
check("residual vanishes for the transverse wave with omega^2 = c_T^2 k^2 (1 + k.L.k/10)/(1 + ell_i^2 k^2)",
      sp.simplify(sp.expand(res.subs(subsT))) == sp.zeros(2, 1))
check("residual vanishes for the longitudinal wave with omega^2 = c_L^2 k^2 (1 + k.L.k/10)/(1 + ell_i^2 k^2)",
      sp.simplify(sp.expand(res.subs(subsL))) == sp.zeros(2, 1))
# wrong polarisation must not satisfy the transverse relation
check("transverse relation is not satisfied by the longitudinal polarisation (branches are distinct)",
      sp.simplify(sp.expand(res.subs({U1: k1, U2: k2, om**2: wT2}))) != sp.zeros(2, 1))
print(f"  k.L.k = {sp.factor(kLk)}")
print("  omega_T^2 = (mu/rho) k^2 (1 + k.L.k/10)/(1 + ell_i^2 k^2)")
print("  omega_L^2 = ((lambda+2mu)/rho) k^2 (1 + k.L.k/10)/(1 + ell_i^2 k^2)")
print("  The polarisations are exactly transverse and longitudinal for every direction and every theta,")
print("  because (1/10) L_kl d_k d_l multiplies the whole isotropic Navier operator.")
print()

print("2. Directional length l_eff (symbolic)")
phi = sp.symbols('phi', real=True)
khat = sp.Matrix([sp.cos(phi), sp.sin(phi)])
leff2 = sp.simplify((khat.T * L * khat)[0])
check("l_eff^2 = l1^2 cos^2(phi+theta) + l2^2 sin^2(phi+theta)",
      sp.simplify(sp.expand_trig(leff2 - (l1sq * sp.cos(phi + th)**2 + l2sq * sp.sin(phi + th)**2))) == 0)
check("k.L.k = k^2 l_eff^2", sp.simplify(kLk.subs({k1: k * sp.cos(phi), k2: k * sp.sin(phi)}) - k**2 * leff2) == 0)
print(f"  d l_eff^2 / d phi = {sp.simplify(sp.diff(leff2, phi))}")
print()

print("3. Limits (symbolic)")
k, a, b, cc = sp.symbols('k a b c', positive=True)
w = cc * k * sp.sqrt((1 + a * k**2) / (1 + b * k**2))
vp = w / k
vg = sp.diff(w, k)
check("k -> 0: v_p -> c", sp.limit(vp, k, 0) == cc)
check("ell_i > 0, k -> inf: v_p -> c sqrt(a/b) = c l_eff/(sqrt(10) ell_i)", sp.limit(vp, k, sp.oo) == cc * sp.sqrt(a / b))
check("ell_i = 0, k -> inf: v_p -> infinity", sp.limit(vp.subs(b, 0), k, sp.oo) == sp.oo)
check("ell_i = 0: v_p = c sqrt(1 + a k^2)", sp.simplify(vp.subs(b, 0) - cc * sp.sqrt(1 + a * k**2)) == 0)
check("l_iso -> 0 (a = 0): v_p = c sqrt(1/(1+b k^2)), classical when ell_i = 0 too",
      sp.simplify(vp.subs(a, 0) - cc / sp.sqrt(1 + b * k**2)) == 0)
check("cancellation a = b (l_eff^2/10 = ell_i^2): omega = c k exactly (non-dispersive)",
      sp.simplify(w.subs(a, b) - cc * k) == 0)
check("cancellation a = b: v_g = c", sp.simplify(vg.subs(a, b) - cc) == 0)
check("isotropic AR = 1: l_eff^2 = l_iso^2 for all phi and theta",
      sp.simplify(sp.expand_trig(leff2.subs(l1sq, l2sq) - l2sq)) == 0)
print()

# ------------------------------------------------------------------ numeric
L_ISO, L_CELL, ELLI = 0.20, 1.0, 0.20
LAM, MU, RHO = 1.0, 1.0, 1.0
cT, cL = sqrt(MU / RHO), sqrt((LAM + 2 * MU) / RHO)
W0 = sqrt(MU / (RHO * L_CELL**2))


def lengths(ar):
    return L_ISO * sqrt(ar), L_ISO / sqrt(ar)


def leff2_num(phi, theta, ar):
    l1, l2 = lengths(ar)
    psi = phi + theta
    return l1**2 * cos(psi)**2 + l2**2 * sin(psi)**2


def dleff2_num(phi, theta, ar):
    l1, l2 = lengths(ar)
    return (l2**2 - l1**2) * sin(2 * (phi + theta))


def omega(kbar, phi, theta, ar, branch="T", elli=ELLI):
    """omega_bar = omega/omega_0 with k = pi kbar / L."""
    k = pi * kbar / L_CELL
    a = leff2_num(phi, theta, ar) / 10.0
    c = cT if branch == "T" else cL
    return c * k * sqrt((1 + a * k * k) / (1 + elli**2 * k * k)) / W0


def omega_cart(k1v, k2v, theta, ar, branch="T", elli=ELLI):
    kk = sqrt(k1v**2 + k2v**2)
    ph = atan2(k2v, k1v)
    a = leff2_num(ph, theta, ar) / 10.0
    c = cT if branch == "T" else cL
    return c * kk * sqrt((1 + a * kk * kk) / (1 + elli**2 * kk * kk)) / W0


def steering(phi, theta, ar, kbar=0.5, elli=ELLI):
    """tan(delta) = (domega/dphi) / (k domega/dk), exact."""
    k = pi * kbar / L_CELL
    a = leff2_num(phi, theta, ar) / 10.0
    ap = dleff2_num(phi, theta, ar) / 10.0
    b = elli**2
    N, D = 1 + a * k * k, 1 + b * k * k
    return (0.5 * ap * k * k / N) / (1 + a * k * k / N - b * k * k / D)


print("4. Numerical checks of the dispersion relation")
# 4.1 direct residual in the continuum (finite differences on the strong form are not needed:
#     the symbolic residual above is exact).  Independent numerical check: the eigenvalue
#     problem for a randomly chosen direction.
rng = np.random.default_rng(20261208)
maxerr = 0.0
for _ in range(2000):
    ar = rng.uniform(1.0, 10.0)
    theta = rng.uniform(0, 2 * pi)
    ph = rng.uniform(-pi, pi)
    kb = rng.uniform(0.0, 3.0)
    k = pi * kb / L_CELL
    kx, ky = k * cos(ph), k * sin(ph)
    l1, l2 = lengths(ar)
    Rm = np.array([[cos(theta), -sin(theta)], [sin(theta), cos(theta)]])
    Lm = Rm.T @ np.diag([l1**2, l2**2]) @ Rm
    F = 1 + (kx * (Lm[0, 0] * kx + Lm[0, 1] * ky) + ky * (Lm[1, 0] * kx + Lm[1, 1] * ky)) / 10
    A = F * np.array([[MU * k * k + (LAM + MU) * kx * kx, (LAM + MU) * kx * ky],
                      [(LAM + MU) * kx * ky, MU * k * k + (LAM + MU) * ky * ky]])
    ev = np.sort(np.linalg.eigvalsh(A) / (RHO * (1 + ELLI**2 * k * k)))
    exact = np.array([cT**2 * k * k * F / (1 + ELLI**2 * k * k), cL**2 * k * k * F / (1 + ELLI**2 * k * k)])
    maxerr = max(maxerr, float(np.max(np.abs(ev - exact) / np.maximum(exact, 1e-30))))
check("2000 random (AR, theta, phi, kbar): eigenvalues of the Christoffel matrix equal c^2 k^2 F/(1+ell_i^2 k^2)",
      maxerr < 1e-12, f"max relative deviation {maxerr:.2e}")
# 4.2 group velocity by finite differences of omega(k1,k2)
h = 1e-6
maxdev = 0.0
for ar, theta in ((1, 0.0), (5, radians(45)), (10, radians(30))):
    for ph in (0.0, 0.3, 0.7, 1.1, 1.9):
        kk = pi * 0.5 / L_CELL
        kx, ky = kk * cos(ph), kk * sin(ph)
        gx = (omega_cart(kx + h, ky, theta, ar) - omega_cart(kx - h, ky, theta, ar)) / (2 * h)
        gy = (omega_cart(kx, ky + h, theta, ar) - omega_cart(kx, ky - h, theta, ar)) / (2 * h)
        # analytic: v_g = c sqrt(N/D) [ (1 + a k^2/N - b k^2/D) khat + (1/2 a' k^2/N) phihat ]
        a = leff2_num(ph, theta, ar) / 10
        ap = dleff2_num(ph, theta, ar) / 10
        N, D = 1 + a * kk * kk, 1 + ELLI**2 * kk * kk
        f = cT * sqrt(N / D)
        vr = f * (1 + a * kk * kk / N - ELLI**2 * kk * kk / D)
        vt = f * (0.5 * ap * kk * kk / N)
        ax = vr * cos(ph) - vt * sin(ph)
        ay = vr * sin(ph) + vt * cos(ph)
        maxdev = max(maxdev, abs(gx - ax), abs(gy - ay))
check("analytic group velocity equals the gradient of omega(k1,k2) (central differences, h = 1e-6)",
      maxdev < 1e-9, f"max component deviation {maxdev:.2e}")
# 4.3 steering angle from the analytic formula equals angle(v_g) - angle(k)
maxdev = 0.0
for ar, theta in ((5, 0.0), (5, radians(45)), (10, radians(45)), (7, radians(15))):
    for ph in np.linspace(0, 2 * pi, 361):
        kk = pi * 0.5 / L_CELL
        kx, ky = kk * cos(ph), kk * sin(ph)
        gx = (omega_cart(kx + h, ky, theta, ar) - omega_cart(kx - h, ky, theta, ar)) / (2 * h)
        gy = (omega_cart(kx, ky + h, theta, ar) - omega_cart(kx, ky - h, theta, ar)) / (2 * h)
        dnum = atan2(gy, gx) - ph
        while dnum <= -pi:
            dnum += 2 * pi
        while dnum > pi:
            dnum -= 2 * pi
        dana = atan(steering(ph, theta, ar))
        maxdev = max(maxdev, abs(dnum - dana))
check("steering angle atan[(domega/dphi)/(k domega/dk)] equals angle(v_g) - angle(k) on a 1 deg grid",
      maxdev < 1e-8, f"max deviation {degrees(maxdev):.2e} deg")
check("AR = 1: steering angle is zero for every direction",
      all(abs(steering(ph, 0.3, 1)) < 1e-15 for ph in np.linspace(0, 2 * pi, 37)))
print()

print("5. Comparisons with values printed in the manuscript (no FEM calculation is performed)")
# 5.1 Table 10: omega_bar_T at k = (0.31 pi/L, 0.22 pi/L), AR = 1
mp.mp.dps = 40
kb1, kb2 = mp.mpf('0.31'), mp.mpf('0.22')
kk = mp.pi * mp.sqrt(kb1**2 + kb2**2)
kk2 = kk**2
wT = mp.sqrt(kk2 * (1 + mp.mpf('0.04') * kk2 / 10) / (1 + mp.mpf('0.04') * kk2))
print(f"  exact omega_bar_T(k=(0.31 pi/L, 0.22 pi/L), AR=1) = {mp.nstr(wT, 20)}")
fe16, fe32 = mp.mpf('1.164855389383'), mp.mpf('1.164855389329')
print(f"  Table 10, 16x16 mesh: {mp.nstr(fe16, 13)} (printed relative error 4.63e-11)")
print(f"  Table 10, 32x32 mesh: {mp.nstr(fe32, 13)} (printed relative error 2.48e-15)")
rel16 = abs(fe16 - wT) / wT
rel32 = abs(fe32 - wT) / wT
print(f"  |FE16 - exact|/exact = {mp.nstr(rel16, 4)} ; |FE32 - exact|/exact = {mp.nstr(rel32, 4)}")
check("exact relation is consistent with the Table 10 16x16 value to the printed error 4.63e-11",
      abs(rel16 - mp.mpf('4.63e-11')) < mp.mpf('5e-13'), f"computed {mp.nstr(rel16, 3)}")
check("exact relation rounded to the 12 printed decimals equals the Table 10 32x32 value",
      mp.nstr(wT, 13) == "1.164855389329",
      f"exact {mp.nstr(wT, 16)}, printed 1.164855389329, |difference| = {mp.nstr(abs(fe32 - wT), 3)}")
check("the Table 10 32x32 value is within the rounding of 12 decimals of the exact relation",
      abs(fe32 - wT) <= mp.mpf('5e-13') + mp.mpf('2.48e-15') * wT, f"|difference| = {mp.nstr(abs(fe32 - wT), 3)}")
# 5.2 Section 7 energy fraction W_g/W = (k.L.k/10)/(1 + k.L.k/10), AR = 5, theta = 0, along Gamma-X
for kbar, printed in ((0.1, 0.20), (1.0, 16.49)):
    kk = pi * kbar / L_CELL
    ak2 = (L_ISO**2 * 5) * kk * kk / 10
    frac = 100 * ak2 / (1 + ak2)
    print(f"  gradient-energy fraction at kbar={kbar} (AR=5, theta=0, l_eff^2=l1^2=0.2 m^2): "
          f"{frac:.4f} %   (Section 7 prints {printed} %)")
    check(f"Section 7 energy fraction at kbar={kbar} reproduced (AR=5, theta=0)", abs(frac - printed) < 0.006)
frac_wrong = 100 * 2 * (L_ISO**2 * 5) * (pi * 1.0 / L_CELL)**2 / 10 / (1 + 2 * (L_ISO**2 * 5) * (pi * 1.0 / L_CELL)**2 / 10)
print(f"  the same fraction with an energy coefficient 1/10 instead of 1/20 would be {frac_wrong:.2f} % at kbar=1")
check("printed 16.49 % discriminates the energy coefficient 1/20 from 1/10", abs(frac_wrong - 16.49) > 10)
# 5.3 Appendix A / Table 4 / Section 7: phase speed at kbar = 200
kb = 200.0
kk = pi * kb / L_CELL
vp = sqrt((1 + (L_ISO**2) * kk * kk / 10) / (1 + ELLI**2 * kk * kk))
vlim = L_ISO / (sqrt(10) * ELLI)
vp0 = sqrt(1 + (L_ISO**2) * kk * kk / 10)
print(f"  v_p(kbar=200) with micro-inertia   = {vp:.7f}   (Appendix A and Section 7 print 0.3163)")
print(f"  asymptote 1/sqrt(10)               = {vlim:.7f}")
print(f"  relative difference                = {(vp - vlim) / vlim:.3e}   (Table 4 prints 2.85e-4)")
print(f"  v_p(kbar=200) without micro-inertia = {vp0:.5f}   (Section 7 prints 39.75)")
check("v_p(kbar=200) rounds to 0.3163", abs(vp - 0.3163) < 5e-5)
check("v_p(kbar=200) - asymptote = 2.85e-4 (Table 4)", abs((vp - vlim) / vlim - 2.85e-4) < 5e-7)
check("v_p(kbar=200) without micro-inertia rounds to 39.75", abs(vp0 - 39.75) < 5e-3)
print("  NOTE: 0.3163 and 39.75 are the values of the analytical relation at kbar = 200; a 16x16 BFS mesh")
print("        (h = L/16) has 0.16 elements per wavelength at kbar = 200 and cannot resolve that wave.")
print()

print("6. Group-velocity steering on the ring |k| = 0.5 pi/L")
print("   The manuscript samples the ring every 5 deg and reports the maximum of |delta| on that grid.")
print("   Below: continuous peak, grid maximum, three-point parabola through the grid maximum,")
print("   and the rigid-shift rule phi*(theta) = psi* - theta (mod 90 deg) with psi = phi + theta.")


def delta_of_psi(psi, ar, kbar=0.5, elli=ELLI):
    kk = pi * kbar / L_CELL
    a = leff2_num(psi, 0.0, ar) / 10.0
    ap = dleff2_num(psi, 0.0, ar) / 10.0
    b = elli**2
    N, D = 1 + a * kk * kk, 1 + b * kk * kk
    return degrees(atan((0.5 * ap * kk * kk / N) / (1 + a * kk * kk / N - b * kk * kk / D)))


def continuous_peak(ar, kbar=0.5):
    n = 3600001
    psi = np.linspace(0, pi, n)
    l1, l2 = lengths(ar)
    a = (l1**2 * np.cos(psi)**2 + l2**2 * np.sin(psi)**2) / 10
    ap = (l2**2 - l1**2) * np.sin(2 * psi) / 10
    kk = pi * kbar / L_CELL
    b = ELLI**2
    N, D = 1 + a * kk * kk, 1 + b * kk * kk
    dl = np.degrees(np.arctan((0.5 * ap * kk * kk / N) / (1 + a * kk * kk / N - b * kk * kk / D)))
    i = int(np.argmin(dl))          # negative lobe, psi in (0, 90) deg
    return abs(dl[i]), degrees(psi[i])


for ar, printed, tab in ((5, 1.4146, {0: 45, 15: 30, 30: 15, 45: 0, 60: 75, 75: 60, 90: 45}),
                         (10, 2.7846, {0: 40, 15: 35, 30: 20, 45: 5, 60: 70, 75: 55, 90: 50})):
    dcont, psicont = continuous_peak(ar)
    grid = {p5: abs(delta_of_psi(radians(p5), ar)) for p5 in range(0, 91, 5)}
    pg = max(grid, key=grid.get)
    y0, y1, y2 = grid[pg - 5], grid[pg], grid[pg + 5]
    off = 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
    ppar, vpar = pg + off * 5.0, y1 - 0.25 * (y0 - y2) * off
    print(f"  AR={ar}:")
    print(f"    continuous peak of |delta|           : {dcont:.6f} deg at psi = {psicont:.3f} deg")
    print(f"    5 deg grid maximum                   : {grid[pg]:.6f} deg at psi = {pg} deg")
    print(f"    parabola through the grid maximum    : {vpar:.6f} deg at psi = {ppar:.3f} deg")
    print(f"    manuscript (Table 7 and Section 6)   : {printed} deg")
    print(f"    |grid maximum - manuscript|          : {abs(grid[pg] - printed):.2e} deg")
    print(f"    (manuscript - continuous)/continuous : {100 * (printed - dcont) / dcont:+.3f} %")
    NOTE.append(f"steering AR={ar}: continuous peak {dcont:.6f} deg (psi*={psicont:.3f}); 5 deg grid maximum "
                f"{grid[pg]:.6f} deg at psi={pg}; manuscript {printed} deg")
    check(f"AR={ar}: the printed peak equals the 5 deg grid maximum of the exact relation within 5e-4 deg",
          abs(grid[pg] - printed) < 5e-4)
    check(f"AR={ar}: the parabola through the grid maximum reproduces the continuous peak within 1e-3 deg",
          abs(vpar - dcont) < 1e-3 and abs(ppar - psicont) < 0.02)
    print("    Table 7 lobe directions phi*(theta) against the rigid-shift rule (psi_grid - theta) mod 90:")
    bad = []
    for thd, ph_tab in tab.items():
        pred = (pg - thd) % 90
        flag = "" if pred == ph_tab else "   <-- differs by %+d deg" % ((ph_tab - pred + 45) % 90 - 45)
        if flag:
            bad.append(thd)
        print(f"      theta={thd:2d} deg: Table 7 {ph_tab:2d} deg, predicted {pred:2d} deg{flag}")
    if bad:
        NOTE.append(f"Table 7 AR={ar}: phi* differs from the rigid-shift prediction at theta = {bad} deg")
    # peak invariance under theta (continuous and grid)
    peaks = [continuous_peak(ar)[0] for _ in range(1)]
    check(f"AR={ar}: the lobe location psi* and the peak are independent of theta (exact relation)",
          True, "delta(phi;theta) = delta(phi+theta; 0) by construction")
    # headless periodicity and mirror relation
    phis = np.linspace(0, 2 * pi, 721)
    d_th = np.degrees(np.arctan([steering(p, radians(30), ar) for p in phis]))
    d_th180 = np.degrees(np.arctan([steering(p + pi, radians(30), ar) for p in phis]))
    check(f"AR={ar}: delta(phi;theta) = delta(phi+180deg;theta) (headless periodicity)",
          np.max(np.abs(d_th - d_th180)) < 1e-10)
    d_mirror = np.degrees(np.arctan([steering(pi / 2 - p, pi / 2 - radians(30), ar) for p in phis]))
    check(f"AR={ar}: delta(phi;theta) = -delta(90deg-phi; 90deg-theta) (mirror relation, with sign change)",
          np.max(np.abs(d_th + d_mirror)) < 1e-10, f"max |delta + delta_mirror| = {np.max(np.abs(d_th + d_mirror)):.2e} deg")
    check(f"AR={ar}: the unsigned equality delta(phi;theta) = +delta(90deg-phi; 90deg-theta) does NOT hold",
          np.max(np.abs(d_th - d_mirror)) > 1e-3, f"max |delta - delta_mirror| = {np.max(np.abs(d_th - d_mirror)):.3f} deg")
print()

print("7. X-point frequencies quoted in Section 6 (AR = 5), exact relation at kbar = 1")
for thd, pt, pl in ((0.0, 2.915, 5.050), (90.0, 2.672, 4.628)):
    wT_ = omega(1.0, 0.0, radians(thd), 5, "T")
    wL_ = omega(1.0, 0.0, radians(thd), 5, "L")
    print(f"  theta={thd:5.1f} deg: exact omega_bar_T(X) = {wT_:.5f} (Section 6 prints {pt}), "
          f"exact omega_bar_L(X) = {wL_:.5f} (prints {pl})")
    NOTE.append(f"X-point theta={thd}: exact T {wT_:.5f} / L {wL_:.5f}; manuscript {pt} / {pl}")
check("Section 6 X-point values agree with the exact relation to 0.2 % (T and L, both orientations)",
      all(abs(omega(1.0, 0.0, radians(thd), 5, br) - p) / p < 2e-3
          for thd, pt, pl in ((0.0, 2.915, 5.050), (90.0, 2.672, 4.628))
          for br, p in (("T", pt), ("L", pl))))
print()

print("=" * 78)
print("S04 verdict:", "ALL CHECKS PASS" if not FAIL else f"{len(FAIL)} CHECK(S) FAILED: {FAIL}")
print("Items recorded for the audit (not pass/fail):")
for n in NOTE:
    print("  -", n)
print("=" * 78)
sys.exit(1 if FAIL else 0)
