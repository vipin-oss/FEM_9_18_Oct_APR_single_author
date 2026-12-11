# Computational Preservation Inventory

## Files Preserved

### Source Code

| File | Description | Tracked by Git |
|------|-------------|----------------|
| `computational/src/bfs_solver.py` | BFS FEM solver (reconstructed, sparse + dense, homogeneous + heterogeneous) | Yes |
| `computational/tests/test_bfs_solver.py` | 22 unit tests, 140 checks | Yes |
| `computational/scripts/benchmark_folded_spectrum.py` | Benchmark script (corrected limits, convergence orders) | Yes |

### Input Files

| File | Description | Tracked by Git |
|------|-------------|----------------|
| `computational/inputs/case_H.json` | Case H (homogeneous) parameters | Yes |
| `computational/inputs/case_C.json` | Case C (composite) parameters | Yes |

### Output Files

| File | Description | Tracked by Git |
|------|-------------|----------------|
| `computational/outputs/benchmark_folded_spectrum_output.txt` | Benchmark results (text) | Yes |
| `computational/outputs/benchmark_folded_spectrum_data.json` | Benchmark results (machine-readable JSON) | Yes |

### Documentation

| File | Description | Tracked by Git |
|------|-------------|----------------|
| `computational/README.md` | Build and execution instructions | Yes |
| `computational/requirements.txt` | Dependency versions | Yes |
| `review/stage04/FEM_Solver_Provenance.md` | Solver provenance inventory | Yes |
| `review/stage04/FEM_Implementation_Verification.md` | Implementation verification | Yes |
| `review/stage04/FEM_Unit_Test_Report.md` | Unit test results | Yes |
| `review/stage04/FEM_Preliminary_Benchmark.md` | Benchmark results | Yes |
| `review/stage04/Section4_Mathematical_Audit.md` | Section 4 audit | Yes |
| `review/stage04/Section4_Equation_Verification.md` | Equation derivations | Yes |
| `review/stage04/Section4_Changes.md` | Section 4 revision plan | Yes |
| `review/stage04/Stage5_Verification_Ledger.md` | Stage 5 action items | Yes |
| `review/stage04/Computational_Preservation_Inventory.md` | This file | Yes |
| `review/stage04/Section4_Build_Record.md` | Build record | Yes |

## Execution Instructions

### From Clean Checkout

1. Clone repository: `git clone https://github.com/vipin-oss/FEM_9_18_Oct_APR_single_author.git`
2. Checkout branch: `git checkout arena/7c507f8d-fem-9-18-oct-apr-single-author`
3. Install dependencies: `pip install -r computational/requirements.txt`
4. Run unit tests: `python3 computational/tests/test_bfs_solver.py`
5. Run benchmark: `python3 computational/scripts/benchmark_folded_spectrum.py`

### Expected Results

- Unit tests: "All 22 unit tests PASSED." Exit code 0. (140 individual checks)
- Benchmark: "Overall convergence: YES". Exit code 0.

## Dependency Versions

- Python 3.11
- numpy 2.4.6
- scipy 1.17.1 (required for sparse eigensolver; dense reference path available)

## Sparse Computational Path

- Global assembly: `scipy.sparse.csr_matrix`
- Bloch transformation T(k): sparse, exactly one nonzero per row
- Reduced matrices: sparse products TᴴKT, TᴴMT
- Eigensolver: `scipy.sparse.linalg.eigsh(K̄, M=M̄, σ=0, which='LM')`
- Dense reference path retained for small-mesh verification

## Traceability

| Manuscript Equation | Computational Routine | Numerical Evidence |
|--------------------|----------------------|-------------------|
| BFS interpolation | `bfs_shape_functions()` | Test 1, 2, 3 |
| Vector interpolation N(x) | Nmat in `_accumulate_element_matrices()` | Test 22c |
| Strain matrices Bc, Bg₁, Bg₂ | `bfs_strain_matrices()` | Test 1, 5, 6, R1 |
| Classical stiffness Kc | `_accumulate_element_matrices()` | Test 5, 8 |
| Gradient stiffness Kg | `_accumulate_element_matrices()` | Test 6, 8 |
| Mass matrices M0, Mg | `_accumulate_element_matrices()` | Test 7, R4 |
| Bloch transformation T(k) | `build_bloch_transformation()` | Test 11, 12, 22a, 22b |
| Sparse Bloch T (one nonzero/row) | `build_bloch_transformation(use_sparse=True)` | Test 22b |
| Sparse reduced matrices | `bloch_reduce(use_sparse=True)` | Test 22c |
| Sparse eigensolver | `solve_generalized_eigenproblem(use_sparse=True)` | Test 22c |
| Dense eigensolver reference | `solve_generalized_eigenproblem(use_sparse=False)` | Test 14, 22c |
| Negative eigenvalue handling | `solve_generalized_eigenproblem()` neg_tol | Test 22e |
| Phase-dependent micro-inertia | `_accumulate_element_matrices()` ell_i per point | Test 22f |
| Inclusion area from quadrature | `compute_inclusion_area_from_quadrature()` | Test 22g |
| Composite Gamma zero modes | `assemble_global()` + `inclusion=` | Test 22h |
| Eigenvalue residuals + M-orthogonality | `solve_generalized_eigenproblem()` | Test 22i |
| Exact folded spectrum | `exact_folded_spectrum()` | Benchmark output |

## Git Preservation Verification

All files listed above are tracked by Git on branch
`arena/7c507f8d-fem-9-18-oct-apr-single-author`. No essential files are in
temporary directories. No files are excluded by .gitignore.