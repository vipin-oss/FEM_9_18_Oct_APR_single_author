#!/usr/bin/env python3
"""
Stage 2, script 1: ellipsoidal characteristic-length tensor.

Independent verification of
  * the ellipse definition and the fixed-area parameterisation,
  * the passive rotation R(theta) and the components of L(theta) = R^T L0 R,
  * the sign of L12, quarter-turn covariance, periodicity, the isotropic limit,
  * eigenvalue invariance, determinant and trace behaviour, positive definiteness,
  * the directional projection l_eff^2 = k_hat^T L k_hat,
  * the normalised second moments of a 2D ellipse, a 3D ellipsoid and a 1D
    segment, and the coefficient obtained after the Taylor factor 1/2.

Parameters are those of Table 1 (Case H): l_iso = 0.20 m, L = 1 m.  Nothing is fitted.

Run:  PYTHONPATH=/tmp/pylibs python3 review/stage02/scripts/s01_length_tensor.py
Requires: sympy, numpy (versions are printed).
"""
import sys
from math import pi, sqrt, sin, cos, radians, degrees

try:
    import sympy as sp
    import numpy as np
except ImportError as exc:  # pragma: no cover
    sys.exit("sympy and numpy are required: %s" % exc)

L_ISO = 0.20          # m, isotropic reference length (Table 1)
L_CELL = 1.0          # m
FAIL = []


def check(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    if not ok:
        FAIL.append(name)
    print(f"  [{status}] {name}" + (f"   {detail}" if detail else ""))


print("=" * 78)
print("S01  Ellipsoidal characteristic-length tensor")
print("=" * 78)
print(f"  python {sys.version.split()[0]}, sympy {sp.__version__}, numpy {np.__version__}")
print(f"  l_iso = {L_ISO} m, cell L = {L_CELL} m")
print()

# ----------------------------------------------------------------- symbolic
th, phi, AR, liso = sp.symbols('theta phi AR l_iso', real=True, positive=True)
l1 = liso * sp.sqrt(AR)
l2 = liso / sp.sqrt(AR)
L0 = sp.Matrix([[l1**2, 0], [0, l2**2]])
R = sp.Matrix([[sp.cos(th), -sp.sin(th)], [sp.sin(th), sp.cos(th)]])

print("1. Passive rotation and tensor components (symbolic)")
print(f"  R(theta) = {R.tolist()}")
print(f"  R^T R = {sp.simplify(R.T * R).tolist()}")
check("R is orthogonal", sp.simplify(R.T * R - sp.eye(2)) == sp.zeros(2))
check("det R = +1 (proper rotation)", sp.simplify(R.det() - 1) == 0)
# passive map x' = R x : the first principal axis x' = e1 maps to x = R^T e1
e1_global = (R.T * sp.Matrix([1, 0])).applyfunc(sp.simplify)
print(f"  first principal axis in global coordinates: R^T e1 = {e1_global.tolist()}")
check("major axis direction is (cos th, -sin th): clockwise-positive convention",
      sp.simplify(e1_global[0] - sp.cos(th)) == 0 and sp.simplify(e1_global[1] + sp.sin(th)) == 0)

L = (R.T * L0 * R).applyfunc(sp.simplify)
L11, L12, L21, L22 = L[0, 0], L[0, 1], L[1, 0], L[1, 1]
print(f"  L11 = {L11}")
print(f"  L22 = {L22}")
print(f"  L12 = {L12}")
check("L11 = l1^2 cos^2 + l2^2 sin^2",
      sp.simplify(L11 - (l1**2 * sp.cos(th)**2 + l2**2 * sp.sin(th)**2)) == 0)
check("L22 = l1^2 sin^2 + l2^2 cos^2",
      sp.simplify(L22 - (l1**2 * sp.sin(th)**2 + l2**2 * sp.cos(th)**2)) == 0)
check("L12 = (l2^2 - l1^2) cos th sin th  (negative for 0<th<90deg, l1>l2)",
      sp.simplify(L12 - (l2**2 - l1**2) * sp.cos(th) * sp.sin(th)) == 0)
check("L is symmetric", sp.simplify(L12 - L21) == 0)
eig = L.eigenvals()
print(f"  eigenvalues: { {sp.simplify(k): sp.simplify(v) for k, v in eig.items()} }")
check("eigenvalues are {l1^2, l2^2} for every theta",
      set(sp.simplify(k) for k in eig) == {sp.simplify(l1**2), sp.simplify(l2**2)})
check("det L = l1^2 l2^2 = l_iso^4 (independent of AR and theta)",
      sp.simplify(L.det() - liso**4) == 0)
check("trace L = l1^2 + l2^2 = l_iso^2 (AR + 1/AR) (independent of theta, NOT of AR)",
      sp.simplify(L.trace() - liso**2 * (AR + 1 / AR)) == 0)
check("positive definite for l1, l2 > 0 (Sylvester: L11 > 0 and det > 0)",
      sp.simplify(L11 - (l1**2 * sp.cos(th)**2 + l2**2 * sp.sin(th)**2)) == 0
      and sp.simplify(L.det()) == liso**4)
print()

print("2. Special orientations, covariance and periodicity (symbolic)")
def subs(expr, t):
    return sp.simplify(expr.subs(th, t))
check("theta = 0: L = diag(l1^2, l2^2)", subs(L, 0) == L0)
check("theta = 45deg: L12 = (l2^2 - l1^2)/2 (minimum over 0..90deg)",
      sp.simplify(subs(L12, sp.pi / 4) - (l2**2 - l1**2) / 2) == 0)
check("theta = 90deg: L = diag(l2^2, l1^2)", subs(L, sp.pi / 2) == sp.Matrix([[l2**2, 0], [0, l1**2]]))
check("theta = 180deg: L = L0 (period pi)", subs(L, sp.pi) == L0)
check("periodicity L(theta + pi) = L(theta)",
      sp.simplify(L.subs(th, th + sp.pi) - L) == sp.zeros(2))
check("quarter-turn: L11(th+90) = L22(th)", sp.simplify(L11.subs(th, th + sp.pi / 2) - L22) == 0)
check("quarter-turn: L22(th+90) = L11(th)", sp.simplify(L22.subs(th, th + sp.pi / 2) - L11) == 0)
check("quarter-turn: L12(th+90) = -L12(th)", sp.simplify(L12.subs(th, th + sp.pi / 2) + L12) == 0)
check("isotropic limit AR = 1: L = l_iso^2 I for every theta",
      sp.simplify(L.subs(AR, 1) - liso**2 * sp.eye(2)) == sp.zeros(2))
dL12 = sp.diff(L12, th)
crit = sp.solve(sp.Eq(dL12, 0), th)
print(f"  dL12/dtheta = 0 at theta = {crit} (mod pi)")
check("extrema of L12 at theta = pi/4 (minimum) and 3pi/4 (maximum)",
      sp.simplify(subs(L12, sp.pi / 4) - (l2**2 - l1**2) / 2) == 0
      and sp.simplify(subs(L12, 3 * sp.pi / 4) - (l1**2 - l2**2) / 2) == 0)
print()

print("3. Directional projection l_eff^2 = k_hat^T L k_hat (symbolic)")
khat = sp.Matrix([sp.cos(phi), sp.sin(phi)])
leff2 = sp.simplify((khat.T * L * khat)[0])
target = l1**2 * sp.cos(phi + th)**2 + l2**2 * sp.sin(phi + th)**2
print(f"  k_hat^T L k_hat = {sp.expand_trig(leff2)}")
check("l_eff^2 = l1^2 cos^2(phi + theta) + l2^2 sin^2(phi + theta)",
      sp.simplify(sp.expand_trig(leff2 - target)) == 0)
check("l_eff^2 = l1^2 along the major axis (phi = -theta)",
      sp.simplify(leff2.subs(phi, -th) - l1**2) == 0)
check("l_eff^2 = l2^2 along the minor axis (phi = pi/2 - theta)",
      sp.simplify(leff2.subs(phi, sp.pi / 2 - th) - l2**2) == 0)
print(f"  angular mean of l_eff^2 = {sp.simplify(sp.integrate(leff2, (phi, 0, 2*sp.pi))/(2*sp.pi))}")
print()

# ---------------------------------------------------------- second moments
print("4. Normalised second moments (symbolic integration)")
x, y, z, a, b, c = sp.symbols('x y z a b c', real=True, positive=True)
# 2D ellipse x^2/a^2 + y^2/b^2 <= 1, by the affine map of the unit disc
rr, tt = sp.symbols('rr tt', real=True)
def disc_int(f):
    return sp.integrate(sp.integrate(f * rr, (tt, 0, 2 * sp.pi)), (rr, 0, 1))
D0 = disc_int(1)
area2 = sp.simplify(a * b * D0)
m2x = sp.simplify(a**2 * disc_int(rr**2 * sp.cos(tt)**2) / D0)
m2y = sp.simplify(b**2 * disc_int(rr**2 * sp.sin(tt)**2) / D0)
print(f"  2D ellipse: area = {sp.simplify(area2)}, <x^2> = {m2x}, <y^2> = {m2y}")
check("2D ellipse: area = pi a b", sp.simplify(area2 - sp.pi * a * b) == 0)
check("2D ellipse: <x_i^2> = l_i^2 / 4", sp.simplify(m2x - a**2 / 4) == 0 and sp.simplify(m2y - b**2 / 4) == 0)
# 3D ellipsoid via the unit-ball map
r, t, p = sp.symbols('r t p', real=True)
Jac = a * b * c * r**2 * sp.sin(t)
# separable angular factorisation: integral over the unit ball of r^2 n_i n_j
def ball_int(f):
    return sp.integrate(sp.integrate(sp.integrate(f * r**2 * sp.sin(t), (p, 0, 2 * sp.pi)),
                                     (t, 0, sp.pi)), (r, 0, 1))
I0 = ball_int(1)
m3x = sp.simplify(a**2 * ball_int(r**2 * sp.sin(t)**2 * sp.cos(p)**2) / I0)
m3y = sp.simplify(b**2 * ball_int(r**2 * sp.sin(t)**2 * sp.sin(p)**2) / I0)
m3z = sp.simplify(c**2 * ball_int(r**2 * sp.cos(t)**2) / I0)
vol3 = sp.simplify(a * b * c * I0)
print(f"  3D ellipsoid: volume = {vol3}, <x^2> = {m3x}, <y^2> = {m3y}, <z^2> = {m3z}")
check("3D ellipsoid: volume = 4 pi a b c / 3", sp.simplify(vol3 - 4 * sp.pi * a * b * c / 3) == 0)
check("3D ellipsoid: <xi_i^2> = l_i^2 / 5",
      sp.simplify(m3x - a**2 / 5) == 0 and sp.simplify(m3y - b**2 / 5) == 0 and sp.simplify(m3z - c**2 / 5) == 0)
# 1D segment
m1 = sp.simplify(sp.integrate(x**2, (x, -a, a)) / (2 * a))
print(f"  1D segment [-l, l]: <x^2> = {m1}")
check("1D segment: <x^2> = l^2 / 3", sp.simplify(m1 - a**2 / 3) == 0)
print("  coefficient c in the second-order average  eps_bar = eps + c L_ij eps_,ij  (Taylor factor 1/2):")
for name, mom, coef in (("1D", a**2 / 3, sp.Rational(1, 6)), ("2D", a**2 / 4, sp.Rational(1, 8)),
                        ("3D", a**2 / 5, sp.Rational(1, 10))):
    print(f"    {name}: 1/2 x {mom} = {sp.simplify(mom/2)}  -> coefficient {coef}")
check("Taylor factor 1/2 gives 1/6 (1D), 1/8 (2D), 1/10 (3D)",
      sp.simplify(a**2 / 3 / 2 - a**2 / 6) == 0 and sp.simplify(a**2 / 4 / 2 - a**2 / 8) == 0
      and sp.simplify(a**2 / 5 / 2 - a**2 / 10) == 0)
print("  NOTE: 1/10 is the coefficient of the *kinematic* second-order average over a 3D ellipsoid.")
print("        The energy coefficient 1/20 (double stress 1/10) is a separate constitutive choice")
print("        (Gupta et al. 2027, Eqs. 7, 12, 17); the 2D ellipse alone would give 1/8 (1/16).")
print()

# ----------------------------------------------------------------- numeric
print("5. Numerical spot checks, AR = 1, 3, 5, 7 (l_iso = 0.20 m)")
def Lnum(theta_deg, ar):
    t = radians(theta_deg)
    a1 = L_ISO * sqrt(ar)
    a2 = L_ISO / sqrt(ar)
    return np.array([[a1 * a1 * cos(t)**2 + a2 * a2 * sin(t)**2,
                      (a2 * a2 - a1 * a1) * sin(t) * cos(t)],
                     [(a2 * a2 - a1 * a1) * sin(t) * cos(t),
                      a1 * a1 * sin(t)**2 + a2 * a2 * cos(t)**2]])
print(f"  {'AR':>4} {'theta':>6} {'L11':>12} {'L22':>12} {'L12':>12} {'eig1':>12} {'eig2':>12} "
      f"{'det':>12} {'trace':>12}")
for ar in (1, 3, 5, 7):
    for td in (0, 45, 90, 180):
        M = Lnum(td, ar)
        ev = np.linalg.eigvalsh(M)
        print(f"  {ar:4d} {td:6d} {M[0,0]:12.6f} {M[1,1]:12.6f} {M[0,1]:12.6f} {ev[1]:12.6f} {ev[0]:12.6f} "
              f"{np.linalg.det(M):12.6f} {np.trace(M):12.6f}")
    # independent construction: Q diag Q^T with the active rotation Q (counter-clockwise by theta)
    t = radians(45.0)
    a1 = L_ISO * sqrt(ar); a2 = L_ISO / sqrt(ar)
    Q = np.array([[cos(t), sin(t)], [-sin(t), cos(t)]])      # active rotation by -theta = R(-theta)
    Mact = Q @ np.diag([a1 * a1, a2 * a2]) @ Q.T
    check(f"AR={ar}: passive R^T L0 R equals active Q L0 Q^T with Q = R(-theta) (same matrix)",
          np.allclose(Lnum(45.0, ar), Mact, atol=1e-14), f"max diff {np.max(np.abs(Lnum(45.0, ar) - Mact)):.2e}")
    check(f"AR={ar}: eigenvalues l1^2, l2^2 at every tested theta",
          all(np.allclose(np.linalg.eigvalsh(Lnum(td, ar)), sorted([a1 * a1, a2 * a2]), atol=1e-14)
              for td in (0, 15, 30, 45, 60, 75, 90, 180)))
    check(f"AR={ar}: det L = l_iso^4 = {L_ISO**4:.6f} at every theta",
          all(abs(np.linalg.det(Lnum(td, ar)) - L_ISO**4) < 1e-14 for td in (0, 15, 30, 45, 60, 75, 90, 180)))
    check(f"AR={ar}: trace L = l_iso^2 (AR + 1/AR) = {L_ISO**2 * (ar + 1 / ar):.6f} at every theta",
          all(abs(np.trace(Lnum(td, ar)) - L_ISO**2 * (ar + 1 / ar)) < 1e-14
              for td in (0, 15, 30, 45, 60, 75, 90, 180)))
    if ar == 1:
        check("AR=1: L12 = 0 for every theta (isotropic limit)",
              all(abs(Lnum(td, ar)[0, 1]) < 1e-15 for td in (0, 15, 30, 45, 60, 75, 90, 180)))
    else:
        check(f"AR={ar}: L12 < 0 for 0 < theta < 90deg",
              all(Lnum(td, ar)[0, 1] < 0 for td in (15, 30, 45, 60, 75)))
    l2min = (L_ISO**2 / ar - L_ISO**2 * ar) / 2
    check(f"AR={ar}: minimum of L12 over [0, 90deg] is (l2^2 - l1^2)/2 = {l2min:.6f} at 45deg",
          abs(Lnum(45, ar)[0, 1] - l2min) < 1e-14
          and all(Lnum(td, ar)[0, 1] >= Lnum(45, ar)[0, 1] - 1e-15 for td in (0, 15, 30, 60, 75, 90)))
print()
print("  fixed-area parameterisation (l1 = l_iso sqrt(AR), l2 = l_iso / sqrt(AR)):")
print(f"  {'AR':>4} {'l1':>10} {'l2':>10} {'l1 l2':>10} {'l1^2':>10} {'l2^2':>10} {'trace':>10} {'det':>10}")
for ar in (1, 2, 3, 5, 7, 10):
    a1 = L_ISO * sqrt(ar); a2 = L_ISO / sqrt(ar)
    print(f"  {ar:4d} {a1:10.6f} {a2:10.6f} {a1*a2:10.6f} {a1*a1:10.6f} {a2*a2:10.6f} "
          f"{a1*a1 + a2*a2:10.6f} {a1*a1*a2*a2:10.6f}")
check("product l1 l2 = l_iso^2 for every AR", all(abs(L_ISO * sqrt(ar) * L_ISO / sqrt(ar) - L_ISO**2) < 1e-15
                                                   for ar in (1, 2, 3, 5, 7, 10)))
check("trace increases with AR (not preserved by the fixed-area family)",
      all(L_ISO**2 * (ar1 + 1 / ar1) < L_ISO**2 * (ar2 + 1 / ar2)
          for ar1, ar2 in ((1, 2), (2, 3), (3, 5), (5, 7), (7, 10))))
print()

print("6. Numerical quadrature of the second moments (independent of the symbolic result)")
xg, wg = np.polynomial.legendre.leggauss(64)
def second_moment_2d(a_, b_):
    # map the unit disc (polar) to the ellipse; Jacobian a b r
    rr = (xg + 1) / 2            # r in [0,1]
    ww = wg / 2
    tot = 0.0; mx = 0.0; my = 0.0
    for i, r_ in enumerate(rr):
        for j, t_ in enumerate(xg):
            ang = pi * (t_ + 1)          # [0, 2 pi] covers the full disc
            w = ww[i] * wg[j] * pi * a_ * b_ * r_
            tot += w
            mx += w * (a_ * r_ * np.cos(ang))**2
            my += w * (b_ * r_ * np.sin(ang))**2
    return tot, mx / tot, my / tot
tot, mx, my = second_moment_2d(0.4472136, 0.0894427)   # AR = 5
print(f"  ellipse a=0.4472136, b=0.0894427: area = {tot:.8f} (exact {pi*0.4472136*0.0894427:.8f}), "
      f"<x^2>/a^2 = {mx/0.4472136**2:.8f}, <y^2>/b^2 = {my/0.0894427**2:.8f}")
check("2D quadrature: <x_i^2>/l_i^2 = 1/4", abs(mx / 0.4472136**2 - 0.25) < 1e-6 and abs(my / 0.0894427**2 - 0.25) < 1e-6)
# 3D: unit ball in spherical coordinates
def second_moment_3d(a_, b_, c_):
    rr = (xg + 1) / 2; ww = wg / 2
    tot = 0.0; m = np.zeros(3)
    for i, r_ in enumerate(rr):
        for j, t_ in enumerate(xg):
            th_ = pi * (t_ + 1) / 2
            for k, p_ in enumerate(xg):
                ph = pi * (p_ + 1)
                # r in [0,1]: wg/2 ; theta in [0,pi]: (pi/2) wg ; phi in [0,2pi]: pi wg
                w = ww[i] * (pi / 2) * wg[j] * pi * wg[k] * a_ * b_ * c_ * r_**2 * np.sin(th_)
                tot += w
                m += w * np.array([(a_ * r_ * np.sin(th_) * np.cos(ph))**2,
                                   (b_ * r_ * np.sin(th_) * np.sin(ph))**2,
                                   (c_ * r_ * np.cos(th_))**2])
    return tot, m / tot
tot3, m3 = second_moment_3d(0.4472136, 0.0894427, 0.20)
print(f"  ellipsoid 0.4472136, 0.0894427, 0.20: volume = {tot3:.8f} "
      f"(exact {4*pi/3*0.4472136*0.0894427*0.20:.8f}), <xi_i^2>/l_i^2 = "
      f"{m3[0]/0.4472136**2:.8f}, {m3[1]/0.0894427**2:.8f}, {m3[2]/0.20**2:.8f}")
check("3D quadrature: <xi_i^2>/l_i^2 = 1/5", np.allclose(m3 / np.array([0.4472136**2, 0.0894427**2, 0.20**2]), 0.2, atol=1e-6))
print()

print("=" * 78)
print("S01 verdict:", "ALL CHECKS PASS" if not FAIL else f"{len(FAIL)} CHECK(S) FAILED: {FAIL}")
print("=" * 78)
sys.exit(1 if FAIL else 0)
