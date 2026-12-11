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

Sparse path:
  - Global assembly produces scipy.sparse.csr_matrix
  - Bloch transformation T is sparse (one nonzero per full-system row)
  - Reduced matrices Kbar = T^H K T, Mbar = T^H M T computed with
    sparse matrix products (no dense conversion in the large-mesh path)
  - Generalised eigenproblem solved with scipy.sparse.linalg.eigsh
    using Kbar, M=Mbar and shift-invert near sigma=0

A dense reference path is retained for small-mesh verification.

Uses numpy and scipy (scipy is required for the sparse path).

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
# Scale-aware tolerance for roundoff-level negative eigenvalues.
# Eigenvalues with |omega2| <= neg_tol * max(1.0, |omega2_max|) are treated
# as roundoff-level and clipped to zero.  Significant negative eigenvalues
# (|omega2| > neg_tol * scale) trigger an explicit failure.
# ---------------------------------------------------------------------------
NEG_EIG_TOL = 1e-8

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


# ---------------------------------------------------------------------------
# Element matrices (homogeneous and heterogeneous)
# ---------------------------------------------------------------------------

def _accumulate_element_matrices(ax, ay, gauss_data):
    """
    Core accumulation loop for element matrices from a list of Gauss-point
    data dicts.  Each dict has keys:
        'xi', 'eta', 'w', 'C' (3x3), 'rho', 'L_tensor' (2x2), 'ell_i', 'detJ'

    Returns:
        Ke, Me, Kc, Kg, M0, Mg  all (32, 32) dense arrays
    """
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
        detJ = data['detJ']

        Bc, Bg1, Bg2 = bfs_strain_matrices(xi, eta, ax, ay)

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
        Mg += w * detJ * rho * ell_i ** 2 * (
            np.outer(dNdx_u1, dNdx_u1) + np.outer(dNdy_u1, dNdy_u1) +
            np.outer(dNdx_u2, dNdx_u2) + np.outer(dNdy_u2, dNdy_u2)
        )

    Ke = Kc + Kg
    Me = M0 + Mg  # Mg already includes ell_i^2 weighting per integration point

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
    detJ = ax * ay
    for i in range(n_gauss):
        for j in range(n_gauss):
            gauss_data.append({
                'xi': gx[i], 'eta': gx[j], 'w': gw[i] * gw[j],
                'C': C, 'rho': rho, 'L_tensor': L_tensor, 'ell_i': ell_i,
                'detJ': detJ
            })

    return _accumulate_element_matrices(ax, ay, gauss_data)


def point_in_circle(x, y, cx, cy, r):
    """Return True if point (x,y) is inside or on circle centered at (cx,cy) radius r."""
    return (x - cx) ** 2 + (y - cy) ** 2 <= r ** 2 + 1e-15


def circle_rectangle_relationship(cx, cy, r, xmin, ymin, xmax, ymax):
    """
    Classify the relationship between a circle and an axis-aligned rectangle.

    Uses exact min/max squared distances from the circle centre to the
    rectangle.  This correctly handles cases where the circle intersects
    the rectangle even though the rectangle centre and all four corners
    are outside the circle.

    Parameters:
        cx, cy : circle centre
        r      : circle radius
        xmin, ymin, xmax, ymax : rectangle bounds

    Returns:
        'outside' : rectangle entirely outside circle
                    (min squared distance from centre to rectangle >= r^2)
        'inside'  : rectangle entirely inside circle
                    (max squared distance from centre to any corner <= r^2)
        'cut'     : circle intersects rectangle boundary
    """
    r2 = r * r

    # Clamp circle centre to rectangle bounds to find closest point
    cx_clamped = min(max(cx, xmin), xmax)
    cy_clamped = min(max(cy, ymin), ymax)
    d2_min = (cx - cx_clamped) ** 2 + (cy - cy_clamped) ** 2

    # Farthest point is always a corner
    corners = [(xmin, ymin), (xmax, ymin), (xmax, ymax), (xmin, ymax)]
    d2_max = max((cx - px) ** 2 + (cy - py) ** 2 for px, py in corners)

    # Boundary convention: touching counts as inside/outside consistently
    if d2_min >= r2:
        return 'outside'
    if d2_max <= r2:
        return 'inside'
    return 'cut'


def global_dof_number(node_i, node_j, N, comp):
    """
    Global DOF number for node (node_i, node_j) on an NxN mesh.
    node_i: index in x-direction (0..N), node_j: index in y-direction (0..N)
    comp: 0..7 (u1, du1/dx, du1/dy, d2u1/dxdy, u2, du2/dx, du2/dy, d2u2/dxdy)
    """
    n = node_i * (N + 1) + node_j
    return 8 * n + comp


def assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss=4,
                    inclusion=None, n_sub=4, use_sparse=False):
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
        use_sparse    : if True and scipy available, return sparse csr_matrix

    Returns:
        K : (ndof, ndof) global stiffness (sparse csr if use_sparse, else dense)
        M : (ndof, ndof) global mass
        ndof : total number of DOFs = 8*(N+1)^2
    """
    ndof = 8 * (N + 1) ** 2

    use_sparse = use_sparse and HAS_SCIPY

    if use_sparse:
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
            # Element bounds in physical coordinates
            x0 = ei * h
            y0 = ej * h
            x1 = (ei + 1) * h
            y1 = (ej + 1) * h

            # Determine if element is cut by inclusion
            if inclusion is not None:
                rel = circle_rectangle_relationship(
                    inc_center[0], inc_center[1], inc_radius,
                    x0, y0, x1, y1)
                if rel == 'outside':
                    is_cut = False
                    use_inclusion = False
                elif rel == 'inside':
                    is_cut = False
                    use_inclusion = True
                else:
                    is_cut = True
                    use_inclusion = False  # subcell integration decides per point
            else:
                is_cut = False
                use_inclusion = False

            if use_inclusion:
                # Element entirely inside inclusion: use inclusion material
                Ke_el, Me_el, _, _, _, _ = element_matrices(
                    ax, ay, C_incl, rho_incl, L_incl, ell_i_incl, n_gauss)
            elif is_cut:
                # Subcell integration: divide element into n_sub x n_sub subcells
                sub_hx = h / n_sub
                sub_hy = h / n_sub
                sub_ax = sub_hx / 2.0
                sub_ay = sub_hy / 2.0

                gx, gw = np.polynomial.legendre.leggauss(n_gauss)

                Ke_el = np.zeros((32, 32))
                Me_el = np.zeros((32, 32))

                x_el = (x0 + x1) / 2.0
                y_el = (y0 + y1) / 2.0

                for si in range(n_sub):
                    for sj in range(n_sub):
                        # Subcell center
                        sx = x_el - h / 2 + si * sub_hx + sub_hx / 2
                        sy = y_el - h / 2 + sj * sub_hy + sub_hy / 2
                        sub_inside = point_in_circle(sx, sy, inc_center[0], inc_center[1], inc_radius)

                        if sub_inside:
                            C_use = C_incl
                            rho_use = rho_incl
                            L_use = L_incl
                            ell_i_use = ell_i_incl
                        else:
                            C_use = C_matrix
                            rho_use = rho_matrix
                            L_use = L_matrix
                            ell_i_use = ell_i_matrix

                        # Gauss points within this subcell
                        for gi in range(n_gauss):
                            for gj in range(n_gauss):
                                xi = gx[gi]
                                eta = gx[gj]
                                w = gw[gi] * gw[gj]
                                # Map from subcell reference to element reference
                                local_x = si * sub_hx + (xi + 1) * sub_hx / 2
                                local_y = sj * sub_hy + (eta + 1) * sub_hy / 2
                                xi_el = -1.0 + 2.0 * local_x / h
                                eta_el = -1.0 + 2.0 * local_y / h
                                # Weight scaling: subcell area / element area * gw
                                w_el = w * (sub_hx * sub_hy) / (h * h)
                                detJ_el = ax * ay

                                Ke_sub, Me_sub, _, _, _, _ = _accumulate_element_matrices(
                                    ax, ay,
                                    [{
                                        'xi': xi_el, 'eta': eta_el, 'w': w_el,
                                        'C': C_use, 'rho': rho_use,
                                        'L_tensor': L_use, 'ell_i': ell_i_use,
                                        'detJ': detJ_el
                                    }],
                                )

                                Ke_el += Ke_sub
                                Me_el += Me_sub
            else:
                # Homogeneous element: use standard integration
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

    if use_sparse:
        K = K.tocsr()
        M = M.tocsr()
    else:
        K = np.array(K)
        M = np.array(M)

    return K, M, ndof


# ---------------------------------------------------------------------------
# Sparse Bloch transformation
# ---------------------------------------------------------------------------

def build_bloch_transformation(N, kx, ky, L, use_sparse=False):
    """
    Build the Bloch transformation matrix T(k) mapping reduced DOFs to full DOFs.

    T has dimensions (ndof_full, ndof_reduced) where:
        ndof_full   = 8*(N+1)^2
        ndof_reduced = 8*N^2

    Each row of T has exactly one nonzero entry (value = phase factor of unit
    modulus), mapping each full-system DOF to its corresponding reduced DOF.
    This makes T a sparse matrix with exactly ndof_full nonzeros.

    Master nodes (independent DOFs):
      - Interior:   i=1..N-1, j=1..N-1     -> (N-1)^2 nodes
      - Left face:  i=0,   j=0..N-1         -> N nodes
      - Bottom face: i=1..N-1, j=0          -> N-1 nodes
    Total: N^2 nodes -> 8N^2 DOFs

    Slave nodes:
      - Right face (x=L):   (N, j) <- (0, j)   with phase exp(i*kx*L)
      - Top face (y=L):     (i, N) <- (i, 0)   with phase exp(i*ky*L)
      - Corner (N,N):       <- (0, 0) with phase exp(i*(kx+ky)*L)

    Parameters:
        N, kx, ky, L : mesh size, Bloch wave vector components, cell length
        use_sparse   : if True and scipy available, return sparse csr_matrix

    Returns:
        T : (ndof_full, ndof_reduced) matrix (sparse csr if use_sparse, else dense)
        master_dofs : list of global DOF numbers that are independent
    """
    use_sparse = use_sparse and HAS_SCIPY

    ndof_full = 8 * (N + 1) ** 2
    ndof_reduced = 8 * N ** 2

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

    phase_x = np.exp(1j * kx * L)
    phase_y = np.exp(1j * ky * L)
    phase_xy = phase_x * phase_y

    if use_sparse:
        # Each row has exactly one nonzero: T[gdof, reduced_idx] = phase
        rows = []
        cols = []
        data = []

        # Master DOFs map to themselves with phase 1
        for idx, gdof in enumerate(master_dofs):
            rows.append(gdof)
            cols.append(idx)
            data.append(1.0 + 0j)

        # Right face slaves: (N, j) <- (0, j) with phase_x, for j=0..N-1
        for j in range(N):
            for cp in range(8):
                sg = global_dof_number(N, j, N, cp)
                mg = global_dof_number(0, j, N, cp)
                rows.append(sg)
                cols.append(gdof_to_reduced[mg])
                data.append(phase_x)

        # Corner (N,N): <- (0,0) with phase_xy
        for cp in range(8):
            sg = global_dof_number(N, N, N, cp)
            mg = global_dof_number(0, 0, N, cp)
            rows.append(sg)
            cols.append(gdof_to_reduced[mg])
            data.append(phase_xy)

        # Top face slaves: (i, N) <- (i, 0) with phase_y, for i=0..N-1
        for i in range(N):
            for cp in range(8):
                sg = global_dof_number(i, N, N, cp)
                mg = global_dof_number(i, 0, N, cp)
                rows.append(sg)
                cols.append(gdof_to_reduced[mg])
                data.append(phase_y)

        T = sp.csr_matrix((data, (rows, cols)), shape=(ndof_full, ndof_reduced), dtype=complex)
    else:
        T = np.zeros((ndof_full, ndof_reduced), dtype=complex)

        # Master DOFs map to themselves with phase 1
        for idx, gdof in enumerate(master_dofs):
            T[gdof, idx] = 1.0

        # Right face slaves
        for j in range(N):
            for cp in range(8):
                sg = global_dof_number(N, j, N, cp)
                mg = global_dof_number(0, j, N, cp)
                T[sg, gdof_to_reduced[mg]] = phase_x

        # Corner (N,N)
        for cp in range(8):
            sg = global_dof_number(N, N, N, cp)
            mg = global_dof_number(0, 0, N, cp)
            T[sg, gdof_to_reduced[mg]] = phase_xy

        # Top face slaves
        for i in range(N):
            for cp in range(8):
                sg = global_dof_number(i, N, N, cp)
                mg = global_dof_number(i, 0, N, cp)
                T[sg, gdof_to_reduced[mg]] = phase_y

    return T, master_dofs


def bloch_reduce(K, M, T, use_sparse=False):
    """
    Apply Bloch reduction: Kbar = T^H K T, Mbar = T^H M T.

    When K, M, T are all sparse, uses sparse matrix multiplication
    (no dense conversion in the large-mesh path).

    Parameters:
        K, M : full-system stiffness and mass matrices
        T    : Bloch transformation matrix
        use_sparse : if True and inputs are sparse, use sparse products

    Returns:
        Kbar, Mbar : reduced matrices (same type as inputs)
    """
    use_sparse = use_sparse and HAS_SCIPY and sp.issparse(K) and sp.issparse(M) and sp.issparse(T)

    if use_sparse:
        # T^H K T: first compute K @ T (sparse @ sparse), then T^H @ result
        KT = K @ T
        Kbar = T.conj().T @ KT
        MT = M @ T
        Mbar = T.conj().T @ MT
        # Ensure CSR format for efficient eigensolver use
        Kbar = Kbar.tocsr()
        Mbar = Mbar.tocsr()
    else:
        K_dense = K.toarray() if sp.issparse(K) else np.array(K, dtype=complex)
        M_dense = M.toarray() if sp.issparse(M) else np.array(M, dtype=complex)
        T_dense = T.toarray() if sp.issparse(T) else np.array(T, dtype=complex)

        Kbar = T_dense.conj().T @ K_dense @ T_dense
        Mbar = T_dense.conj().T @ M_dense @ T_dense

    return Kbar, Mbar


# ---------------------------------------------------------------------------
# Generalised eigenproblem solver
# ---------------------------------------------------------------------------

# Dense fallback is only permitted for small reduced systems.  Above this
# threshold the sparse path is mandatory; a failure is reported explicitly
# rather than silently converting to dense.
_DENSE_FALLBACK_MAX_NDOF = 5000


def _sparse_shift_for_gamma(Kbar):
    """
    Return a scale-aware shift for eigsh shift-invert at Gamma.

    Kbar at the Gamma point has two translational null modes (omega^2 = 0),
    so the shifted matrix (Kbar - sigma*Mbar) with sigma=0 is singular and
    the sparse LU factorization inside eigsh fails.  A small negative shift
    moves the factorization away from the nullspace while keeping the
    smallest eigenvalues well separated.

    The shift magnitude is scaled by the largest diagonal entry of Kbar so
    that it is negligible relative to the physical eigenvalue scale.
    """
    K_diag = Kbar.diagonal()
    k_scale = float(np.max(np.abs(K_diag)))
    if k_scale == 0.0:
        k_scale = 1.0
    # Small negative shift: moves sigma away from 0 without affecting
    # recovered eigenvalues (they are computed relative to sigma).
    return -1e-8 * k_scale


def solve_generalized_eigenproblem(Kbar, Mbar, n_modes=None, use_sparse=False,
                                   sigma=None, neg_tol=NEG_EIG_TOL):
    """
    Solve the generalised eigenproblem Kbar d = omega^2 Mbar d.

    Kbar and Mbar are Hermitian, Mbar is positive definite.
    Uses scipy.sparse.linalg.eigsh with shift-invert strategy when sparse.

    Parameters:
        Kbar, Mbar : reduced stiffness and mass matrices
        n_modes    : number of lowest eigenvalues to return
        use_sparse : if True and scipy available, use sparse eigensolver.
                     If the reduced system exceeds _DENSE_FALLBACK_MAX_NDOF
                     and the sparse solver fails, an explicit error is raised
                     (no unconditional dense fallback for large systems).
        sigma      : shift for shift-invert.  If None, a scale-aware negative
                     shift is chosen automatically at Gamma (where Kbar has
                     null modes and sigma=0 would be singular).
        neg_tol    : scale-aware tolerance for negative eigenvalues.
                     Eigenvalues with |w2| <= neg_tol * max(1.0, w2_max)
                     are treated as roundoff-level and clipped.
                     Significant negative eigenvalues raise ValueError.

    Returns:
        omega2 : (n_modes,) real eigenvalues (omega^2), sorted ascending
        omega  : (n_modes,) real frequencies, sorted ascending
        modes  : (n_reduced, n_modes) eigenvectors in reduced DOFs
        solver_info : dict with 'solver' ('sparse' or 'dense'), 'n_modes',
                      'converged', 'shift' (eigsh shift used)
    """
    n = Kbar.shape[0]
    if n_modes is None:
        n_modes = n

    solver_info = {'solver': 'dense', 'n_modes': n_modes,
                   'converged': True, 'shift': None}

    # Sparse path only when explicitly requested, scipy available,
    # and both matrices are sparse.
    sparse_path = (use_sparse and HAS_SCIPY
                   and sp.issparse(Kbar) and sp.issparse(Mbar))

    if sparse_path:
        # eigsh requires k < n; dense eigh has no such restriction.
        if n_modes >= n:
            n_modes = n - 1

        # Sparse path: attempt eigsh with shift-invert.
        # Strategy:
        #   1. Try sigma=0 first (works when Kbar is positive definite,
        #      i.e. at nonzero Bloch wave vectors).
        #   2. If sigma=0 produces invalid results (silent failure on
        #      singular Kbar at Gamma due to null modes — eigsh does not
        #      raise an exception but returns non-M-orthonormal
        #      eigenvectors), retry with a scale-aware negative shift.
        #   3. If both sparse attempts fail, fall back to dense.
        K_csc = Kbar.tocsc()
        M_csc = Mbar.tocsc()

        def _sparse_attempt(shift):
            """Run eigsh with a given shift and return (omega2, modes, ok)."""
            try:
                theta, Z = spla.eigsh(
                    K_csc, k=n_modes, M=M_csc, sigma=shift,
                    which='LM', tol=1e-10, maxiter=1000
                )
                w2 = theta.real
                # Sort
                idx = np.argsort(w2)
                w2 = w2[idx][:n_modes]
                Z = Z[:, idx][:, :n_modes]
                # Verify: residuals and mass orthonormality
                max_res = 0.0
                for m in range(n_modes):
                    d = Z[:, m]
                    residual = K_csc @ d - w2[m] * M_csc @ d
                    rel_res = np.linalg.norm(residual.toarray() if sp.issparse(residual) else residual) / max(
                        np.linalg.norm(K_csc @ d.toarray() if sp.issparse(K_csc @ d) else K_csc @ d), 1e-30)
                    max_res = max(max_res, rel_res)
                ZH_M_Z = Z.conj().T @ (M_csc @ Z)
                orth_err = np.max(np.abs(ZH_M_Z - np.eye(n_modes)))
                ok = (max_res < 1e-7) and (orth_err < 1e-7)
                return w2, Z, ok, max_res, orth_err
            except Exception as e:
                return None, None, False, float('inf'), float('inf'), str(e)

        sigma_used = None
        sparse_ok = False
        sparse_error = None

        # First attempt: sigma=0 (works when Kbar is positive definite,
        # i.e. at nonzero Bloch wave vectors).
        # NOTE: eigsh with sigma=0 on a singular Kbar (Gamma null modes)
        # does NOT raise an exception — it silently returns incorrect
        # eigenvectors that are not M-orthonormal. We verify explicitly.
        w2_0, Z_0, ok_0, res_0, orth_0 = _sparse_attempt(0.0)
        if ok_0:
            omega2 = w2_0
            modes_reduced = Z_0
            sparse_ok = True
            sigma_used = 0.0
        else:
            sparse_error = f"sigma=0: max_res={res_0:.3e}, orth_err={orth_0:.3e}"

        # Second attempt: scale-aware negative shift for Gamma null modes.
        # At Gamma, Kbar has two translational null modes (omega^2 = 0),
        # so sigma=0 makes (Kbar - 0*Mbar) singular. A negative shift moves
        # the factorization away from the nullspace. eigsh still returns
        # eigenvalues of the original problem.
        if not sparse_ok:
            if sigma is None:
                sigma = _sparse_shift_for_gamma(Kbar)
            w2_s, Z_s, ok_s, res_s, orth_s = _sparse_attempt(sigma)
            if ok_s:
                omega2 = w2_s
                modes_reduced = Z_s
                sparse_ok = True
                sigma_used = sigma
            else:
                sparse_error += f"; sigma={sigma}: max_res={res_s:.3e}, orth_err={orth_s:.3e}"

        if sparse_ok:
            solver_info['solver'] = 'sparse'
            solver_info['converged'] = True
            solver_info['shift'] = sigma_used
        else:
            # Sparse solver failed.  Dense fallback only for small systems;
            # for large systems, report explicit failure.
            if n <= _DENSE_FALLBACK_MAX_NDOF:
                K_dense = Kbar.toarray() if sp.issparse(Kbar) else np.array(Kbar, dtype=complex)
                M_dense = Mbar.toarray() if sp.issparse(Mbar) else np.array(Mbar, dtype=complex)
                omega2, Z = scipy_eigh(K_dense, M_dense)
                modes_reduced = Z
                solver_info['solver'] = 'dense (fallback)'
                solver_info['converged'] = True
                solver_info['shift'] = None
                solver_info['fallback_reason'] = str(sparse_error)
            else:
                raise RuntimeError(
                    f"Sparse eigensolver failed on system of size {n} "
                    f"(exceeds dense-fallback threshold {_DENSE_FALLBACK_MAX_NDOF}). "
                    f"Underlying error: {sparse_error}. "
                    f"Reduce mesh size or increase _DENSE_FALLBACK_MAX_NDOF."
                )

    else:
        # Dense path: used when use_sparse=False, or when matrices are
        # not sparse, or when sparse path is not applicable.  Permitted
        # for any system size when sparse was not explicitly requested;
        # when sparse was explicitly requested but matrices are dense,
        # this is the dense fallback (allowed below threshold only).
        if use_sparse and n > _DENSE_FALLBACK_MAX_NDOF:
            raise RuntimeError(
                f"Sparse eigensolver requested but matrices are dense "
                f"and system size n={n} exceeds dense-fallback threshold "
                f"{_DENSE_FALLBACK_MAX_NDOF}. "
                f"Provide sparse matrices or reduce mesh size."
            )
        K_dense = np.array(Kbar, dtype=complex) if not np.iscomplexobj(Kbar) else Kbar
        M_dense = np.array(Mbar, dtype=complex) if not np.iscomplexobj(Mbar) else Mbar
        omega2, Z = scipy_eigh(K_dense, M_dense)
        modes_reduced = Z
        solver_info['solver'] = 'dense'
        solver_info['converged'] = True
        solver_info['shift'] = None

    # Sort and return exactly n_modes (no silent truncation of full spectrum)
    idx = np.argsort(omega2)
    omega2 = omega2[idx][:n_modes]
    modes_reduced = modes_reduced[:, idx][:, :n_modes]

    # Check for significant negative eigenvalues
    w2_max = max(np.max(np.abs(omega2)), 1.0)
    neg_threshold = neg_tol * w2_max
    significant_neg = omega2[omega2 < -neg_threshold]
    if len(significant_neg) > 0:
        raise ValueError(
            f"Significant negative eigenvalues detected: {significant_neg[:5]} "
            f"(threshold = {-neg_threshold:.3e}). Mass matrix may be indefinite "
            "or the problem is unstable."
        )

    # Clip roundoff-level negatives to zero
    omega2 = np.where(omega2 < 0.0, 0.0, omega2)

    omega = np.sqrt(omega2)

    return omega2, omega, modes_reduced, solver_info


def full_cell_eigenvectors(modes_reduced, T):
    """Map reduced eigenvectors back to full-cell DOFs: d_full = T @ d_reduced."""
    if sp.issparse(T):
        return T @ modes_reduced  # sparse @ dense = dense
    return T @ modes_reduced


def mass_weighted_mac(d1, d2, M_full):
    """
    Mass-weighted MAC between two full-cell eigenvectors.

    MAC = |d1^H M d2|^2 / ((d1^H M d1)(d2^H M d2))

    Invariant under arbitrary complex phase.
    """
    if sp.issparse(M_full):
        M_full = M_full.toarray()
    d1H_M_d2 = np.vdot(d1, M_full @ d2)
    d1H_M_d1 = np.vdot(d1, M_full @ d1).real
    d2H_M_d2 = np.vdot(d2, M_full @ d2).real
    if d1H_M_d1 < 1e-14 or d2H_M_d2 < 1e-14:
        return 0.0
    return abs(d1H_M_d2) ** 2 / (d1H_M_d1 * d2H_M_d2)


# ---------------------------------------------------------------------------
# Heterogeneous integration: inclusion area from quadrature points
# ---------------------------------------------------------------------------

def compute_inclusion_area_from_quadrature(N, L, inclusion, n_sub=4, n_gauss=4):
    """
    Calculate the inclusion area directly from the material-labelled quadrature
    points and weights used by the assembly.  Uses the same
    circle_rectangle_relationship classification as assemble_global so the
    area calculation and the FEM assembly are consistent.

    Parameters:
        N, L          : mesh size and cell length
        inclusion     : inclusion dict with 'center', 'radius'
        n_sub         : subcells per direction for cut elements
        n_gauss       : Gauss points per direction within each subcell

    Returns:
        area_num      : numerically integrated inclusion area
        area_exact    : analytical circle area pi * r0^2
        rel_error     : relative error |area_num - area_exact| / area_exact
        n_points_in   : number of quadrature points inside inclusion
        n_points_total: total number of quadrature points in cut elements
    """
    h = L / N
    inc_center = inclusion['center']
    inc_radius = inclusion['radius']

    gx, gw = np.polynomial.legendre.leggauss(n_gauss)
    sub_hx = h / n_sub
    sub_hy = h / n_sub

    area_num = 0.0
    n_points_in = 0
    n_points_total = 0

    for ei in range(N):
        for ej in range(N):
            # Element bounds in physical coordinates
            x0 = ei * h
            y0 = ej * h
            x1 = (ei + 1) * h
            y1 = (ej + 1) * h

            # Classify element using the same robust test as assemble_global
            rel = circle_rectangle_relationship(
                inc_center[0], inc_center[1], inc_radius,
                x0, y0, x1, y1)

            if rel == 'outside':
                continue
            elif rel == 'inside':
                # Element entirely inside inclusion: add full element area
                area_num += h * h
                continue

            # Cut element: classify at subcell centres (same as FEM assembly)
            # and add full subcell area when the centre lies inside the circle.
            x_el = (x0 + x1) / 2.0
            y_el = (y0 + y1) / 2.0
            subcell_area = sub_hx * sub_hy

            for si in range(n_sub):
                for sj in range(n_sub):
                    # Subcell centre (same classification point as assemble_global)
                    sx = x_el - h / 2 + si * sub_hx + sub_hx / 2
                    sy = y_el - h / 2 + sj * sub_hy + sub_hy / 2
                    n_points_total += 1
                    if point_in_circle(sx, sy, inc_center[0], inc_center[1], inc_radius):
                        area_num += subcell_area
                        n_points_in += 1

    area_exact = math.pi * inc_radius ** 2
    rel_error = abs(area_num - area_exact) / area_exact if area_exact > 0 else 0.0

    return area_num, area_exact, rel_error, n_points_in, n_points_total


def compute_inclusion_area(r0, n_sub_test=50):
    """
    Compute the area of a circle of radius r0 by numerical integration
    over a fine grid, for comparison with analytical pi*r0^2.
    (Kept for backward compatibility.)
    """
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


# ---------------------------------------------------------------------------
# Dispersion path computation
# ---------------------------------------------------------------------------

def dispersion_path(N, L, C, rho, L_tensor, ell_i, k_points, n_gauss=4,
                    n_modes=None, inclusion=None, n_sub=4,
                    use_sparse=True):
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
        results : list of dicts with keys 'kx', 'ky', 'omega2', 'omega',
                  'modes_reduced', 'T', 'solver_info', 'K_full', 'M_full'
    """
    # Assemble once
    K, M, ndof = assemble_global(N, L, C, rho, L_tensor, ell_i, n_gauss,
                                 inclusion=inclusion, n_sub=n_sub,
                                 use_sparse=use_sparse)

    results = []
    for kx, ky in k_points:
        T, _ = build_bloch_transformation(N, kx, ky, L, use_sparse=use_sparse)
        Kbar, Mbar = bloch_reduce(K, M, T, use_sparse=use_sparse)
        omega2, omega, modes, solver_info = solve_generalized_eigenproblem(
            Kbar, Mbar, n_modes, use_sparse=use_sparse)
        results.append({
            'kx': kx, 'ky': ky,
            'omega2': omega2, 'omega': omega,
            'modes_reduced': modes, 'T': T,
            'solver_info': solver_info,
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