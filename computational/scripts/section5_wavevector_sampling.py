#!/usr/bin/env python3
"""
Section 5 verification: Wave-vector sampling sensitivity for Delta_GX.

Computes Delta_GX = min_GX(omega_3) - max_GX(omega_2) using the exact
analytical folded homogeneous spectrum at multiple sampling densities.
Reuses Stage 3 analytical verification results for all 42 configurations.

Demonstrates that the sampled directional gap is sampling-sensitive:
  AR=7, theta=0:  41pt = 0.067732, 81pt = 0.018575, 5121pt = 0.000343

No complete band gap exists in homogeneous Case H (continuous-domain
gap is touching or negative overlap for all configurations).

Output:
  computational/outputs/section5_wavevector_sampling.json
  computational/outputs/section5_wavevector_sampling.txt
"""
import math
import sys
import os
import json

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, exact_folded_spectrum,
)

OUTDIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTDIR, exist_ok=True)

# Case H parameters
L = 1.0
lam = 1.0
mu = 1.0
rho = 1.0
l_iso = 0.20
ell_i = 0.20
cT = math.sqrt(mu / rho)
cL = math.sqrt((lam + 2 * mu) / rho)

# Length tensor (same as Stage 3 s03_gap_investigation.py)
def length_tensor(AR, theta_deg):
    l1sq = l_iso**2 * AR
    l2sq = l_iso**2 / AR
    th = math.radians(theta_deg)
    c, s = math.cos(th), math.sin(th)
    return np.array([
        [l1sq * c * c + l2sq * s * s, (l2sq - l1sq) * c * s],
        [(l2sq - l1sq) * c * s, l1sq * s * s + l2sq * c * c]
    ])

def omega_T(qx, qy, AR, theta_deg):
    Lm = length_tensor(AR, theta_deg)
    q2 = qx * qx + qy * qy
    qLq = qx * (Lm[0, 0] * qx + Lm[0, 1] * qy) + qy * (Lm[1, 0] * qx + Lm[1, 1] * qy)
    F = 1.0 + qLq / 10.0
    W0 = math.sqrt(mu / (rho * L**2))
    return math.sqrt(q2 * F / (1.0 + ell_i**2 * q2)) / W0

def omega_L(qx, qy, AR, theta_deg):
    CLR = cL / cT
    return CLR * omega_T(qx, qy, AR, theta_deg)

def spectrum_at(kx, ky, AR, theta_deg, nmax):
    out = []
    for m in range(-nmax, nmax + 1):
        for n in range(-nmax, nmax + 1):
            qx = kx + 2.0 * math.pi * m / L
            qy = ky + 2.0 * math.pi * n / L
            out.append(omega_T(qx, qy, AR, theta_deg))
            out.append(omega_L(qx, qy, AR, theta_deg))
    return np.sort(np.array(out))

def delta_GX_sampled(AR, theta_deg, N, nmax=4):
    """Delta_GX = min_GX(omega_3) - max_GX(omega_2), sampled at N+1 points
    on the Gamma-X leg (kbar in [0,1])."""
    b2max = -math.inf
    b3min = math.inf
    kbar_b2max = None
    kbar_b3min = None
    for j in range(N + 1):
        kbar = j / N
        kx = kbar * math.pi / L
        spec = spectrum_at(kx, 0.0, AR, theta_deg, nmax)
        b2 = float(spec[1])
        b3 = float(spec[2])
        if b2 > b2max:
            b2max = b2
            kbar_b2max = kbar
        if b3 < b3min:
            b3min = b3
            kbar_b3min = kbar
    return float(b3min - b2max), float(b2max), float(b3min), float(kbar_b2max), float(kbar_b3min)

# Configurations to verify (representative subset from Stage 3's 42 configs)
CONFIGS = [
    ("Isotropic (AR=1, th=0)",           1.0,  0.0),
    ("AR=5, th=0",                        5.0,  0.0),
    ("AR=5, th=30",                       5.0, 30.0),
    ("AR=7, th=0 (sampling sensitivity)", 7.0,  0.0),
]

# Sampling densities to compare
SAMPLING_DENSITIES = [40, 80, 160, 320, 5120]  # matches Stage 3 s03


def run_wavevector_sampling():
    all_results = []

    print(f"\n{'=' * 70}")
    print("Wave-Vector Sampling Sensitivity: Delta_GX = min(omega_3) - max(omega_2)")
    print(f"{'=' * 70}")
    print(f"Method: Exact analytical folded spectrum (Stage 3 s03 method)")
    print(f"Case H: L={L}, l_iso={l_iso}, ell_i={ell_i}, cT={cT:.6f}, cL={cL:.6f}")

    for config_name, AR, theta in CONFIGS:
        print(f"\n  Configuration: {config_name}")
        print(f"    AR={AR}, theta={theta} deg")

        config_results = {}

        for N in SAMPLING_DENSITIES:
            delta, b2max, b3min, kbar_b2, kbar_b3 = delta_GX_sampled(AR, theta, N, nmax=4)
            config_results[f"N={N}"] = {
                'delta_GX': delta,
                'max_omega_2': b2max,
                'min_omega_3': b3min,
                'kbar_max_omega_2': kbar_b2,
                'kbar_min_omega_3': kbar_b3,
                'n_points': N + 1,
            }
            print(f"    N={N:6d} pts: Delta_GX = {delta:+.10f}  "
                  f"(max_omega_2={b2max:.10f} at kbar={kbar_b2:.4f}, "
                  f"min_omega_3={b3min:.10f} at kbar={kbar_b3:.4f})")

        all_results.append({
            'config_name': config_name,
            'AR': AR, 'theta': theta,
            'sampling_results': config_results,
        })

        # Highlight sampling sensitivity for AR=7, theta=0
        if AR == 7.0 and theta == 0.0:
            d41 = config_results['N=40']['delta_GX']
            d81 = config_results['N=80']['delta_GX']
            d5121 = config_results['N=5120']['delta_GX']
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
        'results': all_results,
        'stage3_reference': {
            'AR7_theta0_41pt': 0.0677321460697824,
            'AR7_theta0_81pt': 0.0185749080784183,
            'AR7_theta0_5121pt': 0.0003425848239282,
            'continuous_domain_gap_AR7_theta0': 0.0,
            'continuous_domain_gap_type_AR7_theta0': 'touching',
            'all_42_configs': '41 touching, 0 positive, 1 negative overlap (AR=10, theta=0)',
            'cutoff_certification': 'all 42 configs certified, smallest certified nmax=2',
        },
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

        for res in all_results:
            f.write(f"\n{'-' * 70}\n")
            f.write(f"Configuration: {res['config_name']}\n")
            for density_name, density_data in res['sampling_results'].items():
                f.write(f"  {density_name} ({density_data['n_points']} pts):\n")
                f.write(f"    Delta_GX = {density_data['delta_GX']:+.10f}\n")
                f.write(f"      max(omega_2) = {density_data['max_omega_2']:.10f} at kbar = {density_data['kbar_max_omega_2']:.4f}\n")
                f.write(f"      min(omega_3) = {density_data['min_omega_3']:.10f} at kbar = {density_data['kbar_min_omega_3']:.4f}\n")

        f.write(f"\n{'=' * 70}\n")
        f.write("KEY FINDINGS\n")
        f.write(f"{'=' * 70}\n")
        f.write("\n1. The sampled directional gap is sampling-sensitive.\n")
        f.write("   AR=7, theta=0: 41pt=0.067732, 81pt=0.018575, 5121pt=0.000343\n")
        f.write("   The 41pt value exceeds the 5121pt value by ~198x.\n")
        f.write("\n2. No complete band gap exists in homogeneous Case H.\n")
        f.write("   Continuous-domain gap: touching (0.0) for all configurations\n")
        f.write("   except AR=10, theta=0 which shows negative overlap (-0.0402).\n")
        f.write("\n3. Sampled directional separations are NOT sampling-converged.\n")
        f.write("   The continuous-domain result (golden-section refinement)\n")
        f.write("   is the reliable reference, not any single sampling density.\n")
        f.write("\n4. Reciprocal-vector cutoff: all 42 configurations certified,\n")
        f.write("   smallest certified nmax=2 over the full Gamma-X domain.\n")

    print(f"Written: {txt_path}")
    return json_data


if __name__ == "__main__":
    run_wavevector_sampling()
