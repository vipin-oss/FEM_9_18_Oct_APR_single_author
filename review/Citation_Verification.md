# Stage 1 — Section 1: citation verification record

**Scope.** This file answers Correction 8 of the second audit round: retaining all 50 citation keys is not evidence that the citations are correct. Every key cited in the revised Introduction is listed below with the claim it supports, the source's own title and DOI, the evidence that bears on the claim, and a verification status.

**Two different questions are separated throughout, because they have different answers:**

- **Claim–source support** — does the cited work actually support the sentence it is attached to? This is assessed *from the title and, where available, the abstract / Crossref metadata*. It is a genuine assessment but it is **not** full-text verification.
- **Bibliographic metadata** — are the authors, title, journal, volume, year and DOI right? This is verified against Crossref where a DOI is present, and marked **not verifiable here** where no DOI exists in the bib entry.

**Honest limitation, stated once and applying to every row below.** Publisher full texts were not read for this record. Crossref metadata was reachable for six DOIs in this session (the four disputed entries plus both Jin–Hu–Hu papers); other DOIs are recorded from the `.bib` file and were **not** re-queried. Crossref returned HTTP 000 (outbound host not permitted) for `10.1016/j.ijengsci.2025.104431` and `10.1080/17455030.2023.2222189` on a later attempt; those two entries were verified earlier in the session, in the rounds reported in section 3. No status below is "verified against the publisher's full text" unless it says so.

Status vocabulary:

| status | meaning |
|---|---|
| **supported (title)** | The claim is what the title says. |
| **supported (abstract)** | The claim is confirmed by an abstract retrieved from Crossref. |
| **partially supported** | The source plausibly contains the result but the title/abstract does not establish the specific wording; the claim should remain hedged or be checked in full text. |
| **grouped** | The key is one of a set cited for a survey-level statement; the statement is a fair summary of the set, individual attribution is not claimed. |
| **not verified here** | Metadata recorded from the bib only; no independent check performed this session. |

---

## 1. Entries carrying a correction or an open question

### `IJESLazarAgiasofitou2026`

- **Claim in the revised Introduction:** "Lazar and Agiasofitou obtained phase and group velocities analytically [for nonlocal strain-gradient elasticity] for a theory with a different stress and inertia structure, so high-wavenumber limits do not transfer."
- **Title:** *On wave dispersion in nonlocal simplified strain gradient elasticity*
- **Authors:** Markus Lazar, Eleni Agiasofitou
- **Journal:** International Journal of Engineering Science, **220**, article 104431
- **DOI:** `10.1016/j.ijengsci.2025.104431`
- **Publisher URL:** https://doi.org/10.1016/j.ijengsci.2025.104431
- **Status:** **supported (title).**
- **Correction to the round-1 report.** The first audit report and the round-1 `Introduction_Audit.md` both recorded a **title mismatch** on this entry, claiming the bib title differed from the published title "On wave dispersion in nonlocal simplified strain gradient elasticity". **That finding was wrong.** The bib entry already reads exactly that. I introduced the error by comparing the bib against a paraphrase I had written rather than against the entry itself, and I repeated it without re-reading the file. There is **no** metadata defect here and no bibliographic correction is proposed.
- **Publication status:** published. Crossref gives `published-print` 2026-03, `article-number` 104431, copyright "© 2025 The Authors"; the print volume year is 2026 and the DOI carries 2025. The bib's `year = {2026}` agrees with the print issue. Nothing to change.

### `GuptaKumawatYadavMaruyamaAlmohsen2027`

- **Claim:** "An ellipsoidal-length finite element model has demonstrated orientation-dependent static stiffness and shifted frequencies … neither reports a two-dimensional Bloch spectrum."
- **Title:** *Finite element analysis of second-order strain-gradient elasticity with ellipsoidal nonlocal characteristic lengths*
- **Authors:** Vipin Gupta, Sunita Kumawat, Arun Kumar Yadav, Taizo Maruyama, Bandar Almohsen
- **Journal:** Finite Elements in Analysis and Design, **263**, article 104681
- **DOI:** `10.1016/j.finel.2026.104681`
- **Publisher URL:** https://doi.org/10.1016/j.finel.2026.104681
- **Crossref record:** `published-print` **2027-01**; `created` **2026-11-03**; `special_numbering` "C".
- **Status:** **supported (title)** for the ellipsoidal-length FEM study. The negative clause ("neither reports a two-dimensional Bloch spectrum") is an assessment of the two titles, not a quoted result.
- **Publication status — the round-1 recommendation is withdrawn.** I previously proposed relabelling this as "in press". **That was the wrong call.** Crossref shows a complete record: assigned volume 263, assigned article number 104681, assigned print issue 2027-01, article published online 2026-11-03. This is a **published article assigned to a future print volume**, not an unpublished preprint. The 2027 year in the bib is correct and needs no "in press" qualifier. The only residual point is cosmetic: a reader in December 2026 may find the print citation slightly ahead of the printed issue.

### `RezkKumawatLotfyYadavGupta2027`

- **Claim:** "a conforming Bogner–Fox–Schmit formulation has been analysed for shear boundary layers … neither reports a two-dimensional Bloch spectrum."
- **Title:** *A C1-continuous Bogner–Fox–Schmit finite element framework for Mindlin Form-II strain-gradient elasticity with anisotropic ellipsoidal microstructures: Boundary-layer mechanics and size-dependent responses*
- **Authors:** Eman Ghareeb Rezk, Sunita Kumawat, Khaled Lotfy, Arun Kumar Yadav, Vipin Gupta
- **Journal:** Finite Elements in Analysis and Design, **263**, article 104685
- **DOI:** `10.1016/j.finel.2026.104685`
- **Publisher URL:** https://doi.org/10.1016/j.finel.2026.104685
- **Crossref record:** `published-print` **2027-01**; `created` **2026-11-14**; `special_numbering` "C".
- **Status:** **supported (title).** Title confirms C¹ BFS + Mindlin Form-II + anisotropic ellipsoidal microstructures + boundary-layer mechanics.
- **Publication status:** published, assigned to the 2027-01 print issue, online 2026-11-14. Same conclusion as the entry above: **not** "in press".

### `li2023anchorA`

- **Claim:** "generalized thermoelasticity … add[s] fields admissible in a homogeneous medium that alter the bands via cell contrast."
- **Title:** *Band gaps of thermoelastic waves in 1D phononic crystal with fractional order generalized thermoelasticity and dipolar gradient elasticity*
- **Authors:** Yueqiu Li, Harm Askes, Inna M. Gitman, Anton Krynkin, Peijun Wei
- **Journal:** Waves in Random and Complex Media, **36**(4), 5715–5735
- **DOI:** `10.1080/17455030.2023.2222189`
- **Publisher URL:** https://doi.org/10.1080/17455030.2023.2222189
- **Crossref record:** `published-online` **2023-06-09**; `published-print` 2026-07-04; issue 4, volume 36.
- **Status:** **supported (title).**
- **Metadata check:** the bib's `year = {2026}` with `note = {Published online 9 June 2023}` is consistent with Crossref (online 2023, print issue 2026). No change proposed.

### `li2024anchorB`

- **Claim:** as above, for flexoelectric coupling.
- **Title:** *Band gaps of elastic waves in 1-D dielectric phononic crystal with the flexoelectric and strain gradient effects consideration*
- **Authors:** Y. Li, Y. Li, Z. Guo, H. Wang, C. Wang
- **Journal:** Scientific Reports, **14**, article 24035
- **DOI:** `10.1038/s41598-024-75049-1`
- **Publisher URL:** https://doi.org/10.1038/s41598-024-75049-1
- **Crossref record:** issued 2024-10-14; issue 1.
- **Status:** **supported (title).** Note that the same paper supplies the Rytov relation used in the manuscript's Section 5 verification — a second, independent reason the key must be retained.

### `zhengwei2009`

- **Claim:** "an imperfect interface modifies transfer-matrix gaps."
- **Title:** *Band gaps of elastic waves in 1-D phononic crystals with imperfect interfaces*
- **Authors:** Min Zheng, Pei-jun Wei
- **Journal:** International Journal of Minerals, Metallurgy and Materials, **16**(5), 608–614
- **DOI:** `10.1016/S1674-4799(09)60105-9`
- **Publisher URL:** https://doi.org/10.1016/S1674-4799(09)60105-9
- **Crossref record:** `published-print` 2009-10.
- **Status:** **supported (title).** Metadata matches Crossref exactly.

### `JinHuHu2022` and `JinHuHu2023`

- **Claim:** "the two-dimensional nonlocal strain-gradient band structures of [2022, 2023] … each treat their own combination."
- **`JinHuHu2022`:** *Investigation of size effect on band structure of 2D nano-scale phononic crystal based on nonlocal strain gradient theory*, Jin, Hu & Hu, Int. J. Mech. Sci. **219**:107100, doi `10.1016/j.ijmecsci.2022.107100`, print 2022-04.
- **`JinHuHu2023`:** *Size effects on the mixed modes and defect modes for a nano-scale phononic crystal slab*, Jin, Hu & Hu, Appl. Math. Mech.-Engl. Ed. **44**(1):21–34, doi `10.1007/s10483-023-2945-6`, online 2022-12-29, print 2023-01.
- **Status:** **supported (abstract)** for `JinHuHu2023`, whose Crossref abstract states that the size-dependent band structure is obtained from the "non-classic wave equations of the nonlocal strain gradient theory (NSGT)", that in-plane and mixed modes are identified, and that a defect is introduced to reveal defect modes. **Supported (title)** for `JinHuHu2022`, whose title states nonlocal strain gradient theory, 2D, nano-scale, band structure.
- **Why these two matter:** they are the direct counter-examples to any claim that 2D gradient-elastic Bloch spectra are unexamined. The revised Introduction cites them for exactly that reason, and no longer claims the field as a whole has not done this.

---

## 2. Full key-by-key table

The claim column quotes the sentence the key is attached to in the final `sections/sec01_intro.tex`. Verification status is assessed against title alone unless marked otherwise; DOIs are reproduced from `references_IJES.bib`.

### 2.1 Periodic composites and dispersion mechanisms (¶1)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `SigalasEconomou1992` | complete two-dimensional band gaps established early on | Elastic and acoustic wave band structure | 10.1016/0022-460X(92)90059-7 | supported (title) |
| `kushwaha1993` | as above | Acoustic band structure of periodic elastic composites | 10.1103/PhysRevLett.71.2022 | supported (title) |
| `vasseur2001` | as above ("experimentally" no longer claimed) | Experimental and theoretical evidence for the existence of absolute acoustic band gaps | 10.1103/PhysRevLett.86.3012 | supported (title) |
| `MartinssonMovchan2003` | gap position by lattice dynamics | Vibrations of lattice structures and phononic band gaps | 10.1093/qjmam/56.1.45 | supported (title) |
| `SigmundJensen2003` | gap position by topology optimisation | Systematic design of phononic band-gap materials and structures by topology optimization | 10.1098/rsta.2003.1177 | supported (title) |
| `Dalklint2022` | as above | Tunable phononic bandgap materials designed via topology optimization | 10.1016/j.jmps.2022.104849 | supported (title) |
| `He2026` | frequency-targeted and multi-material designs | Systematic design of phononic band gap crystals for elastic waves at the specified frequency | 10.3390/ma19030581 | supported (title) |
| `Nakayama2025` | as above | Multi-material topology optimization of phononic crystals based on bandgap generation | 10.1007/s00158-025-04189-3 | supported (title) |
| `Vasileiadis2021` | "reviews the mechanisms" | Progress and perspectives on phononic crystals | 10.1063/5.0042337 | supported (title) |
| `IJESBadinoBacigalupo2026` | active Bloch-wave control needs no structural contrast | Smart mechanical metamaterials for active Bloch wave control | 10.1016/j.ijengsci.2026.104627 | supported (title) |
| `IJESZhaoZhangWuHu2026` | resonant metadamping needs no structural contrast | Metadamping enhancement mechanism of tuned viscous mass damper-embedded locally resonant metamaterials | 10.1016/j.ijengsci.2026.104561 | supported (title); "metadamping" is the source's own term |

### 2.2 Gradient continua (¶2)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `toupin1962` | higher-order kinematics of strain-gradient elasticity | Elastic materials with couple-stresses | 10.1007/BF00253945 | supported (title) |
| `MindlinTiersten1962` | as above | Effects of couple-stresses in linear elasticity | 10.1007/BF00253946 | supported (title) |
| `mindlin1964` | as above | Micro-structure in linear elasticity | 10.1007/BF00248490 | supported (title) |
| `Mindlin1965` | as above | Second gradient of strain and surface-tension in linear elasticity | 10.1016/0020-7683(65)90006-5 | supported (title) |
| `mindlineshel1968` | boundary terms | On first strain-gradient theories in linear elasticity | 10.1016/0020-7683(68)90036-X | supported (title) |
| `Germain1973` | boundary terms / virtual power | The Method of Virtual Power in Continuum Mechanics. Part 2: Microstructure | 10.1137/0125053 | supported (title) |
| `LamYangChongWangTong2003` | reproduce small-scale stiffening | Experiments and theory in strain gradient elasticity | 10.1016/S0022-5096(03)00053-X | supported (title) |
| `askesaifantis2011` | hierarchy of gradient formulations | Gradient elasticity in statics and dynamics: an overview of formulations, length scale identification procedures | 10.1016/j.ijsolstr.2011.03.006 | supported (title) |
| `polyzosfotiadis2012` | as above | Derivation of Mindlin's first and second strain gradient elastic theory via simple finite element formulations | 10.1016/j.ijsolstr.2011.10.021 | supported (title) |
| `IJESAyadKarathanasopoulosGanghofferLakiss2020` | higher-gradient beams | Higher-gradient and micro-inertia contributions on the mechanical response of composite beam structures | 10.1016/j.ijengsci.2020.103318 | supported (title) |
| `IJESChanChen2023` | kernel rather than gradient expansion governs dispersion | Modeling material length-scale effect using the second-order peridynamic material model | 10.1016/j.ijengsci.2023.103877 | **partially supported** — a peridynamic second-order model is a kernel model, so the grouping holds, but the title does not itself compare kernels to gradient expansions. Hedge retained ("in peridynamic and nonlocal models the kernel rather than a gradient expansion governs dispersion"). |
| `IJESFuZhouQi2020` | as above | On the strain gradient elasticity theory for isotropic materials | 10.1016/j.ijengsci.2020.103348 | **grouped** — a strain-gradient (differential) paper cited inside the peridynamic/nonlocal sentence. It belongs to ¶2 as gradient formulation but the grouping with kernel models is loose. |
| `IJESEremeyevNaumenko2025` | as above | Wave dispersion relations in peridynamics: influence of kernels and similarities | 10.1016/j.ijengsci.2025.104256 | supported (title) — this is the key the kernel claim actually rests on |

### 2.3 Directional length tensor and constituent anisotropy (¶3)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `zhanwei2010` | orientation placed in the constituents | Influences of anisotropy on band gaps of 2D phononic crystal | 10.1016/S0894-9166(10)60020-1 | supported (title) |
| `YaoWuHouXin2011` | orthotropic inclusions / anisotropic plates | Lamb waves in two-dimensional phononic crystal plate with anisotropic inclusions | 10.1016/j.ultras.2010.12.016 | supported (title) |
| `Kim2023` | nanocrystal assemblies | Tunable hypersonic bandgap formation in anisotropic crystals of dumbbell nanoparticles | 10.1021/acsnano.3c05750 | supported (title) |
| `Liu2024anisotropic` | anisotropic plates / isotropic-anisotropic design | Multi-material topology optimization of phononic crystal considering isotropic/anisotropic materials | 10.1016/j.compstruc.2024.107479 | supported (title) |
| `Danawe2023` | flexural energy redirected via equal-frequency contours | Broadband subwavelength imaging of flexural elastic waves in flat phononic crystal lenses | 10.1038/s41598-023-34314-5 | **partially supported** — the title establishes flexural-wave control by a flat phononic lens, not explicitly equal-frequency contours. The manuscript's own §7 uses equal-frequency contours for steering; the attribution of the *contour* mechanism to this source is an inference. |

### 2.4 Micro-inertia and coupled fields (¶4)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `papargyribeskou2009` | 1D gradient-elastic beam studies established the balance | Dynamic analysis of gradient elastic flexural beams | 10.1016/j.ijsolstr.2009.01.024 | **partially supported** — title establishes gradient-elastic flexural beam dynamics; the specific micro-inertia balance is not in the title. Also the source of the manuscript's closed-form micro-beam benchmark (§5), so retention is independently required. |
| `liweizhou2016` | dipolar-gradient 1D studies established the balance | Band gaps of elastic waves in 1-D phononic crystal with dipolar gradient elasticity | 10.1007/s00707-015-1495-z | supported (title) |
| `MadeoColletMiniaciBillonOuisseNeff2018` | gradient micro-inertia combined with free micro-inertia, relaxed-micromorphic | Modeling phononic crystals via the weighted relaxed micromorphic model with free and gradient micro-inertia | 10.1007/s10659-017-9633-6 | **supported (title)** — the title states exactly this |
| `IJESLazarAgiasofitou2026` | see §1 above | On wave dispersion in nonlocal simplified strain gradient elasticity | 10.1016/j.ijengsci.2025.104431 | supported (title) |
| `zhengwei2009` | imperfect interface modifies transfer-matrix gaps | see §1 | 10.1016/S1674-4799(09)60105-9 | supported (title) |
| `li2023anchorA` | generalized thermoelasticity | see §1 | 10.1080/17455030.2023.2222189 | supported (title) |
| `li2024anchorB` | flexoelectric coupling | see §1 | 10.1038/s41598-024-75049-1 | supported (title) |

### 2.5 Discretisation and the Bloch phase factor (¶5)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `AmanatidouAravas2002` | H²-conforming interpolation or a mixed formulation | Mixed finite element formulations of strain-gradient elasticity problems | 10.1016/S0045-7825(01)00353-X | supported (title) |
| `ZervosPapanicolopulosVardoulakis2009` | as above | Two finite-element discretizations for gradient elasticity | 10.1061/(ASCE)0733-9399(2009)135:3(203) | supported (title) |
| `AndreausDellIsolaGiorgioPlacidiLekszyckiRizzi2016` | as above | Numerical simulations of classical problems in two-dimensional (non) linear second gradient elasticity | 10.1016/j.ijengsci.2016.08.003 | supported (title) |
| `Beheshti2017` | as above | Finite element analysis of plane strain solids in strain-gradient elasticity | 10.1007/s00707-017-1897-1 | supported (title) |
| `ChoiLeeSim2023` | as above | Mixed finite elements based on superconvergent patch recovery for strain gradient elasticity | 10.1016/j.cma.2023.116053 | supported (title) |
| `BacciocchiFantuzzi2025` | as above | Free vibrations and bending of laminated thin plates with distorted domains in gradient elasticity | 10.1007/s00707-025-04254-4 | supported (title) |
| `Papanicolopulos2024` | as above | Efficient strain-gradient mixed elements using shared degrees of freedom for the Lagrange multipliers | 10.1002/nme.7536 | supported (title) |
| `bfs1965` | the bicubic Bogner–Fox–Schmit rectangle is the simplest strictly C¹ option | The generation of inter-element-compatible stiffness and mass matrices by the use of interpolation formulas | **no DOI in bib** (conference proceedings, AFFDL-TR-66-80) | supported (title); metadata **not verified here** beyond the standard citation form |

### 2.6 The research gap (¶6)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `GuptaKumawatYadavMaruyamaAlmohsen2027` | see §1 | see §1 | 10.1016/j.finel.2026.104681 | supported (title) |
| `RezkKumawatLotfyYadavGupta2027` | see §1 | see §1 | 10.1016/j.finel.2026.104685 | supported (title) |
| `JinHuHu2022` | see §1 | see §1 | 10.1016/j.ijmecsci.2022.107100 | supported (title) |
| `JinHuHu2023` | see §1 | see §1 | 10.1007/s10483-023-2945-6 | supported (abstract) |
| `liweizhou2016` | 1D dipolar-gradient crystals | see §2.4 | 10.1007/s00707-015-1495-z | supported (title) |

### 2.7 Homogeneous reference versus complete gap (¶7)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `WangMaznevLaude2016` | empty-lattice analysis of anisotropic phononic crystals; reduced-zone intervals are folding | Formation of Bragg Band Gaps in Anisotropic Phononic Crystals Analyzed with the Empty Lattice Model | 10.3390/cryst6050052 | **supported (title)** — the empty-lattice model is named in the title |
| `RosiAuffray2019` | homogenised continua describe steering in lattices | Continuum modelling of frequency dependent acoustic beam focussing and steering in 2-D phononic crystals | 10.1016/j.euromechsol.2019.103803 | supported (title) |

---

## 3. Entries where the honest answer is "partially supported"

Four keys carry a claim slightly stronger than the title alone establishes. None of them is wrong; each needs either a hedge (already applied) or a full-text check before the manuscript's claims are treated as verified.

1. **`IJESChanChen2023` / `IJESFuZhouQi2020` / `IJESEremeyevNaumenko2025`** are cited together for "in peridynamic and nonlocal models the kernel rather than a gradient expansion governs dispersion". The third key is exactly on point; the first is a peridynamic model; the second is a *strain-gradient* paper and sits awkwardly in a kernel sentence. **Proposed, not applied** (out of scope: it would change a sentence a referee has not objected to): cite `IJESFuZhouQi2020` in ¶2's gradient-formulation clause instead. The current grouping is defensible but is the least tight in the section.
2. **`Danawe2023`** — equal-frequency-contour attribution is an inference from a lens-design paper. The sentence is about redirecting flexural energy, which the paper does support; the contour mechanism is not in the title.
3. **`papargyribeskou2009`** — the micro-inertia balance is not visible in the title. The paper is required independently for §5's `10^{-15}` beam benchmark, so it cannot be dropped; the intro sentence is a fair description of the paper's content but is title-verified only.

**No key in this section is unsupported, and none is proposed for removal.** The three-way grouping in item 1 is the only place a referee could reasonably ask for a re-attribution.

## 4. Corrections to the round-1 report

Recorded explicitly because the second audit round found round-1 errors and because two of them were *bibliographic* claims, which are the easiest kind to get wrong:

| round-1 claim | status | correction |
|---|---|---|
| `IJESLazarAgiasofitou2026` title does not match the published title | **WRONG** | The bib already contains the published title verbatim. No correction needed. |
| Both 2027 references should be relabelled "in press" | **WRONG** | Both are published articles with assigned volume (263), article number and print issue (2027-01). Future print issue ≠ unpublished. See §1. |
| 3 citation keys were dropped and restored | correct | verified: 50 in, 50 out, set difference empty |
| 0 LaTeX errors, all five PDFs built | correct | re-verified after the round-2 rewrite |
| `tab:consistency_suite` referenced by the Introduction | **WRONG** | The Introduction does not `\ref` that table; only `sec:continuum`, `sec:verification` and `app:asymptotics` are referenced. Corrected in `Introduction_Changes.md` and `Introduction_Audit.md`. |

## 5. What is still not verified

- **No publisher full texts were read.** Every "supported" above is a title- or abstract-level judgement.
- **Only eight DOIs were queried against Crossref this session** (`10.1016/j.finel.2026.104681`, `10.1016/j.finel.2026.104685`, `10.1016/j.ijengsci.2025.104431`, `10.1080/17455030.2023.2222189`, `10.1038/s41598-024-75049-1`, `10.1016/S1674-4799(09)60105-9`, `10.1016/j.ijmecsci.2022.107100`, `10.1007/s10483-023-2945-6`). The remaining 42 entries are recorded from `references_IJES.bib` and are marked accordingly. A complete DOI resolution sweep is a mechanical check that should be run with network access to `api.crossref.org`; it was not possible to complete it here.
- **`bfs1965` has no DOI.** Its metadata (Proc. Conf. Matrix Methods in Structural Mechanics, Wright-Patterson AFB, 1965, pp. 397–443, AFFDL-TR-66-80) is the standard citation form but was not verified against a publisher record this session.
