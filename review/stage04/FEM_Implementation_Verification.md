# FEM Implementation Verification

## Summary

The reconstructed BFS FEM solver at `computational/src/bfs_solver.py` implements the
formulation described in approved Sections 2 and 4. All mathematical expressions
were independently derived and verified before implementation.

The solver supports both homogeneous and heterogeneous elements. For heterogeneous
elements intersected by a circular inclusion, subcell integration is used with
material properties evaluated at each subcell's integration points.

## Verification Method

Each equation in Section 4 was independently derived from the continuum formulation
in Section 2 and the Bloch–Floquet formulation in Section 3. The implementation
was then validated against:

1. **140 individual unit tests** (22 test categories) — all pass
2. **Benchmark against exact folded homogeneous analytical spectrum** — converges
   for all 5 test configurations (isotropic, anisotropic unrotated, anisotropic
   rotated, classical elasticity, micro-inertia only) with observed convergence
   orders of 4th–6th order
3. **Analytical energy checks** — strain energy for known fields matches exactly
4. **Sparse vs dense eigensolver agreement** — eigenvalues match to machine precision
5. **Quadrature-based inclusion area** — converges to analytical circle area
   with subcell refinement

## Sparse Computational Path

The solver implements a genuine sparse computational path for large meshes:

- **Global assembly**: produces `scipy.sparse.csr_matrix` (one nonzero per
  element DOF coupling)
- **Bloch transformation T(k)**: sparse matrix with exactly one nonzero entry
  per full-system row (value = phase factor of unit modulus)
  Dimensions: (8(N+1)² × 8N²), nnz = 8(N+1)²
- **Reduced matrices**: K̄ = Tᴴ K T, M̄ = Tᴴ M T computed with sparse
  matrix products (no dense conversion in the large-mesh path)
- **Generalized eigensolver**: `scipy.sparse.linalg.eigsh` with K̄, M=M̄ and
  shift-invert (σ=0) for the smallest eigenvalues
- **Dense reference path**: retained for small-mesh verification

A separate dense reference path is available for small-mesh verification and is
used by default for backward compatibility. The sparse path is activated by
passing `use_sparse=True` to `assemble_global`, `build_bloch_transformation`,
`bloch_reduce`, `solve_generalized_eigenproblem`, or `dispersion_path`.

## Equation-by-Equation Verification

### Eq. (BFS Interpolation): Tensor-product cubic Hermite

Verified: 4 vertices × 4 DOFs per component × 2 components = 32 DOFs/element.
Kronecker-delta properties confirmed for all 16 shape functions at all 4 corners.
Distinct symbols used for element half-widths (a,b) and vertex indices (v).

### Eq. (Vector Displacement Interpolation): N(x) d = [u1, u2]ᵀ

Verified: Nmat (2×32) correctly maps DOFs to displacement components at any
Gauss point. No u1-u2 mixing in the interpolation.

### Eq. (Strain-Displacement): Bc, Bg₁, Bg₂

Derived in engineering notation with ε_eng = [ε₁₁, ε₂₂, γ₁₂]ᵀ.
Factors of two verified for shear terms. Bc maps 32 DOFs → 3 strain components.
Bg₁, Bg₂ map 32 DOFs → 3 gradient components each.
Regression tests R1, R4 confirm correct mixed derivative handling and no
spurious u1-u2 cross-terms.

### Eq. (Classical Stiffness): Kc = ∫ Bcᵀ C Bc dΩ

Verified: symmetric, positive semidefinite. Energy check for u₁ = x field gives
exact analytical result (1.5 for unit element, λ=μ=1).
Quadrature exactness: 4×4 vs 8×8 Gauss rule agrees to machine precision.

### Eq. (Gradient Stiffness): Kg = (1/10) Σₖ Σₗ Lₖₗ ∫ Bgₖᵀ C Bgₗ dΩ

Verified: symmetric, positive semidefinite. Factor 1/10 confirmed from strain
energy density. Off-diagonal L₁₂/L₂₁ terms retained for rotated anisotropic tensors.
Regression test R1 confirms Bg2 includes d²u₂/dxdy for u₂ DOFs.

### Eq. (Mass): M = M0 + ell_i² Mg

Verified: M0 positive definite for ρ > 0. Mg positive semidefinite.
No u1-u2 cross-terms in Mg (kinetic energy separates by component).
M is positive definite for ρ > 0.
Phase-dependent ell_i(x) accumulated per integration point.
Regression test R4 confirms no spurious u1-u2 cross-component entries.

### Eq. (Bloch Transformation): d = T(k) d̄

Verified: T is rectangular with full column rank, NOT unitary.
Exactly one nonzero entry per row (unit-modulus phase factor).
Corner mapping: (N,N) gets product phase exp(i(kₓ+k_y)L).
Full DOFs = 8(N+1)², Reduced = 8N² (verified for N=4, 8, 16).
T_SM is rectangular (not diagonal unitary); maps slave DOFs to master DOFs.

### Eq. (Reduced Eigenproblem): K̄d = ω²M̄d

Verified: K̄ Hermitian PSD, M̄ Hermitian PD.
Generalized eigenvalues real and non-negative.
Gamma point: exactly 2 zero translational modes (homogeneous and heterogeneous).
Eigenvalue residuals < 10⁻⁸ (relative).
M-weighted orthogonality of eigenvectors verified.
Sparse vs dense eigenvalues agree to machine precision.
Scale-aware tolerance for negative eigenvalues; significant negatives raise
explicit ValueError.

## Heterogeneous Integration

Subcell integration for cut elements:
- Element divided into n_sub × n_sub subcells
- Each subcell center classified as matrix or inclusion material
- Gauss–Legendre quadrature within each subcell with corresponding properties
- Element matrix = sum of all subcell contributions

Inclusion area computed directly from quadrature points and weights used in
assembly, converging to analytical πr₀² with subcell refinement.

## Known Corrections to Section 4 Description

The following corrections have been applied to sections/sec04_fem.tex:

1. **T_SM described as "diagonal unitary matrix"** — Corrected: T(k) is rectangular
   with full column rank; T_SM maps slave to master DOFs with unit-modulus entries,
   one nonzero per row, but is rectangular (not square unitary).

2. **Symbol `a` reused for element dimension and vertex index** — Corrected:
   Vertex index changed from `a` to `v` to avoid conflict with element half-width `a`.

3. **Mesh notation `n` vs `N` inconsistent** — Corrected: consistently use `N`
   for number of elements per direction.

4. **Engineering strain not explicitly defined** — Added: ε_eng = [ε₁₁, ε₂₂, γ₁₂]ᵀ
   with explicit component definitions.

5. **Vector displacement interpolation matrix not defined** — Added: N(x) mapping
   DOFs to [u1, u2]ᵀ at any point.

6. **Phase-dependent coefficients outside heterogeneous integrals** — Corrected:
   L_tensor(x), C(x), ρ(x), ell_i(x) placed inside integrals for heterogeneous elements.

7. **Subcell integration algorithm not described** — Added: subdivision into
   n_sub × n_sub subcells, center-based material classification, per-subcell
   Gauss–Legendre quadrature.

8. **Unsupported universal 16×16 mesh adequacy claim** — Removed specific claim
   that all results use 16×16 mesh; mesh size now described parametrically.

9. **Unsupported adaptive branch-tracking claim** — Deferred to Stage 5; MAC
   framework described but automated branch tracking not claimed as implemented.

## Implementation Limitations

- PDF author-review deliverables blocked: no LaTeX (pdflatex) in environment
- Sparse path requires scipy; dense path available as fallback
- Branch tracking (MAC-based adaptive continuation) deferred to Stage 5
- No adaptive mesh refinement