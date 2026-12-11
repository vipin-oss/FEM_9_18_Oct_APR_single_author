#!/usr/bin/env python3
"""
Stage 2, script 6: folded spectrum (q = k + G) and interface conditions in a periodic cell.

Checks:
  1. continuum folding: u = exp(ikx) U(x) with U periodic is also exp(iqx) V(x) with V periodic,
     q = k + G, G = 2 pi m / L, and the residual of Eq. (eq:strong_form) is unchanged;
  2. plane-wave folding in a homogeneous cell: the discrete Bloch spectrum at k equals the
     sorted plane-wave spectrum omega(k + G_n), at fourth order;
  3. discrete folding in the real-basis Bloch reduction of Section 4: K(k + G) = K(k) and
     M(k + G) = M(k) to roundoff, so the spectra coincide (zone periodicity);
  4. two-phase cell with piecewise-constant coefficients: the transfer-matrix spectrum of the
     continuum problem with the interface conditions of Section 2 is reproduced by the
     Hermite finite elements at fourth order;
  5. the interface conditions are satisfied by the discrete eigenfunction: the jumps of the
     double traction [[R]] and of the dynamic traction [[p^dyn]] across the interface tend to
     zero with mesh refinement, and the weak (nodal) interface equilibrium holds to roundoff.

Run:  PYTHONPATH=/tmp/pylibs python3 review/stage02/scripts/s06_folded_spectrum.py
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
print("S06  Folded spectrum q = k + G and interface conditions")
print("=" * 78)
print(f"  python {sys.version.split()[0]}, sympy {sp.__version__}, numpy {np.__version__}")
print()

# ---------------------------------------------------------------------------
print("1. Continuum folding (symbolic)")
x, t = sp.symbols('x t', real=True)
k, q, Lc = sp.symbols('k q L', real=True, positive=True)
m = sp.symbols('m', integer=True)
G = 2 * sp.pi * m / Lc
E, rho, l, ell, om = sp.symbols('E rho l ell omega', positive=True)
c = sp.symbols('c_m2 c_m1 c_0 c_1 c_2')
U = sum(cc * sp.exp(sp.I * 2 * sp.pi * j * x / Lc) for j, cc in zip(range(-2, 3), c))      # L-periodic envelope
u_k = sp.exp(sp.I * k * x) * U
V = sp.exp(-sp.I * G * x) * U
u_q = sp.exp(sp.I * q * x) * V
check("U is L-periodic", sp.simplify(U.subs(x, x + Lc) - U) == 0)
check("V(x) = exp(-iGx) U(x) is L-periodic: V(x + L) = V(x)", sp.simplify(V.subs(x, x + Lc) - V) == 0)
check("exp(iqL) = exp(ikL) for q = k + G, G = 2 pi m/L", sp.simplify(sp.exp(sp.I * (k + G) * Lc) - sp.exp(sp.I * k * Lc)) == 0)
check("u_k(x + L) = exp(ikL) u_k(x) and u_q(x + L) = exp(iqL) u_q(x) = exp(ikL) u_q(x) for q = k + G: the same Bloch condition",
      sp.simplify(u_k.subs(x, x + Lc) - sp.exp(sp.I * k * Lc) * u_k) == 0
      and sp.simplify(sp.expand(u_q.subs(x, x + Lc) - sp.exp(sp.I * q * Lc) * u_q)) == 0
      and sp.simplify((u_q.subs(x, x + Lc) - sp.exp(sp.I * k * Lc) * u_q).subs(q, k + G)) == 0)
u_tt = -om**2 * u_k
resid_k = E * sp.diff(u_k, x, 2) - E * l**2 / 10 * sp.diff(u_k, x, 4) - rho * (u_tt - ell**2 * sp.diff(u_tt, x, 2))
resid_q = E * sp.diff(u_q, x, 2) - E * l**2 / 10 * sp.diff(u_q, x, 4) \
    - rho * (-om**2 * u_q - ell**2 * sp.diff(-om**2 * u_q, x, 2))
resid_q_sub = sp.expand(resid_q.subs(q, k + G).doit())
resid_k_exp = sp.expand(resid_k.doit())
check("the residual of Eq. (eq:strong_form) written with (q, V) equals the residual written with (k, U)",
      sp.simplify(resid_q_sub - resid_k_exp) == 0)
check("the two representations are the same function: exp(iqx) V = exp(ikx) U for q = k + G",
      sp.simplify((u_q - u_k).subs(q, k + G)) == 0)
print()

# ---------------------------------------------------------------------------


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


def assemble(Nel, props):
    """props(e) -> (E, rho, l^2, ell^2) for element e; returns K0, M0 (unreduced, nodes 0..Nel)."""
    h = 1.0 / Nel
    M0e, Mge, Kce, Kge = hermite_mats(h)
    nd = 2 * (Nel + 1)
    K = np.zeros((nd, nd))
    M = np.zeros((nd, nd))
    for e in range(Nel):
        E_, rho_, l2_, ell2_ = props(e)
        Ke = E_ * (Kce + l2_ / 10 * Kge)
        Me = rho_ * (M0e + ell2_ * Mge)
        idx = [2 * e, 2 * e + 1, 2 * e + 2, 2 * e + 3]
        K[np.ix_(idx, idx)] += Ke
        M[np.ix_(idx, idx)] += Me
    return K, M


def reduce_bloch(K, M, Nel, kL):
    """real-basis reduction: the slave node Nel carries the phase exp(i k L)."""
    nd = 2 * (Nel + 1)
    T = np.zeros((nd, 2 * Nel), dtype=complex)
    for j in range(2 * Nel):
        T[j, j] = 1.0
    ph = np.exp(1j * kL)
    T[2 * Nel, 0] = ph
    T[2 * Nel + 1, 1] = ph
    Kr = T.conj().T @ K @ T
    Mr = T.conj().T @ M @ T
    return Kr, Mr


def eig_hermitian(Kr, Mr):
    """generalised eigenproblem K x = w^2 M x with M Hermitian positive definite (Cholesky reduction)."""
    Lc_ = np.linalg.cholesky(Mr)
    Linv = np.linalg.inv(Lc_)
    A = Linv @ Kr @ Linv.conj().T
    A = 0.5 * (A + A.conj().T)
    w2, Y = np.linalg.eigh(A)
    X = Linv.conj().T @ Y
    return w2, X


def spectrum(Kr, Mr):
    w2, _ = eig_hermitian(Kr, Mr)
    return np.sqrt(np.maximum(w2, 0.0))


def exact_omega(kv, E_, l2_, ell2_, rho_=1.0):
    return np.sqrt(E_ / rho_ * kv**2 * (1 + l2_ * kv**2 / 10) / (1 + ell2_ * kv**2))


print("2. Plane-wave folding in a homogeneous cell")
hom = lambda e: (1.0, 1.0, 0.04, 0.04)
Nel = 64
kL = 0.3 * np.pi
K0, M0 = assemble(Nel, hom)
Kr, Mr = reduce_bloch(K0, M0, Nel, kL)
w_fem = spectrum(Kr, Mr)
ns = np.arange(-4, 5)
w_pw = np.sort(exact_omega(kL + 2 * np.pi * ns, 1.0, 0.04, 0.04))
ncomp = 5
dev = np.max(np.abs(w_fem[:ncomp] - w_pw[:ncomp]) / w_pw[:ncomp])
check("homogeneous cell, kbar = 0.3: the five lowest discrete eigenvalues equal the five lowest "
      "plane-wave frequencies omega(k + G_n), n = -4..4", dev < 1e-5,
      f"max relative deviation {dev:.2e}; discrete {np.array2string(w_fem[:ncomp], precision=6)}; "
      f"plane-wave {np.array2string(w_pw[:ncomp], precision=6)}")
devs = []
for Nel_ in (16, 32, 64):
    K_, M_ = assemble(Nel_, hom)
    Kr_, Mr_ = reduce_bloch(K_, M_, Nel_, kL)
    devs.append(np.max(np.abs(spectrum(Kr_, Mr_)[:ncomp] - w_pw[:ncomp]) / w_pw[:ncomp]))
check("the deviation of the folded plane-wave spectrum decreases at fourth order under refinement",
      3.5 < np.log2(devs[0] / devs[1]) < 4.5 and 3.5 < np.log2(devs[1] / devs[2]) < 4.5,
      f"max rel. deviation {devs[0]:.2e} (16), {devs[1]:.2e} (32), {devs[2]:.2e} (64)")
print()

# ---------------------------------------------------------------------------
print("3. Discrete folding in the real-basis Bloch reduction")
for kbar in (0.3, 0.7, 1.0):
    kL = kbar * np.pi
    Kr, Mr = reduce_bloch(K0, M0, Nel, kL)
    maxK = 0.0
    maxM = 0.0
    maxw = 0.0
    for mshift in (1, 2, -3):
        qL = kL + 2 * np.pi * mshift
        Kq, Mq = reduce_bloch(K0, M0, Nel, qL)
        maxK = max(maxK, np.max(np.abs(Kq - Kr)) / np.max(np.abs(Kr)))
        maxM = max(maxM, np.max(np.abs(Mq - Mr)) / np.max(np.abs(Mr)))
        wq, wk = spectrum(Kq, Mq), spectrum(Kr, Mr)
        maxw = max(maxw, np.max(np.abs(wq - wk)) / np.max(wk))
    check(f"kbar = {kbar}: K(k + G) = K(k), M(k + G) = M(k) and identical spectra for G = 2 pi m/L, m = 1, 2, -3",
          maxK < 1e-13 and maxM < 1e-13 and maxw < 1e-13,
          f"max rel. matrix change {maxK:.1e}, {maxM:.1e}; max rel. spectrum change {maxw:.1e}")
check("the reduced matrices are Hermitian (Eq. eq:hermiticity)", np.max(np.abs(Kr - Kr.conj().T)) < 1e-13 * np.max(np.abs(Kr))
      and np.max(np.abs(Mr - Mr.conj().T)) < 1e-13 * np.max(np.abs(Mr)))
a_if = 0.7


def two_phase(Nel_):
    n1 = int(round(a_if * Nel_))
    return lambda e: (1.0, 1.0, 0.01, 0.01) if e < n1 else (25.0, 5.546, 0.04, 0.04)


K2, M2 = assemble(20, two_phase(20))
Kr2, Mr2 = reduce_bloch(K2, M2, 20, 0.6 * np.pi)
Kq2, Mq2 = reduce_bloch(K2, M2, 20, 0.6 * np.pi + 2 * np.pi)
check("two-phase cell, kbar = 0.6: K(k + G) = K(k) and identical spectra",
      np.max(np.abs(Kq2 - Kr2)) < 1e-12 * np.max(np.abs(Kr2))
      and np.max(np.abs(spectrum(Kq2, Mq2) - spectrum(Kr2, Mr2))) / np.max(spectrum(Kr2, Mr2)) < 1e-13)
print()

# ---------------------------------------------------------------------------
print("4. Two-phase cell: global-matrix spectrum and finite-element convergence")
E1, rho1, l1sq, e1sq = 1.0, 1.0, 0.01, 0.01
E2, rho2, l2sq, e2sq = 25.0, 5.546, 0.04, 0.04
d1, d2 = a_if, 1.0 - a_if


def layer_rates(E_, rho_, l2_, ell2_, w):
    """growth rate mu (evanescent pair) and wavenumber nu (oscillatory pair) of
    u_xxxx = (10/(E l^2)) [(E - rho ell^2 w^2) u_xx + rho w^2 u]."""
    a_ = 10 * rho_ * w**2 / (E_ * l2_)
    b_ = 10 * (E_ - rho_ * ell2_ * w**2) / (E_ * l2_)
    disc = np.sqrt(b_**2 + 4 * a_)
    return np.sqrt(max(0.5 * (b_ + disc), 1e-300)), np.sqrt(max(0.5 * (disc - b_), 0.0))


def modes(mu, nu, xi, d):
    """evanescent modes decaying from each end and the oscillatory pair, with derivatives."""
    g = np.array([np.exp(-mu * xi), np.exp(-mu * (d - xi)), np.exp(1j * nu * xi), np.exp(-1j * nu * xi)])
    gp = np.array([-mu * g[0], mu * g[1], 1j * nu * g[2], -1j * nu * g[3]])
    gpp = np.array([mu**2 * g[0], mu**2 * g[1], -nu**2 * g[2], -nu**2 * g[3]])
    gppp = np.array([-mu**3 * g[0], mu**3 * g[1], -1j * nu**3 * g[2], 1j * nu**3 * g[3]])
    return g, gp, gpp, gppp


def global_matrix(w, lam, break_which=None):
    """8x8 system for the mode amplitudes of the two layers.

    Rows 1-4: interface x = a, [[u]] = [[u_x]] = [[R]] = [[p^dyn]] = 0 with the common normal +x.
    Rows 5-8: cell boundary x = L ~ 0, f(L) = exp(ikL) f(0) for f = u, u_x, R, p^dyn.
    The singular-value ratio of the equilibrated matrix vanishes exactly on the dispersion bands.
    A plain transfer matrix is not used: cosh(mu d) ~ 1e9 for l = 0.1, d = 0.7, which destroys the
    two unit-modulus eigenvalues in double precision."""
    mu1, nu1 = layer_rates(E1, rho1, l1sq, e1sq, w)
    mu2, nu2 = layer_rates(E2, rho2, l2sq, e2sq, w)
    g1a, gp1a, gpp1a, gppp1a = modes(mu1, nu1, d1, d1)
    g10, gp10, gpp10, gppp10 = modes(mu1, nu1, 0.0, d1)
    g20, gp20, gpp20, gppp20 = modes(mu2, nu2, 0.0, d2)
    g2b, gp2b, gpp2b, gppp2b = modes(mu2, nu2, d2, d2)
    c1, c2 = E1 * l1sq / 10, E2 * l2sq / 10
    D1, D2 = E1 - rho1 * e1sq * w**2, E2 - rho2 * e2sq * w**2
    A = np.zeros((8, 8), dtype=complex)
    # interface rows
    A[0, 0:4], A[0, 4:8] = g1a, -g20
    A[1, 0:4], A[1, 4:8] = gp1a, -gp20
    if break_which == "double":            # continuity of u_xx instead of continuity of R = (E l^2/10) u_xx
        A[2, 0:4], A[2, 4:8] = gpp1a, -gpp20
        A[6, 0:4], A[6, 4:8] = -lam * gpp10, gpp2b
    else:
        A[2, 0:4], A[2, 4:8] = c1 * gpp1a, -c2 * gpp20
        A[6, 0:4], A[6, 4:8] = -lam * c1 * gpp10, c2 * gpp2b
    if break_which == "traction":          # continuity of the elastic traction instead of the dynamic traction
        A[3, 0:4], A[3, 4:8] = E1 * gp1a - c1 * gppp1a, -(E2 * gp20 - c2 * gppp20)
        A[7, 0:4], A[7, 4:8] = -lam * (E1 * gp10 - c1 * gppp10), E2 * gp2b - c2 * gppp2b
    else:
        A[3, 0:4], A[3, 4:8] = D1 * gp1a - c1 * gppp1a, -(D2 * gp20 - c2 * gppp20)
        A[7, 0:4], A[7, 4:8] = -lam * (D1 * gp10 - c1 * gppp10), D2 * gp2b - c2 * gppp2b
    # cell-boundary rows
    A[4, 0:4], A[4, 4:8] = -lam * g10, g2b
    A[5, 0:4], A[5, 4:8] = -lam * gp10, gp2b
    # equilibration
    sc = max(mu1, nu1, mu2, nu2)
    rowscale = np.array([1.0, 1.0 / sc, 1.0 / (c1 * sc**2), 1.0 / (c1 * sc**3)] * 2)
    A = A * rowscale[:, None]
    A = A / np.max(np.abs(A), axis=0)[None, :]
    sv = np.linalg.svd(A, compute_uv=False)
    return sv[-1] / sv[0]


def tm_bands(kL_, wmax=30.0, nscan=12000, nbands=3, break_which=None):
    """lowest `nbands` frequencies at which exp(i k L) is an admissible Bloch multiplier."""
    lam = np.exp(1j * kL_)

    def F(w):
        return global_matrix(w, lam, break_which)

    ws = np.linspace(0.05, wmax, nscan)
    Fv = np.array([F(w) for w in ws])
    roots = []
    gr = (np.sqrt(5) - 1) / 2
    i = 1
    while i < nscan - 1 and len(roots) < nbands:
        if Fv[i] < Fv[i - 1] and Fv[i] < Fv[i + 1]:
            a_, b_ = ws[i - 1], ws[i + 1]
            c_ = b_ - gr * (b_ - a_)
            d_ = a_ + gr * (b_ - a_)
            fc, fd = F(c_), F(d_)
            for _ in range(90):
                if fc < fd:
                    b_, d_, fd = d_, c_, fc
                    c_ = b_ - gr * (b_ - a_)
                    fc = F(c_)
                else:
                    a_, c_, fc = c_, d_, fd
                    d_ = a_ + gr * (b_ - a_)
                    fd = F(d_)
            w_root = 0.5 * (a_ + b_)
            if F(w_root) < 1e-9:                 # accept only genuine zeros
                roots.append(w_root)
                i += 3
        i += 1
    return np.array(roots)


def fem_two_phase(Nel_, kL_):
    K_, M_ = assemble(Nel_, two_phase(Nel_))
    Kr_, Mr_ = reduce_bloch(K_, M_, Nel_, kL_)
    w2, vecs = eig_hermitian(Kr_, Mr_)
    return np.sqrt(np.maximum(w2, 0.0)), vecs, Kr_, Mr_


tm_results = {}
for kbar in (0.3, 0.6, 0.9):
    kL = kbar * np.pi
    tm = tm_bands(kL)
    tm_results[kbar] = tm
    errs = []
    for Nel_ in (10, 20, 40, 80, 160):
        w, _, _, _ = fem_two_phase(Nel_, kL)
        errs.append(abs(w[0] - tm[0]) / tm[0])
    order = np.log2(errs[-2] / errs[-1])
    check(f"two-phase cell, kbar = {kbar}: lowest band of the Hermite FEM converges to the global-matrix value "
          f"{tm[0]:.8f}", errs[-1] < 1e-7 and order > 3.5 and all(np.diff(errs) < 0),
          f"rel. errors {errs[0]:.2e}, {errs[1]:.2e}, {errs[2]:.2e}, {errs[3]:.2e}, {errs[4]:.2e}; order {order:.2f}")
    w160, _, _, _ = fem_two_phase(160, kL)
    check(f"two-phase cell, kbar = {kbar}: second band {tm[1]:.8f} reproduced on the 160-element mesh",
          abs(w160[1] - tm[1]) / tm[1] < 1e-7, f"rel. error {abs(w160[1] - tm[1]) / tm[1]:.2e}")
# the interface conditions are what make the global matrix work: replace one and the spectrum changes
kL = 0.6 * np.pi
good = tm_results[0.6][0]
bad_double = tm_bands(kL, nbands=1, break_which="double")[0]
bad_traction = tm_bands(kL, nbands=1, break_which="traction")[0]
check("replacing [[R]] = 0 by continuity of u_xx changes the lowest band (so the double-traction condition is active)",
      abs(bad_double - good) / good > 1e-3, f"broken {bad_double:.6f} vs correct {good:.6f}")
check("replacing [[p^dyn]] = 0 by continuity of the elastic traction changes the lowest band "
      "(so the micro-inertia part of the interface traction is active)", abs(bad_traction - good) / good > 1e-3,
      f"broken {bad_traction:.6f} vs correct {good:.6f}")
print()

# ---------------------------------------------------------------------------
print("5. Interface conditions on the discrete eigenfunction (kbar = 0.6)")
kL = 0.6 * np.pi
rows = []
for Nel_ in (10, 20, 40, 80):
    w, vecs, Kr_, Mr_ = fem_two_phase(Nel_, kL)
    om_ = w[0]
    d = vecs[:, 0]
    h = 1.0 / Nel_
    n1 = int(round(a_if * Nel_))
    M0e, Mge, Kce, Kge = hermite_mats(h)

    def d2d3(dofs, s):
        """second and third derivative of the Hermite interpolant at local coordinate s in [0, 1]."""
        ddN = np.array([(-6 + 12 * s) / h**2, (-4 + 6 * s) / h, (6 - 12 * s) / h**2, (-2 + 6 * s) / h])
        dddN = np.array([12 / h**3, 6 / h**2, -12 / h**3, 6 / h**2])
        return ddN @ dofs, dddN @ dofs

    left = np.array([d[2 * (n1 - 1)], d[2 * (n1 - 1) + 1], d[2 * n1], d[2 * n1 + 1]])
    right = np.array([d[2 * n1], d[2 * n1 + 1], d[2 * n1 + 2], d[2 * n1 + 3]])
    u2l, u3l = d2d3(left, 1.0)
    u2r, u3r = d2d3(right, 0.0)
    up = d[2 * n1 + 1]
    R1 = E1 * l1sq / 10 * u2l
    R2 = E2 * l2sq / 10 * u2r
    p1 = (E1 - rho1 * e1sq * om_**2) * up - E1 * l1sq / 10 * u3l
    p2 = (E2 - rho2 * e2sq * om_**2) * up - E2 * l2sq / 10 * u3r
    scale = max(abs(E1 * d[2 * j + 1]) for j in range(0, n1 + 1))
    scale = max(scale, max(abs(E2 * d[2 * j + 1]) for j in range(n1, Nel_)))
    scaleR = max(abs(R1), abs(R2))
    # weak interface equilibrium: nodal forces of the left and right elements at the interface node
    Ke1 = E1 * (Kce + l1sq / 10 * Kge)
    Me1 = rho1 * (M0e + e1sq * Mge)
    Ke2 = E2 * (Kce + l2sq / 10 * Kge)
    Me2 = rho2 * (M0e + e2sq * Mge)
    F_left = (Ke1 @ left - om_**2 * Me1 @ left)[2:]
    F_right = (Ke2 @ right - om_**2 * Me2 @ right)[:2]
    weak = np.linalg.norm(F_left + F_right) / max(np.linalg.norm(F_left), np.linalg.norm(F_right))
    rows.append((Nel_, abs(R2 - R1) / scaleR, abs(p2 - p1) / scale, weak))
    print(f"    N = {Nel_:3d}: |[[R]]|/max|R| = {rows[-1][1]:.3e}, |[[p^dyn]]|/max|E u'| = {rows[-1][2]:.3e}, "
          f"|F_left + F_right|/max|F| = {rows[-1][3]:.2e}")
check("jump of the double traction [[R]] across the interface decreases with refinement (pointwise, O(h^2))",
      all(np.diff([r[1] for r in rows]) < 0) and np.log2(rows[0][1] / rows[-1][1]) / 3 > 1.5,
      f"observed order {np.log2(rows[0][1] / rows[-1][1]) / 3:.2f}")
check("jump of the dynamic traction [[p^dyn]] across the interface decreases with refinement (pointwise, O(h))",
      all(np.diff([r[2] for r in rows]) < 0) and np.log2(rows[0][2] / rows[-1][2]) / 3 > 0.7,
      f"observed order {np.log2(rows[0][2] / rows[-1][2]) / 3:.2f}")
check("weak interface equilibrium: the nodal forces of the two elements meeting at the interface cancel "
      "(discrete form of [[p^dyn]] = 0 and [[R]] = 0)", all(r[3] < 1e-10 for r in rows),
      f"largest relative imbalance {max(r[3] for r in rows):.2e}")
print()

print("=" * 78)
print("S06 verdict:", "ALL CHECKS PASS" if not FAIL else f"{len(FAIL)} CHECK(S) FAILED: {FAIL}")
print("=" * 78)
sys.exit(1 if FAIL else 0)
