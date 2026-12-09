# Stage 1 — Section 1: citation verification record

**Scope.** This file answers Correction 8 of the second audit round: retaining all 50 citation keys is not evidence that the citations are correct. Every key cited in the revised Introduction is listed below with the claim it supports, the source's own title and DOI, the evidence that bears on the claim, and a verification status.

**Round 3 update.** The claim column follows the round-3 text of `sections/sec01_intro.tex`. Three statuses changed: `IJESFuZhouQi2020` is re-attributed to the strain-gradient clause and is no longer "loosely grouped"; `Danawe2023` is now supported by its abstract; `papargyribeskou2009` has a **verified bibliographic defect**, set out in §1. `GuptaKumawatYadavMaruyamaAlmohsen2027` was re-queried and confirmed. The claim attached to `IJESBadinoBacigalupo2026` and `IJESZhaoZhangWuHu2026` was reduced to what their titles support.

**Final expansion update.** The author-requested expansion to about 2.5 pages added no citation. The final revision has the same 50 distinct keys and the same 50 `\cite` instances as round 3, and every instance is still inside the round-3 sentence it was in; none of the sentences added in the expansion carries a citation. The only new pointer is the cross-reference `Appendix~\ref{app:energy_flux}` (Appendix B), which is a label inside the manuscript (`sections/appB_energy_flux.tex`, line 2), not a bibliographic reference. The claim column below therefore still describes the final text. Details in §6.

**Two different questions are separated throughout, because they have different answers:**

- **Claim–source support** — does the cited work actually support the sentence it is attached to? This is assessed *from the title and, where available, the abstract / Crossref metadata*. It is a genuine assessment but it is **not** full-text verification.
- **Bibliographic metadata** — are the authors, title, journal, volume, year and DOI right? This is verified against Crossref where a DOI is present, and marked **not verifiable here** where no DOI exists in the bib entry.

**Honest limitation, stated once and applying to every row below.** Publisher full texts were not read for this record. Ten distinct DOIs have been queried against Crossref across the three rounds (listed in §5); other DOIs are recorded from the `.bib` file and were **not** re-queried. Round 3 also ran three ISSN-restricted Crossref searches for the `papargyribeskou2009` title (§1). No status below is "verified against the publisher's full text" unless it says so.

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

- **Claim in the revised Introduction:** "Lazar and Agiasofitou obtained phase and group velocities analytically in a nonlocal simplified strain-gradient theory, so its high-wavenumber limits do not transfer to the local model used here."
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
- **Round-3 re-confirmation.** `https://api.crossref.org/works/10.1016/j.finel.2026.104681` was queried again in round 3 and returns: title "Finite element analysis of second-order strain-gradient elasticity with ellipsoidal nonlocal characteristic lengths"; authors Vipin Gupta, Sunita Kumawat, Arun Kumar Yadav, Taizo Maruyama (ORCID 0000-0002-6490-8435), Bandar Almohsen; container *Finite Elements in Analysis and Design*; volume 263; article number 104681; `published-print` 2027-01; `created` 2026-11-03; publisher Elsevier BV; funder King Saud University; 58 references. **Title, journal, volume, article number and year in the bib are correct. No correction is needed.**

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

- **Claim:** "Imperfect interfaces, generalized thermoelasticity and flexoelectric coupling provide further mechanisms that modify band structures."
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

- **Claim:** "Imperfect interfaces … provide further mechanisms that modify band structures."
- **Title:** *Band gaps of elastic waves in 1-D phononic crystals with imperfect interfaces*
- **Authors:** Min Zheng, Pei-jun Wei
- **Journal:** International Journal of Minerals, Metallurgy and Materials, **16**(5), 608–614
- **DOI:** `10.1016/S1674-4799(09)60105-9`
- **Publisher URL:** https://doi.org/10.1016/S1674-4799(09)60105-9
- **Crossref record:** `published-print` 2009-10.
- **Status:** **supported (title).** Metadata matches Crossref exactly.

### `papargyribeskou2009` — verified bibliographic defect (round 3)

- **Claim in the revised Introduction:** "One-dimensional dynamic analyses of gradient elastic beams [papargyribeskou2009] … address related but distinct problems." (Round 2 attributed the micro-inertia balance to this paper; that attribution was removed in round 3.)
- **Bib entry as it stands:** Papargyri-Beskou, S. and Beskos, D. E., "Dynamic analysis of gradient elastic flexural beams", *International Journal of Solids and Structures*, volume 46, number 10, pages 2151–2159, year 2009, DOI `10.1016/j.ijsolstr.2009.01.024`.
- **What Crossref shows for that DOI:** `10.1016/j.ijsolstr.2009.01.024` is Li & Ren, "Stochastic damage model for concrete based on energy equivalent strain", *International Journal of Solids and Structures* 46:2407–2419. It is **not** the cited paper.
- **What Crossref shows for the title:** `10.12989/sem.2003.15.6.705` — S. Papargyri-Beskou, D. Polyzos, D. E. Beskos, "Dynamic analysis of gradient elastic flexural beams", *Structural Engineering and Mechanics*, volume **15**, issue **6**, pages **705–716**, `published-print` **2003-06-25**, publisher Techno-Press, ISSN 1225-4568, cited by 63. The title and the first and last authors agree with the bib; the journal, volume, issue, pages, year and DOI do not, and the second author (Polyzos) is missing.
- **Is there an IJSS paper with this title?** Three ISSN-restricted Crossref searches (ISSN 0020-7683: bibliographic query; title + author query; title query with a 2009 date filter) returned **no** such record. The nearest Papargyri-Beskou papers in that journal are "Wave dispersion in gradient elastic solids and structures: A unified treatment" (IJSS 46(21):3751–3759, 2009, `10.1016/j.ijsolstr.2009.05.002`) and "Bending and stability analysis of gradient elastic beams" (IJSS 40(2):385–400, 2003, `10.1016/S0020-7683(02)00522-X`), neither of which is the cited title.
- **Status:** **claim–source support: supported (title)** for the round-3 sentence. **Bibliographic metadata: defective.**
- **Why the key cannot be dropped:** `sections/sec05_verification.tex` and `sections/appC_extended_checks.tex` use it for the closed-form pure-bending micro-beam benchmark (agreement within 10⁻¹⁵).
- **Proposed correction — NOT APPLIED.** The bibliography is outside Stage 1, and the correction changes the reference list:

  ```
  @article{papargyribeskou2003,
    author  = {Papargyri-Beskou, S. and Polyzos, D. and Beskos, D. E.},
    title   = {Dynamic analysis of gradient elastic flexural beams},
    journal = {Structural Engineering and Mechanics},
    volume  = {15},
    number  = {6},
    pages   = {705--716},
    year    = {2003},
    doi     = {10.12989/sem.2003.15.6.705}
  }
  ```

  If this is applied, two follow-on edits are needed: rename the key or keep the old key (the key name carries the wrong year, so renaming is cleaner), and change the body text in §5 and Appendix C from "Papargyri-Beskou and Beskos" to "Papargyri-Beskou, Polyzos and Beskos". Both are body-section edits and are therefore deferred.

### `JinHuHu2022` and `JinHuHu2023`

- **Claim:** "two-dimensional nonlocal strain-gradient band structures [JinHuHu2022, JinHuHu2023] … address related but distinct problems."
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
| `IJESBadinoBacigalupo2026` | active control is a further route to modifying wave propagation in periodic systems | Smart mechanical metamaterials for active Bloch wave control | 10.1016/j.ijengsci.2026.104627 | supported (title); round 2 claimed "needs no structural contrast", which the title does not establish — claim reduced in round 3 |
| `IJESZhaoZhangWuHu2026` | resonant metadamping is a further route to modifying wave propagation in periodic systems | Metadamping enhancement mechanism of tuned viscous mass damper-embedded locally resonant metamaterials | 10.1016/j.ijengsci.2026.104561 | supported (title); "metadamping" is the source's own term; claim reduced in round 3 |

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
| `IJESFuZhouQi2020` | strain-gradient elasticity has been analysed for isotropic materials | On the strain gradient elasticity theory for isotropic materials | 10.1016/j.ijengsci.2020.103348 | supported (title) — **re-attributed in round 3**: round 2 cited it inside the peridynamic/nonlocal sentence |
| `IJESChanChen2023` | length scales also enter nonlocal descriptions, where the kernel choice governs dispersion | Modeling material length-scale effect using the second-order peridynamic material model | 10.1016/j.ijengsci.2023.103877 | **partially supported** — a peridynamic second-order model is a kernel model, so the grouping holds, but the title does not itself compare kernels to gradient expansions |
| `IJESEremeyevNaumenko2025` | as above | Wave dispersion relations in peridynamics: influence of kernels and similarities | 10.1016/j.ijengsci.2025.104256 | supported (title) — this is the key the kernel claim rests on |

### 2.3 Directional length tensor and constituent anisotropy (¶3)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `zhanwei2010` | orientation placed in the constituents | Influences of anisotropy on band gaps of 2D phononic crystal | 10.1016/S0894-9166(10)60020-1 | supported (title) |
| `YaoWuHouXin2011` | orthotropic inclusions / anisotropic plates | Lamb waves in two-dimensional phononic crystal plate with anisotropic inclusions | 10.1016/j.ultras.2010.12.016 | supported (title) |
| `Kim2023` | nanocrystal assemblies | Tunable hypersonic bandgap formation in anisotropic crystals of dumbbell nanoparticles | 10.1021/acsnano.3c05750 | supported (title) |
| `Liu2024anisotropic` | anisotropic plates / isotropic-anisotropic design | Multi-material topology optimization of phononic crystal considering isotropic/anisotropic materials | 10.1016/j.compstruc.2024.107479 | supported (title) |
| `Danawe2023` | shape equal-frequency contours to steer flexural energy | Broadband subwavelength imaging of flexural elastic waves in flat phononic crystal lenses | 10.1038/s41598-023-34314-5 | **supported (abstract)** — the Crossref abstract describes square equal-frequency contours, a group velocity perpendicular to them and independent of frequency and incidence, and the anisotropy of the lattice. Round 2 marked this "partially supported" on the title alone. |

### 2.4 Micro-inertia and coupled fields (¶4)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `papargyribeskou2009` | One-dimensional dynamic analyses of gradient elastic beams … address related but distinct problems | Dynamic analysis of gradient elastic flexural beams | 10.1016/j.ijsolstr.2009.01.024 (wrong — see §1) | supported (title) for the sentence; **bibliographic metadata defective, see §1**. Round 2 attributed the micro-inertia balance to this paper; that attribution was removed in round 3. Required by §5 and Appendix C for the micro-beam benchmark. |
| `liweizhou2016` | dipolar-gradient crystals … address related but distinct problems | Band gaps of elastic waves in 1-D phononic crystal with dipolar gradient elasticity | 10.1007/s00707-015-1495-z | supported (title) |
| `MadeoColletMiniaciBillonOuisseNeff2018` | gradient micro-inertia combined with free micro-inertia, relaxed-micromorphic | Modeling phononic crystals via the weighted relaxed micromorphic model with free and gradient micro-inertia | 10.1007/s10659-017-9633-6 | **supported (title)** — the title states exactly this |
| `IJESLazarAgiasofitou2026` | see §1 above | On wave dispersion in nonlocal simplified strain gradient elasticity | 10.1016/j.ijengsci.2025.104431 | supported (title) |
| `zhengwei2009` | imperfect interfaces are a further mechanism that modifies band structures | see §1 | 10.1016/S1674-4799(09)60105-9 | supported (title) |
| `li2023anchorA` | generalized thermoelasticity, as above | see §1 | 10.1080/17455030.2023.2222189 | supported (title) |
| `li2024anchorB` | flexoelectric coupling, as above | see §1 | 10.1038/s41598-024-75049-1 | supported (title) |

### 2.5 Discretisation and the Bloch phase factor (¶5)

| key | claim as written | source title | DOI | status |
|---|---|---|---|---|
| `AmanatidouAravas2002` | mixed treatment of the second-derivative energy | Mixed finite element formulations of strain-gradient elasticity problems | 10.1016/S0045-7825(01)00353-X | supported (title) |
| `ZervosPapanicolopulosVardoulakis2009` | displacement-based and mixed discretisations exist | Two finite-element discretizations for gradient elasticity | 10.1061/(ASCE)0733-9399(2009)135:3(203) | supported (title) |
| `AndreausDellIsolaGiorgioPlacidiLekszyckiRizzi2016` | second-gradient elements exist | Numerical simulations of classical problems in two-dimensional (non) linear second gradient elasticity | 10.1016/j.ijengsci.2016.08.003 | supported (title) |
| `Beheshti2017` | as above | Finite element analysis of plane strain solids in strain-gradient elasticity | 10.1007/s00707-017-1897-1 | supported (title) |
| `ChoiLeeSim2023` | mixed elements exist | Mixed finite elements based on superconvergent patch recovery for strain gradient elasticity | 10.1016/j.cma.2023.116053 | supported (title) |
| `BacciocchiFantuzzi2025` | as above | Free vibrations and bending of laminated thin plates with distorted domains in gradient elasticity | 10.1007/s00707-025-04254-4 | supported (title) |
| `Papanicolopulos2024` | as above | Efficient strain-gradient mixed elements using shared degrees of freedom for the Lagrange multipliers | 10.1002/nme.7536 | supported (title) |
| `bfs1965` | we use a C¹-conforming bicubic Bogner–Fox–Schmit rectangle on structured meshes | The generation of inter-element-compatible stiffness and mass matrices by the use of interpolation formulas | **no DOI in bib** (conference proceedings, AFFDL-TR-66-80) | supported (title); round 2's "simplest strictly C¹ option" was removed; metadata **not verified here** beyond the standard citation form |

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

Two keys carry a claim slightly stronger than the title alone establishes. Neither is wrong; both are hedged by the wording of the sentence they are attached to.

1. **`IJESChanChen2023`** is cited with `IJESEremeyevNaumenko2025` for "length scales also enter nonlocal descriptions, where the kernel choice governs dispersion". The second key is exactly on point ("influence of kernels"); the first is a peridynamic second-order model, which is a kernel model, but its title does not compare kernels with gradient expansions. The round-2 version of this sentence ("the kernel rather than a gradient expansion governs dispersion") asserted the comparison and has been replaced by the milder wording.
2. **`IJESBadinoBacigalupo2026` / `IJESZhaoZhangWuHu2026`** are cited for "Active control and resonant metadamping provide further routes to modifying wave propagation in periodic systems". Both titles support the wording. Round 2 claimed more — that they "need no structural contrast" — which the titles do not establish; that clause was removed.

**Resolved in round 3.** `IJESFuZhouQi2020` (round 2: loosely grouped inside the kernel sentence) is now cited in the strain-gradient clause, where its title belongs. `Danawe2023` (round 2: equal-frequency contours were an inference from a lens-design paper) is now supported by the published abstract. `papargyribeskou2009` (round 2: the micro-inertia balance was attributed to it) is now cited only for what its title says; its bibliographic defect is recorded in §1.

**No key is unsupported, and none is proposed for removal.**

## 4. Corrections to the round-1 report

Recorded explicitly because the second audit round found round-1 errors and because two of them were *bibliographic* claims, which are the easiest kind to get wrong:

| round-1 claim | status | correction |
|---|---|---|
| `IJESLazarAgiasofitou2026` title does not match the published title | **WRONG** | The bib already contains the published title verbatim. No correction needed. |
| Both 2027 references should be relabelled "in press" | **WRONG** | Both are published articles with assigned volume (263), article number and print issue (2027-01). Future print issue ≠ unpublished. See §1. |
| 3 citation keys were dropped and restored | correct | verified: 50 in, 50 out, set difference empty |
| 0 LaTeX errors, all five PDFs built | correct | re-verified after the round-3 rewrite |
| `tab:consistency_suite` referenced by the Introduction | **WRONG** | The Introduction does not `\ref` that table; only `sec:continuum`, `sec:verification` and `app:asymptotics` are referenced. Corrected in `Introduction_Changes.md` and `Introduction_Audit.md`. |

## 5. What is still not verified

- **No publisher full texts were read.** Every "supported" above is a title- or abstract-level judgement.
- **Ten distinct DOIs have been queried against Crossref** across the three rounds: `10.1016/j.finel.2026.104681` (twice), `10.1016/j.finel.2026.104685`, `10.1016/j.ijengsci.2025.104431`, `10.1080/17455030.2023.2222189`, `10.1038/s41598-024-75049-1`, `10.1016/S1674-4799(09)60105-9`, `10.1016/j.ijmecsci.2022.107100`, `10.1007/s10483-023-2945-6`, `10.1016/j.ijsolstr.2009.01.024` and `10.12989/sem.2003.15.6.705`. Round 3 also ran three ISSN-restricted title searches (ISSN 0020-7683) for the `papargyribeskou2009` title. The remaining entries are recorded from `references_IJES.bib` and are marked accordingly. A complete DOI resolution sweep is a mechanical check that should be run with network access to `api.crossref.org`; it was not possible to complete it here.
- **`bfs1965` has no DOI.** Its metadata (Proc. Conf. Matrix Methods in Structural Mechanics, Wright-Patterson AFB, 1965, pp. 397–443, AFFDL-TR-66-80) is the standard citation form but was not verified against a publisher record.
- **`papargyribeskou2009` is known to be wrong** (§1). The correct record has been verified; what remains is the decision to apply the correction, which belongs to a stage that may edit the bibliography and the body text.

## 6. Final expansion: citation integrity

Checked by `review/tools/wordcount.py` on the round-3 source (`git show 9095a5b:sections/sec01_intro.tex`) and on the final `sections/sec01_intro.tex`, and by `review/tools/diff_intro.py`, which produces the word-level diff:

| | round 3 | final revision |
|---|---|---|
| distinct keys | 50 | 50 |
| `\cite` instances | 50 | 50 |
| keys removed | — | 0 |
| keys added | — | 0 |
| instances moved to a different sentence | — | 0 |
| `\cite` tokens among the 856 added tokens | — | 0 |

`references_IJES.bib` is unchanged (71 entries). No entry was edited in this stage; the `papargyribeskou2009` defect recorded in §1 remains a proposal, not applied.
