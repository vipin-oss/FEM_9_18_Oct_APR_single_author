# Section 2 Dependency Ledger — Stage 2

**Purpose:** Track cross-section dependencies created or affected by the Section 2 revision, with exact file locations and proposed wording for changes that require author approval.
**File:** `sections/sec02_continuum.tex` (working tree, commit `6e8b13a`)
**Rule:** No changes applied outside Section 2 without explicit author permission.

---

## 1. Labels in Section 2 referenced outside Section 2

| Referencing file | Line | Label | Context | Affected by Stage 2? |
|---|---|---|---|---|
| `sections/sec01_intro.tex` | 6 | `sec:continuum` | "the local Form-II law (Section~\ref{sec:continuum})" | No — label retained |
| `sections/appB_energy_flux.tex` | 11 | `eq:strain_energy_W` | "$W$ and $T$ are the strain and kinetic energy densities defined in Eqs.~\eqref{eq:strain_energy_W} and \eqref{eq:kinetic_energy_T}" | No — label retained |
| `sections/appB_energy_flux.tex` | 11 | `eq:kinetic_energy_T` | (same sentence) | No — label retained |
| `sections/appB_energy_flux.tex` | 31 | `eq:strong_form` | "substituting the equation of motion $\sigma_{ij,j} - \tau..." | No — label retained |

No existing label renamed or removed. Cross-references outside Section 2 are unaffected.

---

## 2. Outdated Introduction statement (requires author approval)

**Location:** `sections/sec01_intro.tex`, paragraph 9 (last paragraph), sentence:
> "No general closed-form dispersion relation for the rotated tensor in two dimensions is derived here, so the homogeneous spectra come from the discretisation."

**Status:** This statement is now outdated. Section 2 derives the exact homogeneous plane-wave dispersion relation (eq:dispersion_T, eq:dispersion_L) for the rotated length tensor in 2D.

**Proposed replacement sentence (for author approval):**
> "The homogeneous plane-wave dispersion relation for the rotated length tensor is derived analytically in Section~\ref{sec:continuum}; the finite-element homogeneous spectra are shown to reproduce it."

**Scope note:** Only this one sentence is proposed for revision. The surrounding paragraph and all other Introduction text remain unchanged. The 50 citation keys and 50 citation instances are unchanged. No change applied without author permission.

---

## 3. Appendix A attribution (proposed correction, not applied)

**Location:** `sections/appA_asymptotics.tex`

**Issue:** The appendix attributes the factor 1/10 to "the second moment of the 3D ellipsoidal domain" and attributes $\bar{k}=200$ results to FEM.

**Proposed wording (for author approval):**
- Factor 1/10: describe as the adopted constitutive normalisation (consistent with Section 2 wording), not as derived from the geometric second moment.
- $\bar{k}=200$: clarify whether the value comes from FEM computation or analytical evaluation.

**Status:** Not applied. Awaiting author decision.

---

## 4. Appendix B homogeneous vs heterogeneous (proposed correction, not applied)

**Location:** `sections/appB_energy_flux.tex`

**Issue:** Appendix B treatment should distinguish homogeneous constant-coefficient equations from phase-wise heterogeneous divergence-form equations.

**Proposed wording (for author approval):** Add a sentence clarifying that Eq. (eq:strong_form) is the homogeneous constant-coefficient form and Eq. (eq:strong_form_general) is the phase-wise heterogeneous form, with interface conditions understood weakly.

**Status:** Not applied. Awaiting author decision.

---

## 5. Section 6 complete-gap wording (proposed correction, not applied)

**Location:** `sections/sec06_results.tex`

**Issue:** Complete-gap claims may be affected by Critical Numerical Issues A–D (see `Critical_Numerical_Issues.md`).

**Status:** Not applied. Awaiting author decision after review of `Critical_Numerical_Issues.md`.

---

## 6. Dependency summary

| Dependency | File | Section | Action required | Approval needed? |
|---|---|---|---|---|
| Introduction sentence | `sections/sec01_intro.tex` | ¶9 last sentence | Replace outdated closed-form statement | Yes |
| Appendix A factor 1/10 | `sections/appA_asymptotics.tex` | Throughout | Reword to "adopted constitutive normalisation" | Yes |
| Appendix A FEM attribution | `sections/appA_asymptotics.tex` | $\bar{k}=200$ | Clarify provenance | Yes |
| Appendix B homogeneous/heterogeneous | `sections/appB_energy_flux.tex` | Eq. references | Clarify distinction | Yes |
| Section 6 gap wording | `sections/sec06_results.tex` | Throughout | Review against Critical_Numerical_Issues | Yes |

No dependency change applied outside `sections/sec02_continuum.tex` and `review/stage02/`.
