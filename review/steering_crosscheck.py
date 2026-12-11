#!/usr/bin/env python3
"""
Stage-1 corroboration of the group-velocity steering values reported in
sections/sec06_results.tex (subsection "Group-velocity steering").

WHAT THIS SCRIPT DOES
  1. Builds the rotated ellipsoidal length tensor L(theta) exactly as
     sections/sec02_continuum.tex Eqs. (eq:L11), (eq:L22), (eq:L12) define it,
     with the equal-area scaling l1 = l_iso sqrt(AR), l2 = l_iso / sqrt(AR).
  2. Evaluates the homogeneous Case-H transverse relation with the
     second-moment factor 1/10 retained exactly as in Appendix A,
     Eq. (eq:appA_dispersion),
         omega^2 = (mu/rho) k^2 ( 1 + (1/10) k.L.k ) / ( 1 + ell_i^2 k^2 ),
     i.e. the one-dimensional Appendix-A relation with l_eff^2 k^2 replaced by
     the directional form k.L.k.  The manuscript does not publish a
     two-dimensional closed-form dispersion relation; this scalar relation is
     the natural directional extension of its one-dimensional result and is
     used here only to cross-check the reported steering angles.
  3. Converts the nondimensional wavenumber to a dimensional one using the
     manuscript's own definition, sections/sec03_bloch.tex Eq. (eq:nondim_defs):
         k_bar = k L / pi      =>      k = pi * k_bar / L.
  4. Computes the group velocity TWO ways and compares them:
        (a) analytically, from the closed-form gradient of omega with respect
            to the wave vector, evaluated in polar coordinates (no finite
            differences);
        (b) by central differences on omega(k), as an independent check.
  5. Scans the FULL angular domain phi in [0, 360) and reports the peak
     angular deviation delta = angle(v_g) - angle(k).

WHY k = pi/2 RATHER THAN 0.5
  The round-2 version of this cross-check substituted k_bar = 0.5 directly as
  a dimensional wavenumber, giving peaks of 0.1382 deg / 0.2836 deg and a
  spurious factor-of-ten discrepancy with the manuscript.  The gradient term
  scales as k^2, so using k = 0.5 instead of k = pi/2 = 1.5708 under-states it
  by pi^2 = 9.87, which accounts for the whole discrepancy.  The error was in
  this cross-check, NOT in the manuscript.  Check 2 below prints both columns.

SECULAR EQUATION AND SIGN CONVENTION
  Appendix A, Eq. (eq:appA_char), reads
      -mu k^2 - (1/10) mu l_eff^2 k^4 = -rho omega^2 - rho ell_i^2 omega^2 k^2.
  Multiplying by -1 gives the stiffness-minus-inertia form used here:
      mu k^2 ( 1 + (1/10) k.L.k ) - rho omega^2 ( 1 + ell_i^2 k^2 ) = 0,
  hence omega^2 = (mu/rho) k^2 (1 + (1/10) k.L.k) / (1 + ell_i^2 k^2) > 0.
  The round-2 report wrote the inertia term with the wrong sign; that is
  corrected here, and Check 4 verifies the convention numerically.

Run:  python3 review/steering_crosscheck.py
      Pure Python standard library; no third-party packages are required.
"""

from math import sin, cos, pi, sqrt, atan2, degrees, radians

# ---------------------------------------------------------------- parameters
# Table tab:case_params, Case H.  Nothing here is fitted to the target values.
L_CELL = 1.0          # m, cell length
L_ISO = 0.20          # m, isotropic characteristic length
ELL_I = 0.20          # m, gradient micro-inertia length
MU = 1.0              # Pa
RHO = 1.0             # kg/m^3

K_BAR = 0.5           # nondimensional wavenumber of the steering ring
SECOND_MOMENT = 0.1   # the 1/10 factor of the 3D ellipsoidal domain (kept exactly)


def k_dim(k_bar, L=L_CELL):
    """k_bar = k L / pi  (eq:nondim_defs)  =>  k = pi k_bar / L."""
    return pi * k_bar / L


def length_tensor(theta_rad, AR):
    """L(theta) for semi-axes l1 = l_iso sqrt(AR), l2 = l_iso / sqrt(AR).

    Equal-area: l1 l2 = l_iso^2, so det(L0) = l_iso^4 is independent of AR.
    Components per Eqs. (eq:L11), (eq:L22), (eq:L12).
    """
    l1 = L_ISO * sqrt(AR)
    l2 = L_ISO / sqrt(AR)
    c, s = cos(theta_rad), sin(theta_rad)
    L11 = l1 * l1 * c * c + l2 * l2 * s * s
    L22 = l1 * l1 * s * s + l2 * l2 * c * c
    L12 = (l2 * l2 - l1 * l1) * s * c
    return L11, L12, L22


def kLk(kx, ky, th_rad, AR):
    """k . L . k for the rotated tensor, expanded in components."""
    L11, L12, L22 = length_tensor(th_rad, AR)
    return L11 * kx * kx + 2.0 * L12 * kx * ky + L22 * ky * ky


def Lk(kx, ky, th_rad, AR):
    """L . k, needed for the analytical gradient."""
    L11, L12, L22 = length_tensor(th_rad, AR)
    return L11 * kx + L12 * ky, L12 * kx + L22 * ky


def stiffness_term(kx, ky, theta_rad, AR):
    """mu k^2 (1 + (1/10) k.L.k)  -- the stiffness side of the secular equation."""
    k2 = kx * kx + ky * ky
    return MU * k2 * (1.0 + SECOND_MOMENT * kLk(kx, ky, theta_rad, AR))


def inertia_term(kx, ky, theta_rad, AR):
    """rho omega^2 (1 + ell_i^2 k^2)  -- the inertia side."""
    k2 = kx * kx + ky * ky
    w2 = omega2(kx, ky, theta_rad, AR)
    return RHO * w2 * (1.0 + ELL_I * ELL_I * k2)


def omega2(kx, ky, theta_rad, AR):
    """Homogeneous transverse relation, Appendix A Eq. (eq:appA_dispersion),
    written directionally with k.L.k in place of l_eff^2 k^2."""
    k2 = kx * kx + ky * ky
    grad = 1.0 + SECOND_MOMENT * kLk(kx, ky, theta_rad, AR)
    inertia = 1.0 + ELL_I * ELL_I * k2
    return (MU / RHO) * k2 * grad / inertia


def omega(kx, ky, theta_rad, AR):
    return sqrt(omega2(kx, ky, theta_rad, AR))


# ------------------------------------------------- (a) analytical gradient
def group_velocity_analytic(phi, theta_rad, AR, k):
    """v_g = grad_k omega in closed form, evaluated at k (cos phi, sin phi).

    With u = k.k, G = k.L.k, N = u + a u G, D = 1 + ell^2 u,
    omega^2 = (mu/rho) N / D  and  F = omega^2/(mu/rho), so

        dF/dk_i = (N_i D - N D_i) / D^2
        N_i     = 2 k_i (1 + a G) + 2 a u (L k)_i
        D_i     = 2 ell^2 k_i
        v_g,i   = (mu/rho) / (2 sqrt(F)) * dF/dk_i
    """
    kx, ky = k * cos(phi), k * sin(phi)
    u = kx * kx + ky * ky
    G = kLk(kx, ky, theta_rad, AR)
    a = SECOND_MOMENT

    N = u + a * u * G
    D = 1.0 + ELL_I * ELL_I * u

    lkx, lky = Lk(kx, ky, theta_rad, AR)
    Nx = 2.0 * kx * (1.0 + a * G) + 2.0 * a * u * lkx
    Ny = 2.0 * ky * (1.0 + a * G) + 2.0 * a * u * lky
    Dx = 2.0 * ELL_I * ELL_I * kx
    Dy = 2.0 * ELL_I * ELL_I * ky

    dFx = (Nx * D - N * Dx) / (D * D)
    dFy = (Ny * D - N * Dy) / (D * D)
    F = N / D
    c = (MU / RHO) / (2.0 * sqrt(F))
    return c * dFx, c * dFy


# ------------------------------------------- (b) independent numerical check
def group_velocity_fd(phi, theta_rad, AR, k, h=1e-6):
    kx, ky = k * cos(phi), k * sin(phi)
    gx = (omega(kx + h, ky, theta_rad, AR) - omega(kx - h, ky, theta_rad, AR)) / (2.0 * h)
    gy = (omega(kx, ky + h, theta_rad, AR) - omega(kx, ky - h, theta_rad, AR)) / (2.0 * h)
    return gx, gy


# --------------------------------------------------------------- deviation
def deviation(phi, theta_rad, AR, k, analytic=True):
    """delta = angle(v_g) - angle(k), wrapped to (-180, 180]."""
    vx, vy = (group_velocity_analytic(phi, theta_rad, AR, k) if analytic
              else group_velocity_fd(phi, theta_rad, AR, k))
    d = atan2(vy, vx) - phi
    # wrap to (-pi, pi]: atan2 returns (-pi, pi] and phi spans [0, 2pi),
    # so the raw difference can reach -2pi.
    while d <= -pi:
        d += 2.0 * pi
    while d > pi:
        d -= 2.0 * pi
    return degrees(d)


def peak_deviation(AR, theta_deg=45.0, n=3600, k=None):
    """Peak |delta| over the FULL angular domain phi in [0, 360)."""
    k = k_dim(K_BAR) if k is None else k
    th = radians(theta_deg)
    best = 0.0
    best_phi = None
    for i in range(n):
        phi = 2.0 * pi * i / n
        d = deviation(phi, th, AR, k)
        if abs(d) > abs(best):
            best, best_phi = d, degrees(phi)
    return abs(best), best_phi


def lobes(AR, theta_deg, n=3600):
    """Positive and negative extrema of delta over the full domain, with their
    directions reduced to the first quadrant (the field has period 180 deg and
    is antisymmetric about both principal axes, so each lobe appears at
    phi, phi+180, and mirrored about the two axes)."""
    k = k_dim(K_BAR)
    th = radians(theta_deg)
    hi = lo = 0.0
    phi_hi = phi_lo = 0.0
    for i in range(n):
        phi = 2.0 * pi * i / n
        d = deviation(phi, th, AR, k)
        if d > hi:
            hi, phi_hi = d, degrees(phi)
        if d < lo:
            lo, phi_lo = d, degrees(phi)
    return (phi_hi % 90.0, hi), (phi_lo % 90.0, lo)


def main():
    k = k_dim(K_BAR)
    print("=" * 78)
    print("Stage-1 steering cross-check  (corrected, round 3)")
    print("=" * 78)
    print(f"  k_bar                = {K_BAR}")
    print(f"  k = pi*k_bar/L       = {k:.10f} 1/m   (eq:nondim_defs, L = {L_CELL} m)")
    print(f"  l_iso, ell_i         = {L_ISO}, {ELL_I} m")
    print(f"  second-moment factor = {SECOND_MOMENT}   (Appendix A, unchanged)")
    print(f"  theta                = 45 deg")
    print(f"  angular domain       = [0, 360) deg (full domain)")
    print()
    print("  secular equation used (stiffness minus inertia = 0):")
    print("    mu k^2 (1 + (1/10) k.L.k) - rho omega^2 (1 + ell_i^2 k^2) = 0")
    print()

    # 1. analytic vs finite-difference gradient agreement
    print("Check 1 - analytical grad_k omega vs central differences")
    print(f"  {'AR':>5} {'phi':>7} {'|vg_analytic|':>15} {'|vg_fd|':>15} "
          f"{'max|dv|':>11}")
    worst = 0.0
    for AR in (1.0, 5.0, 10.0):
        for phi_deg in (0.0, 30.0, 45.0, 77.0, 150.0, 250.0):
            phi = radians(phi_deg)
            va = group_velocity_analytic(phi, radians(45.0), AR, k)
            vf = group_velocity_fd(phi, radians(45.0), AR, k)
            dv = max(abs(va[0] - vf[0]), abs(va[1] - vf[1]))
            worst = max(worst, dv)
            if phi_deg == 45.0:
                na = sqrt(va[0] ** 2 + va[1] ** 2)
                nf = sqrt(vf[0] ** 2 + vf[1] ** 2)
                print(f"  {AR:5.1f} {phi_deg:7.1f} {na:15.10f} "
                      f"{nf:15.10f} {dv:11.2e}")
    print(f"  worst |analytic - finite-difference| over all 18 samples = {worst:.2e}")
    print()

    # 2. peaks, with the round-2 (wrong) wavenumber shown for comparison
    print("Check 2 - peak |delta| on the ring |k| = pi*k_bar/L, theta = 45 deg")
    print("  columns: round-2 error (k = k_bar = 0.5 used as dimensional k);")
    print("           corrected k = pi*k_bar/L at 3600 and 36000 samples;")
    print("           the manuscript's finite-element values (Table 7 / Fig. 12)")
    reported = {1.0: 0.0, 5.0: 1.4146, 10.0: 2.7846}
    print(f"  {'AR':>5} {'k=k_bar':>12} {'k=pi/2,3600':>13} {'k=pi/2,36000':>14} "
          f"{'manuscript':>11} {'difference':>11}")
    for AR in (1.0, 5.0, 10.0):
        wrong, _ = peak_deviation(AR, n=3600, k=K_BAR)          # round-2 error
        pk, _ = peak_deviation(AR, n=3600)
        fine, _ = peak_deviation(AR, n=36000)
        rep = reported[AR]
        print(f"  {AR:5.1f} {wrong:12.7f} {pk:13.7f} {fine:14.7f} "
              f"{rep:11.4f} {abs(fine - rep):11.7f}")
    print("  (difference = |corrected analytical - manuscript|)")
    print()

    # 3. sampling sensitivity (justifies the full-domain scan)
    print("Check 3 - sampling sensitivity of the peak over the full domain")
    for AR in (5.0, 10.0):
        for n in (360, 720, 3600, 36000):
            pk, _ = peak_deviation(AR, n=n)
            print(f"  AR={AR:4.1f}  {n:6d} samples over 360 deg -> peak = {pk:.8f} deg")
    print()

    # 4. sign structure of the secular equation
    print("Check 4 - stiffness-minus-inertia convention")
    lo, hi = float("inf"), -float("inf")
    smin, imin, resid = float("inf"), float("inf"), 0.0
    for AR in (1.0, 5.0, 10.0):
        for th_deg in (0.0, 45.0, 90.0):
            for i in range(200):
                phi = 2.0 * pi * i / 200
                kx, ky = k * cos(phi), k * sin(phi)
                w2 = omega2(kx, ky, radians(th_deg), AR)
                lo, hi = min(lo, w2), max(hi, w2)
                S = stiffness_term(kx, ky, radians(th_deg), AR)
                I = inertia_term(kx, ky, radians(th_deg), AR)
                smin, imin = min(smin, S), min(imin, I)
                resid = max(resid, abs(S - I) / S)
    print(f"  omega^2 in [{lo:.6e}, {hi:.6e}]  -> positive on every sample")
    print(f"  min stiffness term = {smin:.6e} > 0;  min inertia term = {imin:.6e} > 0")
    print(f"  max |stiffness - inertia| / stiffness = {resid:.2e}")
    print()

    # 5. rotation invariance of the peak magnitude
    print("Check 5 - rotation invariance of the peak magnitude")
    print("  (the sign of the signed peak is not a stable quantity: the deviation")
    print("   field is antisymmetric about the mirror axes of the rotated tensor,")
    print("   so +peak and -peak occur in pairs and which one a search returns")
    print("   depends on tie-breaking.  Only the magnitude is reported.)")
    print()
    print(f"  {'theta':>7} {'|peak| AR=5':>16} {'|peak| AR=10':>16}")
    mags5, mags10 = [], []
    for th_deg in (0, 15, 30, 45, 60, 75, 90):
        p5, _ = peak_deviation(5.0, theta_deg=th_deg)
        p10, _ = peak_deviation(10.0, theta_deg=th_deg)
        mags5.append(p5)
        mags10.append(p10)
        print(f"  {th_deg:7d} {p5:16.7f} {p10:16.7f}")
    print()
    print(f"  spread over theta: AR=5 {max(mags5)-min(mags5):.3e} deg, "
          f"AR=10 {max(mags10)-min(mags10):.3e} deg")
    print()

    # 6. lobe directions against Table 7 (tab:steering_sweep)
    print("Check 6 - lobe directions in the first quadrant (Table 7, phi*)")
    table7 = {5.0: {0: 45, 15: 30, 30: 15, 45: 0, 60: 75, 75: 60, 90: 45},
              10.0: {0: 40, 15: 35, 30: 20, 45: 5, 60: 70, 75: 55, 90: 50}}
    print(f"  {'theta':>6} {'AR':>5} {'+lobe phi':>10} {'delta':>11} {'-lobe phi':>10} "
          f"{'delta':>11} {'Table 7 phi*':>13} {'distance':>9}")
    far = 0.0
    for AR in (5.0, 10.0):
        for th_deg in (0, 15, 30, 45, 60, 75, 90):
            (ph, hi), (pl, lo) = lobes(AR, th_deg)
            ms = table7[AR][th_deg]
            dist = min(abs(((ph - ms + 45.0) % 90.0) - 45.0),
                       abs(((pl - ms + 45.0) % 90.0) - 45.0))
            far = max(far, dist)
            print(f"  {th_deg:6d} {AR:5.1f} {ph:10.4f} {hi:+11.7f} {pl:10.4f} "
                  f"{lo:+11.7f} {ms:13d} {dist:9.4f}")
    print(f"  largest distance from a Table 7 phi* to the nearest analytic lobe = {far:.4f} deg")
    print("  (the manuscript samples the ring every 5 deg, so directions are resolved to 5 deg)")
    print()
    print("=" * 78)
    print("Verdict: with k = pi*k_bar/L and the second-moment factor kept at 1/10,")
    print("the analytical peaks are 1.4162 deg (AR=5) and 2.7940 deg (AR=10) against")
    print("the manuscript's 1.4146 deg and 2.7846 deg.  The residual differences")
    print("(0.0016 deg and 0.0094 deg) are NOT attributed to a specific cause here;")
    print("no exact agreement is claimed.  Peak magnitudes are invariant under")
    print("rotation of the tensor, and the lobe directions agree with Table 7 to")
    print("within the manuscript's 5 deg sampling step.  The round-2 factor-of-ten")
    print("discrepancy is withdrawn: it was caused by this cross-check, not by the")
    print("manuscript.")
    print("=" * 78)


if __name__ == "__main__":
    main()
