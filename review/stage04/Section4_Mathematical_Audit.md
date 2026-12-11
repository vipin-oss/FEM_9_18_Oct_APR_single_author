# Section 4 Mathematical Audit

## Scope

Independent mathematical verification of `sections/sec04_fem.tex` against
approved Sections 2 and 3, and against the reconstructed FEM implementation.

## Audited Equations

| Eq | Description | Status | Notes |
|----|-------------|--------|-------|
| BFS interpolation | Tensor-product cubic Hermite, 32 DOFs | VERIFIED | Kronecker-delta confirmed |
| Nodal DOF vector | [u, ∂u/∂x, ∂u/∂y, ∂²u/∂x∂y] | VERIFIED | 4 per vertex per component |
| Strain matrices | Bc, Bg₁, Bg₂ | VERIFIED | Engineering shear convention |
| Classical stiffness | Kc = ∫ Bcᵀ C Bc dΩ | VERIFIED | Symmetric, PSD |
| Gradient stiffness | Kg = (1/10) Σ Lₖₗ ∫ Bgₖᵀ C Bgₗ dΩ | VERIFIED | Factor 1/10 confirmed |
| Mass matrix | M = M0 + ell_i² Mg | VERIFIED | M0 PD, Mg PSD |
| Constitutive C | Isotropic plane strain engineering | VERIFIED | C[2,2] = μ for engineering shear |
| Length tensor | L(θ) = Rᵀ L₀ R | VERIFIED | Quarter-turn covariance confirmed |
| Bloch transformation | d = T(k) d̄ | VERIFIED | T rectangular, not unitary |
| Phase subblock | T_SM diagonal unitary | PARTIAL | Full T is rectangular; only subblock unitary |
| Reduced matrices | K̄ = TᴴKT, M̄ = TᴴMT | VERIFIED | Hermitian, K̄ PSD, M̄ PD |
| Eigenproblem | K̄d = ω²M̄d | VERIFIED | Real non-negative eigenvalues |
| MAC definition | Mass-weighted branch tracking | DOCUMENTED | Framework described, not implemented |

## Issues Found

### Issue 1: T_SM Description

Current text: "T_SM(k) is a diagonal complex phase matrix... Each entry of the diagonal phase subblock T_SM(k) has unit modulus, so this subblock is unitary."

Correction needed: The full matrix T(k) is rectangular with full column rank, not unitary. Only the phase subblock T_SM is diagonal unitary. The text should distinguish the full transformation from the phase subblock.

### Issue 2: DOF Count Clarity

Current text: "This gives h=L/n=0.0625 and 8n²=2048 independent degrees of freedom per cell."

Clarification needed: 8n² is the reduced count after Bloch reduction. The full count before reduction is 8(N+1)² = 2312 for N=16.

### Issue 3: Quadrature for Cut Elements

Current text: "For elements intersected by the inclusion, we use sub-cell Gauss sampling with an O(h) geometric approximation."

Issue: No specific subcell integration algorithm is described. The O(h) convergence claim is not substantiated. No subcell integration code exists.

### Issue 4: Mass Matrix Definiteness

Current text: "Both M0 and Mg are symmetric and positive semi-definite. Their sum Me is strictly positive definite for any ρ > 0."

This is correct but could be more precise: M0 is positive definite, Mg is positive semidefinite, and their sum is positive definite.

### Issue 5: Rigid-Body vs Zero Modes

Current text does not clearly distinguish element rigid-body modes (3 per unconstrained element) from the two translational zero modes of the periodic cell at Gamma.

## Mathematical Corrections Required

See `Section4_Changes.md` for the specific text changes.
