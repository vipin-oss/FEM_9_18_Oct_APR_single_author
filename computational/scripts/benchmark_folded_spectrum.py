#!/usr/bin/env python3
"""
Stage 4, PART D — FEM benchmark against exact folded homogeneous spectrum (Case H).

Compares BFS FEM eigenvalues against the analytical folded spectrum from
approved Section 2:

    omega_alpha^2(k) = c_alpha^2 * |q|^2 * [1 + q^T L q / 10] / [1 + ell_i^2 |q|^2]

Test configurations:
  1. Isotropic reference (AR=1, theta=0)
  2. Anisotropic unrotated (AR=5, theta=0)
  3. Anisotropic rotated (AR=5, theta=30)
  4. Classical elasticity limit (l_iso=0 AND ell_i=0)
  5. Micro-inertia-only limit (l_iso=0, ell_i>0) — with finite accumulation frequency

Wave vectors: Gamma, X, M, and a generic interior point.
Compares first 8 frequency-ordered eigenvalues.
Mesh sizes: 4x4, 8x8, 12x12.

Calculates observed convergence orders from actual errors:
    p = log(E_h / E_hnew) / log(h / hnew)

Output: computational/outputs/benchmark_folded_spectrum_output.txt
        computational/outputs/benchmark_folded_spectrum_data.json
"""

import math
import sys
import os
import time
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, dispersion_path,
    exact_folded_spectrum, assemble_global, build_bloch_transformation,
    bloch_reduce, solve_generalized_eigenproblem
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

# Test configurations
# Config 4: classical limit (l_iso=0 AND ell_i=0) — pure classical elasticity
# Config 5: micro-inertia-only (l_iso=0, ell_i=0.20) — strain-gradient stiffness
#             with micro-inertia mass; has finite accumulation frequency
CONFIGS = [
    ("Isotropic (AR=1, th=0)",           1.0,  0.0,  l_iso, ell_i),
    ("Anisotropic unrotated (AR=5, th=0)", 5.0,  0.0,  l_iso, ell_i),
    ("Anisotropic rotated (AR=5, th=30)",  5.0, 30.0,  l_iso, ell_i),
    ("Classical elasticity (l_iso=0, ell_i=0)", 1.0, 0.0, 0.0, 0.0),
    ("Micro-inertia only (l_iso=0, ell_i=0.2)", 1.0, 0.0, 0.0, ell_i),
]

MESH_SIZES = [4, 8, 12]


def observed_convergence_order(errors, mesh_sizes):
    """
    Calculate observed convergence order from errors on successive meshes.

    p = log(E_h / E_hnew) / log(h / hnew)

    where h = L / N, so h / hnew = N_new / N.
    """
    orders = []
    for i in range(len(errors) - 1):
        e_old, e_new = errors[i], errors[i + 1]
        n_old, n_new = mesh_sizes[i], mesh_sizes[i + 1]
        if e_new > 0 and e_old > 0:
            p = math.log(e_old / e_new) / math.log(n_new / n_old)
            orders.append(p)
        else:
            orders.append(float('nan'))
    return orders


def run_benchmark(config_name, AR, theta, l_iso_val, ell_i_val):
    """Run benchmark for one configuration across mesh sizes."""
    C = isotropic_C_eng(lam, mu)
    L_tensor = rotated_length_tensor(l_iso_val, AR, theta)

    print(f"\n{'=' * 70}")
    print(f"Configuration: {config_name}")
    print(f"  AR={AR}, theta={theta} deg, l_iso={l_iso_val}, ell_i={ell_i_val}")
    print(f"  L_tensor = {L_tensor.tolist()}")
    print(f"{'=' * 70}")

    results = []

    for N in MESH_SIZES:
        print(f"\n  Mesh {N}x{N} (full DOFs = {8*(N+1)**2}, reduced = {8*N**2})")

        # Assemble once
        t0 = time.time()
        K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i_val, n_gauss=N_GAUSS)
        t_assembly = time.time() - t0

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
            }
            results.append(result)

            print(f"    {klabel:8s}: max_abs_err={max_abs_err:.3e}, "
                  f"max_rel_err={max_rel_err:.3e}, "
                  f"t_solve={t_solve:.2f}s, solver={solver_info.get('solver', '?')}")

    return results


def check_convergence(results_by_config):
    """Check that errors decrease with mesh refinement and compute convergence orders."""
    print(f"\n{'=' * 70}")
    print("CONVERGENCE CHECK (error reduction under mesh refinement)")
    print(f"{'=' * 70}")

    all_converge = True
    convergence_data = {}

    for config_name, results in results_by_config.items():
        print(f"\n  {config_name}:")
        config_conv = {}
        for klabel in ["Gamma", "X", "M", "Generic"]:
            errors_4 = [r['max_abs_err'] for r in results
                        if r['klabel'] == klabel and r['N'] == 4]
            errors_8 = [r['max_abs_err'] for r in results
                        if r['klabel'] == klabel and r['N'] == 8]
            errors_12 = [r['max_abs_err'] for r in results
                         if r['klabel'] == klabel and r['N'] == 12]
            if errors_4 and errors_8 and errors_12:
                e4, e8, e12 = errors_4[0], errors_8[0], errors_12[0]
                ratio_4_8 = e4 / e8 if e8 > 0 else float('inf')
                ratio_8_12 = e8 / e12 if e12 > 0 else float('inf')
                orders = observed_convergence_order([e4, e8, e12], [4, 8, 12])
                converged = e8 < e4 and e12 < e8
                if not converged:
                    all_converge = False
                print(f"    {klabel:8s}: N=4: {e4:.3e}, N=8: {e8:.3e}, "
                      f"N=12: {e12:.3e}, ratios 4/8={ratio_4_8:.1f}, 8/12={ratio_8_12:.1f}, "
                      f"orders={orders}, {'converges' if converged else 'NOT converging'}")
                config_conv[klabel] = {
                    'e4': float(e4), 'e8': float(e8), 'e12': float(e12),
                    'ratio_4_8': float(ratio_4_8), 'ratio_8_12': float(ratio_8_12),
                    'orders': [float(o) if not math.isnan(o) else None for o in orders],
                    'converged': bool(converged),
                }
        convergence_data[config_name] = config_conv

    return all_converge, convergence_data


def main():
    all_results = {}
    all_converge = True

    for config_name, AR, theta, l_iso_val, ell_i_val in CONFIGS:
        results = run_benchmark(config_name, AR, theta, l_iso_val, ell_i_val)
        all_results[config_name] = results

    all_converge, convergence_data = check_convergence(all_results)

    # Write text output file
    outpath = os.path.join(OUTDIR, "benchmark_folded_spectrum_output.txt")
    with open(outpath, "w") as f:
        f.write("Stage 4 PART D — FEM Benchmark Against Exact Folded Spectrum\n")
        f.write("=" * 70 + "\n\n")
        f.write("Case H parameters: L=1.0, lambda=mu=1.0, rho=1.0\n")
        f.write(f"  l_iso={l_iso}, ell_i={ell_i}, cT={cT:.6f}, cL={cL:.6f}\n")
        f.write(f"  Modes compared: {N_MODES}, Gauss points: {N_GAUSS}x{N_GAUSS}\n")
        f.write(f"  Mesh sizes: {MESH_SIZES}\n\n")

        for config_name, results in all_results.items():
            f.write(f"\n{'-' * 70}\n")
            f.write(f"Configuration: {config_name}\n")
            for r in results:
                f.write(f"\n  Mesh {r['N']}x{r['N']}, k={r['klabel']} "
                        f"(kx={r['kx']:.4f}, ky={r['ky']:.4f})\n")
                f.write(f"    FEM frequencies:   {[f'{w:.6f}' for w in r['omega_fem']]}\n")
                f.write(f"    Exact frequencies: {[f'{w:.6f}' for w in r['omega_exact']]}\n")
                f.write(f"    Abs errors:        {[f'{e:.3e}' for e in r['abs_errors']]}\n")
                f.write(f"    Rel errors:        {[f'{e:.3e}' for e in r['rel_errors']]}\n")
                f.write(f"    Max abs err: {r['max_abs_err']:.3e}, "
                        f"Max rel err: {r['max_rel_err']:.3e}\n")
                f.write(f"    Solver: {r['solver']}\n")

        f.write(f"\n{'=' * 70}\n")
        f.write(f"Convergence under mesh refinement: {'YES' if all_converge else 'NO'}\n")
        f.write(f"{'=' * 70}\n")

        # Convergence orders
        f.write(f"\nObserved convergence orders p = log(E_h/E_hnew)/log(h/hnew):\n")
        for config_name, conv in convergence_data.items():
            f.write(f"\n  {config_name}:\n")
            for klabel, data in conv.items():
                f.write(f"    {klabel}: orders = {data['orders']}, converged = {data['converged']}\n")

    # Write JSON data file
    datapath = os.path.join(OUTDIR, "benchmark_folded_spectrum_data.json")
    json_data = {
        'case': 'H',
        'parameters': {
            'L': L, 'lambda': lam, 'mu': mu, 'rho': rho,
            'l_iso': l_iso, 'ell_i': ell_i,
            'cT': cT, 'cL': cL,
        },
        'configs': [],
        'convergence': convergence_data,
        'overall_converge': bool(all_converge),
    }
    for config_name, AR, theta, l_iso_val, ell_i_val in CONFIGS:
        cfg = {
            'name': config_name,
            'AR': AR, 'theta': theta, 'l_iso': l_iso_val, 'ell_i': ell_i_val,
            'results': all_results[config_name],
        }
        json_data['configs'].append(cfg)

    with open(datapath, "w") as f:
        json.dump(json_data, f, indent=2)

    print(f"\nOutput written to {outpath}")
    print(f"Data written to {datapath}")
    print(f"\nOverall convergence: {'YES' if all_converge else 'NO'}")

    if not all_converge:
        print("\nWARNING: Not all configurations show error reduction under mesh refinement.")
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()