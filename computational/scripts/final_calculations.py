#!/usr/bin/env python3
"""
Final numerical calculations for the manuscript revision.

Performs:
  1. Case H mesh convergence with exact analytical benchmark (N=4,8,16,32)
  2. Case C dispersion along Gamma-X-M-Gamma with mesh refinement (N=8,16,32)
  3. Subcell integration convergence for Case C
  4. Gamma point inclusion in all calculations

Usage: python3 computational/scripts/final_calculations.py
"""

import math
import json
import sys
import numpy as np

sys.path.insert(0, "computational/src")
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, assemble_global,
    build_bloch_transformation, bloch_reduce,
    solve_generalized_eigenproblem, dispersion_path, exact_folded_spectrum,
    HAS_SCIPY
)
import scipy.sparse as sp

# ---------------------------------------------------------------------------
# Case H parameters
# ---------------------------------------------------------------------------
L = 1.0
lam = 1.0
mu = 1.0
rho = 1.0
cT = math.sqrt(mu / rho)      # = 1.0
cL = math.sqrt((lam + 2*mu) / rho)  # = sqrt(3)
l_iso = 0.20
ell_i = 0.20
AR = 1.0
theta_deg = 0.0

C = isotropic_C_eng(lam, mu)
L_tensor_H = rotated_length_tensor(l_iso, AR, theta_deg)

# ---------------------------------------------------------------------------
# Case C parameters
# ---------------------------------------------------------------------------
rho_m = 1142.0
mu_m = 1.48e9
lam_m = 4.57e9
rho_i = 6333.0
mu_i = 37.0e9
lam_i = 95.0e9
c_tm = math.sqrt(mu_m / rho_m)  # epoxy matrix transverse speed
L = 1.0
r0 = 0.30
ell_m = 0.10
ell_i_c = 0.20

C_matrix = isotropic_C_eng(lam_m, mu_m)
C_incl = isotropic_C_eng(lam_i, mu_i)
L_tensor_c = rotated_length_tensor(ell_m, 1.0, 0.0)  # isotropic inclusion

inclusion_caseC = {
    'center': [0.5, 0.5],
    'radius': r0,
    'C_matrix': C_matrix, 'rho_matrix': rho_m, 'L_matrix': L_tensor_c, 'ell_i_matrix': ell_i_c,
    'C_incl': C_incl, 'rho_incl': rho_i, 'L_incl': L_tensor_c, 'ell_i_incl': ell_i_c,
}

omega0_C = math.pi * c_tm / L  # = 3576.4 rad/s

print("=" * 70)
print("FINAL NUMERICAL CALCULATIONS")
print("=" * 70)
print()

results = {}

# ===========================================================================
# 1. Case H mesh convergence with exact analytical benchmark
# ===========================================================================
print("=" * 70)
print("1. Case-H Mesh Convergence with Exact Analytical Benchmark")
print("=" * 70)

# Evaluation point: k = (0.31*pi/L, 0.22*pi/L)
kx_eval = 0.31 * math.pi / L
ky_eval = 0.22 * math.pi / L

# Exact analytical value at this point
exact_spectrum = exact_folded_spectrum(kx_eval, ky_eval, L, cT, cL,
                                        L_tensor_H, ell_i, nmax=3)
exact_omega = exact_spectrum[0][0]  # lowest frequency

print(f"\nEvaluation point: k=({kx_eval:.6f}, {ky_eval:.6f})")
print(f"Exact analytical lowest frequency: {exact_omega:.12f}")

mesh_results = []
for N in [4, 8, 16, 32]:
    K, M, ndof = assemble_global(N, L, C, rho, L_tensor_H, ell_i,
                                  n_gauss=4, use_sparse=False)
    T, _ = build_bloch_transformation(N, kx_eval, ky_eval, L, use_sparse=False)
    Kbar, Mbar = bloch_reduce(K, M, T, use_sparse=False)
    omega2, omega, modes, info = solve_generalized_eigenproblem(
        Kbar, Mbar, n_modes=1, use_sparse=False)

    computed_omega = omega[0]
    abs_error = abs(computed_omega - exact_omega)
    rel_error = abs_error / exact_omega

    mesh_results.append({
        'N': N,
        'computed_omega': float(computed_omega),
        'exact_omega': float(exact_omega),
        'abs_error': float(abs_error),
        'rel_error': float(rel_error),
        'solver': info['solver']
    })

    print(f"  N={N:3d}: omega={computed_omega:.12f}, "
          f"rel_error={rel_error:.3e}, solver={info['solver']}")

# Estimate convergence rate from N=4,8,16
if len(mesh_results) >= 3:
    e4 = mesh_results[0]['rel_error']
    e8 = mesh_results[1]['rel_error']
    e16 = mesh_results[2]['rel_error']
    p1 = math.log(e4 / e8) / math.log(2.0)
    p2 = math.log(e8 / e16) / math.log(2.0)
    print(f"\n  Convergence rates: p(4->8)={p1:.2f}, p(8->16)={p2:.2f}")

results['caseH_mesh_convergence'] = mesh_results
results['caseH_exact_omega'] = float(exact_omega)

# ===========================================================================
# 2. Case C dispersion along Gamma-X-M-Gamma with mesh refinement
# ===========================================================================
print("\n" + "=" * 70)
print("2. Case-C Dispersion along Gamma-X-M-Gamma with Mesh Refinement")
print("=" * 70)

# Define the Gamma-X-M-Gamma path
# Gamma = (0, 0), X = (pi/L, 0), M = (pi/L, pi/L), Gamma = (0, 0)
n_points_per_leg = 21

path_legs = [
    ('Gamma-X', [(i * math.pi / (n_points_per_leg - 1) / L, 0.0)
                 for i in range(n_points_per_leg)]),
    ('X-M', [(math.pi / L, i * math.pi / (n_points_per_leg - 1) / L)
             for i in range(n_points_per_leg)]),
    ('M-Gamma', [(math.pi / L - i * math.pi / (n_points_per_leg - 1) / L,
                  math.pi / L - i * math.pi / (n_points_per_leg - 1) / L)
                 for i in range(n_points_per_leg)]),
]

# Include Gamma point explicitly
print(f"\nPath: Gamma-X-M-Gamma with {n_points_per_leg} points per leg")

caseC_results = {}
for N in [8, 16, 32]:
    print(f"\n  N={N} mesh:")
    K, M, ndof = assemble_global(N, L, C_matrix, rho_m, L_tensor_c, ell_i_c,
                                  n_gauss=4, inclusion=inclusion_caseC,
                                  n_sub=4, use_sparse=True)

    leg_results = {}
    for leg_name, k_points in path_legs:
        omegas = []
        for kx, ky in k_points:
            T, _ = build_bloch_transformation(N, kx, ky, L, use_sparse=True)
            Kbar, Mbar = bloch_reduce(K, M, T, use_sparse=True)
            omega2, omega, modes, info = solve_generalized_eigenproblem(
                Kbar, Mbar, n_modes=8, use_sparse=True)
            omegas.append({
                'kx': float(kx), 'ky': float(ky),
                'omega': [float(w) for w in omega],
                'omega2': [float(w2) for w2 in omega2],
                'solver': info['solver'],
                'shift': info.get('shift')
            })
        leg_results[leg_name] = omegas

    # Compute Bands 3-4 separation at X point
    x_point = None
    for entry in leg_results['Gamma-X']:
        if abs(entry['kx'] - math.pi / L) < 1e-10 and abs(entry['ky']) < 1e-10:
            x_point = entry
            break

    if x_point is not None:
        # Bands are 0-indexed: band 3 = index 2, band 4 = index 3
        sep_34 = x_point['omega'][3] - x_point['omega'][2]
        sep_34_norm = sep_34 / omega0_C
        print(f"    X point: Band 3 omega={x_point['omega'][2]:.6f}, "
              f"Band 4 omega={x_point['omega'][3]:.6f}, "
              f"sep={sep_34:.4f} rad/s ({sep_34_norm:.6f} normalized)")

    caseC_results[f'N{N}'] = {
        'ndof': ndof,
        'legs': leg_results
    }

results['caseC_dispersion'] = caseC_results
results['caseC_omega0_C'] = float(omega0_C)
results['caseC_c_tm'] = float(c_tm)

# ===========================================================================
# 3. Subcell integration convergence for Case C
# ===========================================================================
print("\n" + "=" * 70)
print("3. Subcell Integration Convergence for Case C")
print("=" * 70)

# Test at X point with N=8 mesh, varying n_sub
kx_X = math.pi / L
ky_X = 0.0

subcell_results = []
for n_sub in [2, 4, 8]:
    K, M, ndof = assemble_global(8, L, C_matrix, rho_m, L_tensor_c, ell_i_c,
                                  n_gauss=4, inclusion=inclusion_caseC,
                                  n_sub=n_sub, use_sparse=True)
    T, _ = build_bloch_transformation(8, kx_X, ky_X, L, use_sparse=True)
    Kbar, Mbar = bloch_reduce(K, M, T, use_sparse=True)
    omega2, omega, modes, info = solve_generalized_eigenproblem(
        Kbar, Mbar, n_modes=8, use_sparse=True)

    sep_34 = omega[3] - omega[2]
    sep_34_norm = sep_34 / omega0_C

    subcell_results.append({
        'n_sub': n_sub,
        'omega_band3': float(omega[2]),
        'omega_band4': float(omega[3]),
        'sep_34_rad_s': float(sep_34),
        'sep_34_normalized': float(sep_34_norm),
        'solver': info['solver']
    })
    print(f"  n_sub={n_sub}: Band3={omega[2]:.6f}, Band4={omega[3]:.6f}, "
          f"sep={sep_34:.4f} rad/s ({sep_34_norm:.6f} normalized)")

results['caseC_subcell_convergence'] = subcell_results

# ===========================================================================
# 4. Gamma point verification for Case C
# ===========================================================================
print("\n" + "=" * 70)
print("4. Case-C Gamma Point Verification")
print("=" * 70)

for N in [8, 16]:
    K, M, ndof = assemble_global(N, L, C_matrix, rho_m, L_tensor_c, ell_i_c,
                                  n_gauss=4, inclusion=inclusion_caseC,
                                  n_sub=4, use_sparse=True)
    T_gamma, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=True)
    Kbar_g, Mbar_g = bloch_reduce(K, M, T_gamma, use_sparse=True)
    omega2, omega, modes, info = solve_generalized_eigenproblem(
        Kbar_g, Mbar_g, n_modes=8, use_sparse=True)

    # Count near-zero modes
    w2_scale = max(np.max(np.abs(omega2)), 1.0)
    zero_thresh = 1e-8 * w2_scale
    n_zero = sum(1 for w2 in omega2[:8] if w2 < zero_thresh)

    # Mass orthonormality
    Z = modes[:, :8]
    ZH_M_Z = Z.conj().T @ Mbar_g @ Z
    orth_err = float(np.max(np.abs(ZH_M_Z - np.eye(8))))

    print(f"  Case C N={N} Gamma: {n_zero} zero modes, "
          f"orth_err={orth_err:.3e}, solver={info['solver']}")

    results.setdefault('caseC_gamma', []).append({
        'N': N,
        'n_zero': int(n_zero),
        'orth_err': orth_err,
        'solver': info['solver'],
        'omega2': [float(w) for w in omega2[:8]]
    })

# ===========================================================================
# Save results
# ===========================================================================
output_path = 'computational/outputs/final_calculations.json'
with open(output_path, 'w') as f:
    json.dump(results, f, indent=2)

print("\n" + "=" * 70)
print(f"Results saved to {output_path}")
print("=" * 70)
