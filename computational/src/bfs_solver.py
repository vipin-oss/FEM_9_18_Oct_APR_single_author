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

Supports both homogeneous and heterogeneous elements. For heterogeneous
elements intersected by a circular inclusion, subcell integration is used
with material properties evaluated at each subcells' integration points.

Uses numpy and scipy (sparse eigensolver for large meshes).

Author: reconstructed for Stage 4 verification
"""

import json
import math
import numpy as np

try:
    import scipy.sparse as sp
    import scipy.sparse.linalg as spla
    from scipy.linalg import eigh as scipy_eigh
    HAS_SCIPY = True
except ImportError:
    HAS_SCIPY = False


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

    N_out = np.zeros(16)
    Nx_out = np.zeros(16)
    Ny_out = np.zeros(16)
    Nxx_out = np.zeros(16)
    Nxy_out = np.zeros(16)
    Nyy_out = np.zeros(16)

    # Vertex 0: (-1, -1)
    v = 0
    xi_c = -1.0
    eta_c = -1.0
    vi_xi = 0
    di_xi = 1
    vi_eta = 0
    di_eta = 1
    base = 0
    hv_xi = Hx[vi_xi]; hd_xi = Hx[di_xi]; hvp_xi = Hxp[vi_xi]; hdp_xi = Hxp[di_xi]
    hvpp_xi = Hxpp[vi_xi]; hdpp_xi = Hxpp[di_xi]
    hv_eta = Hy[vi_eta]; hd_eta = Hy[di_eta]; hvp_eta = Hyp[vi_eta]; hdp_eta = Hyp[di_eta]
    hvpp_eta = Hypp[vi_eta]; hdpp_eta = Hypp[di_eta]
    N_out[base] = hv_xi * hv_eta
    Nx_out[base] = hvp_xi * hv_eta * inv_ax
    Ny_out[base] = hv_xi * hvp_eta * inv_ay
    Nxx_out[base] = hvpp_xi * hv_eta * inv_ax * inv_ax
    Nxy_out[base] = hvp_xi * hvp_eta * inv_ax * inv_ay
    Nyy_out[base] = hv_xi * hvpp_eta * inv_ay * inv_ay
    N_out[base + 1] = ax * hd_xi * hv_eta
    Nx_out[base + 1] = hdp_xi * hv_eta
    Ny_out[base + 1] = ax * hd_xi * hvp_eta * inv_ay
    Nxx_out[base + 1] = hdpp_xi * hv_eta * inv_ax
    Nxy_out[base + 1] = hdp_xi * hvp_eta * inv_ay
    Nyy_out[base + 1] = ax * hd_xi * hvpp_eta * inv_ay * inv_ay
    N_out[base + 2] = ay * hv_xi * hd_eta
    Nx_out[base + 2] = ay * hvp_xi * hd_eta * inv_ax
    Ny_out[base + 2] = hv_xi * hdp_eta
    Nxx_out[base + 2] = ay * hvpp_xi * hd_eta * inv_ax * inv_ax
    Nxy_out[base + 2] = hvp_xi * hdp_eta * inv_ax
    Nyy_out[base + 2] = hv_xi * hdpp_eta * inv_ay
    N_out[base + 3] = ax * ay * hd_xi * hd_eta
    Nx_out[base + 3] = ay * hdp_xi * hd_eta
    Ny_out[base + 3] = ax * hd_xi * hdp_eta
    Nxx_out[base + 3] = (ay / ax) * hdpp_xi * hd_eta
    Nxy_out[base + 3] = hdp_xi * hdp_eta
    Nyy_out[base + 3] = (ax / ay) * hd_xi * hdpp_eta

    # Vertex 1: (+1, -1)
    v = 1
    xi_c = 1.0
    eta_c = -1.0
    vi_xi = 2
    di_xi = 3
    vi_eta = 0
    di_eta = 1
    base = 4
    hv_xi = Hx[vi_xi]; hd_xi = Hx[di_xi]; hvp_xi = Hxp[vi_xi]; hdp_xi = Hxp[di_xi]
    hvpp_xi = Hxpp[vi_xi]; hdpp_xi = Hxpp[di_xi]
    hv_eta = Hy[vi_eta]; hd_eta = Hy[di_eta]; hvp_eta = Hyp[vi_eta]; hdp_eta = Hyp[di_eta]
    hvpp_eta = Hypp[vi_eta]; hdpp_eta = Hypp[di_eta]
    N_out[base] = hv_xi * hv_eta
    Nx_out[base] = hvp_xi * hv_eta * inv_ax
    Ny_out[base] = hv_xi * hvp_eta * inv_ay
    Nxx_out[base] = hvpp_xi * hv_eta * inv_ax * inv_ax
    Nxy_out[base] = hvp_xi * hvp_eta * inv_ax * inv_ay
    Nyy_out[base] = hv_xi * hvpp_eta * inv_ay * inv_ay
    N_out[base + 1] = ax * hd_xi * hv_eta
    Nx_out[base + 1] = hdp_xi * hv_eta
    Ny_out[base + 1] = ax * hd_xi * hvp_eta * inv_ay
    Nxx_out[base + 1] = hdpp_xi * hv_eta * inv_ax
    Nxy_out[base + 1] = hdp_xi * hvp_eta * inv_ay
    Nyy_out[base + 1] = ax * hd_xi * hvpp_eta * inv_ay * inv_ay
    N_out[base + 2] = ay * hv_xi * hd_eta
    Nx_out[base + 2] = ay * hvp_xi * hd_eta * inv_ax
    Ny_out[base + 2] = hv_xi * hdp_eta
    Nxx_out[base + 2] = ay * hvpp_xi * hd_eta * inv_ax * inv_ax
    Nxy_out[base + 2] = hvp_xi * hdp_eta * inv_ax
    Nyy_out[base + 2] = hv_xi * hdpp_eta * inv_ay
    N_out[base + 3] = ax * ay * hd_xi * hd_eta
    Nx_out[base + 3] = ay * hdp_xi * hd_eta
    Ny_out[base + 3] = ax * hd_xi * hdp_eta
    Nxx_out[base + 3] = (ay / ax) * hdpp_xi * hd_eta
    Nxy_out[base + 3] = hdp_xi * hdp_eta
    Nyy_out[base + 3] = (ax / ay) * hd_xi * hdpp_eta

    # Vertex 2: (+1, +1)
    v = 2
    xi_c = 1.0
    eta_c = 1.0
    vi_xi = 2
    di_xi = 3
    vi_eta = 2
    di_eta = 3
    base = 8
    hv_xi = Hx[vi_xi]; hd_xi = Hx[di_xi]; hvp_xi = Hxp[vi_xi]; hdp_xi = Hxp[di_xi]
    hvpp_xi = Hxpp[vi_xi]; hdpp_xi = Hxpp[di_xi]
    hv_eta = Hy[vi_eta]; hd_eta = Hy[di_eta]; hvp_eta = Hyp[vi_eta]; hdp_eta = Hyp[di_eta]
    hvpp_eta = Hypp[vi_eta]; hdpp_eta = Hypp[di_eta]
    N_out[base] = hv_xi * hv_eta
    Nx_out[base] = hvp_xi * hv_eta * inv_ax
    Ny_out[base] = hv_xi * hvp_eta * inv_ay
    Nxx_out[base] = hvpp_xi * hv_eta * inv_ax * inv_ax
    Nxy_out[base] = hvp_xi * hvp_eta * inv_ax * inv_ay
    Nyy_out[base] = hv_xi * hvpp_eta * inv_ay * inv_ay
    N_out[base + 1] = ax * hd_xi * hv_eta
    Nx_out[base + 1] = hdp_xi * hv_eta
    Ny_out[base + 1] = ax * hd_xi * hvp_eta * inv_ay
    Nxx_out[base + 1] = hdpp_xi * hv_eta * inv_ax
    Nxy_out[base + 1] = hdp_xi * hvp_eta * inv_ay
    Nyy_out[base + 1] = ax * hd_xi * hvpp_eta * inv_ay * inv_ay
    N_out[base + 2] = ay * hv_xi * hd_eta
    Nx_out[base + 2] = ay * hvp_xi * hd_eta * inv_ax
    Ny_out[base + 2] = hv_xi * hdp_eta
    Nxx_out[base + 2] = ay * hvpp_xi * hd_eta * inv_ax * inv_ax
    Nxy_out[base + 2] = hvp_xi * hdp_eta * inv_ax
    Nyy_out[base + 2] = hv_xi * hdpp_eta * inv_ay
    N_out[base + 3] = ax * ay * hd_xi * hd_eta
    Nx_out[base + 3] = ay * hdp_xi * hd_eta
    Ny_out[base + 3] = ax * hd_xi * hdp_eta
    Nxx_out[base + 3] = (ay / ax) * hdpp_xi * hd_eta
    Nxy_out[base + 3] = hdp_xi * hdp_eta
    Nyy_out[base + 3] = (ax / ay) * hd_xi * hdpp_eta

    # Vertex 3: (-1, +1)
    v = 3
    xi_c = -1.0
    eta_c = 1.0
    vi_xi = 0
    di_xi = 1
    vi_eta = 2
    di_eta = 3
    base = 12
    hv_xi = Hx[vi_xi]; hd_xi = Hx[di_xi]; hvp_xi = Hxp[vi_xi]; hdp_xi = Hxp[di_xi]
    hvpp_xi = Hxpp[vi_xi]; hdpp_xi = Hxpp[di_xi]
    hv_eta = Hy[vi_eta]; hd_eta = Hy[di_eta]; hvp_eta = Hyp[vi_eta]; hdp_eta = Hyp[di_eta]
    hvpp_eta = Hypp[vi_eta]; hdpp_eta = Hypp[di_eta]
    N_out[base] = hv_xi * hv_eta
    Nx_out[base] = hvp_xi * hv_eta * inv_ax
    Ny_out[base] = hv_xi * hvp_eta * inv_ay
    Nxx_out[base] = hvpp_xi * hv_eta * inv_ax * inv_ax
    Nxy_out[base] = hvp_xi * hvp_eta * inv_ax * inv_ay
    Nyy_out[base] = hv_xi * hvpp_eta * inv_ay * inv_ay
    N_out[base + 1] = ax * hd_xi * hv_eta
    Nx_out[base + 1] = hdp_xi * hv_eta
    Ny_out[base + 1] = ax * hd_xi * hvp_eta * inv_ay
    Nxx_out[base + 1] = hdpp_xi * hv_eta * inv_ax
    Nxy_out[base + 1] = hdp_xi * hvp_eta * inv_ay
    Nyy_out[base + 1] = ax * hd_xi * hvpp_eta * inv_ay * inv_ay
    N_out[base + 2] = ay * hv_xi * hd_eta
    Nx_out[base + 2] = ay * hvp_xi * hd_eta * inv_ax
    Ny_out[base + 2] = hv_xi * hdp_eta
    Nxx_out[base + 2] = ay * hvpp_xi * hd_eta * inv_ax * inv_ax
    Nxy_out[base + 2] = hvp_xi * hdp_eta * inv_ax
    Nyy_out[base + 2] = hv_xi * hdpp_eta * inv_ay
    N_out[base + 3] = ax * ay * hd_xi * hd_eta
    Nx_out[base + 3] = ay * hdp_xi * hd_eta
    Ny_out[base + 3] = ax * hd_xi * hdp_eta
    Nxx_out[base + 3] = (ay / ax) * hdpp_xi * hd_eta
    Nxy_out[base + 3] = hdp_xi * hdp_eta
    Nyy_out[base + 3] = (ax / ay) * hd_xi * hdpp_eta

    detJ = ax * ay
    return N_out, Nx_out, Ny_out, Nxx_out, Nxy_out, Nyy_out, detJ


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

    Maps engineering strain [eps11, eps22, gamma12] to
    engineering stress [sig11, sig22, tau12].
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


def element_matrices_heterogeneous(ax, ay, gauss_data, n_gauss=None):
    """
    Compute element stiffness and mass matrices for a single BFS element
    with spatially varying material properties.

    Parameters:
        ax, ay      : element half-widths in x and y
        gauss_data  : list of dicts, one per integration point, each with keys:
                      'xi', 'eta', 'w', 'C' (3x3), 'rho' (float),
                      'L_tensor' (2x2), 'ell_i' (float)
        n_gauss     : ignored (kept for API compatibility)

    Returns:
        Ke, Me, Kc, Kg, M0, Mg  all (32, 32)
    """
    if n_gauss is None:
        n_gauss = int(round(math.sqrt(len(gauss_data))))

    Kc = np.zeros((32, 32))
    Kg = np.zeros((32, 32))
    M0 = np.zeros((32, 32))
    Mg = np.zeros((32, 32))

    for data in gauss_data:
        xi = data['xi']
        eta = data['eta']
        w = data['w']
        C = data['C']
        rho = data['rho']
        L_tensor = data['L_tensor']
        ell_i = data['ell_i']

        Bc, Bg1, Bg2 = bfs_strain_matrices(xi, eta, ax, ay)
        _, _, _, _, _, _, detJ = bfs_shape_functions(xi, eta, ax, ay)

        # Classical stiffness: int Bc^T C Bc dOmega
        Kc += w * detJ * (Bc.T @ C @ Bc)

        # Gradient stiffness: (1/10) sum_kl L_kl int Bgk^T C Bgl dOmega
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

        # Classical mass: M0 = rho int N^T N dOmega
        M0 += w * detJ * rho * (Nmat.T @ Nmat)

        # Gradient mass: Mg = rho sum_k int (dN/dxk)^T (dN/dxk) dOmega
        # Kinetic energy: (1/2) rho ell_i^2 int (|grad u1|^2 + |grad u2|^2) dOmega
        # NO cross-terms between u1 and u2 gradients.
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
    Me = M0 + ell_i ** 2 * Mg  # Note: ell_i from last point; for varying ell_i, integrate separately
    # For varying ell_i, we need ell_i^2 * Mg where ell_i varies per point.
    # Recompute with proper per-point ell_i weighting:
    Me_var = M0.copy()
    for data in gauss_data:
        ell_i = data['ell_i']
        w = data['w']
        detJ = data['detJ']
        rho = data['rho']
        N, Nx, Ny, _, _, _, _ = bfs_shape_functions(data['xi'], data['eta'], ax, ay)
        dNdx_u1 = np.zeros(32)
        dNdy_u1 = np.zeros(32)
        dNdx_u2 = np.zeros(32)
        dNdy_u2 = np.zeros(32)
        for v in range(4):
            base = 8 * v
            s = 4 * v
            dNdx_u1[base + 0:base + 4] = Nx[s:s + 4]
            dNdy_u1[base + 0:base + 4] = Ny[s:s + 4]
            dNdx_u2[base + 4:base + 8] = Nx[s:s + 4]
            dNdy_u2[base + 4:base + 8] = Ny[s:s + 4]
        Me_var += w * detJ * rho * ell_i ** 2 * (
            np.outer(dNdx_u1, dNdx_u1) + np.outer(dNdy_u1, dNdy_u1) +
            np.outer(dNdx_u2, dNdx_u2) + np.outer(dNdy_u2, dNdy_u2)
        )

    # Use the properly integrated version when ell_i varies
    if any(abs(data['ell_i'] - gauss_data[0]['ell_i']) > 1e-14 for data in gauss_data):
        Me = Me_var

    Ke = Kc + Kg
    return Ke, Me, Kc, Kg, M0, Mg


def element_matrices(ax, ay, C, rho, L_tensor, ell_i, n_gauss=4):
    """
    Compute element stiffness and mass matrices for a single BFS element
    (homogeneous material).

    Parameters:
        ax, ay      : element half-widths in x and y
        C           : (3,3) engineering constitutive matrix
        rho         : mass density
        L_tensor    : (2,2) characteristic-length tensor
        ell_i       : micro-inertia length
        n_gauss     : number of Gauss points per direction (default 4)

    Returns:
        Ke, Me, Kc, Kg, M0, Mg  all (32, 32)
    """
    gx, gw = np.polynomial.legendre.leggauss(n_gauss)

    gauss_data = []
    for i in range(n_gauss):
        for j in range(n_gauss):
            gauss_data.append({
                'xi': gx[i], 'eta': gx[j], 'w': gw[i] * gw[j],
                'C': C, 'rho': rho, 'L_tensor': L_tensor, 'ell_i': ell_i,
                'detJ': ax * ay
            })

    return element_matrices_heterogeneous(ax, ay, gauss_data, n_gauss)


def subcell_gauss_points_for_circle(ax, ay, x0, y0, r0, n_sub):
    """
    Generate subcells and Gauss points for an element intersected by a circular
    inclusion.

    The element is divided into n_sub x n_sub subcells. Each subcell is tested
    for inclusion/exclusion relative to the circle centered at (x0, y0) with
    radius r0. Subcell centers inside the circle use inclusion material;
    subcell centers outside use matrix material.

    Parameters:
        ax, ay   : element half-widths
        x0, y0   : element center in physical coordinates
        r0       : inclusion radius
        n_sub    : number of subcells per direction

    Returns:
        List of element data dicts (one per subcell Gauss point), each with
        keys 'xi', 'eta', 'w', 'C', 'rho', 'L_tensor', 'ell_i', 'detJ',
        'phase' ('matrix' or 'inclusion').
    """
    # This is a placeholder; actual material assignment done in assemble_global
    # based on element center vs inclusion center.
    return []


def point_in_circle(x, y, cx, cy, r):
    """Return True if point (x,y) is inside or on circle centered at (cx,cy) radius r."""
    return (x - cx) ** 2 + (y - cy) ** 2 <= r ** 2 + 1e-15


def global_dof_number(node_i, node_j, N, comp):
    """
    Global DOF number for node (node_i, node_j) on an NxN mesh.
    node_i: index in x-direction (0..N), node_j: index in y-direction (0..N)
    comp: 0..7 (u1, du1/dx, du1/dy, d2u1/dxdy, u2, du2/dx, du2/dy, d2u2/dxdy)
    """
    n = node_i * (N + 1) + node_j
    return 8 * n + comp


def assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss=4,
                    inclusion=None, n_sub=4):
    """
    Assemble global stiffness and mass matrices for an NxN mesh of
    BFS elements on a square cell [0,L]x[0,L].

    Parameters:
        N, L          : mesh size and cell length
        C, rho        : homogeneous material (used if inclusion is None)
        L_tensor, ell_i : homogeneous length/micro-inertia
        n_gauss       : Gauss points per direction for homogeneous elements
        inclusion     : dict with keys 'center' (cx,cy), 'radius' r0,
                        'C_matrix', 'rho_matrix', 'L_matrix', 'ell_i_matrix',
                        'C_incl', 'rho_incl', 'L_incl', 'ell_i_incl'
                        If None, all elements are homogeneous.
        n_sub         : subcells per direction for cut elements

    Returns:
        K : (ndof, ndof) global stiffness (sparse if scipy available, else dense)
        M : (ndof, ndof) global mass
        ndof : total number of DOFs = 8*(N+1)^2
    """
    ndof = 8 * (N + 1) ** 2

    if HAS_SCIPY:
        K = sp.lil_matrix((ndof, ndof), dtype=float)
        M = sp.lil_matrix((ndof, ndof), dtype=float)
    else:
        K = np.zeros((ndof, ndof))
        M = np.zeros((ndof, ndof))

    h = L / N
    ax = ay = h / 2.0

    # Inclusion parameters
    if inclusion is not None:
        inc_center = inclusion['center']
        inc_radius = inclusion['radius']
        C_matrix = inclusion['C_matrix']
        rho_matrix = inclusion['rho_matrix']
        L_matrix = inclusion['L_matrix']
        ell_i_matrix = inclusion['ell_i_matrix']
        C_incl = inclusion['C_incl']
        rho_incl = inclusion['rho_incl']
        L_incl = inclusion['L_incl']
        ell_i_incl = inclusion['ell_i_incl']
    else:
        C_matrix = C
        rho_matrix = rho
        L_matrix = L_tensor
        ell_i_matrix = ell_i
        C_incl = C
        rho_incl = rho
        L_incl = L_tensor
        ell_i_incl = ell_i

    for ei in range(N):
        for ej in range(N):
            # Element center in physical coordinates
            x_el = (ei + 0.5) * h
            y_el = (ej + 0.5) * h

            # Determine if element is cut by inclusion
            if inclusion is not None:
                # Check if element center is inside inclusion
                center_inside = point_in_circle(x_el, y_el, inc_center[0], inc_center[1], inc_radius)
                # Check if any corner is inside (element is cut)
                corners_inside = []
                for lv in range(4):
                    xc = (ei + _CORNER_XI_INT[lv]) * h
                    yc = (ej + _CORNER_ETA_INT[lv]) * h
                    corners_inside.append(point_in_circle(xc, yc, inc_center[0], inc_center[1], inc_radius))

                is_cut = not (all(corners_inside) or not any(corners_inside))
            else:
                is_cut = False

            if is_cut:
                # Subcell integration: divide element into n_sub x n_sub subcells
                # Each subcell gets material based on its center
                sub_hx = h / n_sub
                sub_hy = h / n_sub
                sub_ax = sub_hx / 2.0
                sub_ay = sub_hy / 2.0

                gx, gw = np.polynomial.legendre.leggauss(n_gauss)

                for si in range(n_sub):
                    for sj in range(n_sub):
                        # Subcell center
                        sx = x_el - h/2 + si * sub_hx + sub_hx/2
                        sy = y_el - h/2 + sj * sub_hy + sub_hy/2
                        sub_inside = point_in_circle(sx, sy, inc_center[0], inc_center[1], inc_radius)

                        if sub_inside:
                            C_use = C_incl
                            rho_use = rho_incl
                            L_use = L_incl
                            ell_i_use = ell_i_incl
                            phase = 'inclusion'
                        else:
                            C_use = C_matrix
                            rho_use = rho_matrix
                            L_use = L_matrix
                            ell_i_use = ell_i_matrix
                            phase = 'matrix'

                        # Gauss points within this subcell
                        for gi in range(n_gauss):
                            for gj in range(n_gauss):
                                xi = gx[gi]
                                eta = gx[gj]
                                w = gw[gi] * gw[gj]
                                # Map from subcell reference to element reference
                                # Subcell spans [si*sub_hx, (si+1)*sub_hx] in local x
                                # Element reference: xi_el = -1 + 2*(local_x/h)
                                local_x = si * sub_hx + (xi + 1) * sub_hx / 2
                                local_y = sj * sub_hy + (eta + 1) * sub_hy / 2
                                xi_el = -1.0 + 2.0 * local_x / h
                                eta_el = -1.0 + 2.0 * local_y / h
                                # Weight scaling: subcell area / element area * gw
                                w_el = w * (sub_hx * sub_hy) / (h * h)

                                Ke_sub, Me_sub, _, _, _, _ = element_matrices_heterogeneous(
                                    sub_ax, sub_ay,
                                    [{
                                        'xi': xi_el, 'eta': eta_el, 'w': w_el,
                                        'C': C_use, 'rho': rho_use,
                                        'L_tensor': L_use, 'ell_i': ell_i_use,
                                        'detJ': sub_ax * sub_ay
                                    }],
                                    n_gauss=1
                                )

                                # Map subcell local DOFs to global DOFs
                                # Subcell corners correspond to element nodes
                                # We need to scatter subcell matrix into element matrix
                                # For simplicity, accumulate into element-level matrix first
                                if ei == 0 and ej == 0 and si == 0 and sj == 0 and gi == 0 and gj == 0:
                                    pass  # placeholder

                                # Direct scatter: subcell matrix is 32x32 but
                                # subcells share nodes. We need to map subcell
                                # local DOFs to element local DOFs.
                                # This is complex; instead, we assemble subcell
                                # contributions directly into global matrix.
                                # Map subcell vertices (in reference coords) to
                                # element vertices:
                                #   subcell (si,sj) has corners at
                                #   (si, sj), (si+1, sj), (si+1, sj+1), (si, sj+1)
                                # in subcell index space.
                                # These map to element nodes based on which
                                # element node each subcell corner coincides with.
                                # For a subcell not on the element boundary,
                                # its corners are interior Gauss points, not element nodes.
                                # BFS requires DOFs at element vertices only.
                                # Therefore subcell integration for BFS must
                                # integrate the element-level shape functions
                                # at subcell Gauss points, not create new DOFs.

                                # CORRECT APPROACH: integrate element shape functions
                                # at subcell Gauss points, accumulate into element matrix
                                _, _, _, _, _, _, detJ_el = bfs_shape_functions(
                                    xi_el, eta_el, ax, ay)
                                Bc, Bg1, Bg2 = bfs_strain_matrices(
                                    xi_el, eta_el, ax, ay)
                                w_detJ = w_el * detJ_el

                                Kc_sub = w_detJ * (Bc.T @ C_use @ Bc)
                                Kg_sub = np.zeros((32, 32))
                                for k in range(2):
                                    Bgk = Bg1 if k == 0 else Bg2
                                    for l in range(2):
                                        Bgl = Bg1 if l == 0 else Bg2
                                        Kg_sub += (w_detJ / 10.0) * L_use[k, l] * (Bgk.T @ C_use @ Bgl)

                                N, Nx, Ny, _, _, _, _ = bfs_shape_functions(
                                    xi_el, eta_el, ax, ay)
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

                                M0_sub = w_detJ * rho_use * (Nmat.T @ Nmat)

                                # Gradient mass with per-point ell_i
                                dNdx_u1 = np.zeros(32)
                                dNdy_u1 = np.zeros(32)
                                dNdx_u2 = np.zeros(32)
                                dNdy_u2 = np.zeros(32)
                                for v in range(4):
                                    base = 8 * v
                                    s = 4 * v
                                    dNdx_u1[base + 0:base + 4] = Nx[s:s + 4]
                                    dNdy_u1[base + 0:base + 4] = Ny[s:s + 4]
                                    dNdx_u2[base + 4:base + 8] = Nx[s:s + 4]
                                    dNdy_u2[base + 4:base + 8] = Ny[s:s + 4]
                                Mg_sub = w_detJ * rho_use * ell_i_use ** 2 * (
                                    np.outer(dNdx_u1, dNdx_u1) + np.outer(dNdy_u1, dNdy_u1) +
                                    np.outer(dNdx_u2, dNdx_u2) + np.outer(dNdy_u2, dNdy_u2)
                                )

                                Ke_sub = Kc_sub + Kg_sub
                                Me_sub = M0_sub + ell_i_use ** 2 * Mg_sub

                                # Scatter into element matrix
                                Ke_el = Ke_sub
                                Me_el = Me_sub
                            else:
                                # Homogeneous element: use standard integration
                                Ke_el, Me_el, _, _, _, _ = element_matrices(
                                    ax, ay, C_matrix, rho_matrix, L_matrix, ell_i_matrix, n_gauss)

            else:
                # Homogeneous element
                Ke_el, Me_el, _, _, _, _ = element_matrices(
                    ax, ay, C_matrix, rho_matrix, L_matrix, ell_i_matrix, n_gauss)

            # Scatter element matrix into global matrix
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
                            K[gdof, gdof2] += Ke_el[ldof, ldof2]
                            M[gdof, gdof2] += Me_el[ldof, ldof2]

    if HAS_SCIPY:
        K = K.tocsr()
        M = M.tocsr()
    else:
        K = np.array(K)
        M = np.array(M)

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

    T_SM has dimensions (8(2N+1)) x (8(2N-1)) = 16N+8 x 16N-8.
    For N=16: 264 x 248. It is rectangular and NOT diagonal unitary.
    Only the phase subblock entries are unit-modulus diagonal scalars.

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

    # Verify slave count
    # Right face: (N+1) nodes * 8 DOFs = 8(N+1)
    # Top face: N nodes * 8 DOFs = 8N (excluding corner (N,N) counted in right)
    # Total slave = 8(N+1) + 8N = 16N + 8
    # For N=16: 264 slave DOFs
    n_slave = 8 * (N + 1) + 8 * N
    n_master = len(master_dofs)
    n_interior = 8 * (N - 1) ** 2
    assert n_interior == 8 * (N - 1) ** 2
    assert n_master == 8 * N ** 2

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
    if HAS_SCIPY and sp.issparse(K):
        # Sparse K, dense T -> result is dense (T is dense complex)
        K_dense = K.toarray() if sp.issparse(K) else K
        M_dense = M.toarray() if sp.issparse(M) else M
    else:
        K_dense = K
        M_dense = M

    Kbar = T.conj().T @ K_dense @ T
    Mbar = T.conj().T @ M_dense @ T
    return Kbar, Mbar


def solve_generalized_eigenproblem(Kbar, Mbar, n_modes=None, use_sparse=False):
    """
    Solve the generalised eigenproblem Kbar d = omega^2 Mbar d.

    Parameters:
        Kbar, Mbar : (n, n) matrices (dense or sparse)
        n_modes    : number of lowest modes to return
        use_sparse : if True and scipy available, use sparse eigensolver

    Returns:
        omega2 : (n_modes,) real eigenvalues (omega^2), sorted ascending
        omega  : (n_modes,) real frequencies, sorted ascending
        modes  : (n, n_modes) eigenvectors in reduced DOFs
    """
    n = Kbar.shape[0]
    if n_modes is None:
        n_modes = n

    if use_sparse and HAS_SCIPY and sp.issparse(Kbar):
        # Use scipy sparse generalized eigensolver with shift-invert
        sigma = 1e-10
        A = Kbar - sigma * Mbar
        try:
            lu = spla.splu(A.tocsc())
            def matvec(v):
                return lu.solve(Mbar @ v)
            op = spla.LinearOperator((n, n), matvec=matvec, rmatvec=matvec)
            theta, Z = spla.eigsh(op, k=min(n_modes, n - 1), which='LM', tol=1e-10)
            omega2 = 1.0 / theta + sigma
            modes_reduced = Z
        except Exception:
            # Fallback to dense scipy generalized eigensolver
            K_dense = Kbar.toarray() if sp.issparse(Kbar) else np.array(Kbar, dtype=complex)
            M_dense = Mbar.toarray() if sp.issparse(Mbar) else np.array(Mbar, dtype=complex)
            omega2, Z = scipy_eigh(K_dense, M_dense)
            modes_reduced = Z
    elif HAS_SCIPY:
        # Dense scipy generalized eigensolver (more robust than manual Cholesky)
        K_dense = np.array(Kbar, dtype=complex) if not np.iscomplexobj(Kbar) else Kbar
        M_dense = np.array(Mbar, dtype=complex) if not np.iscomplexobj(Mbar) else Mbar
        omega2, Z = scipy_eigh(K_dense, M_dense)
        modes_reduced = Z
    else:
        # Dense Cholesky-based solver (fallback without scipy)
        K_dense = np.array(Kbar, dtype=complex) if not np.iscomplexobj(Kbar) else Kbar
        M_dense = np.array(Mbar, dtype=complex) if not np.iscomplexobj(Mbar) else Mbar

        try:
            Lchol = np.linalg.cholesky(M_dense.real)
        except np.linalg.LinAlgError:
            Lchol = np.linalg.cholesky(M_dense.real + 1e-10 * np.eye(n))

        Y = np.linalg.solve(Lchol, np.eye(n, dtype=complex))
        A = Y @ K_dense @ Y.conj().T
        omega2, Z = np.linalg.eigh(A)
        modes_reduced = Y.conj().T @ Z

    idx = np.argsort(omega2)
    omega2 = np.real(omega2[idx][:n_modes])
    modes_reduced = modes_reduced[:, idx][:, :n_modes]
    omega = np.sqrt(np.maximum(omega2, 0.0))

    return omega2, omega, modes_reduced


def full_cell_eigenvectors(modes_reduced, T):
    """Map reduced eigenvectors back to full-cell DOFs: d_full = T @ d_reduced."""
    return T @ modes_reduced


def mass_weighted_mac(d1, d2, M_full):
    """
    Mass-weighted MAC between two full-cell eigenvectors.

    MAC = |d1^H M d2|^2 / ((d1^H M d1)(d2^H M d2))

    Invariant under arbitrary complex phase.
    """
    d1H_M_d2 = np.vdot(d1, M_full @ d2)
    d1H_M_d1 = np.vdot(d1, M_full @ d1).real
    d2H_M_d2 = np.vdot(d2, M_full @ d2).real
    if d1H_M_d1 < 1e-14 or d2H_M_d2 < 1e-14:
        return 0.0
    return abs(d1H_M_d2) ** 2 / (d1H_M_d1 * d2H_M_d2)


def dispersion_path(N, L, C, rho, L_tensor, ell_i, k_points, n_gauss=4,
                    n_modes=None, inclusion=None, n_sub=4,
                    use_sparse=False):
    """
    Compute dispersion along a list of k-points.

    Parameters:
        N, L, C, rho, L_tensor, ell_i : problem parameters
        k_points : list of (kx, ky) tuples
        n_gauss : Gauss points per direction
        n_modes : number of lowest modes to return
        inclusion : optional inclusion dict for heterogeneous assembly
        n_sub : subcells per direction for cut elements
        use_sparse : use sparse eigensolver

    Returns:
        results : list of dicts with keys 'kx', 'ky', 'omega2', 'omega', 'modes_reduced', 'T'
    """
    # Assemble once
    K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss,
                                 inclusion=inclusion, n_sub=n_sub)

    results = []
    for kx, ky in k_points:
        T, _ = build_bloch_transformation(N, kx, ky, L)
        Kbar, Mbar = bloch_reduce(K, M, T)
        omega2, omega, modes = solve_generalized_eigenproblem(
            Kbar, Mbar, n_modes, use_sparse=use_sparse)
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


def compute_inclusion_area(r0, n_sub_test=50):
    """
    Compute the area of a circle of radius r0 by numerical integration
    over a fine grid, for comparison with analytical pi*r0^2.
    """
    # Simple Monte Carlo / grid integration
    n = n_sub_test
    count = 0
    total = n * n
    for i in range(n):
        for j in range(n):
            x = -r0 + (2 * r0 * i) / (n - 1) if n > 1 else 0
            y = -r0 + (2 * r0 * j) / (n - 1) if n > 1 else 0
            if x * x + y * y <= r0 ** 2:
                count += 1
    area_num = count / total * (2 * r0) ** 2
    area_analytical = math.pi * r0 ** 2
    return area_num, area_analytical
