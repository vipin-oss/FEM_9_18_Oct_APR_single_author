# Final Figure and Table Inventory

**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**Date:** 2026-12-08

---

## 1. Figures (15 total)

| Figure | File | Description | Status |
|--------|------|-------------|--------|
| fig01 | `figures/fig01_ellipsoid_tensor.pdf` | Length-scale anisotropy: equal-area ellipses and tensor components | Preserved |
| fig02 | `figures/fig02_lattice_ibz.pdf` | Lattice and irreducible Brillouin zone | Preserved |
| fig03 | `figures/fig03_bfs_dof_bloch.pdf` | BFS DOF layout and Bloch reduction | Preserved |
| fig05 | `figures/fig05_mesh_convergence.pdf` | Mesh convergence study | Preserved |
| fig06 | `figures/fig06_caseH_dispersion.pdf` | Case H dispersion curves | Preserved |
| fig06_historical | `figures/fig06_caseH_dispersion_historical.pdf` | Historical version preserved | Preserved |
| fig07 | `figures/fig07_caseC_dispersion.pdf` | Case C dispersion curves | Preserved |
| fig08 | `figures/fig08_theta_sweep.pdf` | Theta sweep | Preserved |
| fig08_historical | `figures/fig08_theta_sweep_historical.pdf` | Historical version preserved | Preserved |
| fig09 | `figures/fig09_ar_sweep.pdf` | Aspect ratio sweep | Preserved |
| fig09_historical | `figures/fig09_ar_sweep_historical.pdf` | Historical version preserved | Preserved |
| fig10 | `figures/fig10_design_map_3d.pdf` | 3D design map | Preserved |
| fig11 | `figures/fig11_polar_map_regimes.pdf` | Polar map of regimes | Preserved |
| fig12 | `figures/fig12_ifc_wave_steering.pdf` | IFC wave steering | Preserved |
| fig13 | `figures/fig13_energy_microinertia.pdf` | Gradient-energy fraction and phase velocity | Caption corrected (AR=5 major axis + isotropic reference) |
| fig14 | `figures/fig14_s7_steering_sweep.pdf` | Section 7 steering sweep | Preserved |
| fig15 | `figures/fig15_caseC_mode_shapes.pdf` | Case C mode shapes | Verified identical to computational/ version |

**Note:** All historical figure variants (`*_historical.pdf`) preserved. No figures regenerated for stylistic reasons.

---

## 2. Tables (8 total)

| Table | File | Description | Status |
|-------|------|-------------|--------|
| tab01 | `tables/tab01_case_parameters.tex` | Case H and Case C parameters | Preserved |
| tab04 | `tables/tab04_consistency_suite.tex` | 8 numerical consistency checks | Preserved |
| tab05 | `tables/tab05_gap_summary.tex` | Case-H gap summary (42 configurations) | Preserved |
| tab07 | `tables/tab07_steering_sweep.tex` | Steering sweep results (AR=5, AR=10) | Preserved |
| tab08 | `tables/tab08_full_parameter_summary.tex` | Full parameter summary (3 sub-tables) | Preserved |
| tab09 | `tables/tab09_normalized_gap_ratios.tex` | Normalised directional gap widths | Preserved |
| tab10 | `tables/tab10_mesh_details.tex` | Mesh convergence details | Preserved |
| tab11 | `tables/tab11_caseC_resolution.tex` | Case-C gap vs mesh refinement | Preserved |

---

## 3. Figure-to-Section Mapping

| Section | Figures | Tables |
|---------|---------|--------|
| Section 1 (Introduction) | fig01 | — |
| Section 2 (Continuum) | — | — |
| Section 3 (Bloch) | fig02, fig03 | — |
| Section 4 (FEM) | — | — |
| Section 5 (Verification) | fig05 | tab01, tab04 |
| Section 6 (Results) | fig06, fig07, fig08, fig09, fig10, fig11, fig12, fig14, fig15 | tab05 |
| Section 7 (Steering) | fig13 | — |
| Section 8 (Discussion) | — | tab04, tab07 |
| Section 9 (Conclusions) | — | — |
| Appendix A | — | — |
| Appendix B | — | — |
| Appendix C | — | tab08, tab09, tab10, tab11 |

---

## 4. Corrected Figure Caption

**Figure 13** (`figures/fig13_energy_microinertia.pdf`):
- Panel (a): Gradient-energy fraction Wg/W vs wavenumber for AR=5 major-axis configuration (l_eff = l_iso × √5)
- Panel (b): Transverse-branch phase velocity with/without gradient micro-inertia for isotropic reference (l_eff = l_iso), subject to available historical parameter evidence
- Finite high-wavenumber limit applies to both transverse and longitudinal branches

---

**All figures and tables accounted for. No missing references.**
