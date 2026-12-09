#!/usr/bin/env python3
"""
Sign-regression test for the strain-energy variation sign in eq:elastic_boundary_work.

Domain: Omega = [0,1]^2
Displacement:   u = (x1^4, 0)
Test function:  delta_u = (x1^2*(1-x1)^2*x2^2*(1-x2)^2, 0)
Coefficients:   lambda=0, mu=1, L=I (identity)

Checks:
  1. Variation and its normal derivative vanish on the boundary.
  2. A = ∫Ω [σ_ij δu_i,j + τ_ijk δu_i,jk] dΩ  and
     B = -∫Ω [(σ_ij,j - τ_ijk,jk) δu_i] dΩ
     are nonzero and A = B within tolerance.
  3. The incorrect positive-sign expression fails the test.

Usage:
    cd review/stage02
    python3 sign_regression_test.py
"""

from fractions import Fraction as F

# ---------------------------------------------------------------------------
# Exact polynomial arithmetic on [0,1]^2
# All fields are polynomials, so integrals are exact with Fraction.
# ---------------------------------------------------------------------------

def d(x):
    """d(x) = x^2 * (1-x)^2 = x^2 - 2x^3 + x^4"""
    return x**2 - 2*x**3 + x**4

def dp(x):
    """d'(x) = 2x - 6x^2 + 4x^3"""
    return 2*x - 6*x**2 + 4*x**3

def d2p(x):
    """d''(x) = 2 - 12x + 12x^2"""
    return F(2) - 12*x + 12*x**2

# Monomial integration on [0,1]^2: ∫∫ x^m * y^n dx dy = 1/((m+1)(n+1))
def integrate_monomial(m, n):
    return F(1, (m + 1) * (n + 1))

# Represent a polynomial in x1, x2 as dict {(m,n): coeff}
def poly_add(p1, p2):
    r = dict(p1)
    for k, v in p2.items():
        r[k] = r.get(k, F(0)) + v
    return {k: v for k, v in r.items() if v != 0}

def poly_scale(p, c):
    return {k: v * c for k, v in p.items() if v * c != 0}

def poly_mul(p1, p2):
    r = {}
    for (m1, n1), c1 in p1.items():
        for (m2, n2), c2 in p2.items():
            k = (m1 + m2, n1 + n2)
            r[k] = r.get(k, F(0)) + c1 * c2
    return {k: v for k, v in r.items() if v != 0}

def poly_integrate(p):
    """Integrate polynomial dict over [0,1]^2."""
    return sum(c * integrate_monomial(m, n) for (m, n), c in p.items())

# Build polynomials for d(x), dp(x), d2p(x) in one variable
# d(x) = x^2 - 2x^3 + x^4  -> {(2,0):1, (3,0):-2, (4,0):1}
D = {(2, 0): F(1), (3, 0): F(-2), (4, 0): F(1)}
DP = {(1, 0): F(2), (2, 0): F(-6), (3, 0): F(4)}
D2P = {(0, 0): F(2), (1, 0): F(-12), (2, 0): F(12)}

# Convert univariate to bivariate (multiply by y^0)
def to_bivariate(p):
    return {(m, 0): c for (m, _), c in p.items()}

D_bv = to_bivariate(D)        # d(x1)
DP_bv = to_bivariate(DP)      # d'(x1)
D2P_bv = to_bivariate(D2P)    # d''(x1)

# d(x2) = swap variables
def swap_vars(p):
    return {(n, m): c for (m, n), c in p.items()}

D_x2 = swap_vars(D_bv)        # d(x2)
DP_x2 = swap_vars(DP_bv)      # d'(x2)
D2P_x2 = swap_vars(D2P_bv)    # d''(x2)

# delta_u_1 = d(x1)*d(x2)
DU1 = poly_mul(D_bv, D_x2)

# du1,x1 = d'(x1)*d(x2)
DU1_X1 = poly_mul(DP_bv, D_x2)

# du1,x2 = d(x1)*d'(x2)
DU1_X2 = poly_mul(D_bv, DP_x2)

# du1,x1x1 = d''(x1)*d(x2)
DU1_X1X1 = poly_mul(D2P_bv, D_x2)

# du1,x1x2 = d'(x1)*d'(x2)
DU1_X1X2 = poly_mul(DP_bv, DP_x2)

# du1,x2x2 = d(x1)*d''(x2)
DU1_X2X2 = poly_mul(D_bv, D2P_x2)

# u1 = x1^4  -> eps11 = 4*x1^3
EPS11 = {(3, 0): F(4)}

# sigma_11 = 2*eps11 = 8*x1^3  (lambda=0, mu=1)
SIG11 = {(3, 0): F(8)}

# sigma_11,1 = 24*x1^2
DIV_SIG1 = {(2, 0): F(24)}

# tau_111 = (12/5)*x1^2
TAU111 = {(2, 0): F(12, 5)}

# tau_111 = (12/5)*x1^2  =>  tau_111,11 = d^2/dx1^2 [(12/5)*x1^2] = 24/5 (constant)
DIV2_TAU1 = {(0, 0): F(24, 5)}

# Strong form residual: sigma_11,1 - tau_111,11 = 24*x1^2 - (24/5)*x1
STRONG_RES1 = poly_add(DIV_SIG1, poly_scale(DIV2_TAU1, F(-1)))

# ---------------------------------------------------------------------------
# Compute A = ∫Ω [σ_ij δε_ij + τ_ijk δη_ijk] dΩ
# ---------------------------------------------------------------------------

# δε_11 = du1,x1 ; δε_12 = (1/2)*du1,x2 ; δε_22 = 0
DE11 = DU1_X1
DE12 = poly_scale(DU1_X2, F(1, 2))

# stress_term = σ_11*δε_11 + 2*σ_12*δε_12 (σ_12=0, σ_22=0)
STRESS_TERM = poly_mul(SIG11, DE11)

# τ:δη = τ_111*δη_111 (only τ_111 nonzero)
# δη_111 = du1,x1x1
GRAD_TERM = poly_mul(TAU111, DU1_X1X1)

A_POLY = poly_add(STRESS_TERM, GRAD_TERM)
A = poly_integrate(A_POLY)

# ---------------------------------------------------------------------------
# Compute B = -∫Ω [(σ_ij,j - τ_ijk,jk) δu_i] dΩ  (correct negative sign)
# ---------------------------------------------------------------------------

# (σ_11,1 - τ_111,11) * δu_1
B_INTEGRAND = poly_mul(STRONG_RES1, DU1)
B = poly_integrate(poly_scale(B_INTEGRAND, F(-1)))

# ---------------------------------------------------------------------------
# Compute A_wrong = +∫Ω [(σ_ij,j - τ_ijk,jk) δu_i] dΩ  (wrong positive sign)
# ---------------------------------------------------------------------------

A_WRONG = poly_integrate(B_INTEGRAND)

# ---------------------------------------------------------------------------
# Boundary check
# ---------------------------------------------------------------------------

def check_boundary():
    """delta_u = d(x1)*d(x2) vanishes on boundary since d(0)=d(1)=0.
    Normal derivative also vanishes since d'(0)=d'(1)=0."""
    # d(0) = 0, d(1) = 0, dp(0) = 0, dp(1) = 0
    d0 = d(F(0))
    d1 = d(F(1))
    dp0 = dp(F(0))
    dp1 = dp(F(1))
    return d0 == 0 and d1 == 0 and dp0 == 0 and dp1 == 0

# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("=" * 64)
    print("Sign-regression test for eq:elastic_boundary_work")
    print("=" * 64)
    print()

    # Test 1: Boundary
    print("--- Test 1: Boundary vanishing ---")
    boundary_ok = check_boundary()
    print("  d(0)=0, d(1)=0, d'(0)=0, d'(1)=0  ->  delta_u=0 and")
    print("  ∂delta_u/∂n=0 on ∂Omega=[0,1]^2 boundary")
    print(f"  Result: {'PASS' if boundary_ok else 'FAIL'}")
    print()

    # Test 2: A vs B
    print("--- Test 2: A = B (correct negative sign) ---")
    print(f"  A = {float(A):.12e}  (exact: {A})")
    print(f"  B = {float(B):.12e}  (exact: {B})")
    print(f"  A - B = {float(A - B):.12e}  (exact: {A - B})")
    tol = F(1, 10**12)
    a_nonzero = A != 0
    b_nonzero = B != 0
    ab_close = abs(A - B) < tol
    print(f"  A nonzero: {a_nonzero}")
    print(f"  B nonzero: {b_nonzero}")
    print(f"  |A-B| < 1e-12: {ab_close}")
    test2_ok = a_nonzero and b_nonzero and ab_close
    print(f"  Result: {'PASS' if test2_ok else 'FAIL'}")
    print()

    # Test 3: Wrong sign fails
    print("--- Test 3: Incorrect positive-sign expression fails ---")
    print(f"  A_wrong = {float(A_WRONG):.12e}  (exact: {A_WRONG})")
    print(f"  B       = {float(B):.12e}  (exact: {B})")
    print(f"  A_wrong - B = {float(A_WRONG - B):.12e}")
    wrong_fails = abs(A_WRONG - B) > F(1, 10**10)
    print(f"  A_wrong != B: {'PASS (wrong sign rejected)' if wrong_fails else 'FAIL'}")
    print()

    # Summary
    print("=" * 64)
    all_pass = boundary_ok and test2_ok and wrong_fails
    print(f"OVERALL: {'ALL TESTS PASSED' if all_pass else 'SOME TESTS FAILED'}")
    print("=" * 64)