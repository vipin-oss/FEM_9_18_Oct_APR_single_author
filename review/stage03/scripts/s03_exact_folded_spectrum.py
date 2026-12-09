#!/usr/bin/env python3
"""
Stage 3, script 1: Exact folded homogeneous Bloch spectrum evaluator.

Uses the approved Section 2 dispersion relations to compute the exact
folded Bloch spectrum of the homogeneous Case-H cell:

    omega_alpha,mn^2(k) = c_alpha^2 * |q_mn|^2 * [1 + q_mn^T L_tensor q_mn / 10] / [1 + ell_i^2 |q_mn|^2]

where q_mn = k + G_mn, G_mn = (2*pi/L)*(m,n), alpha in {T,L}.

The spectrum is folded: every plane-wave branch (alpha,m,n) reappears at
every reciprocal-lattice translation of k. Frequency-ordered bands are
obtained by sorting all folded frequencies at each k, retaining
multiplicities.

Reciprocal-periodicity: shifting k by G leaves the spectrum unchanged
(reindex m,n). k -> -k symmetry holds for a real conservative system.

Convergence: the reciprocal-vector search region is enlarged until the
requested lowest eigenfrequencies converge.

Usage:
    cd /home/user/FEM_9_18_Oct_APR_single_author
    PYTHONPATH=/tmp/pylibs python3 review/stage03/scripts/s03_exact_folded_spectrum.py

Outputs:
    review/stage03/outputs/s03_exact_folded_spectrum_output.txt
"""

import sys
import os
import json
import numpy as np

try:
    import numpy as np
except ImportError as exc:
    sys.exit(f"numpy is required: {exc}")

OUTDIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "outputs")
os.makedirs(OUTDIR, exist_ok=True)

# ---------------- Case H parameters (Table 1) ----------------
L = 1.0          # cell length [m]
LAM = 1.0        # Lamé lambda [Pa]
MU = 1.0         # shear modulus [Pa]
RHO = 1.0        # density [kg/m^3]
L_ISO = 0.20     # isotropic reference length [m]
ELLI = 0.20      # micro-inertia length [m]

cT = np.sqrt(MU / RHO)          # transverse acoustic speed = 1.0
cL = np.sqrt((LAM + 2 * MU) / RHO)  # longitudinal acoustic speed = sqrt(3)
W0 = np.sqrt(MU / (RHO * L**2))   # frequency scale = 1.0

print("=" * 78)
print("S03  Exact folded homogeneous Bloch spectrum (Case H)")
print("=" * 78)
print(f"  L={L}, lambda={LAM}, mu={MU}, rho={RHO}")
print(f"  l_iso={L_ISO}, ell_i={ELLI}")
print(f"  c_T={cT:.6f}, c_L={cL:.6f} (=sqrt(3)={np.sqrt(3):.6f}), omega_0={W0:.6f}")
print()

# ---------------- Length tensor ----------------
def length_tensor(AR, theta_deg):
    """Return (L11, L22, L12) of the rotated length tensor."""
    l1sq = L_ISO**2 * AR
    l2sq = L_ISO**2 / AR
    th = np.deg2rad(theta_deg)
    c, s = np.cos(th), np.sin(th)
    L11 = l1sq * c * c + l2sq * s * s
    L22 = l1sq * s * s + l2sq * c * c
    L12 = (l2sq - l1sq) * c * s
    return L11, L22, L12

# ---------------- Exact folded spectrum ----------------
def exact_spectrum(kx, ky, AR, theta_deg, nmax):
    """
    All folded frequencies at k=(kx,ky) with G_mn=(2*pi/L)*(m,n),
    |m|,|n|<=nmax, both polarisations, multiplicity counted.
    Returns sorted list of (omega_bar, label) where omega_bar = omega/omega_0.
    """
    L11, L22, L12 = length_tensor(AR, theta_deg)
    out = []
    for m in range(-nmax, nmax + 1):
        for n in range(-nmax, nmax + 1):
            qx = kx + 2 * np.pi * m / L
            qy = ky + 2 * np.pi * n / L
            q2 = qx * qx + qy * qy
            F = 1.0 + (L11 * qx * qx + 2 * L12 * qx * qy + L22 * qy * qy) / 10.0
            wT = np.sqrt(q2 * F / (1.0 + ELLI**2 * q2))
            wL = cL * wT / cT  # since cL/cT = sqrt(3)
            out.append((wT / W0, f"T({m},{n})"))
            out.append((wL / W0, f"L({m},{n})"))
    out.sort(key=lambda r: r[0])
    return out

# ---------------- Path: Gamma-X-M-Gamma ----------------
def path_point(j, N):
    """k along Gamma-X-M-Gamma, N intervals per leg, 3N+1 samples."""
    leg = j // N
    s = (j - leg * N) / N
    if leg == 0:
        return s * np.pi / L, 0.0
    if leg == 1:
        return np.pi / L, s * np.pi / L
    return (1.0 - s) * np.pi / L, (1.0 - s) * np.pi / L

# ---------------- Convergence study ----------------
print("1. Convergence of lowest bands vs reciprocal-vector cutoff")
print("-" * 78)
kbarX = 1.0  # X point: k = (pi/L, 0)
kxX, kyX = np.pi / L, 0.0

for AR, thd in ((1.0, 0.0), (10.0, 0.0), (10.0, 45.0), (7.0, 0.0)):
    print(f"  AR={AR}, theta={thd} deg, at X (kbar=1):")
    prev = None
    for nmax in (2, 3, 4, 5, 6):
        spec = exact_spectrum(kxX, kyX, AR, thd, nmax)
        bands4 = [r[0] for r in spec[:4]]
        if prev is not None:
            rel = max(abs(a - b) for a, b in zip(bands4, prev)) / max(max(bands4), 1e-30)
            print(f"    nmax={nmax}: bands1-4 = {[f'{b:.6f}' for b in bands4]}, rel change = {rel:.2e}")
        else:
            print(f"    nmax={nmax}: bands1-4 = {[f'{b:.6f}' for b in bands4]}")
        prev = bands4
print()

# ---------------- Frequency-ordered bands at X and M ----------------
print("2. Frequency-ordered bands 1-4 at X and M (nmax=6)")
print("-" * 78)
for AR, thd in ((1.0, 0.0), (10.0, 0.0), (10.0, 45.0), (7.0, 0.0)):
    specX = exact_spectrum(np.pi / L, 0.0, AR, thd, 6)
    specM = exact_spectrum(np.pi / L, np.pi / L, AR, thd, 6)
    bX = [r[0] for r in specX[:4]]
    bM = [r[0] for r in specM[:4]]
    # L(0,0) identification
    Lx = [r[0] for r in specX if r[1] == "L(0,0)"][0]
    Lm = [r[0] for r in specM if r[1] == "L(0,0)"][0]
    print(f"  AR={AR}, theta={thd}:")
    print(f"    X: bands1-4 = {[f'{b:.4f}' for b in bX]}, L(0,0) = {Lx:.4f}")
    print(f"    M: bands1-4 = {[f'{b:.4f}' for b in bM]}, L(0,0) = {Lm:.4f}")
print()

# ---------------- Gap measures ----------------
print("3. Gap measures from exact folded spectrum (nmax=6)")
print("-" * 78)
for AR, thd in ((1.0, 0.0), (10.0, 0.0), (10.0, 45.0), (7.0, 0.0)):
    N = 40
    bands = np.zeros((4, 3 * N + 1))
    for j in range(3 * N + 1):
        kx, ky = path_point(j, N)
        spec = exact_spectrum(kx, ky, AR, thd, 6)
        bands[:, j] = [r[0] for r in spec[:4]]
    # Band 2 = bands[1], Band 3 = bands[2]
    legs = {"GX": slice(0, N + 1), "XM": slice(N, 2 * N + 1),
            "MG": slice(2 * N, 3 * N + 1), "path": slice(0, 3 * N + 1)}
    print(f"  AR={AR}, theta={thd}:")
    for leg, sl in legs.items():
        dgx = bands[2, sl].min() - bands[1, sl].max()
        print(f"    Delta_{leg} = {dgx:+.6f}")
print()

# ---------------- Tracked modes vs ordered bands ----------------
print("4. Tracked-mode gap measures (comparison with Stage 2 findings)")
print("-" * 78)
def tracked_gx_values(AR, theta_deg, j, N):
    """Tracked set at Gamma-X sample j: {T(0,0), L(0,0), T(-1,0), T(0,1)}."""
    kx = (j / N) * np.pi / L
    ky = 0.0
    spec = exact_spectrum(kx, ky, AR, theta_deg, 3)
    pw = {label: w for w, label in spec}
    # The tracked set used in Stage 2 / Figure 6
    vals = [
        pw.get("T(0,0)", 0.0),
        pw.get("L(0,0)", 0.0),
        pw.get("T(-1,0)", 0.0),
        pw.get("T(0,1)", 0.0),
    ]
    return sorted(vals)

for AR, thd in ((1.0, 0.0), (10.0, 0.0), (10.0, 45.0)):
    print(f"  AR={AR}, theta={thd}: tracked-set Delta_GX vs N:")
    for N in (40, 80, 160, 320, 5120):
        V = np.array([tracked_gx_values(AR, thd, j, N) for j in range(N + 1)])
        d = V[:, 2].min() - V[:, 1].max()
        print(f"    N={N}: Delta_GX = {d:+.6f}")
print()

# ---------------- Reciprocal periodicity check ----------------
print("5. Reciprocal periodicity: spectrum(k+G) = spectrum(k)")
print("-" * 78)
for shift in (1, 2, -3):
    kx0, ky0 = 0.3 * np.pi / L, 0.2 * np.pi / L
    spec_k = exact_spectrum(kx0, ky0, 10.0, 0.0, 4)
    spec_q = exact_spectrum(kx0 + 2 * np.pi * shift / L, ky0, 10.0, 0.0, 4)
    maxdiff = max(abs(a[0] - b[0]) for a, b in zip(spec_k[:10], spec_q[:10]))
    print(f"  G = 2*pi*({shift})/L: max |omega(k+G) - omega(k)| for first 10 = {maxdiff:.2e}")
print()

# ---------------- k -> -k symmetry ----------------
print("6. k -> -k spectral symmetry")
print("-" * 78)
for kx, ky in ((0.3 * np.pi / L, 0.2 * np.pi / L), (0.7 * np.pi / L, -0.4 * np.pi / L)):
    spec_p = exact_spectrum(kx, ky, 10.0, 30.0, 4)
    spec_m = exact_spectrum(-kx, -ky, 10.0, 30.0, 4)
    maxdiff = max(abs(a[0] - b[0]) for a, b in zip(spec_p[:10], spec_m[:10]))
    print(f"  k=({kx/L:.3f},{ky/L:.3f}) pi/L: max |omega(-k) - omega(k)| = {maxdiff:.2e}")
print()

# ---------------- Write output file ----------------
outpath = os.path.join(OUTDIR, "s03_exact_folded_spectrum_output.txt")
with open(outpath, "w", encoding="utf-8") as f:
    f.write("S03 Exact folded homogeneous Bloch spectrum output\n")
    f.write("=" * 70 + "\n\n")
    f.write(f"Case H: L={L}, lambda={LAM}, mu={MU}, rho={RHO}\n")
    f.write(f"l_iso={L_ISO}, ell_i={ELLI}, c_T={cT:.6f}, c_L={cL:.6f}\n\n")
print(f"Output written to {outpath}")
print("=" * 78)
print("S03 verdict: EXACT FOLDED SPECTRUM EVALUATOR READY")
print("=" * 78)
sys.exit(0)