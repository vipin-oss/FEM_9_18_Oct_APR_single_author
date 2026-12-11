# Final Build Record

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08
**Status:** All final work committed and pushed

---

## 1. Final Commit

**Hash:** `cfcfbca` → Release corrections committed and pushed
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Not merged into:** `main`

---

## 2. Files Modified in Final Stage

| File | Change |
|------|--------|
| `sections/sec07_steering.tex` | A1-A4: phase-velocity classification, gradient-energy fraction notation, Figure 13 identification |
| `sections/appA_asymptotics.tex` | A3: 1/10 factor wording, unbounded qualification, isotropic reference qualification, longitudinal branch inclusion |
| `sections/sec08_discussion.tex` | Minor closure: historical p=4.17 distinction, removed "not as an internal audit" |
| `sections/sec09_conclusions.tex` | Full revision per Section 9 requirements |
| `02_Blinded_Manuscript_IJES.tex` | Abstract revision |
| `references_IJES.bib` | Papargyri-Beskou DOI fix |
| `review/final/*.md` | 7 final review reports (new) |
| `01_Manuscript_Overleaf.zip` | Complete final manuscript package (new) |
| `02_Complete_FEM_Source_Code.zip` | Complete FEM source code package (new) |
| `03_Complete_Research_Backup.zip` | Complete research backup package (new) |

---

---

## 3. Release Corrections (Final Stage)

| File | Change |
|------|--------|
| `sections/appB_energy_flux.tex` | "mean stored energy" → "total cycle-averaged mechanical energy" (2 instances) |
| `sections/appC_extended_checks.tex` | Historical Case-C gap estimates explicitly qualified as unrecovered historical data |
| `03_Cover_Letter_IJES.tex` | Steering maximum updated to 2.7940° continuous / 2.7846° 5°-sampled; "gap" → "band separation" for composite |

---

## 4. ZIP Packages

| Package | Path | Contents |
|---------|------|----------|
| 01_Manuscript_Overleaf.zip | Root directory | Complete manuscript: title page, blinded manuscript, cover letter, all sections, figures, tables, references, appendices |
| 02_Complete_FEM_Source_Code.zip | Root directory | Complete computational directory: solver source, scripts, inputs, outputs, tests, README, requirements, program-to-figure map, execution sequence |
| 03_Complete_Research_Backup.zip | Root directory | All manuscripts, figures, tables, computational files, review reports, previous section ZIPs, Git bundle |

---

## 4. PDF Compilation Status

**Status:** Blocked — no LaTeX/pdflatex available in environment.

**Required for compilation:**
- TeX Live with `elsarticle` document class
- `bibtex` for bibliography processing
- Packages: `newtxtext`, `newtxmath`, `amsmath`, `amssymb`, `graphicx`, `booktabs`, `multirow`, `threeparttable`, `longtable`, `array`, `bm`, `mathtools`, `enumitem`, `xcolor`, `textcomp`, `microtype`, `url`, `hyperref`

**Overleaf-ready package:** `01_Manuscript_Overleaf.zip` is complete and ready for upload to Overleaf.

**No claim of successful PDF compilation is made** — compilation has not been attempted in this environment.

---



---

## 5. SHA-256 Checksums

| Package | SHA-256 |
|---------|---------|
| `01_Manuscript_Overleaf.zip` | `b577959128294cd2d8ef276193a5da07f55e5e197eb1236f3c49bdcb94e700cb` |
| `02_Complete_FEM_Source_Code.zip` | `7c52a4c7c3788f20e82a4726eb7a6343e8808e58bfbbbb34b063ab813fa46d4d` |
| `03_Complete_Research_Backup.zip` | `dbe850cb9c8180d721050df4d0dcf843f4994347b1cffd1fc47f45f0c983d22f` |


---

## 5. Git History

- Branch: `arena/7c507f8d-fem-9-18-oct-apr-single-author`
- Base: `eed5c8a6ddb3a26d36bbf17a49592c59a9f06231` of `main`
- All work committed and pushed to origin
- Git bundle included in `03_Complete_Research_Backup.zip`

---

## 7. Untracked Files

The following computational figure PDFs are untracked (present in working directory but not committed):
- `computational/figures/fig06_caseH_dispersion.pdf`
- `computational/figures/fig08_theta_sweep.pdf`
- `computational/figures/fig09_ar_sweep.pdf`

These are included in `03_Complete_Research_Backup.zip` but not in the Git repository.
