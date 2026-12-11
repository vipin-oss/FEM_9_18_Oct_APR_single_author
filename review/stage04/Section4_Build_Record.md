# Section 4 Build Record

## Build Date

2026-12-08

## Branch

`arena/7c507f8d-fem-9-18-oct-apr-single-author`

## Final Commit

`9df2a13` (plus subsequent commits for sparse path, tests, benchmark, Section 4 corrections)

## Files Modified

- `sections/sec04_fem.tex` — Section 4 revision (all 11 corrections applied)
- `review/stage04/` — All Stage 4 deliverables updated
- `computational/src/bfs_solver.py` — Sparse path, sparse Bloch T, sparse eigensolver, heterogeneous support, eigenvalue safety
- `computational/tests/test_bfs_solver.py` — 22 test categories, 140 checks
- `computational/scripts/benchmark_folded_spectrum.py` — Corrected classical limit, convergence orders, JSON output
- `computational/README.md` — Updated for sparse path, scipy, heterogeneous support
- `computational/requirements.txt` — Added scipy==1.17.1

## Files Created

### Computational Solver

- `computational/src/bfs_solver.py`
- `computational/tests/test_bfs_solver.py`
- `computational/scripts/benchmark_folded_spectrum.py`
- `computational/inputs/case_H.json`
- `computational/inputs/case_C.json`
- `computational/README.md`
- `computational/requirements.txt`

### Output Files

- `computational/outputs/benchmark_folded_spectrum_output.txt`
- `computational/outputs/benchmark_folded_spectrum_data.json`

### Review Documents

- `review/stage04/FEM_Solver_Provenance.md`
- `review/stage04/FEM_Implementation_Verification.md`
- `review/stage04/FEM_Unit_Test_Report.md`
- `review/stage04/FEM_Preliminary_Benchmark.md`
- `review/stage04/Section4_Mathematical_Audit.md`
- `review/stage04/Section4_Equation_Verification.md`
- `review/stage04/Section4_Changes.md`
- `review/stage04/Stage5_Verification_Ledger.md`
- `review/stage04/Computational_Preservation_Inventory.md`
- `review/stage04/Section4_Build_Record.md`

## Build Commands

### Unit Tests

```bash
python3 computational/tests/test_bfs_solver.py
```

Result: 140 passed, 0 failed. Exit code 0.

### Preliminary Benchmark

```bash
python3 computational/scripts/benchmark_folded_spectrum.py
```

Result: Overall convergence: YES. Exit code 0.

Output: `benchmark_folded_spectrum_output.txt` and `benchmark_folded_spectrum_data.json`

### LaTeX Compilation (PDF Deliverables)

LaTeX (pdflatex) is NOT available in this build environment. PDFs could not be
generated here. This is a **remaining blocker** for author-review deliverables.

The five mandatory PDFs (Section4_OLD.pdf, Section4_NEW.pdf, Section4_COMPARE.pdf,
Manuscript_OLD_Stage4.pdf, Manuscript_NEW_Stage4.pdf) must be produced in an
environment with a working LaTeX installation using the standard review build
pipeline. The MD source files for all Stage 4 deliverables are complete and
tracked by Git.

## Verified Numerical Properties

| Property | Result |
|----------|--------|
| Unit tests | 140/140 pass (22 categories) |
| Benchmark convergence | All 5 configurations converge |
| Observed convergence orders | 4th–6th order |
| Max relative error (N=12, classical) | ~10⁻⁸ |
| Rayleigh-Ritz upper bound | All eigenvalues are upper bounds |
| Gamma zero modes (homogeneous) | Exactly 2 |
| Gamma zero modes (heterogeneous) | Exactly 2 |
| DOF counts (N=16) | 2312 full, 2048 reduced |
| Sparse vs dense eigenvalue agreement | Machine precision (~10⁻¹⁴) |
| Sparse Bloch T nonzeros | Exactly one per row (nnz = 8(N+1)²) |
| Inclusion area quadrature | Converges to πr₀² with subcell refinement |

## Sparse Computational Path Verification

| Component | Sparse Implementation | Verification |
|-----------|----------------------|--------------|
| Global assembly | `scipy.sparse.csr_matrix` | Test 22a |
| Bloch transformation T(k) | Sparse CSR, 1 nonzero/row | Test 22b |
| Reduced matrices K̄, M̄ | Sparse products TᴴKT, TᴴMT | Test 22c |
| Generalized eigensolver | `scipy.sparse.linalg.eigsh(K̄, M=M̄, σ=0)` | Test 22c |
| Dense reference | `scipy.linalg.eigh(K̄, M̄)` | Test 14, 22c |

## Preservation Status

All files committed and pushed to `arena/7c507f8d-fem-9-18-oct-apr-single-author`.
Sections 1–3 preserved unchanged. No merge to main. Stage 5 not started.