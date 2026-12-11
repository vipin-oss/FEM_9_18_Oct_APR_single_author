# Computational Reproducibility

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08

---

## 1. Solver Provenance

**NO original FEM solver exists in the repository.** A thorough search of all branches, commits, and archives confirmed that only LaTeX manuscript files and verification scripts exist — there is no finite element assembly or solution code from the original research.

This implementation is a **reconstructed transparent BFS FEM implementation** built from the approved continuum formulation (Section 2) and Bloch–Floquet formulation (Section 3). It is **NOT described as the recovered original solver**.

## 2. Dependencies

| Package | Version | Installation |
|---------|---------|--------------|
| Python | 3.10+ | System Python |
| numpy | 2.4.6 | `pip install numpy==2.4.6` |
| scipy | 1.17.1 | `pip install scipy==1.17.1` |

No additional installation required. The solver is pure Python/numpy/scipy.

## 3. Execution Sequence

```bash
cd /home/user/FEM_9_18_Oct_APR_single_author

# 1. Unit tests (140 checks, 22 categories)
python3 computational/tests/test_bfs_solver.py
# Expected: "All 22 unit tests PASSED."

# 2. Homogeneous benchmark against exact folded spectrum
python3 computational/scripts/benchmark_folded_spectrum.py
# Expected: "Overall convergence: YES"

# 3. Case C composite benchmark
python3 computational/scripts/case_C_benchmark.py

# 4. Section 5 verification
python3 computational/scripts/section5_verify_homogeneous.py
python3 computational/scripts/section5_verify_case_C.py
python3 computational/scripts/section5_wavevector_sampling.py

# 5. Section 6 figures and analysis
python3 computational/scripts/section6_figures.py
python3 computational/scripts/section6_composite_anisotropy.py
python3 computational/scripts/section6_mode_shapes.py
python3 computational/scripts/section6_mode_shapes_figure.py
```

## 4. Program-to-Figure/Table Mapping

See `02_Complete_FEM_Source_Code.zip` → `PROGRAM_TO_FIGURE_MAP.md` for complete mapping.

## 5. Input Files

| File | Description |
|------|-------------|
| `computational/inputs/case_H.json` | Case H: homogeneous reference, L=1.0, λ=μ=1.0, ρ=1.0, l_iso=0.20, ell_i=0.20, 16×16 mesh |
| `computational/inputs/case_C.json` | Case C: epoxy-YBCO composite, r0/L=0.30, 4×4 mesh, 21×21 zone grid |

## 6. Output Data

All numerical outputs are in `computational/outputs/`:
- JSON files with structured numerical data
- TXT files with human-readable output
- Execution logs for benchmark and tests

## 7. Verification Results

| Check | Result | Criterion |
|-------|--------|-----------|
| Unit tests | 22/22 PASSED | All 140 individual checks |
| Benchmark convergence | YES | Error reduction under mesh refinement |
| Hermiticity | 2.01×10⁻¹⁶, 5.63×10⁻¹⁷ | < 10⁻¹² |
| Energy-flux residual | 6.91×10⁻¹⁰ | < 10⁻⁶ |
| Micro-inertia limit | 2.85×10⁻⁴ from asymptote | < 10⁻³ |

## 8. Limitations

- PDF author-review deliverables blocked: no LaTeX (pdflatex) in environment
- Branch tracking (MAC-based adaptive continuation) deferred
- No adaptive mesh refinement
- Reconstructed solver is not the original historical solver

## 9. Clean-Checkout Smoke Test

Not performed (no LaTeX environment for PDF compilation). All Python scripts are standalone and can be run on a clean checkout with numpy and scipy installed.
