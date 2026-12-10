#!/usr/bin/env python3
"""
Section 5 verification: Wave-vector sampling convergence.

Uses the exact analytical folded spectrum (not FEM) to analyze how
wave-vector sampling density affects the observed directional separations
(band gaps). Distinguishes sampling convergence from FEM mesh convergence.

Output:
  computational/outputs/section5_wavevector_sampling.json
  computational/outputs/section5_wavevector_sampling.txt
"""
import math
import sys
import os
import json
import time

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

N_MODES = 8

# Test configurations
CONFIGS = [
    ("Isotropic (AR=1, th=0)",           1.0,  0.0,  l_iso, ell_i),
    ("Anisotropic unrotated (AR=5, th=0)", 5.0,  0.0,  l_iso, ell_i),
    ("Anisotropic rotated (AR=5, th=30)",  5.0, 30.0,  l_iso, ell_i),
]

# Wave-vector sampling densities to compare
SAMPLING_DENSITIES = [11, 21, 41]  # points per direction


def run_wavevector_sampling():
    all_results = []

    print(f"\n{'=' * 70}")
    print("Wave-Vector Sampling Convergence (Exact Analytical Spectrum)")
    print(f"{'=' * 70}")

    C = isotropic_C_eng(lam, mu)
    L_tensor_map = {}
    for config_name, AR, theta, l_iso_val, ell_i_val in CONFIGS:
        L_tensor_map[config_name] = rotated_length_tensor(l_iso_val, AR, theta)

    for config_name, AR, theta, l_iso_val, ell_i_val in CONFIGS:
        L_tensor = L_tensor_map[config_name]

        print(f"\n  Configuration: {config_name}")
        print(f"    AR={AR}, theta={theta} deg")

        config_results = {}

        for n_density in SAMPLING_DENSITIES:
            print(f"\n    Sampling density: {n_density}x{n_density}")

            # Build wave vector grid in the irreducible Brillouin zone
            # Gamma-X-M-Gamma path
            k_points = []
            # Gamma to X
            for i in range(n_density):
                t = i / (n_density - 1)
                kx = t * math.pi / L
                ky = 0.0
                k_points.append((kx, ky, f"GX_{i}"))
            # X to M (exclude X to avoid duplicate)
            for i in range(1, n_density):
                t = i / (n_density - 1)
                kx = math.pi / L
                ky = t * math.pi / L
                k_points.append((kx, ky, f"XM_{i}"))
            # M to Gamma (exclude M to avoid duplicate)
            for i in range(1, n_density):
                t = i / (n_density - 1)
                kx = (1.0 - t) * math.pi / L
                ky = (1.0 - t) * math.pi / L
                k_points.append((kx, ky, f"MG_{i}"))

            # Compute frequencies at each k-point using exact spectrum
            all_gaps = []
            gap_data_by_mode = {}
            for n in range(N_MODES - 1):
                gap_data_by_mode[n] = []

            for kx, ky, klabel in k_points:
                exact = exact_folded_spectrum(kx, ky, L, cT, cL, L_tensor, ell_i_val, nmax=6)
                omega = [w for w, _ in exact[:N_MODES]]

                for n in range(N_MODES - 1):
                    gap = omega[n + 1] - omega[n]
                    all_gaps.append(gap)
                    gap_data_by_mode[n].append(gap)

            # Maximum directional separation at any single k-point
            max_separation = float(max(all_gaps)) if all_gaps else 0.0

            # Proper band gap check: for each mode pair (n, n+1),
            # a band gap exists if max(omega_n) < min(omega_{n+1})
            # across all sampled k-points.
            band_gaps = {}
            all_omegas_by_mode = {n: [] for n in range(N_MODES)}
            for kd_raw in k_points:
                pass  # already computed above
            # Recompute omegas per mode
            omegas_by_mode = {n: [] for n in range(N_MODES)}
            for kx, ky, klabel in k_points:
                exact = exact_folded_spectrum(kx, ky, L, cT, cL, L_tensor, ell_i_val, nmax=6)
                omega = [w for w, _ in exact[:N_MODES]]
                for n in range(N_MODES):
                    omegas_by_mode[n].append(omega[n])

            for n in range(N_MODES - 1):
                max_omega_n = float(max(omegas_by_mode[n]))
                min_omega_n1 = float(min(omegas_by_mode[n + 1]))
                gap_exists = max_omega_n < min_omega_n1
                band_gaps[f"gap_{n}_{n+1}"] = {
                    'max_omega_n': max_omega_n,
                    'min_omega_n1': min_omega_n1,
                    'gap_exists': bool(gap_exists),
                    'gap_size': float(min_omega_n1 - max_omega_n) if gap_exists else 0.0,
                }

            separations = {}
            for n in range(N_MODES - 1):
                vals = gap_data_by_mode[n]
                separations[f"gap_{n}_{n+1}"] = {
                    'min': float(min(vals)),
                    'max': float(max(vals)),
                    'mean': float(np.mean(vals)),
                }

            config_results[f"density_{n_density}"] = {
                'n_points': len(k_points),
                'max_separation_at_any_k': max_separation,
                'band_gaps': band_gaps,
                'separations': separations,
            }

            n_gaps = sum(1 for g in band_gaps.values() if g['gap_exists'])
            print(f"      n_points={len(k_points)}, "
                  f"max_sep={max_separation:.6f}, "
                  f"band_gaps_found={n_gaps}/{N_MODES-1}")

        all_results.append({
            'config_name': config_name,
            'AR': AR, 'theta': theta,
            'sampling_results': config_results,
        })

    # Write JSON
    json_data = {
        'case': 'H',
        'parameters': {
            'L': L, 'lambda': lam, 'mu': mu, 'rho': rho,
            'l_iso': l_iso, 'ell_i': ell_i,
            'cT': cT, 'cL': cL,
        },
        'sampling_densities': SAMPLING_DENSITIES,
        'results': all_results,
    }

    json_path = os.path.join(OUTDIR, "section5_wavevector_sampling.json")
    with open(json_path, 'w') as f:
        json.dump(json_data, f, indent=2)
    print(f"\nWritten: {json_path}")

    # Write text report
    txt_path = os.path.join(OUTDIR, "section5_wavevector_sampling.txt")
    with open(txt_path, 'w') as f:
        f.write("Section 5 Verification: Wave-Vector Sampling Convergence\n")
        f.write("=" * 70 + "\n\n")
        f.write("Method: Exact analytical folded spectrum (not FEM)\n")
        f.write(f"Case H parameters: L={L}, l_iso={l_iso}, ell_i={ell_i}\n")
        f.write(f"Sampling densities: {SAMPLING_DENSITIES}\n\n")

        for res in all_results:
            f.write(f"\n{'-' * 70}\n")
            f.write(f"Configuration: {res['config_name']}\n")
            for density_name, density_data in res['sampling_results'].items():
                f.write(f"\n  {density_name} ({density_data['n_points']} k-points):\n")
                f.write(f"    Max separation at any k: {density_data['max_separation_at_any_k']:.6f}\n")
                n_bg = sum(1 for g in density_data['band_gaps'].values() if g['gap_exists'])
                f.write(f"    Band gaps found: {n_bg}/{N_MODES-1}\n")
                for gap_name, gap_data in density_data['band_gaps'].items():
                    f.write(f"    {gap_name}: max(omega_n)={gap_data['max_omega_n']:.6f}, "
                            f"min(omega_{gap_name.split('_')[2]})={gap_data['min_omega_n1']:.6f}, "
                            f"gap_exists={gap_data['gap_exists']}\n")
                for gap_name, gap_data in density_data['separations'].items():
                    f.write(f"    {gap_name} (per-k): min={gap_data['min']:.6f}, "
                            f"max={gap_data['max']:.6f}\n")

    print(f"Written: {txt_path}")
    return json_data


if __name__ == "__main__":
    run_wavevector_sampling()
