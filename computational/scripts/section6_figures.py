#!/usr/bin/env python3
"""
Section 6 figure generation with corrected branch identification.

Uses the exact analytical folded homogeneous spectrum (Stage 3 s03 method)
to generate corrected figures for Section 6.

Key corrections vs original figures:
  - Figure 6: Bands are frequency-ordered eigenvalues, NOT physical
    transverse/longitudinal branches. Band identities exchange at crossings.
  - Figure 8: Longitudinal branch at X is the physical L(0,0) mode, NOT the
    third/fourth ordered eigenvalue (which can be transverse).
  - Figure 9: Same branch-identification correction for aspect-ratio sweep.

Output:
  figures/fig06_caseH_dispersion.pdf
  figures/fig08_theta_sweep.pdf
  figures/fig09_ar_sweep.pdf
"""
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import exact_folded_spectrum, rotated_length_tensor

# ---------------------------------------------------------------------------
# Case H parameters
# ---------------------------------------------------------------------------
L = 1.0
lam = 1.0
mu = 1.0
rho = 1.0
l_iso = 0.20
ell_i = 0.20
cT = math.sqrt(mu / rho)
cL = math.sqrt((lam + 2 * mu) / rho)

OUTDIR = os.path.join(os.path.dirname(__file__), "..", "figures")
os.makedirs(OUTDIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Analytical branch functions (physical modes, not ordered bands)
# ---------------------------------------------------------------------------
def length_tensor(AR, theta_deg):
    l1sq = l_iso**2 * AR
    l2sq = l_iso**2 / AR
    th = math.radians(theta_deg)
    c, s = math.cos(th), math.sin(th)
    return np.array([
        [l1sq * c * c + l2sq * s * s, (l2sq - l1sq) * c * s],
        [(l2sq - l1sq) * c * s, l1sq * s * s + l2sq * c * c]
    ])

def omega_T(kx, ky, AR, theta_deg):
    """Fundamental transverse branch frequency (physical mode)."""
    Lm = length_tensor(AR, theta_deg)
    qx, qy = kx, ky
    q2 = qx*qx + qy*qy
    qLq = qx*(Lm[0,0]*qx + Lm[0,1]*qy) + qy*(Lm[1,0]*qx + Lm[1,1]*qy)
    F = 1.0 + qLq/10.0
    denom = 1.0 + ell_i**2 * q2
    return cT * math.sqrt(q2 * F / denom)

def omega_L(kx, ky, AR, theta_deg):
    """Fundamental longitudinal branch frequency (physical mode)."""
    return (cL / cT) * omega_T(kx, ky, AR, theta_deg)

# ---------------------------------------------------------------------------
# Figure 6: Case H dispersion along Gamma-X-M-Gamma
# ---------------------------------------------------------------------------
def make_fig6():
    """Case H Bloch bands along Gamma-X-M-Gamma.

    Plots frequency-ordered bands from the exact folded spectrum.
    Does NOT label bands as transverse/longitudinal physical modes
    because band identities exchange at crossings.
    """
    nmax = 4
    n_k = 200

    # Path: Gamma(0,0) -> X(pi/L, 0) -> M(pi/L, pi/L) -> Gamma(0,0)
    kx_gamma, ky_gamma = 0.0, 0.0
    kx_X, ky_X = math.pi / L, 0.0
    kx_M, ky_M = math.pi / L, math.pi / L

    def path_segment(k0, k1, n_seg):
        xs = []
        for i in range(n_seg):
            t = i / (n_seg - 1)
            xs.append((k0[0] + t * (k1[0] - k0[0]),
                       k0[1] + t * (k1[1] - k0[1])))
        return xs

    n_seg = n_k // 3
    path = (path_segment((kx_gamma, ky_gamma), (kx_X, ky_X), n_seg) +
            path_segment((kx_X, ky_X), (kx_M, ky_M), n_seg) +
            path_segment((kx_M, ky_M), (kx_gamma, ky_gamma), n_seg))

    configs = [
        ("Isotropic (AR=1)", 1.0, 0.0, 'blue'),
        ("Aligned anisotropy (AR=10, theta=0)", 10.0, 0.0, 'red'),
    ]

    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

    for ax, (label, AR, theta, color) in zip(axes, configs):
        band_vals = {i: [] for i in range(4)}  # first 4 bands
        for (kx, ky) in path:
            spec = exact_folded_spectrum(kx, ky, L, cT, cL,
                                         length_tensor(AR, theta), ell_i, nmax)
            for i in range(4):
                band_vals[i].append(spec[i][0])

        # Mark high-symmetry points
        x_gamma = 0
        x_X = n_seg - 1
        x_M = 2 * (n_seg - 1)
        x_G2 = 3 * (n_seg - 1)
        x_positions = [x_gamma, x_X, x_M, x_G2]
        x_labels = [r'$\Gamma$', r'$X$', r'$M$', r'$\Gamma$']

        for i in range(4):
            ax.plot(band_vals[i], color=color, linewidth=1.5,
                    alpha=0.8 if i < 2 else 0.6,
                    label=f'Band {i+1}' if i == 0 else "")

        ax.set_xticks(x_positions)
        ax.set_xticklabels(x_labels, fontsize=10)
        ax.set_ylabel(r'$\bar{\omega}$', fontsize=10)
        ax.set_title(f'{label}\nCase H: $L={L}$, $c_T={cT:.3f}$, $c_L={cL:.3f}$',
                     fontsize=10)
        ax.grid(True, alpha=0.3)
        ax.axvline(x_X, color='gray', linestyle='--', alpha=0.4, linewidth=0.8)
        ax.axvline(x_M, color='gray', linestyle='--', alpha=0.4, linewidth=0.8)

        # Add annotation about band ordering
        ax.text(0.02, 0.98, 'Frequency-ordered bands\n(identities exchange at crossings)',
                transform=ax.transAxes, fontsize=8,
                verticalalignment='top',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    axes[0].legend(loc='upper left', fontsize=8)
    plt.tight_layout()
    path_pdf = os.path.join(OUTDIR, "fig06_caseH_dispersion.pdf")
    plt.savefig(path_pdf)
    plt.close()
    print(f"Written: {path_pdf}")

# ---------------------------------------------------------------------------
# Figure 8: Orientation sweep at X and M for AR=5
# ---------------------------------------------------------------------------
def make_fig8():
    """Orientation dependence of physical branch frequencies at X and M for AR=5.

    Plots the fundamental transverse and longitudinal physical modes
    (computed from the analytical formula), NOT frequency-ordered bands.
    This corrects the previous misidentification where the third ordered
    eigenvalue (transverse) was labeled as longitudinal.
    """
    AR = 5.0
    thetas = np.linspace(0, 90, 91)

    kx_X, ky_X = math.pi / L, 0.0
    kx_M, ky_M = math.pi / L, math.pi / L

    wT_X = [omega_T(kx_X, ky_X, AR, t) for t in thetas]
    wL_X = [omega_L(kx_X, ky_X, AR, t) for t in thetas]
    wT_M = [omega_T(kx_M, ky_M, AR, t) for t in thetas]
    wL_M = [omega_L(kx_M, ky_M, AR, t) for t in thetas]

    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=False)

    # Panel (a): X point
    ax = axes[0]
    ax.plot(thetas, wT_X, 'b-', linewidth=2, label='Transverse (fundamental)')
    ax.plot(thetas, wL_X, 'r-', linewidth=2, label='Longitudinal (fundamental)')
    ax.set_xlabel(r'$\theta$ (deg)', fontsize=10)
    ax.set_ylabel(r'$\bar{\omega}$', fontsize=10)
    ax.set_title(r'AR=5, X point ($\bar{k}=0.5$)', fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=9)
    # Mark endpoint values
    ax.annotate(f'T: {wT_X[0]:.2f} $\\to$ {wT_X[-1]:.2f}',
                xy=(0, wT_X[0]), xytext=(10, wT_X[0]+0.1),
                fontsize=8, color='blue')
    ax.annotate(f'L: {wL_X[0]:.2f} $\\to$ {wL_X[-1]:.2f}',
                xy=(0, wL_X[0]), xytext=(10, wL_X[0]-0.3),
                fontsize=8, color='red')

    # Panel (b): M point
    ax = axes[1]
    ax.plot(thetas, wT_M, 'b-', linewidth=2, label='Transverse (fundamental)')
    ax.plot(thetas, wL_M, 'r-', linewidth=2, label='Longitudinal (fundamental)')
    ax.set_xlabel(r'$\theta$ (deg)', fontsize=10)
    ax.set_ylabel(r'$\bar{\omega}$', fontsize=10)
    ax.set_title(r'AR=5, M point ($\bar{k}=\sqrt{2}/2$)', fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=9)

    plt.tight_layout()
    path_pdf = os.path.join(OUTDIR, "fig08_theta_sweep.pdf")
    plt.savefig(path_pdf)
    plt.close()
    print(f"Written: {path_pdf}")

# ---------------------------------------------------------------------------
# Figure 9: Aspect-ratio sweep at X and M for theta=45°
# ---------------------------------------------------------------------------
def make_fig9():
    """Aspect-ratio sweep at X and M for theta=45°.

    Plots fundamental transverse and longitudinal physical modes vs AR.
    """
    theta = 45.0
    ARs = np.linspace(1, 10, 50)

    kx_X, ky_X = math.pi / L, 0.0
    kx_M, ky_M = math.pi / L, math.pi / L

    wT_X = [omega_T(kx_X, ky_X, ar, theta) for ar in ARs]
    wL_X = [omega_L(kx_X, ky_X, ar, theta) for ar in ARs]
    wT_M = [omega_T(kx_M, ky_M, ar, theta) for ar in ARs]
    wL_M = [omega_L(kx_M, ky_M, ar, theta) for ar in ARs]

    fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=False)

    # Panel (a): X point
    ax = axes[0]
    ax.plot(ARs, wT_X, 'b-', linewidth=2, label='Transverse')
    ax.plot(ARs, wL_X, 'r-', linewidth=2, label='Longitudinal')
    ax.set_xlabel('Aspect ratio AR', fontsize=10)
    ax.set_ylabel(r'$\bar{\omega}$', fontsize=10)
    ax.set_title(r'theta=45°, X point ($\bar{k}=0.5$)', fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=9)

    # Panel (b): M point
    ax = axes[1]
    ax.plot(ARs, wT_M, 'b-', linewidth=2, label='Transverse')
    ax.plot(ARs, wL_M, 'r-', linewidth=2, label='Longitudinal')
    ax.set_xlabel('Aspect ratio AR', fontsize=10)
    ax.set_ylabel(r'$\bar{\omega}$', fontsize=10)
    ax.set_title(r'theta=45°, M point ($\bar{k}=\sqrt{2}/2$)', fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=9)

    plt.tight_layout()
    path_pdf = os.path.join(OUTDIR, "fig09_ar_sweep.pdf")
    plt.savefig(path_pdf)
    plt.close()
    print(f"Written: {path_pdf}")


if __name__ == "__main__":
    make_fig6()
    make_fig8()
    make_fig9()
    print("\nAll Section 6 figures generated.")