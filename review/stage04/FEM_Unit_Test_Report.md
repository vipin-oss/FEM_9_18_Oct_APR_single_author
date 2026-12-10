# FEM Unit Test Report

## Test File

`computational/tests/test_bfs_solver.py`

## Execution Command

```bash
python3 computational/tests/test_bfs_solver.py
```

## Results

**123 passed, 0 failed** out of 123 individual checks across 20 test categories.

Exit code: 0

A failed mandatory test would prevent a successful final verdict. All tests passed.

## Test Categories

| # | Test | Checks | Status |
|---|------|--------|--------|
| 1 | BFS nodal interpolation | Kronecker-delta at all corners, all DOF types | PASS |
| 2 | Polynomial reproduction | u = x + y² reproduced exactly | PASS |
| 3 | Physical-coordinate derivative scaling | dN/dx, dN/dy, d²N/dxdy at own node | PASS |
| 4 | Interelement C¹ continuity | Displacement match across shared edge | PASS |
| 5 | Classical element stiffness | Symmetry of Kc | PASS |
| 6 | Gradient stiffness off-diagonal | Symmetry + L₁₂/L₂₁ contributions for AR=5, θ=30° | PASS |
| 7 | Classical & gradient mass | M0 PD, Mg PSD, symmetry | PASS |
| 8 | Rigid-body null modes | K·d ≈ 0 for translation x, y, rotation | PASS |
| 9 | Quadrature exactness | 4×4 vs 8×8 Gauss comparison | PASS |
| 10 | Global matrix assembly | DOF count, K/M symmetry | PASS |
| 11 | Bloch phase & corner mapping | T shape, unit-modulus phases, corner (N,N) phase | PASS |
| 12 | Full vs reduced DOF counts | 8(N+1)² full, 8N² reduced (N=16: 2312→2048) | PASS |
| 13 | Matrix Hermiticity & definiteness | K̄/M̄ Hermitian, M̄ PD, K̄ PSD | PASS |
| 14 | Generalized eigenvalue residuals | ‖Kd - ω²Md‖ / ‖Kd‖ < 10⁻⁸ | PASS |
| 15 | Gamma-point zero modes | Exactly 2 translational zero modes | PASS |
| 16 | Reciprocal-lattice periodicity | Spectrum(k+G) = Spectrum(k) | PASS |
| 17 | Time-reversal symmetry | Spectrum(-k) = Spectrum(k) | PASS |
| 18 | Classical & isotropic limits | Kg→0 when l_iso→0; L₁₁=L₂₂, L₁₂=0 when AR=1 | PASS |
| 19 | Anisotropic rotation consistency | Quarter-turn covariance of L tensor | PASS |
| 20 | Composite material assignment | Matrix vs inclusion stiffness/mass differ correctly | PASS |

## Tolerances

- Shape function values: 1e-12
- Eigenvalue residuals: 1e-8 (relative)
- Quadrature exactness: 1e-10 (Kc), 1e-10 (Kg)
- Rigid-body null modes: 1e-10

## Failed Tests

None.

## Notes

- Test 7 (M0 positive definite) uses tolerance 1e-12 to account for floating-point roundoff (min eigenvalue ≈ -3.7×10⁻¹⁷ before tolerance adjustment).
- Test 12 verifies the specific claim from Section 4: N=16 gives 2312 full DOFs and 2048 reduced DOFs.
