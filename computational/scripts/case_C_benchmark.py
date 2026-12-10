"""Case C benchmark: Epoxy-YBCO composite dispersion and verification.

Produces:
  computational/outputs/case_C_benchmark.json   (machine-readable results)
  computational/outputs/case_C_benchmark.txt    (human-readable report)

No Infinity or NaN values are written to the JSON.
"""
import json
import math
import sys

sys.path.insert(0, 'computational/src')

import bfs_solver
import numpy as np
import scipy.sparse as sp


def run_case_C():
    # ------------------------------------------------------------------
    # Load input parameters
    # ------------------------------------------------------------------
    with open('computational/inputs/case_C.json') as f:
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
    nx = int(case['mesh']['nx'])
    ny = int(case['mesh']['ny'])
    n_gauss = 4
    n_sub = 4
    n_modes = 8

    # Constitutive and length tensors
    C_matrix = bfs_solver.isotropic_C_eng(lam_m, mu_m)
    C_incl = bfs_solver.isotropic_C_eng(lam_i, mu_i)
    L_tensor_m = bfs_solver.rotated_length_tensor(l_iso_m, AR_m, theta_m)
    L_tensor_i = bfs_solver.rotated_length_tensor(l_iso_i, AR_i, theta_i)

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
    freq_scale = float(case.get('frequency_scale', 3576.4))
    # Frequency scale = cT * pi / L = transverse wave frequency at X point
    # of the homogeneous matrix.  Non-dimensional frequency: omega_bar =
    # omega * L / cT.  At X point for homogeneous matrix, omega_bar = pi.

    results = {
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
            'inclusion_type': case['geometry']['inclusion_type'],
            'center': center,
        },
        'mesh': {
            'nx': nx, 'ny': ny,
            'n_gauss': n_gauss, 'n_sub': n_sub,
            'integration': case['mesh']['integration'],
        },
        'frequency_scale': freq_scale,
        'frequency_scale_definition': 'cT_matrix * pi / L (transverse wave frequency at X point of homogeneous matrix)',
        'nondimensional_frequency': 'omega_bar = omega * L / cT_matrix',
    }

    # ------------------------------------------------------------------
    # Inclusion area via quadrature (N=4, 8, 16 with n_sub=4)
    # ------------------------------------------------------------------
    area_results = []
    for N in [4, 8, 16]:
        area_num, area_exact, rel_err, n_in, n_total = \
            bfs_solver.compute_inclusion_area_from_quadrature(
                N, L, inclusion, n_sub=n_sub, n_gauss=n_gauss)
        area_results.append({
            'N': N,
            'area_numerical': area_num,
            'area_exact': area_exact,
            'relative_error': rel_err,
            'n_subcell_in': n_in,
            'n_subcell_total': n_total,
        })
    results['inclusion_area'] = area_results

    # ------------------------------------------------------------------
    # Assemble global matrices (dense) for the case_C mesh
    # ------------------------------------------------------------------
    K, M, ndof = bfs_solver.assemble_global(
        nx, L, C_matrix, rho_m, L_tensor_m, ell_i_m,
        n_gauss=n_gauss, inclusion=inclusion, n_sub=n_sub,
        use_sparse=False)

    # Sparse assembly for agreement check
    K_sp, M_sp, ndof_sp = bfs_solver.assemble_global(
        nx, L, C_matrix, rho_m, L_tensor_m, ell_i_m,
        n_gauss=n_gauss, inclusion=inclusion, n_sub=n_sub,
        use_sparse=True)

    results['ndof_full'] = int(ndof)
    results['ndof_full_sparse'] = int(ndof_sp)
    results['K_shape'] = [int(K.shape[0]), int(K.shape[1])]
    results['M_shape'] = [int(M.shape[0]), int(M.shape[1])]

    # ------------------------------------------------------------------
    # Wave vectors: Gamma, X, M, generic
    # ------------------------------------------------------------------
    k_points = [
        (0.0, 0.0, 'Gamma'),
        (math.pi / L, 0.0, 'X'),
        (math.pi / L, math.pi / L, 'M'),
        (0.37 * math.pi / L, 0.21 * math.pi / L, 'Generic'),
    ]

    kpoint_results = []

    for kx, ky, klabel in k_points:
        # Dense
        Td, _ = bfs_solver.build_bloch_transformation(
            nx, kx, ky, L, use_sparse=False)
        Kbard, Mbard = bfs_solver.bloch_reduce(
            K, M, Td, use_sparse=False)
        omega2d, omegad, modes_d, info_d = \
            bfs_solver.solve_generalized_eigenproblem(
                Kbard, Mbard, n_modes=n_modes, use_sparse=False)

        # Sparse
        Ts, _ = bfs_solver.build_bloch_transformation(
            nx, kx, ky, L, use_sparse=True)
        Kbars, Mbars = bfs_solver.bloch_reduce(
            K_sp, M_sp, Ts, use_sparse=True)
        omega2s, omegas, modes_s, info_s = \
            bfs_solver.solve_generalized_eigenproblem(
                Kbars, Mbars, n_modes=n_modes, use_sparse=True)

        # --- Dense/sparse agreement ---
        max_diff_omega2 = float(np.max(np.abs(omega2s - omega2d)))
        max_diff_omega = float(np.max(np.abs(omegas - omegad)))

        # --- Zero-mode threshold (relative) ---
        zero_threshold = 1e-6 * float(np.max(omega2d))

        # --- Residuals (dense) ---
        # For zero modes (omega^2 ~ 0), use absolute residual ||K d||.
        # For nonzero modes, use relative residual ||K d - w^2 M d|| / ||K d||.
        max_rel_residual = 0.0
        max_abs_residual_zero = 0.0
        for m in range(min(n_modes, len(omegad))):
            dvec = modes_d[:, m]
            residual = Kbard @ dvec - omega2d[m] * Mbard @ dvec
            res_norm = float(np.linalg.norm(residual))
            if omega2d[m] < zero_threshold:
                max_abs_residual_zero = max(max_abs_residual_zero, res_norm)
            else:
                denom = max(float(np.linalg.norm(Kbard @ dvec)), 1e-30)
                max_rel_residual = max(max_rel_residual, res_norm / denom)

        # --- M-weighted orthogonality (dense) ---
        max_orthogonality = 0.0
        n_mod = min(n_modes, modes_d.shape[1])
        for i in range(n_mod):
            for j in range(n_mod):
                if i != j:
                    orth = abs(np.vdot(modes_d[:, i], Mbard @ modes_d[:, j]))
                    max_orthogonality = max(max_orthogonality, float(orth))

        # --- Zero-mode check at Gamma ---
        n_zero_modes = int(np.sum(omega2d < zero_threshold))
        zero_mode_abs_errors = []
        nonzero_rel_errors = []
        for m in range(len(omegad)):
            if omega2d[m] < zero_threshold:
                zero_mode_abs_errors.append(float(abs(omega2d[m])))
            else:
                # Relative error of sparse vs dense for nonzero modes
                rel_err = abs(omega2s[m] - omega2d[m]) / max(abs(omega2d[m]), 1e-30)
                nonzero_rel_errors.append(float(rel_err))

        kpoint_results.append({
            'label': klabel,
            'max_abs_residual_zero_mode': max_abs_residual_zero,
            'kx': kx,
            'ky': ky,
            'n_modes': n_modes,
            'omega_dense': [float(w) for w in omegad[:n_modes]],
            'omega2_dense': [float(w) for w in omega2d[:n_modes]],
            'omega_sparse': [float(w) for w in omegas[:n_modes]],
            'omega2_sparse': [float(w) for w in omega2s[:n_modes]],
            'max_diff_omega2': max_diff_omega2,
            'max_diff_omega': max_diff_omega,
            'solver_dense': info_d['solver'],
            'solver_sparse': info_s['solver'],
            'max_relative_residual': max_rel_residual,
            'max_m_orthogonality': max_orthogonality,
            'n_zero_modes': n_zero_modes,
            'zero_mode_abs_errors': zero_mode_abs_errors,
            'nonzero_mode_rel_errors_sparse_vs_dense': nonzero_rel_errors,
            'has_inf_or_nan_dense_omega': bool(np.any(np.isinf(omegad)) or np.any(np.isnan(omegad))),
            'has_inf_or_nan_sparse_omega': bool(np.any(np.isinf(omegas)) or np.any(np.isnan(omegas))),
        })

    results['k_points'] = kpoint_results

    # ------------------------------------------------------------------
    # Homogeneous zero-mode check (no inclusion) at Gamma
    # ------------------------------------------------------------------
    K_h, M_h, _ = bfs_solver.assemble_global(
        nx, L, C_matrix, rho_m, L_tensor_m, ell_i_m,
        n_gauss=n_gauss, use_sparse=False)
    T_h, _ = bfs_solver.build_bloch_transformation(
        nx, 0.0, 0.0, L, use_sparse=False)
    Kbar_h, Mbar_h = bfs_solver.bloch_reduce(K_h, M_h, T_h, use_sparse=False)
    omega2_h, omega_h, modes_h, info_h = \
        bfs_solver.solve_generalized_eigenproblem(
            Kbar_h, Mbar_h, n_modes=n_modes, use_sparse=False)

    zero_threshold_h = 1e-6 * float(np.max(omega2_h))
    n_zero_h = int(np.sum(omega2_h < zero_threshold_h))
    zero_abs_errors_h = [float(abs(w2)) for w2 in omega2_h if w2 < zero_threshold_h]
    nonzero_rel_errors_h = []
    for m in range(n_modes):
        if omega2_h[m] >= zero_threshold_h:
            # compare with sparse at Gamma
            K_hs, M_hs, _ = bfs_solver.assemble_global(
                nx, L, C_matrix, rho_m, L_tensor_m, ell_i_m,
                n_gauss=n_gauss, use_sparse=True)
            T_hs, _ = bfs_solver.build_bloch_transformation(
                nx, 0.0, 0.0, L, use_sparse=True)
            Kbar_hs, Mbar_hs = bfs_solver.bloch_reduce(
                K_hs, M_hs, T_hs, use_sparse=True)
            omega2_hs, _, _, info_hs = \
                bfs_solver.solve_generalized_eigenproblem(
                    Kbar_hs, Mbar_hs, n_modes=n_modes, use_sparse=True)
            rel_err = abs(omega2_hs[m] - omega2_h[m]) / max(abs(omega2_h[m]), 1e-30)
            nonzero_rel_errors_h.append(float(rel_err))
            break  # just one comparison is enough

    results['homogeneous_zero_mode_check'] = {
        'n_zero_modes': n_zero_h,
        'zero_mode_abs_errors': zero_abs_errors_h,
        'nonzero_mode_rel_errors': nonzero_rel_errors_h,
    }

    # ------------------------------------------------------------------
    # Sanity: check for Infinity/NaN anywhere in results
    # ------------------------------------------------------------------
    def _check_no_inf_nan(obj, path=''):
        if isinstance(obj, dict):
            for k, v in obj.items():
                _check_no_inf_nan(v, f'{path}.{k}')
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                _check_no_inf_nan(v, f'{path}[{i}]')
        elif isinstance(obj, float):
            if math.isinf(obj) or math.isnan(obj):
                raise ValueError(f'Infinity or NaN found at {path} = {obj}')

    _check_no_inf_nan(results)

    # ------------------------------------------------------------------
    # Write outputs
    # ------------------------------------------------------------------
    import os
    os.makedirs('computational/outputs', exist_ok=True)

    json_path = 'computational/outputs/case_C_benchmark.json'
    txt_path = 'computational/outputs/case_C_benchmark.txt'

    with open(json_path, 'w') as f:
        json.dump(results, f, indent=2)

    # Human-readable report
    lines = []
    lines.append('=' * 72)
    lines.append('Case C Benchmark: Epoxy-YBCO Composite')
    lines.append('=' * 72)
    lines.append('')
    lines.append(f'Description: {case["description"]}')
    lines.append(f'Unit cell size L = {L}')
    lines.append(f'Frequency scale = {freq_scale}')
    lines.append('')
    lines.append('-' * 72)
    lines.append('Materials')
    lines.append('-' * 72)
    lines.append(f'  Matrix:        rho={rho_m}, mu={mu_m:.6e}, lambda={lam_m:.6e},')
    lines.append(f'                 l_iso={l_iso_m}, ell_i={ell_i_m}, AR={AR_m}, theta={theta_m}')
    lines.append(f'                 cT={cT_m:.4f}, cL={cL_m:.4f}')
    lines.append(f'  Inclusion:     rho={rho_i}, mu={mu_i:.6e}, lambda={lam_i:.6e},')
    lines.append(f'                 l_iso={l_iso_i}, ell_i={ell_i_i}, AR={AR_i}, theta={theta_i}')
    lines.append('')
    lines.append('-' * 72)
    lines.append('Geometry')
    lines.append('-' * 72)
    lines.append(f'  Inclusion type: circular, r0/L={r0/L}, r0={r0:.6f}')
    lines.append(f'  Center: {center}')
    lines.append('')
    lines.append('-' * 72)
    lines.append('Mesh / Quadrature')
    lines.append('-' * 72)
    lines.append(f'  nx={nx}, ny={ny}, n_gauss={n_gauss}, n_sub={n_sub}')
    lines.append(f'  Integration: subcell')
    lines.append(f'  Full DOFs: {ndof}')
    lines.append('')
    lines.append('-' * 72)
    lines.append('Inclusion Area (quadrature)')
    lines.append('-' * 72)
    area_exact = math.pi * r0**2
    for ar in area_results:
        lines.append(f"  N={ar['N']:3d}: area_num={ar['area_numerical']:.8f}, "
                     f"area_exact={ar['area_exact']:.8f}, rel_err={ar['relative_error']:.3e}")
    lines.append(f'  Exact circle area: {area_exact:.8f}')
    lines.append('')
    lines.append('-' * 72)
    lines.append('Dispersion (ordered frequencies, n_modes=8)')
    lines.append('-' * 72)
    for kp in kpoint_results:
        lines.append(f"  {kp['label']} (kx={kp['kx']:.4f}, ky={kp['ky']:.4f}):")
        lines.append(f"    omega  = {[f'{w:.6f}' for w in kp['omega_dense']]}")
        lines.append(f"    solver dense={kp['solver_dense']}, sparse={kp['solver_sparse']}")
        lines.append(f"    max_diff_omega2={kp['max_diff_omega2']:.3e}, "
                     f"max_diff_omega={kp['max_diff_omega']:.3e}")
        lines.append(f"    max_rel_residual={kp['max_relative_residual']:.3e}")
        if kp['n_zero_modes'] > 0:
            lines.append(f"    max_abs_residual_zero_mode={kp['max_abs_residual_zero_mode']:.3e}")
        lines.append(f"    max_M_orthogonality={kp['max_m_orthogonality']:.3e}")
        lines.append(f"    n_zero_modes={kp['n_zero_modes']}")
        if kp['n_zero_modes'] > 0:
            lines.append(f"    zero_mode_abs_errors={['%.2e' % e for e in kp['zero_mode_abs_errors']]}")
        lines.append(f"    nonzero_rel_errors_sparse_vs_dense={['%.2e' % e for e in kp['nonzero_mode_rel_errors_sparse_vs_dense']]}")
        lines.append(f"    has_inf_nan_dense={kp['has_inf_or_nan_dense_omega']}, "
                     f"has_inf_nan_sparse={kp['has_inf_or_nan_sparse_omega']}")
        lines.append('')

    lines.append('-' * 72)
    lines.append('Homogeneous Zero-Mode Check (no inclusion, Gamma)')
    lines.append('-' * 72)
    lines.append(f"  n_zero_modes={results['homogeneous_zero_mode_check']['n_zero_modes']}")
    lines.append(f"  zero_mode_abs_errors={['%.2e' % e for e in results['homogeneous_zero_mode_check']['zero_mode_abs_errors']]}")
    lines.append(f"  nonzero_rel_errors={['%.2e' % e for e in results['homogeneous_zero_mode_check']['nonzero_mode_rel_errors']]}")
    lines.append('')
    lines.append('=' * 72)
    lines.append('End of Case C Benchmark')
    lines.append('=' * 72)

    with open(txt_path, 'w') as f:
        f.write('\n'.join(lines) + '\n')

    print(f'Written: {json_path}')
    print(f'Written: {txt_path}')
    print()
    print('Summary:')
    for kp in kpoint_results:
        print(f"  {kp['label']:8s}: omega={[round(w, 2) for w in kp['omega_dense'][:6]]} "
              f"max_diff={kp['max_diff_omega2']:.2e} resid={kp['max_relative_residual']:.2e}")

    return results


if __name__ == '__main__':
    run_case_C()
