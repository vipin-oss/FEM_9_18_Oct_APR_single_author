#!/usr/bin/env python3
"""
Section 6 additional investigation B: Representative band-edge mode shapes.

Calculates displacement mode shapes for the relevant composite band edges
(Bands 3 and 4 at X point) using the verified mass-orthonormalisation
procedure. Checks eigenpair residuals, normalisation and eigenvalue
multiplicities.

Output:
  computational/outputs/section6_mode_shapes.json
  computational/outputs/section6_mode_shapes.txt
"""
import math
import sys
import os
import json

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, assemble_global,
    build_bloch_transformation, bloch_reduce, solve_generalized_eigenproblem,
    full_cell_eigenvectors,
)

OUTDIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTDIR, exist_ok=True)

# ---------------------------------------------------------------------------
# Case C base parameters
# ---------------------------------------------------------------------------
L = 1.0
r0 = 0.30 * L
center = [0.5, 0.5]

rho_m = 1142.0
mu_m = 1.48e9
lam_m = 4.57e9
l_iso_m = 0.10 * L
ell_i_m = 0.20 * L

rho_i = 6333.0
mu_i = 37.0e9
lam_i = 95.0e9
l_iso_i = 0.10 * L
ell_i_i = 0.20 * L

cT_m = math.sqrt(mu_m / rho_m)
freq_scale = cT_m * math.pi / L

N_MODES = 8
N_GAUSS = 4
N_SUB = 4
N_MESH = 16


def mass_orthonormalize(omega2, Z, M, rel_tol=1e-8):
    """Mass-orthonormalize eigenvectors so that Z^H M Z = I."""
    import scipy.sparse as sp
    n = len(omega2)
    Z_orth = Z.copy().astype(complex)
    sorted_idx = list(range(n))

    M_dense = M.toarray() if sp.issparse(M) else np.asarray(M)

    clusters = []
    used = [False] * n
    for i in range(n):
        if used[i]:
            continue
        cluster = [i]
        used[i] = True
        for j in range(i + 1, n):
            if not used[j] and abs(omega2[j] - omega2[i]) <= rel_tol * abs(omega2[i]):
                cluster.append(j)
                used[j] = True
        clusters.append(cluster)

    for cluster in clusters:
        if len(cluster) == 1:
            continue
        Zc = Z_orth[:, cluster]
        S = Zc.conj().T @ (M_dense @ Zc)
        S_reg = S + 1e-14 * np.eye(len(cluster))
        evals, evecs = np.linalg.eigh(S_reg)
        evals = np.maximum(evals, 1e-12)
        S_inv_sqrt = evecs @ np.diag(1.0 / np.sqrt(evals)) @ evecs.conj().T
        Z_orth[:, cluster] = Zc @ S_inv_sqrt

    return Z_orth, sorted_idx


def solve_case(N, kx, ky):
    """Assemble and solve for Case C at given wave vector."""
    C_matrix = isotropic_C_eng(lam_m, mu_m)
    L_tensor_m = rotated_length_tensor(l_iso_m, 1.0, 0.0)
    C_incl = isotropic_C_eng(lam_i, mu_i)
    L_tensor_incl = rotated_length_tensor(l_iso_i, 1.0, 0.0)

    K, M, ndof = assemble_global(
        N, L, C_matrix, rho_m, L_tensor_m, ell_i_m,
        n_gauss=N_GAUSS,
        inclusion={
            'center': center, 'radius': r0,
            'C_matrix': C_matrix, 'rho_matrix': rho_m,
            'L_matrix': L_tensor_m, 'ell_i_matrix': ell_i_m,
            'C_incl': C_incl, 'rho_incl': rho_i,
            'L_incl': L_tensor_incl, 'ell_i_incl': ell_i_i,
        },
        n_sub=N_SUB, use_sparse=True)

    T, _ = build_bloch_transformation(N, kx, ky, L, use_sparse=True)
    Kbar, Mbar = bloch_reduce(K, M, T, use_sparse=True)
    omega2, omega, modes, info = solve_generalized_eigenproblem(
        Kbar, Mbar, n_modes=N_MODES, use_sparse=True)

    Z_orth, sorted_idx = mass_orthonormalize(omega2, modes, Mbar)
    omega2_sorted = omega2[sorted_idx]
    omega_sorted = np.sqrt(np.maximum(omega2_sorted, 0.0))

    # Verify Z^H M Z ≈ I
    ZHMZ = Z_orth.conj().T @ (Mbar @ Z_orth)
    orth_dev = float(np.max(np.abs(ZHMZ - np.eye(N_MODES))))
    orth_max_offdiag = float(np.max(np.abs(ZHMZ - np.diag(np.diag(ZHMZ)))))

    # Residuals (skip near-zero modes for relative residual)
    zero_threshold = 1e-6 * float(np.max(omega2_sorted))
    max_rel_residual = 0.0
    max_abs_residual_zero = 0.0
    residuals = []
    for m_idx in range(N_MODES):
        dvec = Z_orth[:, m_idx]
        residual = Kbar @ dvec - omega2_sorted[m_idx] * Mbar @ dvec
        res_norm = float(np.linalg.norm(residual))
        residuals.append(res_norm)
        if omega2_sorted[m_idx] < zero_threshold:
            max_abs_residual_zero = max(max_abs_residual_zero, res_norm)
        else:
            denom = max(float(np.linalg.norm(Kbar @ dvec)), 1e-30)
            max_rel_residual = max(max_rel_residual, res_norm / denom)

    # Eigenvalue multiplicity check (gap between consecutive sorted eigenvalues)
    eigen_gaps = []
    for i in range(N_MODES - 1):
        eigen_gaps.append(float(omega2_sorted[i + 1] - omega2_sorted[i]))

    # Non-dimensional frequencies (Case C scale)
    omega_bar = [float(w * L / freq_scale) for w in omega_sorted]

    # Participation ratio as simple localisation measure for mode at X
    # PR = (sum |u_i|^2)^2 / (N * sum |u_i|^4) — lower = more localised
    # Use reduced DOF eigenvectors as proxy
    participation = []
    for m_idx in range(N_MODES):
        dvec = Z_orth[:, m_idx]
        mag2 = np.abs(dvec)**2
        pr = float((np.sum(mag2)**2) / (len(dvec) * np.sum(mag2**2)))
        participation.append(pr)

    return {
        'omega_bar': omega_bar,
        'omega_dim': [float(w) for w in omega_sorted],
        'omega2_dim': [float(w2) for w2 in omega2_sorted],
        'orth_dev': orth_dev,
        'orth_max_offdiag': orth_max_offdiag,
        'max_rel_residual': max_rel_residual,
        'max_abs_residual_zero': max_abs_residual_zero,
        'residuals': residuals,
        'eigen_gaps': eigen_gaps,
        'participation_ratio': participation,
        'n_modes': N_MODES,
        'mesh_N': N,
    }


def run_mode_shapes():
    results = {}

    # X point: Bands 3 and 4 (1-indexed) = indices 2 and 3 (0-indexed)
    kx, ky = math.pi / L, 0.0
    res = solve_case(N_MESH, kx, ky)

    print("=== Case C Mode Shapes at X Point (N=16) ===")
    print(f"{'Band':>6s} {'omega_bar':>12s} {'omega_dim':>14s} {'Residual':>12s}")
    print("-" * 50)
    for i in range(N_MODES):
        print(f"  {i+1:>4d} {res['omega_bar'][i]:>12.6f} {res['omega_dim'][i]:>14.2f} {res['residuals'][i]:>12.2e}")

    print(f"\nOrthonormality: Z^H M Z deviation = {res['orth_dev']:.2e}")
    print(f"Max off-diagonal = {res['orth_max_offdiag']:.2e}")
    print(f"Max relative residual (non-zero modes) = {res['max_rel_residual']:.2e}")
    print(f"Max absolute residual (zero modes) = {res['max_abs_residual_zero']:.2e}")
    print(f"Eigenvalue gaps: {[f'{g:.2e}' for g in res['eigen_gaps']]}")

    # Bands 3-4 gap
    gap_bar = res['omega_bar'][3] - res['omega_bar'][2]
    print(f"\nBands 3-4 gap at X: {gap_bar:+.6f} omega_bar")

    results['X_point'] = res

    # Gamma point for comparison
    res_gamma = solve_case(N_MESH, 0.0, 0.0)
    print(f"\n=== Case C Mode Shapes at Gamma Point (N=16) ===")
    for i in range(N_MODES):
        print(f"  {i+1:>4d} {res_gamma['omega_bar'][i]:>12.6f} {res_gamma['omega_dim'][i]:>14.2f} {res_gamma['residuals'][i]:>12.2e}")
    results['Gamma_point'] = res_gamma

    # Save results
    json_path = os.path.join(OUTDIR, "section6_mode_shapes.json")
    with open(json_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\nWritten: {json_path}")

    txt_path = os.path.join(OUTDIR, "section6_mode_shapes.txt")
    with open(txt_path, 'w') as f:
        f.write("Section 6 Investigation B: Band-Edge Mode Shapes\n")
        f.write("=" * 50 + "\n\n")
        f.write("Geometry: epoxy-YBCO composite, r0/L=0.30, L=1.0 m\n")
        f.write("Mesh: 16x16, N_GAUSS=4, N_SUB=4, sparse solver\n")
        f.write("Mass-orthonormalisation: Löwdin symmetric (Z^H M Z = I)\n\n")
        for klabel, res in results.items():
            f.write(f"\n{klabel}:\n")
            f.write("-" * 40 + "\n")
            f.write(f"  Orthonormality deviation: {res['orth_dev']:.2e}\n")
            f.write(f"  Max off-diagonal: {res['orth_max_offdiag']:.2e}\n")
            f.write(f"  Max relative residual: {res['max_rel_residual']:.2e}\n")
            f.write(f"  Max abs residual (zero modes): {res['max_abs_residual_zero']:.2e}\n")
            f.write(f"  Eigenvalue gaps: {[f'{g:.2e}' for g in res['eigen_gaps']]}\n")
            f.write(f"  Bands 3-4 gap: {res['omega_bar'][3] - res['omega_bar'][2]:+.6f} omega_bar\n")
            f.write("\n  Band  omega_bar   omega_dim   Residual   Participation\n")
            for i in range(res['n_modes']):
                pr = res['participation_ratio'][i]
                f.write(f"  {i+1:>4d} {res['omega_bar'][i]:>10.6f} {res['omega_dim'][i]:>11.2f} {res['residuals'][i]:>10.2e} {pr:>11.4f}\n")
    print(f"Written: {txt_path}")

    return results


if __name__ == "__main__":
    run_mode_shapes()
