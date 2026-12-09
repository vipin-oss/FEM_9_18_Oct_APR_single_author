# Section 3 Dependency Ledger — Stage 3

**Purpose:** Track cross-section dependencies created or affected by the Section 3 revision.
**File:** `sections/sec03_bloch.tex` (working tree, commit `72ebe94`)
**Rule:** No changes applied outside Section 3 without explicit author permission.
Sections 1 and 2 are LOCKED.

--


## 1. Labels in Section 3 referenced outside Section 3

| Referencing file | Line | Label | Context | Affected by Stage 3? |
|---|---|---|---|---|
| `sections/sec04_fem.tex` | — | `sec:bloch` | References Section 3 for Bloch formulation | No — label retained |
| `sections/sec06_results.tex` | — | `eq:delta_path`, `eq:delta_complete` | Gap measures | No — labels retained |
| `sections/sec07_steering.tex` | — | `eq:group_velocity` | Group velocity definition | No — label retained |

No existing label renamed or removed. Cross-references outside Section 3 are unaffected.

## 2. Section 2 labels referenced in Section 3

| Label | Section 2 location | Context | Affected? |
|---|---|---|---|
| `eq:steering_angle` | Section 2, eq:steering_angle | Steering angle definition | No — label retained, referred to from Section 3 |
| `eq:dispersion_T`, `eq:dispersion_L` | Section 2 | Dispersion relations | No — basis for folded spectrum |

Section 3 refers to Section 2's `eq:steering_angle` rather than duplicating it.
Section 3's local restatement uses label `eq:steering_angle_sec3`.

## 3. New labels in Section 3 (not referenced outside Section 3)

| Label | Context | Referenced outside Section 3? |
|---|---|---|
| `eq:folded_spectrum` | Folded homogeneous spectrum | No |
| `eq:steering_angle_sec3` | Local restatement of steering angle | No |

## 4. Dependency summary

| Dependency | File | Section | Action required | Approval needed? |
|---|---|---|---|---|
| Figure 6 caption (tracked vs ordered) | `sections/sec06_results.tex` | Figure 6 | Clarify "tracked modes" vs "ordered bands" | Yes |
| Figure 8 legend (branch identity) | `figures/fig08_theta_sweep.pdf` | Panel (a) | Correct "L(X)" label (red series = branch 3) | Yes |
| Section 6 X-point values | `sections/sec06_results.tex` | l. 21 | Update to exact relation values | Yes |
| Design-map maximum presentation | `sections/sec06_results.tex` | Figure 10 | Describe as sampled value, not continuous maximum | Yes |

No dependency change applied outside `sections/sec03_bloch.tex` and `review/stage03/`.

--


**STAGE 3 — DEPENDENCY LEDGER COMPLETE.**