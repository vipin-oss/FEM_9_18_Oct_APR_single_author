# Section 4 Equation Verification

## Verification Approach

Each equation in Section 4 was independently derived from first principles using
the approved continuum formulation (Section 2) and Bloch–Floquet formulation
(Section 3). The implementation in `computational/src/bfs_solver.py` was then
validated against these derivations.

## BFS Interpolation (Eqs. for N_{a,p}, nodal DOF vector)

### Derivation

1D cubic Hermite basis on [-1,1]:
- H₁(ξ) = (1/4)(ξ-1)²(ξ+2): value at ξ=-1
- H₂(ξ) = (1/4)(ξ-1)²(ξ+1): derivative at ξ=-1
- H₃(ξ) = (1/4)(ξ+1)²(2-ξ): value at ξ=+1
- H₄(ξ) = (1/4)(ξ+1)²(ξ-1): derivative at ξ=+1

2D BFS shape functions with physical scaling:
- N_value = h_v(ξ)·h_v(η)
- N_dx = ax·h_d(ξ)·h_v(η) → ∂N_dx/∂x = h_d'(ξ)·h_v(η)
- N_dy = ay·h_v(ξ)·h_d(η) → ∂N_dy/∂y = h_v(ξ)·h_d'(η)
- N_dxy = ax·ay·h_d(ξ)·h_d(η) → ∂²N_dxy/∂x∂y = h_d'(ξ)·h_d'(η)

### Verification

- Kronecker-delta property: N_value=1 at own node, 0 at others; derivatives = 1 at own node for corresponding DOF type
- Polynomial reproduction: u = x + y² reproduced exactly (machine precision)
- 32 DOFs/element confirmed (4 vertices × 4 DOFs × 2 components)

## Strain-Displacement Matrices (Bc, Bg₁, Bg₂)

### Engineering Notation

ε_eng = [ε₁₁, ε₂₂, γ₁₂]ᵀ where γ₁₂ = 2ε₁₂
η_eng,k = [∂ε₁₁/∂xₖ, ∂ε₂₂/∂xₖ, 2∂ε₁₂/∂xₖ]ᵀ

### Bc (3×32)

Row 0 (ε₁₁ = ∂u₁/∂x): ∂N/∂x for u1 DOFs
Row 1 (ε₂₂ = ∂u₂/∂y): ∂N/∂y for u2 DOFs
Row 2 (γ₁₂ = ∂u₁/∂y + ∂u₂/∂x): ∂N/∂y for u1 DOFs + ∂N/∂x for u2 DOFs

### Bg₁ (3×32) = ∂ε/∂x

Row 0: ∂²u₁/∂x² for u1 DOFs
Row 1: ∂²u₂/∂x∂y for u2 DOFs
Row 2: ∂²u₁/∂x∂y + ∂²u₂/∂x² for u1+u2 DOFs

### Bg₂ (3×32) = ∂ε/∂y

Row 0: ∂²u₁/∂x∂y for u1 DOFs
Row 1: ∂²u₂/∂y² for u2 DOFs
Row 2: ∂²u₁/∂y² + ∂²u₂/∂x∂y for u1+u2 DOFs

### Verification

- Bg2 row 2 for u2 DOFs includes ∂²u₂/∂x∂y term (bug found and fixed during implementation)
- Factors of 2 verified for engineering shear
- Energy check: u₁ = x gives exactly 0.375 strain energy for unit element

## Constitutive Matrix C (Engineering)

C_eng = [[λ+2μ, λ, 0], [λ, λ+2μ, 0], [0, 0, μ]]

### Verification

- ε_engᵀ C_eng ε_eng = Cᵢⱼₘₙ εᵢⱼ εₘₙ for isotropic plane strain
- Shear term: μ·γ₁₂² = 4με₁₂² matches tensor form

## Stiffness Matrices

### Kc = ∫ Bcᵀ C Bc dΩ

Verified: symmetric, PSD, 3 rigid-body null modes per element.

### Kg = (1/10) Σₖ Σₗ Lₖₗ ∫ Bgₖᵀ C Bgₗ dΩ

Factor 1/10 derived from W_grad = (1/20) Lₖₗ Cᵢⱼₘₙ ηᵢⱼₖ ηₘₙₗ.
Verified: η_eng,kᵀ C_eng η_eng,l = Cᵢⱼₘₙ ηᵢⱼₖ ηₘₙₗ.
Off-diagonal L₁₂/L₂₁ retained for rotated tensors.

## Mass Matrices

### M0 = ρ ∫ Nᵀ N dΩ

Verified: positive definite for ρ > 0, symmetric.

### Mg = ρ Σₖ ∫ (∂N/∂xₖ)ᵀ (∂N/∂xₖ) dΩ

Verified: positive semidefinite, symmetric, NO u1-u2 cross-terms.
Critical implementation detail: u1 and u2 gradients computed separately.

### M = M0 + ell_i² Mg

Verified: positive definite for ρ > 0.

## Bloch Transformation

### T(k) Structure

Rectangular, full column rank, NOT unitary.
Phase subblock T_SM is diagonal unitary.

### Master/Slave Partition

- Interior nodes: all 8 DOFs independent
- Left face (x=0): master for x-direction
- Bottom face (y=0): master for y-direction
- Right face (x=L): slave from left with phase exp(ikₓL)
- Top face (y=L): slave from bottom with phase exp(ik_yL)
- Corner (N,N): slave from (0,0) with phase exp(i(kₓ+k_y)L)

### DOF Counts

Full: 8(N+1)². Reduced: 8N².
N=16: 2312 full → 2048 reduced.

### Verification

- TᵀT entries have unit modulus for phase entries
- Corner (N,N) phase = exp(i(kₓ+k_y)L) relative to (0,0)
- K̄ = TᴴKT Hermitian PSD, M̄ = TᴴMT Hermitian PD

## Eigenproblem

### K̄d = ω²M̄d

Solved via Cholesky factorization of M̄: M̄ = LLᴴ, then standard eigenproblem on L⁻¹K̄L⁻ᴴ.

### Verification

- Eigenvalues real and non-negative
- Eigenvalue residuals < 10⁻⁸ (relative)
- Gamma point: exactly 2 zero translational modes
- Reciprocal periodicity: spectrum(k+G) = spectrum(k)
- Time-reversal: spectrum(-k) = spectrum(k)
