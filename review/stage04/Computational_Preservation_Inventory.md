# Computational Preservation Inventory

## Files Preserved

### Source Code

| File | Description | Tracked by Git |
|------|-------------|----------------|
| `computational/src/bfs_solver.py` | BFS FEM solver (reconstructed) | Yes |
| `computational/tests/test_bfs_solver.py` | 20 unit tests, 123 checks | Yes |
| `computational/scripts/benchmark_folded_spectrum.py` | Preliminary benchmark script | Yes |

### Input Files

| File | Description | Tracked by Git |
|------|-------------|----------------|
| `computational/inputs/case_H.json` | Case H (homogeneous) parameters | Yes |
| `computational/inputs/case_C.json` | Case C (composite) parameters | Yes |

### Output Files

| File | Description | Tracked by Git |
|------|-------------|----------------|
| `computational/outputs/benchmark_folded_spectrum_output.txt` | Benchmark results | Yes |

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
3. Install dependencies: `pip install numpy==2.4.6`
4. Run unit tests: `python3 computational/tests/test_bfs_solver.py`
5. Run benchmark: `python3 computational/scripts/benchmark_folded_spectrum.py`

### Expected Results

- Unit tests: "All 20 unit tests PASSED." Exit code 0.
- Benchmark: "Overall convergence: YES". Exit code 0.

## Dependency Versions

- Python 3.11
- numpy 2.4.6
- No scipy required

## Traceability

| Manuscript Equation | Computational Routine | Numerical Evidence |
|--------------------|----------------------|-------------------|
| BFS interpolation | `bfs_shape_functions()` | Test 1, 2, 3 |
| Strain matrices Bc, Bg₁, Bg₂ | `bfs_strain_matrices()` | Test 1, 5, 6 |
| Classical stiffness Kc | `element_matrices()` | Test 5, 8 |
| Gradient stiffness Kg | `element_matrices()` | Test 6, 8 |
| Mass matrices M0, Mg | `element_matrices()` | Test 7 |
| Bloch transformation T(k) | `build_bloch_transformation()` | Test 11, 12 |
| Reduced eigenproblem | `solve_generalized_eigenproblem()` | Test 13, 14, 15 |
| Exact folded spectrum | `exact_folded_spectrum()` | Benchmark output |

## Git Preservation Verification

All files listed above are tracked by Git on branch
`arena/7c507f8d-fem-9-18-oct-apr-single-author`. No essential files are in
temporary directories. No files are excluded by .gitignore.
