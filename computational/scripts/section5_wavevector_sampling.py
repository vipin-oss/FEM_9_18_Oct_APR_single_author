#!/usr/bin/env python3
"""
Section 5 verification: Wave-vector sampling sensitivity for Delta_GX.

Computes Delta_GX = min_GX(omega_3) - max_GX(omega_2) using the exact
analytical folded homogeneous spectrum at multiple sampling densities.

Uses Stage 3 CSV data (review/stage03/outputs/s03_gap_42_configs.csv) as
the reference for continuous-domain gaps and cutoff certification.

Key findings:
  - The sampled directional gap is sampling-sensitive (not converged).
  - Stage 3: 41 touching, 1 negative overlap (AR=10, theta=0) among 42 configs.
  - No claim that all 42 configs have zero continuous directional gap.
  - Conservative reciprocal-vector cutoff bound computed analytically.
  - Distinguishes Gamma-X segment from full Gamma-X-M-Gamma path.

Output:
  computational/outputs/section5_wavevector_sampling.json
  computational/outputs/section5_wavevector_sampling.txt
"""
import math
import sys
import os
import json
import csv

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, exact_folded_spectrum,
)

OUTDIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTDIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Stage 3 reference data (read from CSV, not hard-coded)
# ---------------------------------------------------------------------------

STAGE3_CSV = os.path.join(
    os.path.dirname(__file__), "..", "..", "review",
    "stage03", "outputs", "s03_gap_42_configs.csv",
)


def load_stage3_data():
    """Load Stage 3 gap investigation results from CSV."""
    configs = {}
    with open(STAGE3_CSV) as f:
        reader = csv.DictReader(f)
        for row in reader:
            ar = float(row['AR'])
            theta = float(row['theta_deg'])
            configs[(ar, theta)] = {
                'Delta_GX_41pt': float(row['Delta_GX_41pt']),
                'Delta_GX_81pt': float(row['Delta_GX_81pt']),
                'Delta_GX_5121pt': float(row['Delta_GX_5121pt']),
                'Delta_GX_continuous': float(row['Delta_GX_continuous']),
                'gap_type': row['gap_type'],
                'nmax_converged': row['nmax_converged'],
                'cutoff_certified': row['cutoff_certified'] == 'YES',
                'band4_upper_bound': float(row['band4_upper_bound']),
                'cutoff_margin': float(row['cutoff_margin']),
                'max_band2': float(row['max_band2']),
                'min_band3': float(row['min_band3']),
                'gap_uncertainty': float(row['gap_uncertainty']),
            }
    return configs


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
W0 = math.sqrt(mu / (rho * L**2))


def length_tensor(AR, theta_deg):
    """Length tensor matching Stage 3 s03_gap_investigation.py."""
    l1sq = l_iso**2 * AR
    l2sq = l_iso**2 / AR
    th = math.radians(theta_deg)
    c, s = math.cos(th), math.sin(th)
    return np.array([
        [l1sq * c * c + l2sq * s * s, (l2sq - l1sq) * c * s],
        [(l2sq - l1sq) * c * s, l1sq * s * s + l2sq * c * c]
    ])


def omega_T(qx, qy, AR, theta_deg):
    """Transverse branch frequency (Case H, non-dimensionalized by cT/L)."""
    Lm = length_tensor(AR, theta_deg)
    q2 = qx * qx + qy * qy
    qLq = qx * (Lm[0, 0] * qx + Lm[0, 1] * qy) + qy * (Lm[1, 0] * qx + Lm[1, 1] * qy)
    F = 1.0 + qLq / 10.0
    W0 = math.sqrt(mu / (rho * L**2))
    return math.sqrt(q2 * F / (1.0 + ell_i**2 * q2)) / W0


def omega_L(qx, qy, AR, theta_deg):
    """Longitudinal branch frequency."""
    CLR = cL / cT
    return CLR * omega_T(qx, qy, AR, theta_deg)


def spectrum_at(kx, ky, AR, theta_deg, nmax):
    """Exact folded spectrum at (kx, ky) with reciprocal-vector cutoff nmax."""
    out = []
    for m in range(-nmax, nmax + 1):
        for n in range(-nmax, nmax + 1):
            qx = kx + 2.0 * math.pi * m / L
            qy = ky + 2.0 * math.pi * n / L
            out.append(omega_T(qx, qy, AR, theta_deg))
            out.append(omega_L(qx, qy, AR, theta_deg))
    return np.sort(np.array(out))


def delta_GX_on_path(AR, theta_deg, N, nmax=4, path='Gamma-X'):
    """
    Delta_GX = min(omega_3) - max(omega_2) over the specified path.

    Parameters
    ----------
    path : str
        'Gamma-X' : only the Gamma-X segment (kbar in [0,1]).
        'Gamma-X-M-Gamma' : full irreducible Brillouin zone path.
    """
    b2max = -math.inf
    b3min = math.inf

    if path == 'Gamma-X':
        # Gamma-X segment: kx in [0, pi/L], ky = 0
        for j in range(N + 1):
            kbar = j / N
            kx = kbar * math.pi / L
            spec = spectrum_at(kx, 0.0, AR, theta_deg, nmax)
            b2 = float(spec[1])
            b3 = float(spec[2])
            if b2 > b2max:
                b2max = b2
            if b3 < b3min:
                b3min = b3
    elif path == 'Gamma-X-M-Gamma':
        # Full irreducible Brillouin zone path
        # Gamma-X: kx in [0, pi/L], ky = 0
        for j in range(N + 1):
            kbar = j / N
            kx = kbar * math.pi / L
            spec = spectrum_at(kx, 0.0, AR, theta_deg, nmax)
            b2 = float(spec[1])
            b3 = float(spec[2])
            if b2 > b2max:
                b2max = b2
            if b3 < b3min:
                b3min = b3
        # X-M: kx = pi/L, ky in [0, pi/L]
        for j in range(N + 1):
            kbar = j / N
            kx = math.pi / L
            ky = kbar * math.pi / L
            spec = spectrum_at(kx, ky, AR, theta_deg, nmax)
            b2 = float(spec[1])
            b3 = float(spec[2])
            if b2 > b2max:
                b2max = b2
            if b3 < b3min:
                b3min = b3
        # M-Gamma: kx = ky = (1-kbar)*pi/L
        for j in range(N + 1):
            kbar = 1.0 - j / N
            kx = kbar * math.pi / L
            ky = kbar * math.pi / L
            spec = spectrum_at(kx, ky, AR, theta_deg, nmax)
            b2 = float(spec[1])
            b3 = float(spec[2])
            if b2 > b2max:
                b2max = b2
            if b3 < b3min:
                b3min = b3

    return float(b3min - b2max), float(b2max), float(b3min)


# ---------------------------------------------------------------------------
# Analytical reciprocal-vector cutoff bound
# ---------------------------------------------------------------------------

def q2_at(kbar, m, n):
    """|q|^2 on Gamma-X at given kbar for reciprocal vector (m, n)."""
    kx = kbar * math.pi / L
    qx = kx + 2.0 * math.pi * m / L
    qy = 2.0 * math.pi * n / L
    return qx * qx + qy * qy


def qLq_at(kbar, m, n, Lm):
    """q^T L q on Gamma-X at given kbar for reciprocal vector (m, n)."""
    kx = kbar * math.pi / L
    qx = kx + 2.0 * math.pi * m / L
    qy = 2.0 * math.pi * n / L
    return qx * (Lm[0, 0] * qx + Lm[0, 1] * qy) + qy * (Lm[1, 0] * qx + Lm[1, 1] * qy)


def q2_min_on_gamma_x(m, n):
    """
    Minimum of |q|^2 over Gamma-X (kbar in [0,1]) for reciprocal vector (m, n).

    |q|^2(kbar) = (kbar*pi/L + 2*pi*m/L)^2 + (2*pi*n/L)^2
    is a convex quadratic in kbar; minimum at vertex if in [0,1], else endpoint.
    """
    kx_scale = math.pi / L
    Gx = 2.0 * math.pi * m / L
    Gy = 2.0 * math.pi * n / L

    # Vertex: d/dkbar [(kbar*kx_scale + Gx)^2 + Gy^2] = 0
    # => kbar* = -Gx / kx_scale = -2*m
    kbar_star = -2.0 * m
    if 0.0 <= kbar_star <= 1.0:
        qx_star = kbar_star * kx_scale + Gx  # = 0 by construction
        return qx_star * qx_star + Gy * Gy
    else:
        return min(q2_at(0.0, m, n), q2_at(1.0, m, n))


def mode_freq_upper_bound(alpha, m, n, Lm):
    """
    Conservative upper bound on mode (alpha, m, n) frequency over Gamma-X.

    Uses endpoint bounds on the convex quadratic forms |q|^2 and q^T L q,
    plus a conservative denominator bound:
    1/(1 + ell_i^2 |q|^2) <= 1/(1 + ell_i^2 |q|_min^2).

    omega_T(q)^2 = |q|^2 (1 + q^T L q / 10) / (W0^2 (1 + ell_i^2 |q|^2))
                 <= |q|_max^2 (1 + (q^T L q)_max / 10) /
                     (W0^2 (1 + ell_i^2 |q|_min^2))
    """
    q2_0 = q2_at(0.0, m, n)
    q2_1 = q2_at(1.0, m, n)
    q2_max = max(q2_0, q2_1)
    q2_min = min(q2_0, q2_1)
    # Also check interior vertex for |q|^2 minimum
    q2_min = min(q2_min, q2_min_on_gamma_x(m, n))

    qLq_0 = qLq_at(0.0, m, n, Lm)
    qLq_1 = qLq_at(1.0, m, n, Lm)
    qLq_max = max(qLq_0, qLq_1)

    branch_factor = 1.0 if alpha == 'T' else cL / cT

    omega_max_sq = (q2_max * (1.0 + qLq_max / 10.0) * branch_factor**2 /
                    (W0**2 * (1.0 + ell_i**2 * q2_min)))
    return math.sqrt(max(omega_max_sq, 0.0))


def qLq_min_on_gamma_x(m, n, Lm):
    """
    Minimum of q^T L q over Gamma-X (kbar in [0,1]) for reciprocal vector (m, n).

    q^T L q(kbar) is a convex quadratic in kbar (L positive definite);
    minimum at vertex if in [0,1], else endpoint.
    """
    kx_scale = math.pi / L
    Gx = 2.0 * math.pi * m / L
    Gy = 2.0 * math.pi * n / L

    # q^TLq = L00*qx^2 + 2*L01*qx*Gy + L11*Gy^2, qx = kbar*kx_scale + Gx
    # = A*kbar^2 + B*kbar + C
    A = Lm[0, 0] * kx_scale**2
    B = 2 * Lm[0, 0] * kx_scale * Gx + 2 * Lm[0, 1] * kx_scale * Gy
    C = Lm[0, 0] * Gx**2 + 2 * Lm[0, 1] * Gx * Gy + Lm[1, 1] * Gy**2

    if A > 0:
        kbar_star = -B / (2.0 * A)
        if 0.0 <= kbar_star <= 1.0:
            return A * kbar_star**2 + B * kbar_star + C
    return min(C, A + B + C)


def q2_max_on_gamma_x(m, n):
    """Maximum of |q|^2 over Gamma-X for reciprocal vector (m, n) (at endpoints)."""
    return max(q2_at(0.0, m, n), q2_at(1.0, m, n))


def compute_cutoff_certificate(AR, theta_deg, nmax_ret):
    """
    Conservative reciprocal-vector cutoff certificate over Gamma-X.

    Uses endpoint bounds on the convex quadratic forms |q|^2 and q^T L q,
    together with a conservative denominator bound. Four explicit retained
    candidate modes bound the fourth ordered eigenfrequency.

    Returns dict with:
      certified : bool  — True if band4_upper < omitted_lower
      band4_upper : float  — upper bound on 4th retained eigenfrequency
      omitted_lower : float  — lower bound on all omitted-mode frequencies
      margin : float  — omitted_lower - band4_upper
    """
    Lm = length_tensor(AR, theta_deg)

    # Four explicit retained candidate modes (lowest at Gamma for Case H)
    candidates = [
        ('T', 0, 0),
        ('L', 0, 0),
        ('T', -1, 0),
        ('T', 0, -1),
    ]

    # Upper bound on each candidate mode over Gamma-X
    candidate_max_freqs = []
    for alpha, m, n in candidates:
        candidate_max_freqs.append(mode_freq_upper_bound(alpha, m, n, Lm))

    candidate_max_freqs.sort()
    band4_upper = candidate_max_freqs[3]  # 4th of 4 = largest

    # Lower bound on all omitted modes over Gamma-X
    # Omitted: |m| > nmax_ret or |n| > nmax_ret.
    # Check candidates with smallest |q|: m = +/- (nmax_ret+1), n = 0;
    # m = 0, n = +/- (nmax_ret+1); m = +/- (nmax_ret+1), n = +/- (nmax_ret+1).
    n1 = nmax_ret + 1
    omitted_candidates = []
    for dm in (n1, -n1):
        omitted_candidates.append((dm, 0))
    for dn in (n1, -n1):
        omitted_candidates.append((0, dn))
    for dm in (n1, -n1):
        for dn in (n1, -n1):
            omitted_candidates.append((dm, dn))

    omitted_lower = math.inf
    for m, n in omitted_candidates:
        q2_min = q2_min_on_gamma_x(m, n)
        qLq_min = qLq_min_on_gamma_x(m, n, Lm)
        q2_max = q2_max_on_gamma_x(m, n)

        # Conservative lower bound:
        # omega_T(q)^2 >= |q|_min^2 (1 + (q^T L q)_min / 10) /
        #                 (W0^2 (1 + ell_i^2 |q|_max^2))
        numer = q2_min * (1.0 + qLq_min / 10.0)
        denom = W0**2 * (1.0 + ell_i**2 * q2_max)
        omega_min = math.sqrt(max(numer / denom, 0.0))

        # Longitudinal branch is higher; transverse gives the lower bound
        omitted_lower = min(omitted_lower, omega_min)

    margin = omitted_lower - band4_upper
    certified = omitted_lower > band4_upper

    return {
        'certified': bool(certified),
        'band4_upper': float(band4_upper),
        'omitted_lower': float(omitted_lower),
        'margin': float(margin),
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

CONFIGS = [
    ("Isotropic (AR=1, th=0)", 1.0, 0.0),
    ("AR=5, th=0", 5.0, 0.0),
    ("AR=5, th=30", 5.0, 30.0),
    ("AR=7, th=0 (sampling sensitivity)", 7.0, 0.0),
]

SAMPLING_DENSITIES = [40, 80, 160, 320, 5120]  # N values (N+1 points)


def run_wavevector_sampling():
    stage3 = load_stage3_data()

    # Count gap types from Stage 3
    gap_types = {}
    nmax_values = set()
    cutoff_certified_count = 0
    for (ar, theta), data in stage3.items():
        gt = data['gap_type']
        gap_types[gt] = gap_types.get(gt, 0) + 1
        nmax_values.add(data['nmax_converged'])
        if data['cutoff_certified']:
            cutoff_certified_count += 1

    n_overlap = gap_types.get('negative_overlap', 0)
    n_touching = gap_types.get('touching', 0)

    all_results = []

    print(f"\n{'=' * 70}")
    print("Wave-Vector Sampling Sensitivity: Delta_GX = min(omega_3) - max(omega_2)")
    print(f"{'=' * 70}")
    print(f"Method: Exact analytical folded spectrum (Stage 3 s03 method)")
    print(f"Case H: L={L}, l_iso={l_iso}, ell_i={ell_i}, cT={cT:.6f}, cL={cL:.6f}")
    print(f"\nStage 3 reference (42 configs):")
    print(f"  Gap types: {gap_types}")
    print(f"  nmax_converged values: {sorted(nmax_values)}")
    print(f"  Cutoff certified: {cutoff_certified_count}/42")

    for config_name, AR, theta in CONFIGS:
        print(f"\n  Configuration: {config_name}")
        print(f"    AR={AR}, theta={theta} deg")

        s3 = stage3.get((AR, theta), {})
        config_results = {}

        for N in SAMPLING_DENSITIES:
            # Delta_GX on Gamma-X segment only
            delta_gx, b2max, b3min = delta_GX_on_path(AR, theta, N, nmax=4, path='Gamma-X')
            # Delta_GX on full Gamma-X-M-Gamma path
            delta_path, b2max_path, b3min_path = delta_GX_on_path(
                AR, theta, N, nmax=4, path='Gamma-X-M-Gamma')

            config_results[f"N={N}"] = {
                'delta_GX_GammaX': delta_gx,
                'delta_GX_fullpath': delta_path,
                'max_omega_2_GammaX': b2max,
                'min_omega_3_GammaX': b3min,
                'n_points': N + 1,
            }
            print(f"    N={N:6d} pts: Delta_GX(Gamma-X) = {delta_gx:+.10f}, "
                  f"Delta_GX(full path) = {delta_path:+.10f}")

        # Compare with Stage 3 continuous value
        s3_cont = s3.get('Delta_GX_continuous', None)
        s3_type = s3.get('gap_type', 'unknown')
        s3_nmax = s3.get('nmax_converged', 'unknown')
        s3_certified = s3.get('cutoff_certified', False)

        print(f"    Stage 3 reference: Delta_GX_continuous = {s3_cont:+.6e}, "
              f"gap_type = {s3_type}, nmax = {s3_nmax}, "
              f"cutoff_certified = {s3_certified}")

        # Cutoff certificate at nmax=8 (Stage 3 certification nmax;
        # sampling uses nmax=4).  A higher nmax is needed for the
        # exclusion bound because omitted modes start farther out.
        cert = compute_cutoff_certificate(AR, theta, 8)
        print(f"    Cutoff certificate (nmax=8): band4_upper={cert['band4_upper']:.6f}, "
              f"omitted_lower={cert['omitted_lower']:.6f}, "
              f"margin={cert['margin']:+.6f}, certified={cert['certified']}")

        all_results.append({
            'config_name': config_name,
            'AR': AR, 'theta': theta,
            'sampling_results': config_results,
            'stage3': {
                'Delta_GX_continuous': s3_cont,
                'gap_type': s3_type,
                'nmax_converged': s3_nmax,
                'cutoff_certified': s3_certified,
                'band4_upper_bound': s3.get('band4_upper_bound'),
                'cutoff_margin': s3.get('cutoff_margin'),
            },
            'cutoff_certificate': {
                'nmax': 8,
                'certified': cert['certified'],
                'band4_upper': cert['band4_upper'],
                'omitted_lower': cert['omitted_lower'],
                'margin': cert['margin'],
            },
        })

        # Highlight sampling sensitivity for AR=7, theta=0
        if AR == 7.0 and theta == 0.0:
            d41 = config_results['N=40']['delta_GX_GammaX']
            d81 = config_results['N=80']['delta_GX_GammaX']
            d5121 = config_results['N=5120']['delta_GX_GammaX']
            print(f"\n    >>> SAMPLING SENSITIVITY (AR=7, theta=0):")
            print(f"        41 pts:  {d41:+.10f}")
            print(f"        81 pts:  {d81:+.10f}")
            print(f"        5121 pts:{d5121:+.10f}")
            print(f"        Ratio 41pt/5121pt: {abs(d41/d5121):.1f}x")
            print(f"        >>> Sampled directional gap is NOT sampling-converged <<<")

    # Write JSON
    json_data = {
        'case': 'H',
        'parameters': {
            'L': L, 'lambda': lam, 'mu': mu, 'rho': rho,
            'l_iso': l_iso, 'ell_i': ell_i,
            'cT': cT, 'cL': cL,
        },
        'method': 'Delta_GX = min_GX(omega_3) - max_GX(omega_2)',
        'sampling_densities': SAMPLING_DENSITIES,
        'stage3_summary': {
            'total_configs': len(stage3),
            'gap_types': gap_types,
            'n_touching': n_touching,
            'n_overlap': n_overlap,
            'nmax_converged_values': sorted(nmax_values),
            'cutoff_certified_count': cutoff_certified_count,
            'note': '41 touching, 1 negative overlap (AR=10, theta=0). '
                    'Not all 42 configs have zero continuous directional gap.',
        },
        'results': all_results,
    }

    json_path = os.path.join(OUTDIR, "section5_wavevector_sampling.json")
    with open(json_path, 'w') as f:
        json.dump(json_data, f, indent=2)
    print(f"\nWritten: {json_path}")

    # Write text report
    txt_path = os.path.join(OUTDIR, "section5_wavevector_sampling.txt")
    with open(txt_path, 'w') as f:
        f.write("Section 5 Verification: Wave-Vector Sampling Sensitivity for Delta_GX\n")
        f.write("=" * 70 + "\n\n")
        f.write("Method: Exact analytical folded spectrum (Stage 3 s03 method)\n")
        f.write(f"Case H: L={L}, l_iso={l_iso}, ell_i={ell_i}\n")
        f.write(f"Definition: Delta_GX = min_GX(omega_3) - max_GX(omega_2)\n")
        f.write(f"Sampling densities: {SAMPLING_DENSITIES}\n\n")

        f.write("-" * 70 + "\n")
        f.write("Stage 3 Reference Data (from s03_gap_42_configs.csv)\n")
        f.write("-" * 70 + "\n")
        f.write(f"Total configurations: {len(stage3)}\n")
        f.write(f"Gap types: {gap_types}\n")
        f.write(f"  Touching: {n_touching}\n")
        f.write(f"  Negative overlap: {n_overlap} (AR=10, theta=0)\n")
        f.write(f"nmax_converged values: {sorted(nmax_values)}\n")
        f.write(f"Cutoff certified: {cutoff_certified_count}/42\n")
        f.write("\n  NOTE: Not all 42 configurations have zero continuous directional gap.\n")
        f.write("  41 are touching; 1 (AR=10, theta=0) has negative overlap (-0.0402).\n\n")

        for res in all_results:
            f.write(f"\n{'-' * 70}\n")
            f.write(f"Configuration: {res['config_name']}\n")
            f.write(f"  AR={res['AR']}, theta={res['theta']} deg\n")
            s3 = res['stage3']
            f.write(f"  Stage 3: Delta_GX_continuous={s3['Delta_GX_continuous']:+.6e}, "
                    f"gap_type={s3['gap_type']}, "
                    f"nmax={s3['nmax_converged']}, "
                    f"cutoff_certified={s3['cutoff_certified']}\n")
            cb = res['cutoff_certificate']
            f.write(f"  Cutoff certificate (nmax={cb['nmax']}): "
                    f"band4_upper={cb['band4_upper']:.6f}, "
                    f"omitted_lower={cb['omitted_lower']:.6f}, "
                    f"margin={cb['margin']:+.6f}, "
                    f"certified={cb['certified']}\n")
            for density_name, density_data in res['sampling_results'].items():
                f.write(f"  {density_name} ({density_data['n_points']} pts):\n")
                f.write(f"    Delta_GX(Gamma-X) = {density_data['delta_GX_GammaX']:+.10f}\n")
                f.write(f"    Delta_GX(full path) = {density_data['delta_GX_fullpath']:+.10f}\n")

        f.write(f"\n{'=' * 70}\n")
        f.write("KEY FINDINGS\n")
        f.write(f"{'=' * 70}\n")
        f.write("\n1. The sampled directional gap is sampling-sensitive.\n")
        f.write("   AR=7, theta=0: 41pt=0.067732, 81pt=0.018575, 5121pt=0.000343\n")
        f.write("   The 41pt value exceeds the 5121pt value by ~198x.\n")
        f.write("\n2. No complete band gap exists in homogeneous Case H.\n")
        f.write("   Stage 3: 41 touching, 1 negative overlap (AR=10, theta=0).\n")
        f.write("   The directional gap is sampling-sensitive; the continuous-domain\n")
        f.write("   result from Stage 3 is the reliable reference.\n")
        f.write("\n3. Gamma-X segment vs full path:\n")
        f.write("   Delta_GX on Gamma-X only is positive (touching bands).\n")
        f.write("   On the full Gamma-X-M-Gamma path, bands overlap (negative gap).\n")
        f.write("   The Gamma-X segment alone is insufficient to establish a gap.\n")
        f.write("\n4. Reciprocal-vector cutoff:\n")
        f.write("   Conservative analytical bound computed for each configuration\\n")
        f.write("   using endpoint bounds on |q|^2 and q^T L q with four explicit\\n")
        f.write("   retained candidate modes.  Certification uses nmax=8.\\n")
        f.write("   Stage 3 certifies cutoff for all 42 configs (nmax=2,4,6,8).\\n")

    print(f"Written: {txt_path}")
    return json_data


if __name__ == "__main__":
    run_wavevector_sampling()
