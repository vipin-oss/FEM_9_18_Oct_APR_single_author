#!/usr/bin/env python3
"""
Section 6 additional investigation A: Composite anisotropy/orientation.

Uses the existing epoxy-YBCO geometry and material properties.
Adds anisotropy to the YBCO inclusion phase at AR=5 with two orientations
(theta=0 and theta=45), compared against the isotropic reference (AR=1).

Examines how the sampled band edges (Bands 3-4) and their separation respond
to anisotropy in the inclusion phase.

Output:
  computational/outputs/section6_composite_anisotropy.json
  computational/outputs/section6_composite_anisotropy.txt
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

# ---------------------------------------------------------------------------
# Case C base parameters (epoxy-YBCO composite)
# ---------------------------------------------------------------------------
L = 1.0
r0 = 0.30 * L
center = [0.5, 0.5]

# Epoxy matrix (isotropic)
rho_m = 1142.0
mu_m = 1.48e9
lam_m = 4.57e9
l_iso_m = 0.10 * L
ell_i_m = 0.20 * L

# YBCO inclusion - isotropic reference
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

K_POINTS = [
    (0.0, 0.0, "Gamma"),
    (math.pi / L, 0.0, "X"),
    (math.pi / L, math.pi / L, "M"),
]


def mass_orthonormalize(omega2, Z, M, rel_tol=1e-8):
    """Mass-orthonormalize eigenvectors so that Z^H M Z = I."""
    import scipy.sparse as sp
    n = len(omega2)
    Z_orth = Z.copy().astype(complex)
    sorted_idx = list(range(n))

    # Convert M to dense for operations (moderate-size matrices)
    M_dense = M.toarray() if sp.issparse(M) else np.asarray(M)

    # Cluster by eigenvalue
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
        # Regularize if needed
        S_reg = S + 1e-14 * np.eye(len(cluster))
        evals, evecs = np.linalg.eigh(S_reg)
        evals = np.maximum(evals, 1e-12)
        S_inv_sqrt = evecs @ np.diag(1.0 / np.sqrt(evals)) @ evecs.conj().T
        Z_orth[:, cluster] = Zc @ S_inv_sqrt

    return Z_orth, sorted_idx


def solve_case(N, kx, ky, C_matrix, rho_m_val, L_tensor_m, ell_i_m_val,
               C_incl, rho_i_val, L_tensor_incl, ell_i_i_val,
               n_modes=N_MODES, use_sparse=True):
    """Assemble and solve for a given configuration."""
    K, M, ndof = assemble_global(
        N, L, C_matrix, rho_m_val, L_tensor_m, ell_i_m_val,
        n_gauss=N_GAUSS,
        inclusion={
            'center': center, 'radius': r0,
            'C_matrix': C_matrix, 'rho_matrix': rho_m_val,
            'L_matrix': L_tensor_m, 'ell_i_matrix': ell_i_m_val,
            'C_incl': C_incl, 'rho_incl': rho_i_val,
            'L_incl': L_tensor_incl, 'ell_i_incl': ell_i_i_val,
        },
        n_sub=N_SUB, use_sparse=use_sparse)

    T, _ = build_bloch_transformation(N, kx, ky, L, use_sparse=use_sparse)
    Kbar, Mbar = bloch_reduce(K, M, T, use_sparse=use_sparse)
    omega2, omega, modes, info = solve_generalized_eigenproblem(
        Kbar, Mbar, n_modes=n_modes, use_sparse=use_sparse)

    # Mass-orthonormalization
    Z_orth, sorted_idx = mass_orthonormalize(omega2, modes, Mbar)
    omega2_sorted = omega2[sorted_idx]
    omega_sorted = np.sqrt(np.maximum(omega2_sorted, 0.0))

    # Verify Z^H M Z ≈ I
    ZHMZ = Z_orth.conj().T @ (Mbar @ Z_orth)
    orth_dev = float(np.max(np.abs(ZHMZ - np.eye(n_modes))))

    # Residuals
    max_rel_residual = 0.0
    for m_idx in range(n_modes):
        dvec = Z_orth[:, m_idx]
        residual = Kbar @ dvec - omega2_sorted[m_idx] * Mbar @ dvec
        res_norm = float(np.linalg.norm(residual))
        denom = max(float(np.linalg.norm(Kbar @ dvec)), 1e-30)
        max_rel_residual = max(max_rel_residual, res_norm / denom)

    # Non-dimensional frequencies (Case C scale: omega_bar = omega * L / (cT * pi))
    omega_bar = [float(w * L / freq_scale) for w in omega_sorted]

    return {
        'omega_bar': omega_bar[:n_modes],
        'omega_dim': [float(w) for w in omega_sorted[:n_modes]],
        'orth_dev': orth_dev,
        'max_rel_residual': max_rel_residual,
    }


def run_comparison():
    results = {}

    # Configurations:
    # 1. Isotropic reference: YBCO inclusion AR=1
    # 2. Anisotropic YBCO: AR=5, theta=0
    # 3. Anisotropic YBCO: AR=5, theta=45
    configs = [
        ("Isotropic YBCO (AR=1)", 1.0, 0.0),
        ("Anisotropic YBCO (AR=5, theta=0)", 5.0, 0.0),
        ("Anisotropic YBCO (AR=5, theta=45)", 5.0, 45.0),
    ]

    N = 16  # Moderate mesh for the comparison

    for config_name, AR_i_val, theta_i_deg in configs:
        print(f"\n=== {config_name} (N={N}) ===")

        C_matrix = isotropic_C_eng(lam_m, mu_m)
        L_tensor_m = rotated_length_tensor(l_iso_m, 1.0, 0.0)  # isotropic matrix

        C_incl = isotropic_C_eng(lam_i, mu_i)
        L_tensor_incl = rotated_length_tensor(l_iso_i, AR_i_val, math.degrees(theta_i_deg) if isinstance(theta_i_deg, float) and theta_i_deg < 1 else theta_i_deg)

        config_result = {}
        for kx, ky, klabel in K_POINTS:
            res = solve_case(
                N, kx, ky,
                C_matrix, rho_m, L_tensor_m, ell_i_m,
                C_incl, rho_i, L_tensor_incl, ell_i_i,
            )
            config_result[klabel] = res

            # Report Bands 3-4 (1-indexed) = indices 2-3 (0-indexed)
            w3 = res['omega_bar'][2] if len(res['omega_bar']) > 2 else None
            w4 = res['omega_bar'][3] if len(res['omega_bar']) > 3 else None
            gap = (w4 - w3) if (w3 is not None and w4 is not None) else None
            print(f"  {klabel}: omega_3_bar={w3:.6f}, omega_4_bar={w4:.6f}, "
                  f"gap_bar={gap:+.6f}, orth_dev={res['orth_dev']:.2e}, "
                  f"max_rel_res={res['max_rel_residual']:.2e}")

        results[config_name] = config_result

    # Compute gap changes relative to isotropic reference
    print("\n=== Gap Changes (Bands 3-4, omega_bar) ===")
    ref = results["Isotropic YBCO (AR=1)"]
    for config_name in ["Anisotropic YBCO (AR=5, theta=0)", "Anisotropic YBCO (AR=5, theta=45)"]:
        cfg = results[config_name]
        for klabel in ["Gamma", "X", "M"]:
            w3_ref = ref[klabel]['omega_bar'][2]
            w4_ref = ref[klabel]['omega_bar'][3]
            gap_ref = w4_ref - w3_ref
            w3_cfg = cfg[klabel]['omega_bar'][2]
            w4_cfg = cfg[klabel]['omega_bar'][3]
            gap_cfg = w4_cfg - w3_cfg
            print(f"  {config_name} at {klabel}: "
                  f"gap_ref={gap_ref:+.6f}, gap_cfg={gap_cfg:+.6f}, "
                  f"change={gap_cfg-gap_ref:+.6f}")

    # Save results
    json_path = os.path.join(OUTDIR, "section6_composite_anisotropy.json")
    with open(json_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\nWritten: {json_path}")

    txt_path = os.path.join(OUTDIR, "section6_composite_anisotropy.txt")
    with open(txt_path, 'w') as f:
        f.write("Section 6 Investigation A: Composite Anisotropy/Orientation\n")
        f.write("=" * 60 + "\n\n")
        f.write("Geometry: epoxy-YBCO composite, r0/L=0.30, L=1.0 m\n")
        f.write("Matrix: isotropic epoxy. Inclusion: YBCO with optional anisotropy.\n")
        f.write("Mesh: 16x16, N_GAUSS=4, N_SUB=4\n\n")
        for config_name, config_result in results.items():
            f.write(f"\n{config_name}:\n")
            f.write("-" * 40 + "\n")
            for klabel in ["Gamma", "X", "M"]:
                res = config_result[klabel]
                w3 = res['omega_bar'][2]
                w4 = res['omega_bar'][3]
                gap = w4 - w3
                f.write(f"  {klabel}: omega_3_bar={w3:.6f}, omega_4_bar={w4:.6f}, "
                        f"gap_bar={gap:+.6f}, orth_dev={res['orth_dev']:.2e}, "
                        f"max_rel_res={res['max_rel_residual']:.2e}\n")
    print(f"Written: {txt_path}")

    return results


if __name__ == "__main__":
    run_comparison()
