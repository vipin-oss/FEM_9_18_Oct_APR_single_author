#!/usr/bin/env python3
"""
Section 6 Investigation B figure: Representative band-edge mode shapes.

Computes displacement mode shapes for Case C Bands 3 and 4 at the X point
using the verified mass-orthonormalised sparse solver (N=16).

The displacement field is reconstructed by bicubic BFS interpolation using
all 32 element coefficients (displacement, first-derivative and mixed-derivative
DOFs) with correct derivative scaling and node ordering.  A deterministic
complex phase convention is applied: each eigenvector is rotated so that its
component of largest magnitude is real and positive.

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
from matplotlib.patches import Circle

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, assemble_global,
    build_bloch_transformation, bloch_reduce, solve_generalized_eigenproblem,
    full_cell_eigenvectors, bfs_shape_functions, global_dof_number,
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
N_EVAL = 12  # evaluation points per element direction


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


def fix_phase(modes_full, band_idx):
    """Fix complex phase: rotate so component of largest magnitude is real+."""
    col = modes_full[:, band_idx]
    max_idx = int(np.argmax(np.abs(col)))
    phase = np.exp(-1j * np.angle(col[max_idx]))
    return modes_full * phase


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

    # Verify Z^H M Z ≈ I (for the full modal set)
    ZHMZ = Z_orth.conj().T @ (Mbar @ Z_orth)
    orth_dev = float(np.max(np.abs(ZHMZ - np.eye(N_MODES))))

    # Max off-diagonal of Z^H M Z (excluding diagonal)
    ZHMZ_off = ZHMZ.copy()
    np.fill_diagonal(ZHMZ_off, 0.0)
    orth_offdev = float(np.max(np.abs(ZHMZ_off)))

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
        'orth_offdev': orth_offdev,
        'max_rel_residual': max_rel_residual,
        'modes_full': modes_full,
        'ndof': ndof,
    }


def extract_displacement_bicubic(modes_full, N, band_idx, n_eval=12):
    """
    Reconstruct the displacement field by bicubic BFS interpolation.

    For each element, uses all 32 element coefficients (4 nodes x 8 DOFs)
    with correct derivative scaling and node ordering.  Returns u1, u2 on
    an (n_eval*n, n_eval*n) grid over the cell.

    Parameters:
        modes_full : (ndof, n_modes) complex eigenvectors in full-cell DOFs
        N          : mesh size (elements per direction)
        band_idx   : column index of the eigenvector to use
        n_eval     : evaluation points per element direction

    Returns:
        X, Y : (n_eval*n, n_eval*n) coordinate grids
        U1, U2 : (n_eval*n, n_eval*n) complex displacement components
    """
    h = L / N
    ax = ay = h / 2.0

    # Evaluation points: Gauss-Lobatto-like within each element
    # Use Chebyshev points mapped to [-1, 1] for good interpolation
    xi_eval = np.cos(np.pi * np.arange(n_eval) / (n_eval - 1))  # [-1, 1]
    eta_eval = xi_eval.copy()

    n_total = n_eval * N
    X = np.zeros((n_total, n_total))
    Y = np.zeros((n_total, n_total))
    U1 = np.zeros((n_total, n_total), dtype=complex)
    U2 = np.zeros((n_total, n_total), dtype=complex)

    for ei in range(N):
        for ej in range(N):
            x0 = ei * h
            y0 = ej * h
            x_c = x0 + h / 2.0
            y_c = y0 + h / 2.0

            # Global node indices for this element's 4 corners
            # v=0: (ei, ej) lower-left   v=1: (ei+1, ej) lower-right
            # v=2: (ei+1, ej+1) upper-right  v=3: (ei, ej+1) upper-left
            nodes = [
                (ei, ej), (ei + 1, ej), (ei + 1, ej + 1), (ei, ej + 1),
            ]

            # Extract 32 DOFs for this element: 4 nodes x 8 components
            # DOF layout per node: [u1, du1/dx, du1/dy, d2u1/dxdy,
            #                       u2, du2/dx, du2/dy, d2u2/dxdy]
            elem_dofs = np.zeros((4, 8), dtype=complex)
            for v, (gi, gj) in enumerate(nodes):
                for cp in range(8):
                    gdof = global_dof_number(gi, gj, N, cp)
                    elem_dofs[v, cp] = modes_full[gdof, band_idx]

            # Evaluate on the evaluation grid within this element
            for ii, xi in enumerate(xi_eval):
                for jj, eta in enumerate(eta_eval):
                    Nsf, Nx, Ny, _, Nxy, _, _ = bfs_shape_functions(
                        xi, eta, ax, ay)

                    # Physical coordinates
                    x = x_c + ax * xi
                    y = y_c + ay * eta

                    # Interpolate u1 using DOFs 0-3 of each node
                    u1_val = 0.0 + 0.0j
                    u2_val = 0.0 + 0.0j
                    for v in range(4):
                        # u1: components 0-3
                        u1_val += (
                            Nsf[4 * v] * elem_dofs[v, 0] +
                            Nx[4 * v] * elem_dofs[v, 1] +
                            Ny[4 * v] * elem_dofs[v, 2] +
                            Nxy[4 * v] * elem_dofs[v, 3]
                        )
                        # u2: components 4-7
                        u2_val += (
                            Nsf[4 * v] * elem_dofs[v, 4] +
                            Nx[4 * v] * elem_dofs[v, 5] +
                            Ny[4 * v] * elem_dofs[v, 6] +
                            Nxy[4 * v] * elem_dofs[v, 7]
                        )

                    # Map evaluation index to global grid index
                    # xi goes from +1 (top/right) to -1 (bottom/left) as ii increases
                    # We want row 0 = top of cell, so reverse jj for eta
                    gi_global = ii + ei * n_eval
                    gj_global = (N - 1 - ej) * n_eval + jj

                    X[gi_global, gj_global] = x
                    Y[gi_global, gj_global] = y
                    U1[gi_global, gj_global] = u1_val
                    U2[gi_global, gj_global] = u2_val

    return X, Y, U1, U2


def make_mode_shapes_figure():
    """Generate mode shape figure for Case C Bands 3 and 4 at X point."""
    kx, ky = math.pi / L, 0.0  # X point

    res = solve_case_c(N_MESH, kx, ky)

    print(f"Case C mode shapes at X point (N={N_MESH}):")
    print(f"  Bands 3-4 gap: {res['omega_bar'][3] - res['omega_bar'][2]:+.6f} omega_bar")
    print(f"  Band 3 omega_bar: {res['omega_bar'][2]:.6f}")
    print(f"  Band 4 omega_bar: {res['omega_bar'][3]:.6f}")
    print(f"  Band 3 omega_dim: {res['omega_dim'][2]:.4f} rad/s")
    print(f"  Band 4 omega_dim: {res['omega_dim'][3]:.4f} rad/s")
    print(f"  Z^H M Z max deviation (modal set): {res['orth_dev']:.2e}")
    print(f"  Z^H M Z max off-diagonal: {res['orth_offdev']:.2e}")
    print(f"  Max relative residual (modal set): {res['max_rel_residual']:.2e}")

    # Verify bands 3-4 are not degenerate (distinct eigenvalues)
    gap_b34 = res['omega2_dim'][3] - res['omega2_dim'][2]
    print(f"  Band 3 omega^2: {res['omega2_dim'][2]:.4e}")
    print(f"  Band 4 omega^2: {res['omega2_dim'][3]:.4e}")
    print(f"  Gap in omega^2: {gap_b34:.4e}")

    # Setup evaluation grid
    N = N_MESH
    coords = np.linspace(0, L, N * N_EVAL + 1)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    for ax, band_idx, band_label in [(axes[0], 2, "Band 3"), (axes[1], 3, "Band 4")]:
        # Fix phase deterministically
        modes_phased = fix_phase(res['modes_full'], band_idx)

        # Bicubic interpolation using all 32 element coefficients
        X, Y, U1, U2 = extract_displacement_bicubic(
            modes_phased, N, band_idx, n_eval=N_EVAL)

        mag = np.abs(U1) ** 2 + np.abs(U2) ** 2
        mag = np.sqrt(mag)

        # Normalize by max for consistent visual comparison
        mag_norm = mag / mag.max()

        # Plot displacement magnitude as contour
        cf = ax.contourf(X, Y, mag_norm, levels=20, cmap='viridis')
        ax.quiver(X[::3, ::3], Y[::3, ::3],
                  np.real(U1[::3, ::3]), np.real(U2[::3, ::3]),
                  scale=30, color='white', alpha=0.7, width=0.003)

        # Draw circular inclusion boundary
        circ = Circle((0.5, 0.5), r0, fill=False, color='red',
                      linewidth=1.5, linestyle='--')
        ax.add_patch(circ)

        ax.set_xlabel('$x/L$', fontsize=9)
        ax.set_ylabel('$y/L$', fontsize=9)
        ax.set_title(f'{band_label}: $\\bar{{\\omega}}_C$ = {res["omega_bar"][band_idx]:.4f}',
                     fontsize=9)
        ax.set_aspect('equal')
        ax.set_xlim(0, L)
        ax.set_ylim(0, L)
        plt.colorbar(cf, ax=ax, label='$|\\mathbf{u}|/\\max|\\mathbf{u}|$',
                     fraction=0.046, pad=0.04)

    fig.suptitle(f'Case C displacement mode shapes at the X point (N={N}, mass-orthonormalised)',
                 fontsize=10)
    plt.tight_layout()

    fig_path = os.path.join(OUTDIR_FIGS, "fig15_caseC_mode_shapes.pdf")
    plt.savefig(fig_path)
    plt.close()
    print(f"Written: {fig_path}")

    # Save data
    data = {
        'X_point': {
            'kx': kx, 'ky': ky,
            'omega_bar': res['omega_bar'],
            'omega_dim': res['omega_dim'],
            'omega2_dim': res['omega2_dim'],
            'orth_dev_modal_set': res['orth_dev'],
            'orth_offdev_modal_set': res['orth_offdev'],
            'max_rel_residual_modal_set': res['max_rel_residual'],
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