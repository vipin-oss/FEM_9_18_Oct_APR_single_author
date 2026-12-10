#!/usr/bin/env python3
"""
Section 5 verification: Case H (homogeneous) analytical-FEM verification.

Verifies the reconstructed BFS FEM solver against the exact folded homogeneous
spectrum from Section 2 at multiple mesh sizes and wave vectors.

Output:
  computational/outputs/section5_case_H_verification.json
  computational/outputs/section5_case_H_verification.txt
"""
import math
import sys
import os
import json
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, dispersion_path,
    exact_folded_spectrum, assemble_global, build_bloch_transformation,
    bloch_reduce, solve_generalized_eigenproblem,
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
cT = math.sqrt(mu / rho)          # 1.0
cL = math.sqrt((lam + 2 * mu) / rho)  # sqrt(3)

N_MODES = 8
N_GAUSS = 4

# Wave vectors: Gamma, X, M, generic interior
K_POINTS = [
    (0.0, 0.0, "Gamma"),
    (math.pi / L, 0.0, "X"),
    (math.pi / L, math.pi / L, "M"),
    (0.37 * math.pi / L, 0.21 * math.pi / L, "Generic"),
]

# Mesh sizes: include 16 and 32 for convergence study
MESH_SIZES = [4, 8, 12, 16]

# Test configurations
CONFIGS = [
    ("Isotropic (AR=1, th=0)",           1.0,  0.0,  l_iso, ell_i),
    ("Anisotropic unrotated (AR=5, th=0)", 5.0,  0.0,  l_iso, ell_i),
    ("Anisotropic rotated (AR=5, th=30)",  5.0, 30.0,  l_iso, ell_i),
    ("Classical elasticity (l_iso=0, ell_i=0)", 1.0, 0.0, 0.0, 0.0),
    ("Micro-inertia only (l_iso=0, ell_i=0.2)", 1.0, 0.0, 0.0, ell_i),
]


def run_case_H_verification():
    all_results = {}
    convergence_summary = {}

    for config_name, AR, theta, l_iso_val, ell_i_val in CONFIGS:
        C = isotropic_C_eng(lam, mu)
        L_tensor = rotated_length_tensor(l_iso_val, AR, theta)

        print(f"\n{'=' * 70}")
        print(f"Configuration: {config_name}")
        print(f"  AR={AR}, theta={theta} deg, l_iso={l_iso_val}, ell_i={ell_i_val}")
        print(f"{'=' * 70}")

        config_results = []

        for N in MESH_SIZES:
            print(f"\n  Mesh {N}x{N} (full DOFs = {8*(N+1)**2}, reduced = {8*N**2})")

            t0 = time.time()
            K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i_val, n_gauss=N_GAUSS)
            t_assembly = time.time() - t0

            kpoint_results = []
            for kx, ky, klabel in K_POINTS:
                t0 = time.time()
                T, _ = build_bloch_transformation(N, kx, ky, L)
                Kbar, Mbar = bloch_reduce(K, M, T)
                omega2_fem, omega_fem, _, solver_info = solve_generalized_eigenproblem(
                    Kbar, Mbar, n_modes=N_MODES)
                t_solve = time.time() - t0

                # Exact reference
                exact = exact_folded_spectrum(kx, ky, L, cT, cL, L_tensor, ell_i_val, nmax=6)
                exact_omega = [w for w, _ in exact[:N_MODES]]

                # Compare
                abs_errors = []
                rel_errors = []
                for m in range(N_MODES):
                    w_fem = omega_fem[m]
                    w_ex = exact_omega[m]
                    abs_err = abs(w_fem - w_ex)
                    abs_errors.append(abs_err)
                    if w_ex > 1e-10:
                        rel_errors.append(abs_err / w_ex)
                    else:
                        rel_errors.append(0.0 if abs_err < 1e-10 else float('inf'))

                max_abs_err = max(abs_errors)
                max_rel_err = max(rel_errors) if rel_errors else 0.0

                # Zero-mode check at Gamma
                n_zero = sum(1 for w2 in omega2_fem if w2 < 1e-8 * max(omega2_fem))

                result = {
                    'N': N, 'klabel': klabel, 'kx': float(kx), 'ky': float(ky),
                    'omega_fem': [float(w) for w in omega_fem],
                    'omega_exact': [float(w) for w in exact_omega],
                    'abs_errors': [float(e) for e in abs_errors],
                    'rel_errors': [float(e) for e in rel_errors],
                    'max_abs_err': float(max_abs_err),
                    'max_rel_err': float(max_rel_err),
                    't_assembly': float(t_assembly),
                    't_solve': float(t_solve),
                    'solver': solver_info.get('solver', 'unknown'),
                    'n_zero_modes': int(n_zero),
                }
                kpoint_results.append(result)

                print(f"    {klabel:8s}: max_abs_err={max_abs_err:.3e}, "
                      f"max_rel_err={max_rel_err:.3e}, "
                      f"t_solve={t_solve:.2f}s, solver={solver_info.get('solver', '?')}")

            config_results.append({
                'N': N,
                'kpoints': kpoint_results,
                't_assembly': float(t_assembly),
            })

        all_results[config_name] = config_results

    # Compute convergence orders
    print(f"\n{'=' * 70}")
    print("CONVERGENCE ORDERS (p = log(E_h/E_hnew)/log(h/hnew))")
    print(f"{'=' * 70}")

    for config_name, config_results in all_results.items():
        print(f"\n  {config_name}:")
        conv = {}
        for klabel in ["Gamma", "X", "M", "Generic"]:
            errors = {}
            for cr in config_results:
                for kp in cr['kpoints']:
                    if kp['klabel'] == klabel:
                        errors[cr['N']] = kp['max_abs_err']
            ns = sorted(errors.keys())
            if len(ns) >= 2:
                orders = []
                for i in range(len(ns) - 1):
                    n_old, n_new = ns[i], ns[i + 1]
                    e_old, e_new = errors[n_old], errors[n_new]
                    if e_new > 0 and e_old > 0:
                        p = math.log(e_old / e_new) / math.log(n_new / n_old)
                        orders.append(p)
                    else:
                        orders.append(float('nan'))
                converged = all(errors[ns[i]] > errors[ns[i + 1]] for i in range(len(ns) - 1))
                print(f"    {klabel:8s}: N={ns}: {[f'{errors[n]:.3e}' for n in ns]}, "
                      f"orders={[f'{o:.2f}' if not math.isnan(o) else 'nan' for o in orders]}, "
                      f"{'converges' if converged else 'NOT converging'}")
                conv[klabel] = {
                    'errors': {str(n): float(e) for n, e in errors.items()},
                    'orders': [float(o) if not math.isnan(o) else None for o in orders],
                    'converged': bool(converged),
                }
        convergence_summary[config_name] = conv

    # Write JSON
    json_data = {
        'case': 'H',
        'parameters': {
            'L': L, 'lambda': lam, 'mu': mu, 'rho': rho,
            'l_iso': l_iso, 'ell_i': ell_i,
            'cT': cT, 'cL': cL,
        },
        'mesh_sizes': MESH_SIZES,
        'n_modes': N_MODES,
        'n_gauss': N_GAUSS,
        'configs': [],
        'convergence': convergence_summary,
    }
    for config_name, AR, theta, l_iso_val, ell_i_val in CONFIGS:
        cfg = {
            'name': config_name,
            'AR': AR, 'theta': theta, 'l_iso': l_iso_val, 'ell_i': ell_i_val,
            'results': all_results[config_name],
        }
        json_data['configs'].append(cfg)

    json_path = os.path.join(OUTDIR, "section5_case_H_verification.json")
    with open(json_path, 'w') as f:
        json.dump(json_data, f, indent=2)
    print(f"\nWritten: {json_path}")

    # Write text report
    txt_path = os.path.join(OUTDIR, "section5_case_H_verification.txt")
    with open(txt_path, 'w') as f:
        f.write("Section 5 Verification: Case H (Homogeneous) Analytical-FEM\n")
        f.write("=" * 70 + "\n\n")
        f.write(f"Case H parameters: L={L}, lambda={lam}, mu={mu}, rho={rho}\n")
        f.write(f"  l_iso={l_iso}, ell_i={ell_i}, cT={cT:.6f}, cL={cL:.6f}\n")
        f.write(f"  Modes compared: {N_MODES}, Gauss points: {N_GAUSS}x{N_GAUSS}\n")
        f.write(f"  Mesh sizes: {MESH_SIZES}\n\n")

        for config_name, config_results in all_results.items():
            f.write(f"\n{'-' * 70}\n")
            f.write(f"Configuration: {config_name}\n")
            for cr in config_results:
                N = cr['N']
                f.write(f"\n  Mesh {N}x{N} (full DOFs = {8*(N+1)**2}, reduced = {8*N**2})\n")
                for kp in cr['kpoints']:
                    f.write(f"    {kp['klabel']:8s} (kx={kp['kx']:.4f}, ky={kp['ky']:.4f}):\n")
                    f.write(f"      FEM:     {[f'{w:.6f}' for w in kp['omega_fem']]}\n")
                    f.write(f"      Exact:   {[f'{w:.6f}' for w in kp['omega_exact']]}\n")
                    f.write(f"      Abs err: {[f'{e:.3e}' for e in kp['abs_errors']]}\n")
                    f.write(f"      Max abs err: {kp['max_abs_err']:.3e}, "
                            f"Max rel err: {kp['max_rel_err']:.3e}\n")
                    f.write(f"      n_zero_modes: {kp['n_zero_modes']}\n")

        f.write(f"\n{'=' * 70}\n")
        f.write("CONVERGENCE ORDERS\n")
        f.write(f"{'=' * 70}\n")
        for config_name, conv in convergence_summary.items():
            f.write(f"\n  {config_name}:\n")
            for klabel, data in conv.items():
                f.write(f"    {klabel}: orders = {data['orders']}, converged = {data['converged']}\n")

    print(f"Written: {txt_path}")
    return json_data


if __name__ == "__main__":
    run_case_H_verification()
