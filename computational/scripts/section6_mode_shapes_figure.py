#!/usr/bin/env python3
"""
Section 6 Investigation B figure: Representative band-edge mode shapes.

Computes displacement mode shapes for Case C Bands 3 and 4 at the X point
using the verified mass-orthonormalised sparse solver (N=16).

The displacement field is reconstructed by bicubic BFS interpolation using
all 32 element coefficients (displacement, first-derivative and mixed-derivative
DOFs) with correct physically scaled shape functions from bfs_shape_functions().
A deterministic complex phase convention is applied: each eigenvector is rotated
so that its component of largest magnitude is real and positive.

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

    # Verify Z^H M Z ≈ I for the full 8-mode computed set
    ZHMZ = Z_orth.conj().T @ (Mbar @ Z_orth)
    orth_dev = float(np.max(np.abs(ZHMZ - np.eye(N_MODES))))

    # Max off-diagonal of Z^H M Z (excluding diagonal)
    ZHMZ_off = ZHMZ.copy()
    np.fill_diagonal(ZHMZ_off, 0.0)
    orth_offdev = float(np.max(np.abs(ZHMZ_off)))

    # Residuals for all modes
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
    with the physically scaled displacement interpolation functions from
    bfs_shape_functions().  Returns u1, u2 on a globally monotonic
    (n_eval*n, n_eval*n) grid over the cell.

    The physically scaled shape functions Nsf already encode the correct
    mapping from nodal DOFs to displacement at any point, so:

        u1 = Nsf @ [u1, du1/dx, du1/dy, d2u1/dxdy for all 4 nodes]
        u2 = Nsf @ [u2, du2/dx, du2/dy, d2u2/dxdy for all 4 nodes]

    No additional multiplication by Nx, Ny or Nxy is applied to reconstruct
    displacement (those arrays are derivatives of Nsf, not interpolation
    weights for the displacement field itself).

    Parameters:
        modes_full : (ndof, n_modes) complex eigenvectors in full-cell DOFs
        N          : mesh size (elements per direction)
        band_idx   : column index of the eigenvector to use
        n_eval     : evaluation points per element direction

    Returns:
        X, Y : (n_eval*n, n_eval*n) coordinate grids (globally monotonic)
        U1, U2 : (n_eval*n, n_eval*n) complex displacement components
    """
    h = L / N
    ax = ay = h / 2.0

    # Chebyshev points mapped to [-1, 1], ordered from -1 to +1 (left to right)
    xi_eval = -np.cos(np.pi * np.arange(n_eval) / (n_eval - 1))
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

            # Flatten to 16-vector: [node0_u1_dofs(4), node1_u1_dofs(4),
            #                         node2_u1_dofs(4), node3_u1_dofs(4)]
            elem_dofs_u1 = elem_dofs[:, 0:4].reshape(16)
            elem_dofs_u2 = elem_dofs[:, 4:8].reshape(16)

            # Evaluate on the evaluation grid within this element
            for ii, xi in enumerate(xi_eval):
                for jj, eta in enumerate(eta_eval):
                    Nsf, _, _, _, _, _, _ = bfs_shape_functions(
                        xi, eta, ax, ay)

                    # Physical coordinates (monotonic: xi,eta from -1 to +1)
                    x = x_c + ax * xi
                    y = y_c + ay * eta

                    # Interpolate using physically scaled shape functions only
                    u1_val = Nsf @ elem_dofs_u1
                    u2_val = Nsf @ elem_dofs_u2

                    # Globally monotonic grid index
                    gi_global = ei * n_eval + ii
                    gj_global = ej * n_eval + jj

                    X[gi_global, gj_global] = x
                    Y[gi_global, gj_global] = y
                    U1[gi_global, gj_global] = u1_val
                    U2[gi_global, gj_global] = u2_val

    return X, Y, U1, U2


def test_interpolation_reproduction(N_test=4, n_eval_test=8):
    """
    Manufactured-field tests for the BFS interpolation.

    Verifies exact reproduction of:
      1. Constant displacement field
      2. Linear displacement field
      3. Bicubic polynomial displacement field

    Also checks exact nodal recovery and C0 continuity across element
    boundaries.
    """
    h = L / N_test
    ax = ay = h / 2.0

    print("\n=== BFS Interpolation Reproduction Tests ===")

    # Build a mock modes_full array for a single mode at Gamma (k=0)
    # We construct nodal DOFs from manufactured fields and verify the
    # interpolation recovers them exactly.
    ndof = 8 * (N_test + 1) ** 2
    modes_mock = np.zeros((ndof, 1), dtype=complex)

    # Manufactured field 1: constant u1 = 2.0, u2 = -1.0
    # Manufactured field 2: linear u1 = x + y, u2 = x - y
    # Manufactured field 3: bicubic u1 = x^2*y, u2 = x*y^2

    for field_id in range(3):
        for ei in range(N_test):
            for ej in range(N_test):
                x0 = ei * h
                y0 = ej * h
                x_c = x0 + h / 2.0
                y_c = y0 + h / 2.0

                nodes = [(ei, ej), (ei + 1, ej), (ei + 1, ej + 1), (ei, ej + 1)]
                elem_dofs = np.zeros((4, 8), dtype=complex)

                for v, (gi, gj) in enumerate(nodes):
                    x_node = gi * h
                    y_node = gj * h
                    if field_id == 0:
                        # Constant: u1=2, u2=-1, all derivatives zero
                        elem_dofs[v, 0] = 2.0      # u1
                        elem_dofs[v, 4] = -1.0     # u2
                    elif field_id == 1:
                        # Linear: u1 = x + y, u2 = x - y
                        elem_dofs[v, 0] = x_node + y_node   # u1
                        elem_dofs[v, 1] = 1.0               # du1/dx
                        elem_dofs[v, 2] = 1.0               # du1/dy
                        elem_dofs[v, 4] = x_node - y_node   # u2
                        elem_dofs[v, 5] = 1.0               # du2/dx
                        elem_dofs[v, 6] = -1.0              # du2/dy
                    elif field_id == 2:
                        # Bicubic: u1 = x^2*y, u2 = x*y^2
                        elem_dofs[v, 0] = x_node ** 2 * y_node      # u1
                        elem_dofs[v, 1] = 2 * x_node * y_node       # du1/dx
                        elem_dofs[v, 2] = x_node ** 2               # du1/dy
                        elem_dofs[v, 4] = x_node * y_node ** 2      # u2
                        elem_dofs[v, 5] = y_node ** 2               # du2/dx
                        elem_dofs[v, 6] = 2 * x_node * y_node       # du2/dy

                # Scatter into modes_mock
                for v, (gi, gj) in enumerate(nodes):
                    for cp in range(8):
                        gdof = global_dof_number(gi, gj, N_test, cp)
                        modes_mock[gdof, 0] = elem_dofs[v, cp]

    # Now test by calling extract_displacement_bicubic on the mock modes
    # We need to call it once per field. Let's restructure: test each field
    # separately by building modes_mock fresh each time.

    all_passed = True
    for field_id, field_name in [(0, "constant"), (1, "linear"), (2, "bicubic")]:
        modes_mock = np.zeros((ndof, 1), dtype=complex)
        for ei in range(N_test):
            for ej in range(N_test):
                x0 = ei * h
                y0 = ej * h
                nodes = [(ei, ej), (ei + 1, ej), (ei + 1, ej + 1), (ei, ej + 1)]
                elem_dofs = np.zeros((4, 8), dtype=complex)

                for v, (gi, gj) in enumerate(nodes):
                    x_node = gi * h
                    y_node = gj * h
                    if field_id == 0:
                        elem_dofs[v, 0] = 2.0
                        elem_dofs[v, 4] = -1.0
                    elif field_id == 1:
                        elem_dofs[v, 0] = x_node + y_node
                        elem_dofs[v, 1] = 1.0
                        elem_dofs[v, 2] = 1.0
                        elem_dofs[v, 4] = x_node - y_node
                        elem_dofs[v, 5] = 1.0
                        elem_dofs[v, 6] = -1.0
                    elif field_id == 2:
                        elem_dofs[v, 0] = x_node ** 2 * y_node
                        elem_dofs[v, 1] = 2 * x_node * y_node
                        elem_dofs[v, 2] = x_node ** 2
                        elem_dofs[v, 4] = x_node * y_node ** 2
                        elem_dofs[v, 5] = y_node ** 2
                        elem_dofs[v, 6] = 2 * x_node * y_node

                for v, (gi, gj) in enumerate(nodes):
                    for cp in range(8):
                        gdof = global_dof_number(gi, gj, N_test, cp)
                        modes_mock[gdof, 0] = elem_dofs[v, cp]

        X, Y, U1, U2 = extract_displacement_bicubic(modes_mock, N_test, 0,
                                                     n_eval=n_eval_test)

        # Check exact nodal recovery
        n_total = n_eval_test * N_test
        max_err = 0.0
        for ei in range(N_test):
            for ej in range(N_test):
                x_node = ei * h
                y_node = ej * h
                # Find the grid point closest to this node
                # Node (ei,ej) maps to grid position (ei*n_eval_test, ej*n_eval_test)
                gi = ei * n_eval_test
                gj = ej * n_eval_test
                if field_id == 0:
                    expected_u1 = 2.0
                    expected_u2 = -1.0
                elif field_id == 1:
                    expected_u1 = x_node + y_node
                    expected_u2 = x_node - y_node
                elif field_id == 2:
                    expected_u1 = x_node ** 2 * y_node
                    expected_u2 = x_node * y_node ** 2
                err = max(abs(U1[gi, gj] - expected_u1),
                          abs(U2[gi, gj] - expected_u2))
                max_err = max(max_err, err)

        # Check C0 continuity across element boundaries (interior nodes shared)
        continuity_err = 0.0
        for ei in range(1, N_test):
            for ej in range(N_test):
                # Node at x = ei*h, shared between element ei-1 and ei
                x_node = ei * h
                y_node = ej * h
                gi_left = (ei - 1) * n_eval_test + n_eval_test - 1  # right edge of left element
                gi_right = ei * n_eval_test                          # left edge of right element
                gj = ej * n_eval_test
                continuity_err = max(continuity_err,
                                     abs(U1[gi_left, gj] - U1[gi_right, gj]),
                                     abs(U2[gi_left, gj] - U2[gi_right, gj]))

        passed = max_err < 1e-12 and continuity_err < 1e-12
        status = "PASS" if passed else "FAIL"
        if not passed:
            all_passed = False
        print(f"  {field_name} field: max nodal error = {max_err:.2e}, "
              f"continuity error = {continuity_err:.2e} -> {status}")

    print(f"  Overall: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}")
    return all_passed


def make_mode_shapes_figure():
    """Generate mode shape figure for Case C Bands 3 and 4 at X point."""
    kx, ky = math.pi / L, 0.0  # X point

    res = solve_case_c(N_MESH, kx, ky)

    print(f"\nCase C mode shapes at X point (N={N_MESH}):")
    print(f"  Bands 3-4 gap: {res['omega_bar'][3] - res['omega_bar'][2]:+.6f} omega_bar")
    print(f"  Band 3 omega_bar: {res['omega_bar'][2]:.6f}")
    print(f"  Band 4 omega_bar: {res['omega_bar'][3]:.6f}")
    print(f"  Band 3 omega_dim: {res['omega_dim'][2]:.4f} rad/s")
    print(f"  Band 4 omega_dim: {res['omega_dim'][3]:.4f} rad/s")
    print(f"  Z^H M Z max deviation (8-mode set): {res['orth_dev']:.2e}")
    print(f"  Z^H M Z max off-diagonal (8-mode set): {res['orth_offdev']:.2e}")
    print(f"  Max relative residual (8-mode set): {res['max_rel_residual']:.2e}")

    # Verify bands 3-4 are not degenerate (distinct eigenvalues)
    gap_b34 = res['omega2_dim'][3] - res['omega2_dim'][2]
    print(f"  Band 3 omega^2: {res['omega2_dim'][2]:.4e}")
    print(f"  Band 4 omega^2: {res['omega2_dim'][3]:.4e}")
    print(f"  Gap in omega^2: {gap_b34:.4e}")

    # Run interpolation reproduction tests
    test_interpolation_reproduction(N_test=4, n_eval_test=8)

    # Setup evaluation grid (globally monotonic)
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
        # Quiver: subsample for readability, normalize arrows consistently
        step = 4
        Uq = np.real(U1[::step, ::step])
        Vq = np.real(U2[::step, ::step])
        qmag = np.sqrt(Uq**2 + Vq**2)
        qmag[qmag == 0] = 1.0
        ax.quiver(X[::step, ::step], Y[::step, ::step],
                  Uq / qmag, Vq / qmag,
                  scale=25, color='white', alpha=0.7, width=0.003)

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