# FEM Solver Provenance Inventory

## Search for Original FEM Solver

A thorough search was conducted across all accessible repository locations:

| Location | Result |
|----------|--------|
| Working branch `arena/7c507f8d-fem-9-18-oct-apr-single-author` | No FEM solver found |
| `main` branch | No FEM solver found |
| All git commits (`git log --all`) | No .py, .cpp, .f90, .m, .jl, or .ipynb FEM files |
| All commit name-only file listings | No source code files of any kind |
| ZIP/archive files in any commit | None found |
| `review/stage02/` scripts | Verification/numerical investigation scripts only (no FEM assembly) |
| `review/stage03/` scripts | Gap/CFD verification scripts only (no FEM assembly) |

## Finding

**No original FEM solver exists in the repository.** The repository contains only:
- LaTeX manuscript source files (`sections/`, root `.tex` files)
- Figure PDFs (`figures/`)
- Tables (`tables/`)
- Bibliography (`references_IJES.bib`)
- Review scripts for mathematical/numerical verification (`review/stage02/`, `review/stage03/`)
- No finite element assembly, stiffness/mass matrix computation, or eigensolver code

## Action Taken

Per the Stage 4 instructions (PART A2), a **transparent BFS FEM implementation was reconstructed** from the approved continuum formulation (Section 2) and Bloch–Floquet formulation (Section 3).

### Reconstruction Location

`computational/src/bfs_solver.py` — complete BFS FEM solver implementation

### Key Implementation Details

| Aspect | Implementation |
|--------|---------------|
| Element | BFS bicubic Hermite, 32 DOFs/element (4 vertices × 4 DOFs × 2 components) |
| Shape functions | Tensor-product 1D cubic Hermite with physical-coordinate scaling |
| Classical stiffness | Kc = ∫ Bcᵀ C Bc dΩ |
| Gradient stiffness | Kg = (1/10) Σₖ Σₗ Lₖₗ ∫ Bgₖᵀ C Bgₗ dΩ (full L tensor, incl. L12/L21) |
| Classical mass | M0 = ρ ∫ Nᵀ N dΩ |
| Gradient mass | Mg = ρ Σₖ ∫ (∂N/∂xₖ)ᵀ (∂N/∂xₖ) dΩ (no u1-u2 cross-terms) |
| Total mass | M = M0 + ell_i² Mg |
| Bloch transformation | Master-slave reduction, T is rectangular (full column rank, not unitary) |
| DOF counts | Full = 8(N+1)², Reduced = 8N² (N=16: 2312 → 2048) |
| Eigensolver | Dense Cholesky + numpy.linalg.eigh |
| Language | Python 3 + numpy only |

### Distinction from Original

This implementation is **never described as the recovered original solver**. It is a reconstructed implementation built from first principles based on the approved manuscript formulations. No claim is made that it matches any historical implementation, since no historical implementation exists.

### Historical Computational Evidence

No historical computational evidence exists to preserve or reproduce. The only computational artifacts in the repository are the Stage 2 and Stage 3 verification scripts, which are preserved and committed.
