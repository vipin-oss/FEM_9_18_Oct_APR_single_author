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

No scipy required — uses dense Cholesky-based generalized eigensolver from numpy.

## Installation

```bash
pip install numpy
```

No installation required beyond numpy. The solver is pure Python/numpy.

## Execution

### Run unit tests

```bash
cd /home/user/FEM_9_18_Oct_APR_single_author
python3 computational/tests/test_bfs_solver.py
```

Expected output: "All 20 unit tests PASSED." Exit code 0.

### Run preliminary benchmark

```bash
cd /home/user/FEM_9_18_Oct_APR_single_author
python3 computational/scripts/benchmark_folded_spectrum.py
```

Expected output: "Overall convergence: YES". Exit code 0.

Output written to `computational/outputs/benchmark_folded_spectrum_output.txt`.

## Solver Capabilities

- BFS C¹-conforming bicubic Hermite element, 32 DOFs/element
- Classical stiffness: Kc = ∫ Bcᵀ C Bc dΩ
- Gradient stiffness: Kg = (1/10) Σₖ Σₗ Lₖₗ ∫ Bgₖᵀ C Bgₗ dΩ (full L tensor, incl. off-diagonal)
- Classical mass: M0 = ρ ∫ Nᵀ N dΩ
- Gradient mass: Mg = ρ Σₖ ∫ (∂N/∂xₖ)ᵀ (∂N/∂xₖ) dΩ (no u1-u2 cross-terms)
- Total mass: M = M0 + ell_i² Mg
- Bloch transformation with master-slave reduction and corner phase mapping
- Generalized eigenproblem: K̄ d = ω² M̄ d (dense Cholesky + eigh)
- Exact folded homogeneous spectrum for analytical benchmarking

## Verified Properties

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

## Benchmark Results

Preliminary benchmark against exact folded homogeneous spectrum (Case H):
- Configurations: isotropic, anisotropic unrotated, anisotropic rotated,
  classical limit, zero micro-inertia
- Wave vectors: Gamma, X, M, generic interior
- Mesh sizes: 4×4, 8×8, 12×12
- All configurations show error reduction under mesh refinement
- Relative errors down to ~10⁻⁶ at N=12 for classical limit

## Traceability

- Approved Section 2 (continuum) → constitutive matrices, strain energy, kinetic energy
- Approved Section 3 (Bloch–Floquet) → Bloch transformation, reduced eigenproblem
- Approved Section 4 (FEM) → element matrices, assembly, DOF counts
- All equations in sections/sec04_fem.tex correspond to routines in bfs_solver.py
