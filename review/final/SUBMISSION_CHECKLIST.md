# Submission Checklist

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Target Journal:** International Journal of Engineering Science
**Status:** Ready for author review (not submitted)

---

## 1. Manuscript Completeness

- [x] Title page (`01_Title_Page_IJES.tex`) — author, ORCID, affiliation, funding, competing interest
- [x] Blinded manuscript (`02_Blinded_Manuscript_IJES.tex`) — title, abstract, keywords, all sections, appendices, bibliography
- [x] Cover letter (`03_Cover_Letter_IJES.tex`) — consistent with final scientific claims
- [x] Abstract — revised, no superseded claims, communicates 6 key contributions
- [x] Keywords — consistent with final manuscript
- [x] Sections 1–9 — all present, Sections 1–6 untouched beyond authorized corrections
- [x] Appendices A, B, C — all present, Appendix A corrected, Appendix B verified, Appendix C reconciled

## 2. Scientific Claims Verified

- [x] Homogeneous analytical dispersion relation (transverse + longitudinal)
- [x] BFS formulation benchmarked against analytical solution
- [x] No complete band gap in homogeneous medium
- [x] 0.0677 identified as sampling-dependent, not converged physical gap
- [x] 41 touching + 1 overlapping configuration among 42 designs
- [x] Steering maxima: continuous 2.7940°, 5°-sampled 2.7846°
- [x] Composite Bands 3–4 separation narrows with refinement; converged width not established
- [x] Micro-inertia finite asymptote; 0.3162278 for isotropic reference only
- [x] Phase-velocity classification: a<b, a=b, a>b>0, b=0 (all four cases)
- [x] Values at k̄=200 identified as analytical evaluations, not FEM
- [x] Gradient-energy fraction: AR=5 major axis vs isotropic reference distinguished

## 3. Bibliography

- [x] Papargyri-Beskou DOI fixed (10.1016/j.ijsolstr.2009.01.024 → 10.12989/sem.2003.15.6.705)
- [x] All other entries preserved
- [x] No invented references, DOIs, or bibliographic metadata

## 4. Figures and Tables

- [x] All 15 figures present (including 3 historical variants preserved)
- [x] All 8 tables present
- [x] Figure 13 caption corrected (AR=5 major axis + isotropic reference)
- [x] Figure 15 verified identical in manuscript and computational directories
- [x] All `\ref{}` targets verified to exist
- [x] All `\label{}` targets verified to be referenced

## 5. Computational Preservation

- [x] `01_Manuscript_Overleaf.zip` — complete final manuscript
- [x] `02_Complete_FEM_Source_Code.zip` — solver, scripts, inputs, outputs, tests, mapping, execution sequence
- [x] `03_Complete_Research_Backup.zip` — all manuscripts, figures, computational files, review reports, previous ZIPs, Git bundle
- [x] `fem_source_code.zip` — earlier FEM source code package (retained)
- [x] Solver provenance: NOT claimed as recovered original solver

## 6. Constraints Honored

- [x] Sections 1–6 not modified beyond explicitly authorized Figure 15 preservation
- [x] Not merged into `main`
- [x] Section 9 not started before this stage (now complete)
- [x] No new physical models, materials, or geometries added
- [x] No extensive new simulations or parameter studies
- [x] No claim of PDF compilation (no LaTeX available)
- [x] No claim of recovered original FEM solver

## 7. Pending Items

- [ ] PDF compilation — blocked (no LaTeX/pdflatex in environment); Overleaf-ready package provided
- [ ] Independent ChatGPT verification — awaits external review
- [ ] Author approval — awaits external review
- [ ] Journal submission — NOT submitted (per instructions: "Do not submit the manuscript to the journal")
- [ ] Merge into main — NOT merged (per instructions: "Do not merge into main without explicit author approval")

---

## 8. Final Commit

All work is committed and pushed to `arena/7c507f8d-fem-9-18-oct-apr-single-author`. The branch is ready for independent verification and author approval.
