# Section 4 Build Record

## Build Date

2026-12-08

## Branch

`arena/7c507f8d-fem-9-18-oct-apr-single-author`

## Starting Commit

`04cccaa` (Stage 3 approved baseline)

## Files Modified

- `sections/sec04_fem.tex` — Section 4 revision (minimum necessary changes)
- `review/stage04/` — All Stage 4 deliverables (10 MD files)
- `computational/` — Complete solver, tests, inputs, outputs, docs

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
Result: 123 passed, 0 failed. Exit code 0.

### Preliminary Benchmark
```bash
python3 computational/scripts/benchmark_folded_spectrum.py
```
Result: Overall convergence: YES. Exit code 0.

### LaTeX Compilation

LaTeX (pdflatex) is not available in this build environment. PDFs (Section4_OLD.pdf, Section4_NEW.pdf, Section4_COMPARE.pdf, Manuscript_OLD_Stage4.pdf, Manuscript_NEW_Stage4.pdf) could not be generated here. They must be produced in an environment with a working LaTeX installation using the standard review build pipeline.

The MD source files for all Stage 4 deliverables are complete and tracked by Git.

## Verified Numerical Properties

| Property | Result |
|----------|--------|
| Unit tests | 123/123 pass |
| Benchmark convergence | All 5 configurations converge |
| Max relative error (N=12, classical) | ~10⁻⁶ |
| Rayleigh-Ritz upper bound | All eigenvalues are upper bounds |
| Gamma zero modes | Exactly 2 |
| DOF counts (N=16) | 2312 full, 2048 reduced |

## Preservation Status

All files committed and pushed to `arena/7c507f8d-fem-9-18-oct-apr-single-author`.
