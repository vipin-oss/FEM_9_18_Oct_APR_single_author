#!/usr/bin/env python3
"""
Section 6 Investigation B figure: Representative band-edge mode shapes.

Computes displacement mode shapes for Case C Bands 3 and 4 at the X point
using the verified mass-orthonormalised sparse solver (N=16).

Plots nodal displacement magnitude (not derivative DOFs) on a grid.

Output:
  figures/fig15_caseC_mode_shapes.pdf
  computational/outputs/section6_mode_shapes_figure.json
"""
import math
import sys
import os
import json

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, assemble_global,
    build_bloch_transformation, bloch_reduce, solve_generalized_eigenproblem,
    full_cell_eigenvectors,
)

OUTDIR_FIGS = os.path.join(os.path.dirname(__file__), "..", "figures")
OUTDIR_DATA = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTDIR_FIGS, exist_ok=True)
os.makedirs(OUTDIR_DATA, exist_ok=True)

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


def solve_case_c(N, kx, ky):
    """Assemble and solve Case C at given wave vector."""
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

    # Residuals
    zero_threshold = 1e-6 * float(np.max(omega2_sorted))
    max_rel_residual = 0.0
    for m_idx in range(N_MODES):
        dvec = Z_orth[:, m_idx]
        residual = Kbar @ dvec - omega2_sorted[m_idx] * Mbar @ dvec
        res_norm = float(np.linalg.norm(residual))
        if omega2_sorted[m_idx] >= zero_threshold:
            denom = max(float(np.linalg.norm(Kbar @ dvec)), 1e-30)
            max_rel_residual = max(max_rel_residual, res_norm / denom)

    # Full-cell eigenvectors
    modes_full = full_cell_eigenvectors(Z_orth, T)

    # Non-dimensional frequencies (Case C scale)
    omega_bar = [float(w * L / freq_scale) for w in omega_sorted]

    return {
        'omega_bar': omega_bar,
        'omega_dim': [float(w) for w in omega_sorted],
        'omega2_dim': [float(w2) for w2 in omega2_sorted],
        'orth_dev': orth_dev,
        'max_rel_residual': max_rel_residual,
        'modes_full': modes_full,
        'ndof': ndof,
    }


def extract_displacement(modes_full, N, band_idx):
    """
    Extract nodal displacement components (u1, u2) for a given band.
    
    DOF layout per node: comp 0..7 = (u1, du1/dx, du1/dy, d2u1/dxdy,
                                        u2, du2/dx, du2/dy, d2u2/dxdy)
    We extract comp 0 (u1) and comp 4 (u2) at each node.
    """
    n_nodes = (N + 1) ** 2
    u1 = np.zeros(n_nodes)
    u2 = np.zeros(n_nodes)
    
    for node_i in range(N + 1):
        for node_j in range(N + 1):
            n = node_i * (N + 1) + node_j
            dof_u1 = 8 * n + 0      # u1 displacement
            dof_u2 = 8 * n + 4      # u2 displacement
            u1[n] = modes_full[dof_u1, band_idx].real
            u2[n] = modes_full[dof_u2, band_idx].real
    
    return u1, u2


def make_mode_shapes_figure():
    """Generate mode shape figure for Case C Bands 3 and 4 at X point."""
    kx, ky = math.pi / L, 0.0  # X point
    
    res = solve_case_c(N_MESH, kx, ky)
    
    print(f"Case C mode shapes at X point (N={N_MESH}):")
    print(f"  Z^H M Z deviation: {res['orth_dev']:.2e}")
    print(f"  Max relative residual: {res['max_rel_residual']:.2e}")
    print(f"  Bands 3-4 gap: {res['omega_bar'][3] - res['omega_bar'][2]:+.6f} omega_bar")
    
    # Verify bands 3-4 are not degenerate (distinct eigenvalues)
    gap_b34 = res['omega2_dim'][3] - res['omega2_dim'][2]
    print(f"  Band 3 omega^2: {res['omega2_dim'][2]:.4e}")
    print(f"  Band 4 omega^2: {res['omega2_dim'][3]:.4e}")
    print(f"  Gap in omega^2: {gap_b34:.4e}")
    
    # Extract displacements for Bands 3 and 4 (0-indexed: bands 2 and 3)
    N = N_MESH
    coords = np.linspace(0, L, N + 1)
    X, Y = np.meshgrid(coords, coords)
    
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    
    for ax, band_idx, band_label in [(axes[0], 2, "Band 3"), (axes[1], 3, "Band 4")]:
        u1, u2 = extract_displacement(res['modes_full'], N, band_idx)
        U = u1.reshape(N + 1, N + 1)
        V = u2.reshape(N + 1, N + 1)
        mag = np.sqrt(U**2 + V**2)
        
        # Normalize by max for consistent visual comparison
        mag_norm = mag / mag.max()
        
        # Plot displacement magnitude as contour
        cf = ax.contourf(X, Y, mag_norm, levels=20, cmap='viridis')
        ax.quiver(X[::2, ::2], Y[::2, ::2],
                  U[::2, ::2], V[::2, ::2],
                  scale=30, color='white', alpha=0.7, width=0.003)
        ax.set_xlabel('$x/L$', fontsize=9)
        ax.set_ylabel('$y/L$', fontsize=9)
        ax.set_title(f'{band_label}: $\\omega$ = {res["omega_bar"][band_idx]:.4f} $\\bar\\omega$',
                     fontsize=9)
        ax.set_aspect('equal')
        plt.colorbar(cf, ax=ax, label='$|\\mathbf{u}|/\\max|\\mathbf{u}|$', fraction=0.046, pad=0.04)
    
    fig.suptitle(f'Case C displacement mode shapes at X point (N={N}, mass-orthonormalised)',
                 fontsize=10)
    plt.tight_layout()
    
    fig_path = os.path.join(OUTDIR_FIGS, "fig15_caseC_mode_shapes.pdf")
    plt.savefig(fig_path)
    plt.close()
    print(f"Written: {fig_path}")
    
    # Save data (modes_full too large for JSON)
    data = {
        'X_point': {
            'kx': kx, 'ky': ky,
            'omega_bar': res['omega_bar'],
            'omega_dim': res['omega_dim'],
            'omega2_dim': res['omega2_dim'],
            'orth_dev': res['orth_dev'],
            'max_rel_residual': res['max_rel_residual'],
            'bands_3_4_gap_bar': res['omega_bar'][3] - res['omega_bar'][2],
        }
    }
    json_path = os.path.join(OUTDIR_DATA, "section6_mode_shapes_figure.json")
    with open(json_path, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"Written: {json_path}")
    
    return res


if __name__ == "__main__":
    make_mode_shapes_figure()
