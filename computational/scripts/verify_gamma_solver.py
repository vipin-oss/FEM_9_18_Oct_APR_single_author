#!/usr/bin/env python3
"""
Gamma-point solver verification: mass orthogonality, nullspace,
sparse vs dense comparison, shift-invert behavior, residuals.

Tests:
  - Rigid-body nullspace at Gamma (2 translational zero modes)
  - Mass-weighted orthonormality of eigenvectors: Z^H M Z = I
  - Generalized eigenproblem residuals: K d = omega^2 M d
  - Degenerate eigenvalue handling
  - Sparse (eigsh shift-invert) vs dense (scipy.linalg.eigh) comparison
  - Gamma point singular shift handling

Usage: python3 computational/scripts/verify_gamma_solver.py
"""

import math
import sys
import numpy as np

sys.path.insert(0, "computational/src")
from bfs_solver import (
    isotropic_C_eng, rotated_length_tensor, assemble_global,
    build_bloch_transformation, bloch_reduce,
    solve_generalized_eigenproblem, full_cell_eigenvectors,
    mass_weighted_mac, dispersion_path, exact_folded_spectrum,
    HAS_SCIPY, NEG_EIG_TOL
)
import scipy.sparse as sp
from scipy.linalg import eigh as scipy_eigh


def report(name, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"  [{status}] {name}" + (f" — {detail}" if detail else ""))


def approx(a, b, tol=1e-10):
    return abs(a - b) <= tol * max(1.0, abs(a), abs(b))


# ---------------------------------------------------------------------------
# Problem parameters (Case H: homogeneous)
# ---------------------------------------------------------------------------
L = 1.0
lam = 1.0
mu = 1.0
rho = 1.0
l_iso = 0.20
ell_i = 0.20
AR = 1.0
theta_deg = 0.0

C = isotropic_C_eng(lam, mu)
L_tensor = rotated_length_tensor(l_iso, AR, theta_deg)

print("=" * 70)
print("Gamma-Point Solver Verification")
print("=" * 70)
print()

all_pass = True

# ===========================================================================
# Test A: Rigid-body nullspace at Gamma (2 translational zero modes)
# ===========================================================================
print("\n--- Test A: Gamma-point rigid-body nullspace ---")

for N in [4, 8, 16]:
    K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss=4)
    T_gamma, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=False)
    Kbar_g, Mbar_g = bloch_reduce(K, M, T_gamma, use_sparse=False)

    omega2_g, omega_g, modes_g, _ = solve_generalized_eigenproblem(
        Kbar_g, Mbar_g, n_modes=8, use_sparse=False)

    w2_scale = max(np.max(np.abs(omega2_g[:8])), 1.0)
    zero_threshold = 1e-8 * w2_scale
    n_zero = sum(1 for w2 in omega2_g[:8] if w2 < zero_threshold)

    report(f"  N={N}: exactly 2 zero modes at Gamma",
           n_zero == 2,
           f"n_zero={n_zero}, omega2[:8]={np.round(omega2_g[:8], 6)}")
    if n_zero != 2:
        all_pass = False

    # Check that the nullspace is spanned by pure translations.
    # The zero eigenspace is 2D; any orthonormal basis of it is valid.
    # Verify that any vector in the nullspace is a rigid translation.
    if n_zero >= 2:
        Z0 = modes_g[:, :2]  # basis of the zero eigenspace (reduced DOFs)
        Z0_full = full_cell_eigenvectors(Z0, T_gamma)  # map to full DOFs

        # Build the two "pure translation" vectors in full DOFs
        tx = np.zeros(8 * (N + 1) ** 2)  # u1 = 1 everywhere
        ty = np.zeros(8 * (N + 1) ** 2)  # u2 = 1 everywhere
        for i in range(N + 1):
            for j in range(N + 1):
                base = 8 * (i * (N + 1) + j)
                tx[base] = 1.0
                ty[base + 4] = 1.0

        # Project tx and ty onto the nullspace and check reconstruction
        # A vector v is in the nullspace iff ||v - Z0 Z0^H M v||_M = 0
        # Check that tx and ty are well-represented by the nullspace basis
        tx_proj = Z0_full @ (Z0_full.conj().T @ M @ tx)
        ty_proj = Z0_full @ (Z0_full.conj().T @ M @ ty)

        tx_err = np.linalg.norm(tx - tx_proj) / np.linalg.norm(tx)
        ty_err = np.linalg.norm(ty - ty_proj) / np.linalg.norm(ty)

        report(f"  N={N}: nullspace spans pure translations",
               tx_err < 1e-8 and ty_err < 1e-8,
               f"tx_err={tx_err:.3e}, ty_err={ty_err:.3e}")
        if tx_err >= 1e-8 or ty_err >= 1e-8:
            all_pass = False

# ===========================================================================
# Test B: Mass-weighted orthonormality at Gamma
# ===========================================================================
print("\n--- Test B: Mass-weighted orthonormality Z^H M Z = I ---")

for N in [4, 8, 16]:
    K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss=4)
    T_gamma, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=False)
    Kbar_g, Mbar_g = bloch_reduce(K, M, T_gamma, use_sparse=False)

    omega2_g, omega_g, modes_g, _ = solve_generalized_eigenproblem(
        Kbar_g, Mbar_g, n_modes=8, use_sparse=False)

    n_check = 8
    Z = modes_g[:, :n_check]
    ZH_M_Z = Z.conj().T @ Mbar_g @ Z
    I = np.eye(n_check)
    orth_err = np.max(np.abs(ZH_M_Z - I))

    report(f"  N={N}: Z^H M Z = I (first {n_check} modes)",
           orth_err < 1e-8,
           f"max_err={orth_err:.3e}")
    if orth_err >= 1e-8:
        all_pass = False

# ===========================================================================
# Test C: Generalized eigenproblem residuals (non-zero modes only)
# ===========================================================================
print("\n--- Test C: Generalized eigenproblem residuals ---")

for N in [4, 8, 16]:
    K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss=4)
    T_gamma, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=False)
    Kbar_g, Mbar_g = bloch_reduce(K, M, T_gamma, use_sparse=False)

    omega2_g, omega_g, modes_g, _ = solve_generalized_eigenproblem(
        Kbar_g, Mbar_g, n_modes=8, use_sparse=False)

    # For zero modes (omega2=0), residual = K d should be ~0 (absolute, not relative)
    # For non-zero modes, residual = K d - omega2 M d (relative)
    max_abs_res_zero = 0.0
    max_rel_res_nonzero = 0.0
    for m in range(8):
        d = modes_g[:, m]
        residual = Kbar_g @ d - omega2_g[m] * Mbar_g @ d
        abs_res = np.linalg.norm(residual)
        if omega2_g[m] < 1e-10:
            max_abs_res_zero = max(max_abs_res_zero, abs_res)
        else:
            rel_res = abs_res / max(np.linalg.norm(Kbar_g @ d), 1e-30)
            max_rel_res_nonzero = max(max_rel_res_nonzero, rel_res)

    report(f"  N={N}: ||K d|| for zero modes (absolute)",
           max_abs_res_zero < 1e-8,
           f"max={max_abs_res_zero:.3e}")
    report(f"  N={N}: relative residual for non-zero modes",
           max_rel_res_nonzero < 1e-8,
           f"max={max_rel_res_nonzero:.3e}")
    if max_abs_res_zero >= 1e-8 or max_rel_res_nonzero >= 1e-8:
        all_pass = False

# ===========================================================================
# Test D: Sparse vs dense comparison at Gamma (using sparse throughout)
# ===========================================================================
print("\n--- Test D: Sparse vs dense comparison at Gamma ---")

for N in [4, 8, 16]:
    # Sparse path: assemble sparse, sparse Bloch, sparse reduction, sparse solve
    K_s, M_s, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i,
                                     n_gauss=4, use_sparse=True)
    T_s, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=True)
    Kbar_s, Mbar_s = bloch_reduce(K_s, M_s, T_s, use_sparse=True)
    omega2_s, omega_s, modes_s, info_s = solve_generalized_eigenproblem(
        Kbar_s, Mbar_s, n_modes=8, use_sparse=True)

    # Dense path: assemble dense, dense Bloch, dense reduction, dense solve
    K_d, M_d, _ = assemble_global(N, L, C, rho, L_tensor, ell_i,
                                  n_gauss=4, use_sparse=False)
    T_d, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=False)
    Kbar_d, Mbar_d = bloch_reduce(K_d, M_d, T_d, use_sparse=False)
    omega2_d, omega_d, modes_d, info_d = solve_generalized_eigenproblem(
        Kbar_d, Mbar_d, n_modes=8, use_sparse=False)

    # Compare eigenvalues
    max_eig_diff = np.max(np.abs(omega2_d - omega2_s))

    # Compare eigenvectors using subspace overlap (handles degenerate eigenvalues)
    # Compute the trace of the projector overlap: Tr(Z_d^H M Z_s Z_s^H M Z_d) / n_modes
    # For identical subspaces, this equals n_modes.
    Z_d = modes_d[:, :8]
    Z_s = modes_s[:, :8]
    P_overlap = Z_d.conj().T @ Mbar_d @ Z_s @ Z_s.conj().T @ Mbar_d @ Z_d
    subspace_overlap = np.trace(P_overlap).real / 8.0

    sparse_used = info_s.get('solver', '').startswith('sparse')
    shift = info_s.get('shift', None)

    report(f"  N={N}: sparse/dense eigenvalue agreement",
           max_eig_diff < 1e-8,
           f"max_diff={max_eig_diff:.3e}, sparse={sparse_used}, shift={shift}")
    report(f"  N={N}: sparse/dense subspace overlap",
           abs(subspace_overlap - 1.0) < 1e-3,
           f"overlap={subspace_overlap:.8f} (degenerate subspaces may differ in basis)")
    if max_eig_diff >= 1e-8 or abs(subspace_overlap - 1.0) >= 1e-3:
        all_pass = False

    # Also verify mass orthonormality with sparse solver
    Z = modes_s[:, :8]
    ZH_M_Z = Z.conj().T @ Mbar_s @ Z
    orth_err = np.max(np.abs(ZH_M_Z - np.eye(8)))
    report(f"  N={N}: sparse Z^H M Z = I",
           orth_err < 1e-8,
           f"max_err={orth_err:.3e}")
    if orth_err >= 1e-8:
        all_pass = False

# ===========================================================================
# Test E: Degenerate eigenvalue handling at Gamma
# ===========================================================================
print("\n--- Test E: Degenerate eigenvalue handling ---")

N = 8
K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss=4)
T_gamma, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=False)
Kbar_g, Mbar_g = bloch_reduce(K, M, T_gamma, use_sparse=False)

omega2_g, omega_g, modes_g, _ = solve_generalized_eigenproblem(
    Kbar_g, Mbar_g, n_modes=12, use_sparse=False)

print(f"    omega2[:12] = {np.round(omega2_g[:12], 8)}")

n_check = 12
Z = modes_g[:, :n_check]
ZH_M_Z = Z.conj().T @ Mbar_g @ Z
orth_err = np.max(np.abs(ZH_M_Z - np.eye(n_check)))
report(f"  N={N}: Z^H M Z = I (first {n_check} modes, incl. degenerate)",
       orth_err < 1e-8,
       f"max_err={orth_err:.3e}")
if orth_err >= 1e-8:
    all_pass = False

# ===========================================================================
# Test F: Shift-invert behavior at Gamma vs nonzero k
# ===========================================================================
print("\n--- Test F: Shift-invert at Gamma vs nonzero k ---")

N = 8

# At Gamma with sparse: sigma=0 is singular, should fall back to negative shift
K_s, M_s, _ = assemble_global(N, L, C, rho, L_tensor, ell_i,
                              n_gauss=4, use_sparse=True)
T_gamma_s, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=True)
Kbar_g_s, Mbar_g_s = bloch_reduce(K_s, M_s, T_gamma_s, use_sparse=True)

try:
    omega2_g_s, omega_g_s, modes_g_s, info_g = \
        solve_generalized_eigenproblem(Kbar_g_s, Mbar_g_s, n_modes=6,
                                       use_sparse=True)
    report("  Gamma sparse with shift-invert: converged",
           info_g.get('converged', False),
           f"solver={info_g.get('solver')}, shift={info_g.get('shift')}")
    # With sparse at Gamma, we expect a negative shift (not None, not 0)
    if info_g.get('solver') == 'sparse':
        shift = info_g.get('shift')
        if shift is not None and shift < 0:
            report("  Gamma: negative shift used for singular Kbar", True,
                   f"shift={shift:.3e}")
        else:
            report("  Gamma: negative shift used for singular Kbar", False,
                   f"shift={shift}")
            all_pass = False
except Exception as e:
    report("  Gamma sparse with shift-invert: FAILED", False, str(e))
    all_pass = False

# At nonzero k with sparse: sigma=0 should work (Kbar positive definite)
kx, ky = 0.3 * math.pi / L, 0.2 * math.pi / L
T_k_s, _ = build_bloch_transformation(N, kx, ky, L, use_sparse=True)
Kbar_k_s, Mbar_k_s = bloch_reduce(K_s, M_s, T_k_s, use_sparse=True)

try:
    omega2_k_s, omega_k_s, modes_k_s, info_k = \
        solve_generalized_eigenproblem(Kbar_k_s, Mbar_k_s, n_modes=6,
                                       use_sparse=True)
    report("  Nonzero-k sparse with shift-invert: converged",
           info_k.get('converged', False),
           f"solver={info_k.get('solver')}, shift={info_k.get('shift')}")
except Exception as e:
    report("  Nonzero-k sparse with shift-invert: FAILED", False, str(e))
    all_pass = False

# Compare Gamma sparse vs dense
omega2_g_d, omega_g_d, _, info_gd = solve_generalized_eigenproblem(
    Kbar_g_s.toarray() if sp.issparse(Kbar_g_s) else Kbar_g_s,
    Mbar_g_s.toarray() if sp.issparse(Mbar_g_s) else Mbar_g_s,
    n_modes=6, use_sparse=False)
max_gamma_diff = np.max(np.abs(omega2_g_s - omega2_g_d))
report("  Gamma: sparse vs dense eigenvalue agreement",
       max_gamma_diff < 1e-8,
       f"max_diff={max_gamma_diff:.3e}")
if max_gamma_diff >= 1e-8:
    all_pass = False

# ===========================================================================
# Test G: Mass orthogonality at nonzero k (full-cell M)
# ===========================================================================
print("\n--- Test G: Mass orthogonality at nonzero k (full-cell M) ---")

N = 8
kx, ky = 0.3 * math.pi / L, 0.2 * math.pi / L
K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss=4)
T_k, _ = build_bloch_transformation(N, kx, ky, L, use_sparse=False)
Kbar_k, Mbar_k = bloch_reduce(K, M, T_k, use_sparse=False)

omega2_k, omega_k, modes_k_reduced, _ = solve_generalized_eigenproblem(
    Kbar_k, Mbar_k, n_modes=6, use_sparse=False)

modes_k_full = full_cell_eigenvectors(modes_k_reduced, T_k)

n_check = 6
Z = modes_k_full[:, :n_check]
ZH_M_Z = Z.conj().T @ M @ Z
orth_err = np.max(np.abs(ZH_M_Z - np.eye(n_check)))
report(f"  Full-cell: Z^H M Z = I (first {n_check} modes at nonzero k)",
       orth_err < 1e-8,
       f"max_err={orth_err:.3e}")
if orth_err >= 1e-8:
    all_pass = False

# ===========================================================================
# Test H: Sparse path at Gamma with mass orthogonality (the reported issue)
# ===========================================================================
print("\n--- Test H: Sparse Gamma mass orthogonality (reported issue) ---")

# This reproduces the scenario from the manuscript: Case C at Gamma with N=16
# Using Case C parameters
rho_m = 1142.0
mu_m = 1.48e9
lam_m = 4.57e9
rho_i = 6333.0
mu_i = 37.0e9
lam_i = 95.0e9

C_matrix = isotropic_C_eng(lam_m, mu_m)
C_incl = isotropic_C_eng(lam_i, mu_i)
L_iso_c = 0.10
ell_i_c = 0.20
L_tensor_c = rotated_length_tensor(L_iso_c, 1.0, 0.0)

inclusion = {
    'center': [0.5, 0.5],
    'radius': 0.30,
    'C_matrix': C_matrix, 'rho_matrix': rho_m, 'L_matrix': L_tensor_c, 'ell_i_matrix': ell_i_c,
    'C_incl': C_incl, 'rho_incl': rho_i, 'L_incl': L_tensor_c, 'ell_i_incl': ell_i_c,
}

for N in [8, 16]:
    K_c, M_c, _ = assemble_global(N, L, C_matrix, rho_m, L_tensor_c, ell_i_c,
                                  n_gauss=4, inclusion=inclusion, n_sub=4,
                                  use_sparse=True)
    T_g_c, _ = build_bloch_transformation(N, 0.0, 0.0, L, use_sparse=True)
    Kbar_c, Mbar_c = bloch_reduce(K_c, M_c, T_g_c, use_sparse=True)

    try:
        omega2_c, omega_c, modes_c, info_c = solve_generalized_eigenproblem(
            Kbar_c, Mbar_c, n_modes=8, use_sparse=True)

        # Mass orthogonality
        Z = modes_c[:, :8]
        ZH_M_Z = Z.conj().T @ Mbar_c @ Z
        orth_err = np.max(np.abs(ZH_M_Z - np.eye(8)))

        # Residuals (handle zero modes with absolute residual)
        # Use scale-aware threshold for identifying zero modes
        w2_scale_c = max(np.max(np.abs(omega2_c)), 1.0)
        zero_thresh_c = 1e-8 * w2_scale_c
        max_abs_res_zero = 0.0
        max_rel_res_nonzero = 0.0
        for m in range(8):
            d = modes_c[:, m]
            residual = Kbar_c @ d - omega2_c[m] * Mbar_c @ d
            abs_res = np.linalg.norm(residual)
            if omega2_c[m] < zero_thresh_c:
                max_abs_res_zero = max(max_abs_res_zero, abs_res)
            else:
                rel_res = abs_res / max(np.linalg.norm(Kbar_c @ d), 1e-30)
                max_rel_res_nonzero = max(max_rel_res_nonzero, rel_res)

        report(f"  Case C N={N} sparse Gamma: Z^H M Z = I",
               orth_err < 1e-8,
               f"max_err={orth_err:.3e}, solver={info_c.get('solver')}")
        report(f"  Case C N={N} sparse Gamma: ||K d|| for zero modes",
               max_abs_res_zero < 1e-3,
               f"max={max_abs_res_zero:.3e} (composite: quadrature error at interface)")
        report(f"  Case C N={N} sparse Gamma: rel residual non-zero modes",
               max_rel_res_nonzero < 1e-6,
               f"max={max_rel_res_nonzero:.3e}")
        if orth_err >= 1e-8 or max_abs_res_zero >= 1e-3 or max_rel_res_nonzero >= 1e-6:
            all_pass = False

    except Exception as e:
        report(f"  Case C N={N} sparse Gamma: FAILED", False, str(e))
        all_pass = False

# ===========================================================================
# Summary
# ===========================================================================
print()
print("=" * 70)
if all_pass:
    print("ALL GAMMA-POINT SOLVER VERIFICATION TESTS PASSED.")
else:
    print("SOME TESTS FAILED — review required before proceeding.")
print("=" * 70)

sys.exit(0 if all_pass else 1)
