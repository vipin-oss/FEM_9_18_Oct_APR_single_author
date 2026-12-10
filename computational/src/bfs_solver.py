#!/usr/bin/env python3
"""
BFS (Bogner-Fox-Schmit) bicubic Hermite finite element solver
for anisotropic strain-gradient elasticity with micro-inertia.

Reconstructed implementation (NOT the recovered original solver -- no
original FEM solver exists in the repository; see FEM_Solver_Provenance.md).

Implements the formulation described in approved Sections 2 and 4:
  - BFS C1-conforming bicubic Hermite element, 32 DOFs/element
  - Classical stiffness Kc = int Bc^T C Bc dOmega
  - Gradient stiffness Kg = (1/10) sum_kl L_kl int Bgk^T C Bgl dOmega
  - Classical mass M0 = rho int N^T N dOmega
  - Gradient mass Mg = rho sum_k int (dN/dxk)^T (dN/dxk) dOmega
  - M = M0 + ell_i^2 Mg
  - Bloch transformation T(k), reduced matrices Kbar = T^H K T, Mbar = T^H M T
  - Generalised eigenproblem: Kbar d = omega^2 Mbar d

Uses numpy only (no scipy). Dense Cholesky-based generalized eigensolver.

Author: reconstructed for Stage 4 verification
"""

import json
import math
import numpy as np


# ---------------------------------------------------------------------------
# 1D cubic Hermite basis on [-1, 1]
# Four basis functions:
#   H1: value at -1   H2: derivative at -1
#   H3: value at  1   H4: derivative at  1
# ---------------------------------------------------------------------------

def hermite1d(xi):
    """
    Evaluate the four 1D cubic Hermite basis functions and their
    first and second derivatives at a point xi in [-1, 1].

    Returns:
        H  : (4,) array of basis values
        Hp : (4,) array of first derivatives dH/dxi
        Hpp: (4,) array of second derivatives d2H/dxi2
    """
    x = xi
    x2 = x * x
    x3 = x2 * x

    # H1 = (1/4)(x-1)^2 (x+2) = (1/4)(x^3 - 3x + 2)
    H1 = 0.25 * (x3 - 3.0 * x + 2.0)
    H1p = 0.75 * (x2 - 1.0)
    H1pp = 1.5 * x

    # H2 = (1/4)(x-1)^2 (x+1) = (1/4)(x^3 - x^2 - x + 1)
    H2 = 0.25 * (x3 - x2 - x + 1.0)
    H2p = 0.25 * (3.0 * x2 - 2.0 * x - 1.0)
    H2pp = 0.5 * (3.0 * x - 1.0)

    # H3 = (1/4)(x+1)^2 (2-x) = (1/4)(-x^3 + 3x + 2)
    H3 = 0.25 * (-x3 + 3.0 * x + 2.0)
    H3p = -0.75 * (x2 - 1.0)
    H3pp = -1.5 * x

    # H4 = (1/4)(x+1)^2 (x-1) = (1/4)(x^3 + x^2 - x - 1)
    H4 = 0.25 * (x3 + x2 - x - 1.0)
    H4p = 0.25 * (3.0 * x2 + 2.0 * x - 1.0)
    H4pp = 0.5 * (3.0 * x + 1.0)

    H = np.array([H1, H2, H3, H4])
    Hp = np.array([H1p, H2p, H3p, H4p])
    Hpp = np.array([H1pp, H2pp, H3pp, H4pp])
    return H, Hp, Hpp


# Corner signs: vertex index 0..3 maps to (xi, eta) in {-1,+1}^2
#   v=0: (-1,-1)  v=1: (+1,-1)  v=2: (+1,+1)  v=3: (-1,+1)
_CORNER_XI = np.array([-1.0, 1.0, 1.0, -1.0])
_CORNER_ETA = np.array([-1.0, -1.0, 1.0, 1.0])

# Integer corner offsets for assembly (element ei,ej -> global node)
_CORNER_XI_INT = np.array([0, 1, 1, 0])
_CORNER_ETA_INT = np.array([0, 0, 1, 1])


def _value_basis_idx(coord):
    """Index of 1D value basis: H1 (idx 0) at coord=-1, H3 (idx 2) at coord=+1."""
    return 0 if coord < 0 else 2


def _deriv_basis_idx(coord):
    """Index of 1D derivative basis: H2 (idx 1) at coord=-1, H4 (idx 3) at coord=+1."""
    return 1 if coord < 0 else 3


def bfs_shape_functions(xi, eta, ax, ay):
    """
    Evaluate the 16 BFS shape functions and their spatial derivatives
    at a point (xi, eta) in the reference element [-1,1]^2.

    The element has physical half-widths ax (x-direction) and ay (y-direction).
    Mapping: x = x0 + ax*xi, y = y0 + ay*eta, det(J) = ax*ay.

    The 16 shape functions are ordered by vertex (0..3) and DOF type:
        0: value, 1: d/dx, 2: d/dy, 3: d2/dxdy
    with stride 4 per vertex.

    Physical scaling (Kronecker-delta properties for physical DOFs
    [u, du/dx, du/dy, d2u/dxdy]):
        N_value      = h_v(xi) * h_v(eta)
        N_dx         = ax * h_d(xi) * h_v(eta)      -> dN_dx/dx = h_d'(xi)*h_v(eta)
        N_dy         = ay * h_v(xi) * h_d(eta)      -> dN_dy/dy = h_v(xi)*h_d'(eta)
        N_dxy        = ax*ay * h_d(xi) * h_d(eta)   -> d2N_dxy/dxdy = h_d'(xi)*h_d'(eta)

    Returns:
        N, Nx, Ny, Nxx, Nxy, Nyy : (16,) arrays
        detJ : float, Jacobian determinant = ax*ay
    """
    Hx, Hxp, Hxpp = hermite1d(xi)
    Hy, Hyp, Hypp = hermite1d(eta)

    inv_ax = 1.0 / ax
    inv_ay = 1.0 / ay

    N = np.zeros(16)
    Nx = np.zeros(16)
    Ny = np.zeros(16)
    Nxx = np.zeros(16)
    Nxy = np.zeros(16)
    Nyy = np.zeros(16)

    for v in range(4):
        xi_c = _CORNER_XI[v]
        eta_c = _CORNER_ETA[v]
        # Separate basis indices for xi and eta directions (vertices 1,3
        # have different signs for xi and eta)
        vi_xi = _value_basis_idx(xi_c)
        di_xi = _deriv_basis_idx(xi_c)
        vi_eta = _value_basis_idx(eta_c)
        di_eta = _deriv_basis_idx(eta_c)
        base = 4 * v

        hv_xi = Hx[vi_xi]
        hd_xi = Hx[di_xi]
        hvp_xi = Hxp[vi_xi]
        hdp_xi = Hxp[di_xi]
        hvpp_xi = Hxpp[vi_xi]
        hdpp_xi = Hxpp[di_xi]

        hv_eta = Hy[vi_eta]
        hd_eta = Hy[di_eta]
        hvp_eta = Hyp[vi_eta]
        hdp_eta = Hyp[di_eta]
        hvpp_eta = Hypp[vi_eta]
        hdpp_eta = Hypp[di_eta]

        # --- Value DOF (p=0): N = hv(xi) * hv(eta) ---
        N[base] = hv_xi * hv_eta
        Nx[base] = hvp_xi * hv_eta * inv_ax
        Ny[base] = hv_xi * hvp_eta * inv_ay
        Nxx[base] = hvpp_xi * hv_eta * inv_ax * inv_ax
        Nxy[base] = hvp_xi * hvp_eta * inv_ax * inv_ay
        Nyy[base] = hv_xi * hvpp_eta * inv_ay * inv_ay

        # --- x-derivative DOF (p=1): N = ax * hd(xi) * hv(eta) ---
        N[base + 1] = ax * hd_xi * hv_eta
        Nx[base + 1] = hdp_xi * hv_eta
        Ny[base + 1] = ax * hd_xi * hvp_eta * inv_ay
        Nxx[base + 1] = hdpp_xi * hv_eta * inv_ax
        Nxy[base + 1] = hdp_xi * hvp_eta * inv_ay
        Nyy[base + 1] = ax * hd_xi * hvpp_eta * inv_ay * inv_ay

        # --- y-derivative DOF (p=2): N = ay * hv(xi) * hd(eta) ---
        N[base + 2] = ay * hv_xi * hd_eta
        Nx[base + 2] = ay * hvp_xi * hd_eta * inv_ax
        Ny[base + 2] = hv_xi * hdp_eta
        Nxx[base + 2] = ay * hvpp_xi * hd_eta * inv_ax * inv_ax
        Nxy[base + 2] = hvp_xi * hdp_eta * inv_ax
        Nyy[base + 2] = hv_xi * hdpp_eta * inv_ay

        # --- mixed derivative DOF (p=3): N = ax*ay * hd(xi) * hd(eta) ---
        N[base + 3] = ax * ay * hd_xi * hd_eta
        Nx[base + 3] = ay * hdp_xi * hd_eta
        Ny[base + 3] = ax * hd_xi * hdp_eta
        Nxx[base + 3] = (ay / ax) * hdpp_xi * hd_eta
        Nxy[base + 3] = hdp_xi * hdp_eta
        Nyy[base + 3] = (ax / ay) * hd_xi * hdpp_eta

    detJ = ax * ay
    return N, Nx, Ny, Nxx, Nxy, Nyy, detJ


def bfs_strain_matrices(xi, eta, ax, ay):
    """
    Compute the strain-displacement matrix Bc (3x32) and the
    strain-gradient matrices Bg1, Bg2 (3x32 each) at a Gauss point.

    Engineering strain vector:  eps = [eps11, eps22, gamma12]^T
        eps11 = du1/dx,  eps22 = du2/dy,  gamma12 = du1/dy + du2/dx

    Engineering gradient vectors:
        eta_1 = [d eps11/dx, d eps22/dx, 2 d eps12/dx]^T = Bg1 d
        eta_2 = [d eps11/dy, d eps22/dy, 2 d eps12/dy]^T = Bg2 d

    DOF ordering per node (8 DOFs):
        [u1, du1/dx, du1/dy, d2u1/dxdy, u2, du2/dx, du2/dy, d2u2/dxdy]

    Returns:
        Bc  : (3, 32)
        Bg1 : (3, 32)
        Bg2 : (3, 32)
    """
    N, Nx, Ny, Nxx, Nxy, Nyy, _ = bfs_shape_functions(xi, eta, ax, ay)

    Bc = np.zeros((3, 32))
    Bg1 = np.zeros((3, 32))
    Bg2 = np.zeros((3, 32))

    for v in range(4):
        base = 8 * v
        s = 4 * v  # shape function index offset within the 16 shape functions

        # ---- u1 DOFs (columns base+0 .. base+3) ----
        Bc[0, base + 0] = Nx[s + 0]
        Bc[0, base + 1] = Nx[s + 1]
        Bc[0, base + 2] = Nx[s + 2]
        Bc[0, base + 3] = Nx[s + 3]
        Bc[2, base + 0] = Ny[s + 0]
        Bc[2, base + 1] = Ny[s + 1]
        Bc[2, base + 2] = Ny[s + 2]
        Bc[2, base + 3] = Ny[s + 3]

        Bg1[0, base + 0] = Nxx[s + 0]
        Bg1[0, base + 1] = Nxx[s + 1]
        Bg1[0, base + 2] = Nxx[s + 2]
        Bg1[0, base + 3] = Nxx[s + 3]
        Bg1[2, base + 0] = Nxy[s + 0]
        Bg1[2, base + 1] = Nxy[s + 1]
        Bg1[2, base + 2] = Nxy[s + 2]
        Bg1[2, base + 3] = Nxy[s + 3]

        Bg2[0, base + 0] = Nxy[s + 0]
        Bg2[0, base + 1] = Nxy[s + 1]
        Bg2[0, base + 2] = Nxy[s + 2]
        Bg2[0, base + 3] = Nxy[s + 3]

        # ---- u2 DOFs (columns base+4 .. base+7) ----
        Bc[1, base + 4] = Ny[s + 0]
        Bc[1, base + 5] = Ny[s + 1]
        Bc[1, base + 6] = Ny[s + 2]
        Bc[1, base + 7] = Ny[s + 3]
        Bc[2, base + 4] = Nx[s + 0]
        Bc[2, base + 5] = Nx[s + 1]
        Bc[2, base + 6] = Nx[s + 2]
        Bc[2, base + 7] = Nx[s + 3]

        Bg1[1, base + 4] = Nxy[s + 0]
        Bg1[1, base + 5] = Nxy[s + 1]
        Bg1[1, base + 6] = Nxy[s + 2]
        Bg1[1, base + 7] = Nxy[s + 3]
        Bg1[2, base + 4] += Nxx[s + 0]
        Bg1[2, base + 5] += Nxx[s + 1]
        Bg1[2, base + 6] += Nxx[s + 2]
        Bg1[2, base + 7] += Nxx[s + 3]

        Bg2[1, base + 4] = Nyy[s + 0]
        Bg2[1, base + 5] = Nyy[s + 1]
        Bg2[1, base + 6] = Nyy[s + 2]
        Bg2[1, base + 7] = Nyy[s + 3]
        Bg2[2, base + 0] += Nyy[s + 0]
        Bg2[2, base + 1] += Nyy[s + 1]
        Bg2[2, base + 2] += Nyy[s + 2]
        Bg2[2, base + 3] += Nyy[s + 3]
        Bg2[2, base + 4] += Nxy[s + 0]
        Bg2[2, base + 5] += Nxy[s + 1]
        Bg2[2, base + 6] += Nxy[s + 2]
        Bg2[2, base + 7] += Nxy[s + 3]

    return Bc, Bg1, Bg2


def isotropic_C_eng(lam, mu):
    """
    Engineering constitutive matrix for isotropic plane strain.

    C_eng = [[lam+2mu, lam,     0   ],
             [lam,     lam+2mu, 0   ],
             [0,       0,       mu  ]]
    """
    return np.array([
        [lam + 2.0 * mu, lam,          0.0],
        [lam,            lam + 2.0 * mu, 0.0],
        [0.0,            0.0,            mu]
    ])


def rotated_length_tensor(l_iso, AR, theta_deg):
    """
    Return the rotated characteristic-length tensor L(theta) in the global frame.

    L(theta) = R^T L0 R, with passive rotation R(theta).
    Positive theta = clockwise rotation of principal axes.
    """
    l1sq = l_iso ** 2 * AR
    l2sq = l_iso ** 2 / AR
    th = math.radians(theta_deg)
    c, s = math.cos(th), math.sin(th)
    L11 = l1sq * c * c + l2sq * s * s
    L22 = l1sq * s * s + l2sq * c * c
    L12 = (l2sq - l1sq) * c * s
    return np.array([[L11, L12], [L12, L22]])


def element_matrices(ax, ay, C, rho, L_tensor, ell_i, n_gauss=4):
    """
    Compute element stiffness and mass matrices for a single BFS element.

    Returns:
        Ke, Me, Kc, Kg, M0, Mg  all (32, 32)
    """
    gx, gw = np.polynomial.legendre.leggauss(n_gauss)

    Kc = np.zeros((32, 32))
    Kg = np.zeros((32, 32))
    M0 = np.zeros((32, 32))
    Mg = np.zeros((32, 32))

    for i in range(n_gauss):
        for j in range(n_gauss):
            xi = gx[i]
            eta = gx[j]
            w = gw[i] * gw[j]

            Bc, Bg1, Bg2 = bfs_strain_matrices(xi, eta, ax, ay)
            _, _, _, _, _, _, detJ = bfs_shape_functions(xi, eta, ax, ay)

            Kc += w * detJ * (Bc.T @ C @ Bc)

            for k in range(2):
                Bgk = Bg1 if k == 0 else Bg2
                for l in range(2):
                    Bgl = Bg1 if l == 0 else Bg2
                    Kg += (w * detJ / 10.0) * L_tensor[k, l] * (Bgk.T @ C @ Bgl)

            N, Nx, Ny, _, _, _, _ = bfs_shape_functions(xi, eta, ax, ay)

            # Nmat: (2, 32) mapping DOFs to [u1, u2] at the point
            Nmat = np.zeros((2, 32))
            for v in range(4):
                base = 8 * v
                s = 4 * v
                Nmat[0, base + 0] = N[s + 0]
                Nmat[0, base + 1] = N[s + 1]
                Nmat[0, base + 2] = N[s + 2]
                Nmat[0, base + 3] = N[s + 3]
                Nmat[1, base + 4] = N[s + 0]
                Nmat[1, base + 5] = N[s + 1]
                Nmat[1, base + 6] = N[s + 2]
                Nmat[1, base + 7] = N[s + 3]

            M0 += w * detJ * rho * (Nmat.T @ Nmat)

            # Gradient mass: Mg = rho sum_k int (dN/dxk)^T (dN/dxk) dOmega
            # Kinetic energy: (1/2) rho ell_i^2 int (|grad u1|^2 + |grad u2|^2) dOmega
            # NO cross-terms between u1 and u2 gradients.
            # Build separate gradient vectors for u1 and u2 DOFs.
            dNdx_u1 = np.zeros(32)
            dNdy_u1 = np.zeros(32)
            dNdx_u2 = np.zeros(32)
            dNdy_u2 = np.zeros(32)
            for v in range(4):
                base = 8 * v
                s = 4 * v
                # u1 DOFs: base+0..base+3
                dNdx_u1[base + 0:base + 4] = Nx[s:s + 4]
                dNdy_u1[base + 0:base + 4] = Ny[s:s + 4]
                # u2 DOFs: base+4..base+7
                dNdx_u2[base + 4:base + 8] = Nx[s:s + 4]
                dNdy_u2[base + 4:base + 8] = Ny[s:s + 4]
            Mg += w * detJ * rho * (
                np.outer(dNdx_u1, dNdx_u1) + np.outer(dNdy_u1, dNdy_u1) +
                np.outer(dNdx_u2, dNdx_u2) + np.outer(dNdy_u2, dNdy_u2)
            )

    Ke = Kc + Kg
    Me = M0 + ell_i ** 2 * Mg
    return Ke, Me, Kc, Kg, M0, Mg


def global_dof_number(node_i, node_j, N, comp):
    """
    Global DOF number for node (node_i, node_j) on an NxN mesh.
    node_i: index in x-direction (0..N), node_j: index in y-direction (0..N)
    comp: 0..7 (u1, du1/dx, du1/dy, d2u1/dxdy, u2, du2/dx, du2/dy, d2u2/dxdy)
    """
    n = node_i * (N + 1) + node_j
    return 8 * n + comp


def assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss=4):
    """
    Assemble global stiffness and mass matrices for an NxN mesh of
    BFS elements on a square cell [0,L]x[0,L].

    Returns:
        K : (ndof, ndof) global stiffness
        M : (ndof, ndof) global mass
        ndof : total number of DOFs = 8*(N+1)^2
    """
    ndof = 8 * (N + 1) ** 2
    K = np.zeros((ndof, ndof))
    M = np.zeros((ndof, ndof))

    h = L / N
    ax = ay = h / 2.0

    for ei in range(N):
        for ej in range(N):
            Ke, Me, _, _, _, _ = element_matrices(ax, ay, C, rho, L_tensor, ell_i, n_gauss)
            for lv in range(4):
                gi = ei + _CORNER_XI_INT[lv]
                gj = ej + _CORNER_ETA_INT[lv]
                for cp in range(8):
                    gdof = global_dof_number(gi, gj, N, cp)
                    ldof = 8 * lv + cp
                    for lp2 in range(4):
                        gi2 = ei + _CORNER_XI_INT[lp2]
                        gj2 = ej + _CORNER_ETA_INT[lp2]
                        for cp2 in range(8):
                            gdof2 = global_dof_number(gi2, gj2, N, cp2)
                            ldof2 = 8 * lp2 + cp2
                            K[gdof, gdof2] += Ke[ldof, ldof2]
                            M[gdof, gdof2] += Me[ldof, ldof2]

    return K, M, ndof


def build_bloch_transformation(N, kx, ky, L):
    """
    Build the Bloch transformation matrix T(k) of size (ndof_full, ndof_reduced).

    ndof_full   = 8*(N+1)^2
    ndof_reduced = 8*N^2

    Master nodes (independent DOFs):
      - Interior:   i=1..N-1, j=1..N-1     -> (N-1)^2 nodes
      - Left face:  i=0,   j=0..N-1         -> N nodes
      - Bottom face: i=1..N-1, j=0          -> N-1 nodes
    Total: N^2 nodes -> 8N^2 DOFs

    Slave nodes:
      - Right face (x=L):   (N, j) <- (0, j)   with phase exp(i*kx*L)
      - Top face (y=L):     (i, N) <- (i, 0)   with phase exp(i*ky*L)
      - Corner (N,N):       <- (0, 0) with phase exp(i*(kx+ky)*L)

    Returns:
        T : (ndof_full, ndof_reduced) complex matrix
        master_dofs : list of global DOF numbers that are independent
    """
    ndof_full = 8 * (N + 1) ** 2
    ndof_reduced = 8 * N ** 2

    T = np.zeros((ndof_full, ndof_reduced), dtype=complex)

    master_dofs = []

    # 1. Interior nodes
    for i in range(1, N):
        for j in range(1, N):
            for cp in range(8):
                master_dofs.append(global_dof_number(i, j, N, cp))

    # 2. Left face (master for x): i=0, j=0..N-1
    for j in range(N):
        for cp in range(8):
            master_dofs.append(global_dof_number(0, j, N, cp))

    # 3. Bottom face (master for y): i=1..N-1, j=0
    for i in range(1, N):
        for cp in range(8):
            master_dofs.append(global_dof_number(i, 0, N, cp))

    assert len(master_dofs) == ndof_reduced, \
        f"Expected {ndof_reduced} master DOFs, got {len(master_dofs)}"

    gdof_to_reduced = {gdof: idx for idx, gdof in enumerate(master_dofs)}

    for idx, gdof in enumerate(master_dofs):
        T[gdof, idx] = 1.0

    phase_x = np.exp(1j * kx * L)
    phase_y = np.exp(1j * ky * L)
    phase_xy = phase_x * phase_y

    # Right face slaves: (N, j) <- (0, j) with phase_x, for j=0..N-1
    for j in range(N):
        for cp in range(8):
            sg = global_dof_number(N, j, N, cp)
            mg = global_dof_number(0, j, N, cp)
            T[sg, gdof_to_reduced[mg]] = phase_x

    # Corner (N,N): <- (0,0) with phase_xy
    for cp in range(8):
        sg = global_dof_number(N, N, N, cp)
        mg = global_dof_number(0, 0, N, cp)
        T[sg, gdof_to_reduced[mg]] = phase_xy

    # Top face slaves: (i, N) <- (i, 0) with phase_y, for i=0..N-1
    for i in range(N):
        for cp in range(8):
            sg = global_dof_number(i, N, N, cp)
            mg = global_dof_number(i, 0, N, cp)
            T[sg, gdof_to_reduced[mg]] = phase_y

    return T, master_dofs


def bloch_reduce(K, M, T):
    """
    Apply Bloch reduction: Kbar = T^H K T, Mbar = T^H M T.
    """
    Kbar = T.conj().T @ K @ T
    Mbar = T.conj().T @ M @ T
    return Kbar, Mbar


def solve_generalized_eigenproblem(Kbar, Mbar, n_modes=None):
    """
    Solve Kbar d = omega^2 Mbar d via Cholesky factorisation of Mbar.
    """
    n = Kbar.shape[0]
    if n_modes is None:
        n_modes = n

    try:
        Lchol = np.linalg.cholesky(Mbar)
    except np.linalg.LinAlgError:
        Lchol = np.linalg.cholesky(Mbar + 1e-10 * np.eye(n, dtype=complex))

    Y = np.linalg.solve(Lchol, np.eye(n, dtype=complex))
    A = Y @ Kbar @ Y.conj().T
    omega2, Z = np.linalg.eigh(A)
    modes_reduced = Y.conj().T @ Z

    idx = np.argsort(omega2)
    omega2 = omega2[idx][:n_modes]
    modes_reduced = modes_reduced[:, idx][:, :n_modes]
    omega = np.sqrt(np.maximum(omega2, 0.0))

    return omega2, omega, modes_reduced


def full_cell_eigenvectors(modes_reduced, T):
    """Map reduced eigenvectors back to full-cell DOFs: d_full = T @ d_reduced."""
    return T @ modes_reduced


def mass_weighted_mac(d1, d2, M_full):
    """
    Mass-weighted MAC between two full-cell eigenvectors.
    Invariant under arbitrary complex phase.
    """
    d1H_M_d2 = np.vdot(d1, M_full @ d2)
    d1H_M_d1 = np.vdot(d1, M_full @ d1).real
    d2H_M_d2 = np.vdot(d2, M_full @ d2).real
    if d1H_M_d1 < 1e-14 or d2H_M_d2 < 1e-14:
        return 0.0
    return abs(d1H_M_d2) ** 2 / (d1H_M_d1 * d2H_M_d2)


def dispersion_path(N, L, C, rho, L_tensor, ell_i, k_points, n_gauss=4,
                    n_modes=None):
    """
    Compute dispersion along a list of k-points.
    Assembles K, M once; applies Bloch reduction at each k.
    """
    K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss)
    results = []
    for kx, ky in k_points:
        T, _ = build_bloch_transformation(N, kx, ky, L)
        Kbar, Mbar = bloch_reduce(K, M, T)
        omega2, omega, modes = solve_generalized_eigenproblem(Kbar, Mbar, n_modes)
        results.append({
            'kx': kx, 'ky': ky,
            'omega2': omega2, 'omega': omega,
            'modes_reduced': modes, 'T': T,
            'K_full': K, 'M_full': M
        })
    return results


def exact_folded_spectrum(kx, ky, L, cT, cL, L_tensor, ell_i, nmax):
    """
    Exact folded homogeneous Bloch spectrum for benchmarking.

    omega_alpha^2(k) = c_alpha^2 * |q|^2 * [1 + q^T L q / 10] / [1 + ell_i^2 |q|^2]
    """
    out = []
    for m in range(-nmax, nmax + 1):
        for n in range(-nmax, nmax + 1):
            qx = kx + 2.0 * math.pi * m / L
            qy = ky + 2.0 * math.pi * n / L
            q2 = qx * qx + qy * qy
            qLq = (L_tensor[0, 0] * qx * qx +
                   2.0 * L_tensor[0, 1] * qx * qy +
                   L_tensor[1, 1] * qy * qy)
            F = 1.0 + qLq / 10.0
            denom = 1.0 + ell_i ** 2 * q2
            wT = cT * math.sqrt(q2 * F / denom)
            wL = cL * math.sqrt(q2 * F / denom)
            out.append((wT, f"T({m},{n})"))
            out.append((wL, f"L({m},{n})"))
    out.sort(key=lambda r: r[0])
    return out
