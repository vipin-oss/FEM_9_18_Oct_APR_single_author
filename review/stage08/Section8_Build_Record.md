# Section 8 Build Record

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Commit:** Baseline `69a69e0`
**Date:** 2026-12-08
**Status:** Section 8 revised (minimum-change)

---

## 1. Modified Files

| File | Change Type |
|------|-------------|
| `sections/sec08_discussion.tex` | Full text revision per B1-B7 |

## 2. Preserved Files (No Changes)

| File | Reason |
|------|--------|
| `sections/sec01_intro.tex` through `sections/sec07_steering.tex` | Not modified per minimum-change policy (Section 7 corrections already committed separately) |
| `sections/appA_asymptotics.tex` through `sections/appC_extended_checks.tex` | Not modified |
| All figures | Not modified |
| All tables | Not modified |

## 3. Numerical Values Referenced (All Previously Verified)

| Quantity | Value | Source |
|----------|-------|--------|
| p (convergence rate) | 4.17 | Section 5 mesh convergence |
| Energy-flux residual | 6.91×10⁻¹⁰ | Section 5 consistency checks |
| Transfer-matrix fit | 2.22×10⁻¹⁶ | Section 5 consistency checks |
| Band 3-4 separation at N=4 | +801.3 rad/s | Section 6 reconstructed results |
| Band 3-4 separation at N=32 | +766.7 rad/s | Section 6 reconstructed results |
| Historical gap sequence | 2.5732 → 1.9179 | Section 6 historical data |
| Largest sampled Δ_GX | 0.0677 at (θ=0°, AR=7) | Section 6 |
| 81-point Δ_GX | 0.0186 | Section 6 |
| 5121-point Δ_GX | 0.0003 | Section 6 |
| Asymptote v_p,∞ | 0.3162278 | Section 7 / Appendix A |

## 4. C9: PDF Generation

**Status:** Blocked — no LaTeX/pdflatex available in environment.

**Impact:** Cannot produce OLD, NEW, or comparison PDFs for Section 8.

**Required for PDF generation:** pdflatex (TeX Live), bibtex, manuscript compilation toolchain.

## 5. Consequential Changes for Future Stages

| Section | Needed Change | Priority |
|---------|--------------|----------|
| Abstract | May need to reflect no-complete-gap conclusion for homogeneous medium | Low |
| Conclusions | May need to reflect corrected phase-velocity classification | Low |
| Appendices | Already consistent with Section 7 corrections | N/A |

**Minimum-change policy:** These are recorded for future stages, not applied now.

---

**Section 8 is complete and committed. Awaiting independent verification and author approval.**
