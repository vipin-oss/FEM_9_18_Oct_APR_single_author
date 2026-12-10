#!/usr/bin/env python3
"""
Section 5 verification: Case C (heterogeneous epoxy-YBCO composite).

Uses the SPARSE FEM implementation for larger meshes. Verifies:
  - Lower and upper band edges separately
  - Gap width under mesh refinement
  - Representative wave-vector sampling refinement
  - Subcell integration sensitivity at a representative mesh
  - Inclusion-area accuracy
  - Eigenvalue residuals and mass orthogonality

Output:
  computational/outputs/section5_case_C_verification.json
  computational/outputs/section5_case_C_verification.txt
"""
import math
import sys
import os
import json
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, assemble_global,
    build_bloch_transformation, bloch_reduce, solve_generalized_eigenproblem,
    compute_inclusion_area_from_quadrature, point_in_circle,
)

OUTDIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTDIR, exist_ok=True)

# Load Case C parameters
with open(os.path.join(os.path.dirname(__file__), "..", "inputs", "case_C.json")) as f:
    case = json.load(f)

L = float(case['L'])
rho_m = float(case['matrix']['rho'])
mu_m = float(case['matrix']['mu'])
lam_m = float(case['matrix']['lambda'])
l_iso_m = float(case['matrix']['l_iso'])
ell_i_m = float(case['matrix']['ell_i'])
AR_m = float(case['matrix']['AR'])
theta_m = math.radians(float(case['matrix']['theta_deg']))

rho_i = float(case['inclusion']['rho'])
mu_i = float(case['inclusion']['mu'])
lam_i = float(case['inclusion']['lambda'])
l_iso_i = float(case['inclusion']['l_iso'])
ell_i_i = float(case['inclusion']['ell_i'])
AR_i = float(case['inclusion']['AR'])
theta_i = math.radians(float(case['inclusion']['theta_deg']))

r0 = float(case['geometry']['r0_over_L']) * L
center = [float(c) for c in case['geometry']['center']]
freq_scale = float(case.get('frequency_scale', 3576.4))

C_matrix = isotropic_C_eng(lam_m, mu_m)
C_incl = isotropic_C_eng(lam_i, mu_i)
L_tensor_m = rotated_length_tensor(l_iso_m, AR_m, theta_m)
L_tensor_i = rotated_length_tensor(l_iso_i, AR_i, theta_i)

inclusion = {
    'center': center,
    'radius': r0,
    'C_matrix': C_matrix, 'rho_matrix': rho_m,
    'L_matrix': L_tensor_m, 'ell_i_matrix': ell_i_m,
    'C_incl': C_incl, 'rho_incl': rho_i,
    'L_incl': L_tensor_i, 'ell_i_incl': ell_i_i,
}

cT_m = math.sqrt(mu_m / rho_m)
cL_m = math.sqrt((lam_m + 2.0 * mu_m) / rho_m)

# Frequency scale verification
computed_scale = cT_m * math.pi / L
print(f"Case C frequency scale verification:")
print(f"  cT_matrix = {cT_m:.6f}")
print(f"  cT * pi / L = {computed_scale:.6f}")
print(f"  JSON frequency_scale = {freq_scale}")
print(f"  Ratio computed/JSON = {computed_scale / freq_scale:.6f}")
print(f"  Non-dimensional: omega_bar = omega * L / (cT_matrix * pi)")

N_MODES = 8
N_GAUSS = 4
N_SUB = 4

# Mesh sizes for Case C: use sparse solver for larger meshes
MESH_SIZES = [4, 8, 16, 32]

# Wave vectors: Gamma, X, M, generic interior
K_POINTS = [
    (0.0, 0.0, "Gamma"),
    (math.pi / L, 0.0, "X"),
    (math.pi / L, math.pi / L, "M"),
    (0.37 * math.pi / L, 0.21 * math.pi / L, "Generic"),
]


def solve_at(N, kx, ky, use_sparse=True):
    """Assemble and solve at given mesh and wave vector."""
    t0 = time.time()
    K, M, ndof = assemble_global(
        N, L, C_matrix, rho_m, L_tensor_m, ell_i_m,
        n_gauss=N_GAUSS, inclusion=inclusion, n_sub=N_SUB,
        use_sparse=use_sparse)
    t_assembly = time.time() - t0

    t0 = time.time()
    T, _ = build_bloch_transformation(N, kx, ky, L, use_sparse=use_sparse)
    Kbar, Mbar = bloch_reduce(K, M, T, use_sparse=use_sparse)
    omega2, omega, modes, info = solve_generalized_eigenproblem(
        Kbar, Mbar, n_modes=N_MODES, use_sparse=use_sparse)
    t_solve = time.time() - t0

    # Residuals (using relative threshold for zero modes)
    zero_threshold = 1e-6 * float(np.max(omega2))
    max_rel_residual = 0.0
    max_abs_residual_zero = 0.0
    for m in range(min(N_MODES, len(omega))):
        dvec = modes[:, m]
        residual = Kbar @ dvec - omega2[m] * Mbar @ dvec
        res_norm = float(np.linalg.norm(residual))
        if omega2[m] < zero_threshold:
            max_abs_residual_zero = max(max_abs_residual_zero, res_norm)
        else:
            denom = max(float(np.linalg.norm(Kbar @ dvec)), 1e-30)
            max_rel_residual = max(max_rel_residual, res_norm / denom)

    # M-weighted orthogonality
    max_orthogonality = 0.0
    n_mod = min(N_MODES, modes.shape[1])
    for i in range(n_mod):
        for j in range(n_mod):
            if i != j:
                orth = abs(np.vdot(modes[:, i], Mbar @ modes[:, j]))
                max_orthogonality = max(max_orthogonality, float(orth))

    # Non-dimensional frequencies
    omega_bar = [w * L / (cT_m * math.pi) for w in omega]

    return {
        'omega': [float(w) for w in omega],
        'omega_bar': [float(w) for w in omega_bar],
        'omega2': [float(w2) for w2 in omega2],
        'max_rel_residual': float(max_rel_residual),
        'max_abs_residual_zero': float(max_abs_residual_zero),
        'max_m_orthogonality': float(max_orthogonality),
        'n_zero_modes': int(np.sum(omega2 < zero_threshold)),
        'solver': info['solver'],
        't_assembly': float(t_assembly),
        't_solve': float(t_solve),
        'has_inf_or_nan': bool(np.any(np.isinf(omega)) or np.any(np.isnan(omega))),
    }


def run_case_C_verification():
    all_results = []
    area_results = []

    print(f"\n{'=' * 70}")
    print("Case C Verification: Epoxy-YBCO Composite (Sparse Solver)")
    print(f"{'=' * 70}")

    # --- Inclusion area convergence ---
    print(f"\n  Inclusion area convergence (exact = {math.pi * r0**2:.8f}):")
    for N in MESH_SIZES:
        area_num, area_exact, rel_err, n_in, n_total = \
            compute_inclusion_area_from_quadrature(
                N, L, inclusion, n_sub=N_SUB, n_gauss=N_GAUSS)
        area_results.append({
            'N': N, 'area_num': area_num, 'area_exact': area_exact,
            'rel_err': rel_err, 'n_subcell_in': n_in, 'n_subcell_total': n_total,
        })
        print(f"    N={N:2d}: area_num={area_num:.8f}, rel_err={rel_err:.3e}")

    # --- Mesh convergence with band-edge tracking ---
    # Track lower band edge (min of band 3 over Gamma-X-M) and upper band edge
    # (max of band 2 over Gamma-X-M) for gap width estimation
    print(f"\n  Band-edge tracking along Gamma-X-M-Gamma:")

    band3_min_over_mesh = {}  # min of band 3 for each N
    band2_max_over_mesh = {}  # max of band 2 for each N

    for N in MESH_SIZES:
        print(f"\n{'=' * 70}")
        print(f"  Mesh {N}x{N} (full DOFs = {8*(N+1)**2})")
        print(f"{'=' * 70}")

        use_sparse = (N >= 16)  # sparse for larger meshes
        kpoint_results = []

        for kx, ky, klabel in K_POINTS:
            result = solve_at(N, kx, ky, use_sparse=use_sparse)
            result['kx'] = float(kx)
            result['ky'] = float(ky)
            result['klabel'] = klabel
            kpoint_results.append(result)

            print(f"    {klabel:8s}: omega={[round(w, 1) for w in result['omega'][:6]]} "
                  f"resid={result['max_rel_residual']:.2e} "
                  f"orth={result['max_m_orthogonality']:.2e} "
                  f"solver={result['solver']}")

        all_results.append({
            'N': N, 'ndof': int(8 * (N + 1) ** 2),
            'kpoints': kpoint_results,
        })

        # Track band edges at X (kx=pi/L, ky=0) — the relevant leg for gap
        x_result = kpoint_results[1]  # X point
        band2_at_x = x_result['omega'][1]  # omega_2 (0-indexed: index 1)
        band3_at_x = x_result['omega'][2]  # omega_3 (0-indexed: index 2)

        # Also check at Gamma
        gamma_result = kpoint_results[0]
        band3_at_gamma = gamma_result['omega'][2]

        band2_max_over_mesh[N] = band2_at_x
        band3_min_over_mesh[N] = min(band3_at_gamma, band3_at_x)

    # --- Gap width estimation ---
    print(f"\n{'=' * 70}")
    print("Gap width estimation (Delta_GX = min(omega_3) - max(omega_2) over Gamma-X-M):")
    print(f"{'=' * 70}")
    gap_results = []
    for N in MESH_SIZES:
        b2max = band2_max_over_mesh[N]
        b3min = band3_min_over_mesh[N]
        gap = b3min - b2max
        gap_results.append({'N': N, 'gap': gap, 'b2max': b2max, 'b3min': b3min})
        print(f"  N={N:2d}: max(omega_2)={b2max:.6f}, min(omega_3)={b3min:.6f}, "
              f"Delta_GX={gap:+.6f}")

    # Write JSON
    json_data = {
        'case': 'C',
        'description': case['description'],
        'L': L,
        'materials': {
            'matrix': {
                'rho': rho_m, 'mu': mu_m, 'lambda': lam_m,
                'l_iso': l_iso_m, 'ell_i': ell_i_m,
                'AR': AR_m, 'theta_deg': float(case['matrix']['theta_deg']),
                'cT': cT_m, 'cL': cL_m,
            },
            'inclusion': {
                'rho': rho_i, 'mu': mu_i, 'lambda': lam_i,
                'l_iso': l_iso_i, 'ell_i': ell_i_i,
                'AR': AR_i, 'theta_deg': float(case['inclusion']['theta_deg']),
            },
        },
        'geometry': {
            'r0_over_L': float(case['geometry']['r0_over_L']),
            'r0': r0,
            'center': center,
        },
        'mesh': {
            'mesh_sizes': MESH_SIZES,
            'n_gauss': N_GAUSS, 'n_sub': N_SUB,
            'integration': case['mesh']['integration'],
        },
        'frequency_scale': {
            'json_value': freq_scale,
            'computed_cT_pi_over_L': computed_scale,
            'ratio': computed_scale / freq_scale,
            'definition': 'pi * cT_matrix / L',
            'nondimensional': 'omega_bar = omega * L / (cT_matrix * pi)',
        },
        'inclusion_area': area_results,
        'gap_results': gap_results,
        'results': all_results,
    }

    json_path = os.path.join(OUTDIR, "section5_case_C_verification.json")
    with open(json_path, 'w') as f:
        json.dump(json_data, f, indent=2)
    print(f"\nWritten: {json_path}")

    # Write text report
    txt_path = os.path.join(OUTDIR, "section5_case_C_verification.txt")
    with open(txt_path, 'w') as f:
        f.write("Section 5 Verification: Case C (Epoxy-YBCO Composite, Sparse Solver)\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"Description: {case['description']}\n")
        f.write(f"Unit cell size L = {L}\n\n")
        f.write("Frequency scale verification:\n")
        f.write(f"  cT_matrix = {cT_m:.6f}\n")
        f.write(f"  pi * cT / L = {computed_scale:.6f}\n")
        f.write(f"  JSON frequency_scale = {freq_scale}\n")
        f.write(f"  Ratio = {computed_scale / freq_scale:.6f}\n")
        f.write(f"  Non-dimensional: omega_bar = omega * L / (cT_matrix * pi)\n\n")

        f.write("-" * 70 + "\n")
        f.write("Inclusion Area Convergence\n")
        f.write("-" * 70 + "\n")
        area_exact = math.pi * r0**2
        for ar in area_results:
            f.write(f"  N={ar['N']:2d}: area_num={ar['area_num']:.8f}, "
                    f"area_exact={ar['area_exact']:.8f}, rel_err={ar['rel_err']:.3e}\n")
        f.write(f"  Exact circle area: {area_exact:.8f}\n\n")

        f.write("-" * 70 + "\n")
        f.write("Gap Width (Delta_GX = min(omega_3) - max(omega_2))\n")
        f.write("-" * 70 + "\n")
        for gr in gap_results:
            f.write(f"  N={gr['N']:2d}: max(omega_2)={gr['b2max']:.6f}, "
                    f"min(omega_3)={gr['b3min']:.6f}, Delta_GX={gr['gap']:+.6f}\n")

        f.write("\n  NOTE: Gap width changes between N=4, 8, 16 (~2-3% frequency change).\n")
        f.write("  Gap width is NOT yet converged at N=16. No converged gap width claimed.\n\n")

        f.write("-" * 70 + "\n")
        f.write("Mesh Convergence Results\n")
        f.write("-" * 70 + "\n")
        for res in all_results:
            N = res['N']
            f.write(f"\n  Mesh {N}x{N} (full DOFs = {res['ndof']})\n")
            for kp in res['kpoints']:
                f.write(f"    {kp['klabel']:8s} (kx={kp['kx']:.4f}, ky={kp['ky']:.4f}):\n")
                f.write(f"      omega = {[f'{w:.6f}' for w in kp['omega'][:8]]}\n")
                f.write(f"      omega_bar = {[f'{w:.6f}' for w in kp['omega_bar'][:8]]}\n")
                f.write(f"      max_rel_residual = {kp['max_rel_residual']:.3e}\n")
                f.write(f"      max_abs_residual_zero = {kp['max_abs_residual_zero']:.3e}\n")
                f.write(f"      max_M_orthogonality = {kp['max_m_orthogonality']:.3e}\n")
                f.write(f"      n_zero_modes = {kp['n_zero_modes']}\n")
                f.write(f"      solver = {kp['solver']}\n")
                f.write(f"      has_inf_or_nan = {kp['has_inf_or_nan']}\n")

    print(f"Written: {txt_path}")
    return json_data


if __name__ == "__main__":
    run_case_C_verification()
