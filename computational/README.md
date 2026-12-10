# Computational Directory — BFS FEM Solver

This directory contains the reconstructed BFS (Bogner-Fox-Schmit) bicubic Hermite
finite element solver for anisotropic strain-gradient elasticity with micro-inertia,
implemented as part of Stage 4 of the research project.

## IMPORTANT: Solver Provenance

NO original FEM solver exists in the repository. A thorough search of all branches,
commits, and archives confirmed that only LaTeX manuscript files and verification
scripts exist — there is no finite element assembly or solution code.

This implementation is a **reconstructed transparent BFS FEM implementation** built
from the approved continuum formulation (Section 2) and Bloch–Floquet formulation
(Section 3). It is NOT described as the recovered original solver. See
`review/stage04/FEM_Solver_Provenance.md` for details.

## Directory Structure

    computational/
        src/            Source code (bfs_solver.py)
        tests/          Unit tests (test_bfs_solver.py)
        inputs/         Input parameter files (case_H.json, case_C.json)
        scripts/        Execution scripts (benchmark_folded_spectrum.py)
        outputs/        Numerical output files
        README.md       This file
        requirements.txt Dependency versions

## Dependencies

- Python 3.10+
- numpy 2.4.6
- scipy 1.17.1 (required for sparse eigensolver; dense reference path available)

No installation required beyond numpy and scipy. The solver is pure Python/numpy/scipy.

## Execution

### Run unit tests

```bash
cd /home/user/FEM_9_18_Oct_APR_single_author
python3 computational/tests/test_bfs_solver.py
```

Expected output: "All 22 unit tests PASSED." Exit code 0.
140 individual test checks across 22 categories.

### Run preliminary benchmark

```bash
cd /home/user/FEM_9_18_Oct_APR_single_author
python3 computational/scripts/benchmark_folded_spectrum.py
```

Expected output: "Overall convergence: YES". Exit code 0.

Output written to `computational/outputs/benchmark_folded_spectrum_output.txt`
and `computational/outputs/benchmark_folded_spectrum_data.json`.

## Solver Capabilities

- BFS C¹-conforming bicubic Hermite element, 32 DOFs/element
- Classical stiffness: Kc = ∫ Bcᵀ C Bc dΩ
- Gradient stiffness: Kg = (1/10) Σₖ Σₗ Lₖₗ ∫ Bgₖᵀ C Bgₗ dΩ (full L tensor, incl. off-diagonal)
- Classical mass: M0 = ρ ∫ Nᵀ N dΩ
- Gradient mass: Mg = ρ Σₖ ∫ (∂N/∂xₖ)ᵀ (∂N/∂xₖ) dΩ (no u1-u2 cross-terms)
- Total mass: M = M0 + ell_i² Mg (ell_i evaluated per integration point for heterogeneous)
- Homogeneous and heterogeneous element support
- Subcell integration for elements intersected by circular inclusion
- Bloch transformation with master-slave reduction and corner phase mapping
- **Sparse computational path**: sparse global assembly, sparse Bloch T (one
  nonzero per row), sparse reduced matrices, sparse generalized eigensolver
- **Dense reference path**: retained for small-mesh verification
- Generalized eigenproblem: K̄ d = ω² M̄ d (scipy sparse eigsh with shift-invert;
  dense scipy eigh reference)
- Exact folded homogeneous spectrum for analytical benchmarking
- Scale-aware negative eigenvalue handling (significant negatives raise ValueError)

## Sparse vs Dense

By default, `assemble_global`, `build_bloch_transformation`, `bloch_reduce`,
`solve_generalized_eigenproblem`, and `dispersion_path` use dense matrices
for backward compatibility. Pass `use_sparse=True` to activate the sparse path.

The sparse path:
- Produces `scipy.sparse.csr_matrix` for K and M
- Builds T(k) as sparse with exactly nnz = 8(N+1)² (one per row)
- Computes K̄ = TᴴKT, M̄ = TᴴMT with sparse matrix products
- Solves with `scipy.sparse.linalg.eigsh(K̄, M=M̄, σ=0, which='LM')`
- No dense conversion in the large-mesh computational path

## Verified Properties (140 checks, 22 categories)

1. BFS nodal interpolation (Kronecker-delta property)
2. Polynomial reproduction
3. Physical-coordinate derivative scaling
4. Interelement C¹ continuity
5. Classical element stiffness symmetry
6. Gradient stiffness symmetry (incl. off-diagonal tensor terms)
7. Classical mass and gradient mass symmetry/definiteness
8. Rigid-body null modes (3 per element)
9. Quadrature exactness (4×4 Gauss–Legendre)
10. Global matrix assembly
11. Bloch phase and corner mapping
12. Full DOFs = 8(N+1)², Reduced DOFs = 8N² (e.g. N=16: 2312 → 2048)
13. Matrix Hermiticity and definiteness
14. Generalized eigenvalue residuals
15. Gamma-point: exactly 2 translational zero modes
16. Reciprocal-lattice periodicity: spectrum(k+G) = spectrum(k)
17. Time-reversal symmetry: spectrum(-k) = spectrum(k)
18. Classical and isotropic limiting cases
19. Anisotropic rotation consistency (quarter-turn covariance)
20. Composite material assignment and interface integration
21. Regression tests for known implementation bugs (R1–R8)
22. Sparse execution: sparse assembly, sparse T (one nonzero/row), sparse/dense
    eigenvalue agreement, complex Hermitian mass, negative eigenvalue rejection,
    phase-dependent micro-inertia, quadrature-based inclusion area, composite
    Gamma zero modes, eigenvalue residuals and M-weighted orthogonality

## Benchmark Results

Benchmark against exact folded homogeneous spectrum (Case H):
- Configurations: isotropic, anisotropic unrotated, anisotropic rotated,
  classical elasticity (l_iso=0, ell_i=0), micro-inertia only (l_iso=0, ell_i=0.2)
- Wave vectors: Gamma, X, M, generic interior
- Mesh sizes: 4×4, 8×8, 12×12
- All configurations show error reduction under mesh refinement
- Observed convergence orders: 4th–6th order
- Relative errors down to ~10⁻⁸ at N=12 for classical limit

## Heterogeneous Composite (Case C)

Case C parameters from `computational/inputs/case_C.json`:
- Epoxy matrix: ρ=1142, μ=1.48 GPa, λ=4.57 GPa
- YBCO inclusion: ρ=6333, μ=37 GPa, λ=95 GPa
- r₀/L = 0.30, circular inclusion at cell center

Subcell integration verifies:
- Matrix vs inclusion stiffness differ
- Density affects mass matrix
- Composite Gamma point: exactly 2 translational zero modes
- Inclusion area from quadrature converges to πr₀²

## Traceability

- Approved Section 2 (continuum) → constitutive matrices, strain energy, kinetic energy
- Approved Section 3 (Bloch–Floquet) → Bloch transformation, reduced eigenproblem
- Approved Section 4 (FEM) → element matrices, assembly, DOF counts
- All equations in sections/sec04_fem.tex correspond to routines in bfs_solver.py

## Limitations

- PDF author-review deliverables blocked: no LaTeX (pdflatex) in environment
- Branch tracking (MAC-based adaptive continuation) deferred to Stage 5
- No adaptive mesh refinement