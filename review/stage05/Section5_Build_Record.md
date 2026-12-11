# Section 5 Build Record

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Baseline commit:** `13a26f4`
**Date:** 2026-12-08

---

## 1. Environment

- OS: Linux (python3.11)
- Python packages: numpy 2.4.6, scipy 1.17.1
- LaTeX: Not available (no pdflatex/xelatex/lualatex, no root access to install)
- Git branch: `arena/7c507f8d-fem-9-18-oct-apr-single-author`

---

## 2. Scripts Executed

| Script | Output | Runtime |
|--------|--------|---------|
| `computational/tests/test_bfs_solver.py` | All 140 tests PASS | ~1.7s |
| `computational/scripts/section5_verify_homogeneous.py` | Case H verification (N=4,8,12,16) | ~178s |
| `computational/scripts/section5_verify_case_C.py` | Case C verification (N=4,8,16,32; sparse N>=16; Löwdin orthonormalization; bands 3-4) | ~8 min |
| `computational/scripts/section5_wavevector_sampling.py` | Wave-vector sampling (40,80,160,320,5120 densities; Stage 3 CSV reference; Gamma-X vs full path) | ~52s |

---

## 3. Output Files Generated

### Computational outputs:
- `computational/outputs/section5_case_H_verification.json`
- `computational/outputs/section5_case_H_verification.txt`
- `computational/outputs/section5_case_C_verification.json`
- `computational/outputs/section5_case_C_verification.txt`
- `computational/outputs/section5_wavevector_sampling.json`
- `computational/outputs/section5_wavevector_sampling.txt`

### Computational scripts:
- `computational/scripts/section5_verify_homogeneous.py`
- `computational/scripts/section5_verify_case_C.py`
- `computational/scripts/section5_wavevector_sampling.py`

### Review documents:
- `review/stage05/Section5_Verification_Report.md`
- `review/stage05/Section5_Changes.md`
- `review/stage05/Numerical_Convergence_Report.md`
- `review/stage05/Historical_vs_Reconstructed_Results.md`
- `review/stage05/Section6_Required_Corrections.md`
- `review/stage05/Section5_Build_Record.md`

---

## 4. Reproducible Run Instructions

```bash
# From repository root
cd /home/user/FEM_9_18_Oct_APR_single_author

# Run all unit tests (should pass 140/140)
python3 -B computational/tests/test_bfs_solver.py

# Run Case H verification
python3 -B computational/scripts/section5_verify_homogeneous.py

# Run Case C verification
python3 -B computational/scripts/section5_verify_case_C.py

# Run wave-vector sampling analysis
python3 -B computational/scripts/section5_wavevector_sampling.py
```

---

## 5. PDF Compilation

LaTeX is not available in this environment. Per the standing instruction C9:
- PDF generation is blocked
- Do not claim author-review deliverables complete
- Provide build instructions instead

**Build instructions (when LaTeX is available):**
```bash
sudo apt-get install texlive-latex-base texlive-latex-recommended texlive-fonts-recommended
pdflatex 02_Blinded_Manuscript_IJES.tex
pdflatex 02_Blinded_Manuscript_IJES.tex  # second pass for cross-references
```

---

## 6. Files Preserved (Not Overwritten)

| File | Status |
|------|--------|
| `computational/outputs/benchmark_folded_spectrum_output.txt` | Preserved (original Stage 4) |
| `computational/outputs/benchmark_folded_spectrum_data.json` | Preserved (original Stage 4) |
| `computational/outputs/case_C_benchmark.json` | Preserved (original Stage 4) |
| `computational/outputs/case_C_benchmark.txt` | Preserved (original Stage 4) |
| `computational/src/bfs_solver.py` | Preserved (no modifications in Section 5) |
| `sections/sec01_intro.tex` through `sec04_fem.tex` | Preserved (locked per instructions) |

---

## 7. Git Status

All computational files tracked by Git. Commit hash: [to be assigned on commit]
