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
| `polyzosfotiadis2012` | as above | Derivation of Mindlin's first and second strain gradient elastic theory via simple lattice and continuum models | 10.1016/j.ijsolstr.2011.10.021 | supported (title) |
| `IJESAyadKarathanasopoulosGanghofferLakiss2020` | higher-gradient beams | Higher-gradient and micro-inertia contributions on the mechanical response of composite beam structures | 10.1016/j.ijengsci.2020.103318 | supported (title) |
| `IJESFuZhouQi2020` | strain-gradient elasticity has been analysed for isotropic materials | On the strain gradient elasticity theory for isotropic materials | 10.1016/j.ijengsci.2020.103348 | supported (title) — **re-attributed in round 3**: round 2 cited it inside the peridynamic/nonlocal sentence |
| `IJESChanChen2023` | length scales also enter nonlocal descriptions, where the kernel choice governs dispersion | Modeling material length-scale effect using the second-order peridynamic material correspondence model | 10.1016/j.ijengsci.2023.103877 | **partially supported** — a peridynamic second-order model is a kernel model, so the grouping holds, but the title does not itself compare kernels to gradient expansions |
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

---

## 7. Final revision: Crossref sweep of all 50 keys, and claim-level evidence

The independent audit of the 2.5-page expansion required a revision of the Introduction. The text was rewritten (`Introduction_Changes.md` Part G). This section records the citation evidence for the final text.

### 7.1 Metadata sweep

49 of the 50 Introduction keys carry a DOI. All 49 were resolved through the Crossref `x-bibtex` transform or the `/works` endpoint: 39 in this revision and 10 in the evidence pass that preceded it (the five 1962–1973 theory papers, `IJESLazarAgiasofitou2026`, `IJESChanChen2023`, `IJESEremeyevNaumenko2025`, `IJESAyad…2020`, `IJESFuZhouQi2020`, `Madeo…2018`, `Gupta…2027`). `bfs1965` has no DOI. The sweep was read from the Crossref records, not from the bibliography file; **no entry of `references_IJES.bib` was edited**.

| # | key | title as deposited at Crossref | journal | volume (issue) | pages / article | year | bib entry |
|---|---|---|---|---|---|---|---|
| 1 | `SigalasEconomou1992` | Elastic and acoustic wave band structure | Journal of Sound and Vibration | 158(2) | 377–382 | 1992 | matches |
| 2 | `kushwaha1993` | Acoustic band structure of periodic elastic composites | Physical Review Letters | 71(13) | 2022–2025 | 1993 | matches |
| 3 | `vasseur2001` | Experimental and Theoretical Evidence for the Existence of Absolute Acoustic Band Gaps in Two-Dimensional Solid Phononic Crystals | Physical Review Letters | 86(14) | 3012–3015 | 2001 | matches |
| 4 | `MartinssonMovchan2003` | Vibrations of Lattice Structures and Phononic Band Gaps | The Quarterly Journal of Mechanics and Applied Mathematics | 56(1) | 45–64 | 2003 | matches; Crossref lists only the first author, the paper is by Martinsson and Movchan (F7) |
| 5 | `SigmundJensen2003` | Systematic design of phononic band–gap materials and structures by topology optimization | Philosophical Transactions of the Royal Society of London. Series A | 361(1806) | 1001–1019 | 2003 | matches (journal name abbreviated in the bib) |
| 6 | `Dalklint2022` | Tunable phononic bandgap materials designed via topology optimization | Journal of the Mechanics and Physics of Solids | 163 | 104849 | 2022 | matches |
| 7 | `He2026` | Systematic Design of Phononic Band Gap Crystals for Elastic Waves at the Specified Target Frequency via Topology Optimization | Materials | 19(3) | 581 | 2026 | matches |
| 8 | `Nakayama2025` | Multi-material topology optimization of phononic crystals based on bandgap generation and control | Structural and Multidisciplinary Optimization | 68(11) | article 241 | 2025 | matches |
| 9 | `Vasileiadis2021` | Progress and perspectives on phononic crystals | Journal of Applied Physics | 129(16) | article 160901 | 2021 | matches |
| 10 | `IJESBadinoBacigalupo2026` | Smart mechanical metamaterials for active Bloch wave control | International Journal of Engineering Science | 229 | 104627 | 2026 | matches |
| 11 | `IJESZhaoZhangWuHu2026` | Metadamping enhancement mechanism of tuned viscous mass damper-embedded locally resonant metamaterial | International Journal of Engineering Science | 225 | 104561 | 2026 | title matches; no `volume` in the bib (F9) |
| 12 | `LamYangChongWangTong2003` | Experiments and theory in strain gradient elasticity | Journal of the Mechanics and Physics of Solids | 51(8) | 1477–1508 | 2003 | matches |
| 13 | `mindlin1964` | Micro-structure in linear elasticity | Archive for Rational Mechanics and Analysis | 16(1) | 51–78 | 1964 | matches |
| 14 | `Germain1973` | The Method of Virtual Power in Continuum Mechanics. Part 2: Microstructure | SIAM Journal on Applied Mathematics | 25(3) | 556–575 | 1973 | matches |
| 15 | `toupin1962` | Elastic materials with couple-stresses | Archive for Rational Mechanics and Analysis | 11(1) | 385–414 | 1962 | matches |
| 16 | `MindlinTiersten1962` | Effects of couple-stresses in linear elasticity | Archive for Rational Mechanics and Analysis | 11 | 415–448 | 1962 | matches |
| 17 | `Mindlin1965` | Second gradient of strain and surface-tension in linear elasticity | International Journal of Solids and Structures | 1(4) | 417–438 | 1965 | matches |
| 18 | `mindlineshel1968` | On first strain-gradient theories in linear elasticity | International Journal of Solids and Structures | 4(1) | 109–124 | 1968 | matches |
| 19 | `IJESChanChen2023` | Modeling material length-scale effect using the second-order peridynamic material correspondence model | International Journal of Engineering Science | 189 | 103877 | 2023 | matches; the bib title contains "correspondence" (F8) |
| 20 | `IJESEremeyevNaumenko2025` | Wave dispersion relations in peridynamics: Influence of kernels and similarities to nonlocal elasticity theories | International Journal of Engineering Science | 211 | 104256 | 2025 | matches |
| 21 | `IJESFuZhouQi2020` | On the strain gradient elasticity theory for isotropic materials | International Journal of Engineering Science | 154 | 103348 | 2020 | title matches; no `volume` in the bib (F9) |
| 22 | `askesaifantis2011` | Gradient elasticity in statics and dynamics: An overview of formulations, length scale identification procedures, finite element implementations and new results | International Journal of Solids and Structures | 48(13) | 1962–1990 | 2011 | bib title shortened; bib pages 1968–1990 (F5) |
| 23 | `polyzosfotiadis2012` | Derivation of Mindlin's first and second strain gradient elastic theory via simple lattice and continuum models | International Journal of Solids and Structures | 49(3–4) | 470–480 | 2012 | bib title omits "and continuum" (F6) |
| 24 | `zhanwei2010` | Influences of anisotropy on band gaps of 2D phononic crystal | Acta Mechanica Solida Sinica | 23(2) | 181–188 | 2010 | matches |
| 25 | `YaoWuHouXin2011` | Lamb waves in two-dimensional phononic crystal plate with anisotropic inclusions | Ultrasonics | 51(5) | 602–605 | 2011 | matches |
| 26 | `Kim2023` | Tunable Hypersonic Bandgap Formation in Anisotropic Crystals of Dumbbell Nanoparticles | ACS Nano | 17(19) | 19224–19231 | 2023 | matches |
| 27 | `Liu2024anisotropic` | Multi-material topology optimization of phononic crystal considering isotropic/anisotropic materials | Computers & Structures | 302 | 107479 | 2024 | matches |
| 28 | `Danawe2023` | Broadband subwavelength imaging of flexural elastic waves in flat phononic crystal lenses | Scientific Reports | 13(1) | article 7310 | 2023 | matches |
| 29 | `IJESLazarAgiasofitou2026` | On wave dispersion in nonlocal simplified strain gradient elasticity | International Journal of Engineering Science | 220 | 104431 | 2026 | matches |
| 30 | `IJESAyadKarathanasopoulosGanghofferLakiss2020` | Higher-gradient and micro-inertia contributions on the mechanical response of composite beam structures | International Journal of Engineering Science | 154 | 103318 | 2020 | matches |
| 31 | `MadeoColletMiniaciBillonOuisseNeff2018` | Modeling phononic crystals via the weighted relaxed micromorphic model with free and gradient micro-inertia | Journal of Elasticity | 130(1) | 59–83 | 2018 | matches |
| 32 | `AmanatidouAravas2002` | Mixed finite element formulations of strain-gradient elasticity problems | Computer Methods in Applied Mechanics and Engineering | 191(15–16) | 1723–1751 | 2002 | matches |
| 33 | `ChoiLeeSim2023` | Mixed finite elements based on superconvergent patch recovery for strain gradient theory | Computer Methods in Applied Mechanics and Engineering | 411 | 116053 | 2023 | matches |
| 34 | `Papanicolopulos2024` | Efficient strain-gradient mixed elements using shared degrees of freedom for the discretised fields | International Journal for Numerical Methods in Engineering | 125(16) | e7536 | 2024 | matches |
| 35 | `ZervosPapanicolopulosVardoulakis2009` | Two Finite-Element Discretizations for Gradient Elasticity | Journal of Engineering Mechanics | 135(3) | 203–213 | 2009 | matches |
| 36 | `AndreausDellIsolaGiorgioPlacidiLekszyckiRizzi2016` | Numerical simulations of classical problems in two-dimensional (non) linear second gradient elasticity | International Journal of Engineering Science | 108 | 34–50 | 2016 | matches |
| 37 | `Beheshti2017` | Finite element analysis of plane strain solids in strain-gradient elasticity | Acta Mechanica | 228(10) | 3543–3559 | 2017 | matches |
| 38 | `BacciocchiFantuzzi2025` | Free vibrations and bending of laminated thin plates with distorted domains in gradient elasticity: an isoparametric finite element formulation based on Hermite mapping | Acta Mechanica | 237(11) | 7911–7931 | 2025 online; volume year 2026 | title matches; no `volume` and no `pages` in the bib (F9) |
| 39 | `JinHuHu2022` | Investigation of size effect on band structure of 2D nano-scale phononic crystal based on nonlocal strain gradient theory | International Journal of Mechanical Sciences | 219 | 107100 | 2022 | matches |
| 40 | `WangMaznevLaude2016` | Formation of Bragg Band Gaps in Anisotropic Phononic Crystals Analyzed With the Empty Lattice Model | Crystals | 6(5) | 52 | 2016 | matches |
| 41 | `RosiAuffray2019` | Continuum modelling of frequency dependent acoustic beam focussing and steering in hexagonal lattices | European Journal of Mechanics - A/Solids | 77 | 103803 | 2019 | matches |
| 42 | `GuptaKumawatYadavMaruyamaAlmohsen2027` | Finite element analysis of second-order strain-gradient elasticity with ellipsoidal nonlocal characteristic lengths | Finite Elements in Analysis and Design | 263 | 104681 | 2027 | matches (re-confirmed) |
| 43 | `RezkKumawatLotfyYadavGupta2027` | A C1-continuous Bogner–Fox–Schmit finite element framework for Mindlin Form-II strain-gradient elasticity with anisotropic ellipsoidal microstructures: Boundary-layer mechanics and size-dependent responses | Finite Elements in Analysis and Design | 263 | 104685 | 2027 | matches |
| 44 | `papargyribeskou2009` | (the DOI in the bib resolves to Li & Ren, "Stochastic damage model for concrete based on energy equivalent strain") | International Journal of Solids and Structures | 46(11–12) | 2407–2419 | 2009 | known defect, §1; unchanged |
| 45 | `liweizhou2016` | Band gaps of elastic waves in 1-D phononic crystal with dipolar gradient elasticity | Acta Mechanica | 227(4) | 1005–1023 | 2015 online; volume year 2016 | matches (bib year = volume year) |
| 46 | `zhengwei2009` | Band gaps of elastic waves in 1-D phononic crystals with imperfect interfaces | International Journal of Minerals, Metallurgy and Materials | 16(5) | 608–614 | 2009 | matches |
| 47 | `li2023anchorA` | Band gaps of thermoelastic waves in 1D phononic crystal with fractional order generalized thermoelasticity and dipolar gradient elasticity | Waves in Random and Complex Media | 36(4) | 5715–5735 | 2026 | matches (bib year 2026, note "Published online 9 June 2023") |
| 48 | `li2024anchorB` | Band gaps of elastic waves in 1-D dielectric phononic crystal with the flexoelectric and strain gradient effects consideration | Scientific Reports | 14(1) | article 24035 | 2024 | matches |
| 49 | `JinHuHu2023` | Size effects on the mixed modes and defect modes for a nano-scale phononic crystal slab | Applied Mathematics and Mechanics | 44(1) | 21–34 | 2022 online; volume year 2023 | matches (bib year = volume year) |

### 7.2 Findings (proposals only; the bibliography is outside Stage 1)

- **F5 — `askesaifantis2011`, first page.** The bib gives pages 1968–1990. Crossref and the ScienceDirect article page give **1962–1990**. The bib title is also a shortened form of the published title ("…length scale identification and applications" against "…length scale identification procedures, finite element implementations and new results").
- **F6 — `polyzosfotiadis2012`, title.** The bib title ends "via simple lattice models"; the published title is "…via simple lattice **and continuum** models". The record in §2.2 of this file ("via simple finite element formulations") was wrong and has been corrected in place.
- **F7 — `MartinssonMovchan2003`, authors.** Crossref lists only P. G. Martinsson. The paper is by P. G. Martinsson **and A. B. Movchan** (author's preprint, *Q. Jl Mech. Appl. Math.* (2003) 56 (1), 45–64). The bib is correct; the Crossref record is incomplete.
- **F8 — `IJESChanChen2023`, title.** The bib title contains "correspondence" and matches Crossref. The "source title" cell in §2.2 of this file omitted the word; it has been corrected in place. This closes the open question left by the preceding evidence pass.
- **F9 — missing volume or pages.** `IJESZhaoZhangWuHu2026` (volume 225), `IJESFuZhouQi2020` (volume 154), `BacciocchiFantuzzi2025` (volume 237, pages 7911–7931). No entry is wrong; the fields are absent.
- **F10 — abbreviated titles in §2 of this file.** The "source title" column of §2 paraphrases or truncates several titles (`He2026`, `Nakayama2025`, `IJESZhaoZhangWuHu2026`, `askesaifantis2011`, `IJESEremeyevNaumenko2025`, `ChoiLeeSim2023`, `Papanicolopulos2024`, `RosiAuffray2019`). The verified titles are in §7.1. No bib entry is affected.
- **F11 — year conventions.** `liweizhou2016` (online 2015, volume year 2016), `JinHuHu2023` (online 2022, volume year 2023) and `BacciocchiFantuzzi2025` (online 2025, volume year 2026) carry the online year at Crossref; the bib uses the volume year for the first two and the online year for the third. `li2023anchorA` is dated 2026 in both, with the bib note "Published online 9 June 2023".
- **F12 — `bfs1965`.** No DOI and no journal field (conference proceedings, pp. 397–443, Wright-Patterson AFB, 1965). Unchanged.
- **F13 — `papargyribeskou2009`.** Unchanged; the defect recorded in §1 is still a proposal.

### 7.3 Claim-level evidence for the final text

"Abstract" means the published abstract was read; "introduction" means the first paragraphs of the article page were read; "title" means the title alone. No full text was read.

| key | sentence in the final revision | evidence | level |
|---|---|---|---|
| `SigalasEconomou1992`, `kushwaha1993`, `vasseur2001` | "complete two-dimensional band gaps were established early on" | titles; `vasseur2001` names absolute band gaps in two-dimensional solid phononic crystals | title |
| `MartinssonMovchan2003` | "studied by lattice dynamics" | preprint abstract: propagating modes and filtering properties of lattices; connection between microstructural geometry and phononic band gaps | abstract (preprint) |
| `SigmundJensen2003`, `Dalklint2022`, `He2026`, `Nakayama2025` | "by topology optimisation …, including frequency-targeted and multi-material designs" | titles: topology optimization; target frequency; multi-material | title |
| `Vasileiadis2021` | "reviews the field" | title | title |
| `IJESBadinoBacigalupo2026` | "The spectrum of a periodic structure can also be modified by active feedback control" | abstract: a PID feedback control law is introduced "to reconfigure the spectral response"; propagation regimes and band gaps are modulated beyond the limits of passive configurations | abstract |
| `IJESZhaoZhangWuHu2026` | "or by the damping of local resonators" | abstract and highlights: locally resonant metamaterial; inerter and tuned viscous mass damper shift and broaden band gaps; metadamping enhancement | abstract |
| `LamYangChongWangTong2003` | "the size dependence seen when a structural dimension approaches the microstructural scale" | abstract: five length-scale parameters reduced to three; micron-beam bending tests; normalized bending rigidity varies as the inverse square of thickness | abstract |
| `mindlin1964`, `Germain1973` | "The micromorphic theory introduces a micro-deformation field as an independent kinematic variable" | `Germain1973` abstract: micromorphic media of order one, equations of motion for the general micromorphic medium, special cases by constraint; `mindlin1964` title | title + abstract |
| `toupin1962`, `MindlinTiersten1962` | "the couple-stress theory keeps the displacement as the only kinematic field and adds a couple stress work-conjugate to the gradient of the rotation, the skew part of the displacement gradient" | Crossref metadata for both papers; technical-report abstract of Mindlin (1964): the couple-stress theory follows by eliminating the difference between cell and medium deformation and then the symmetric part of the strain gradient; secondary literature (Lubarda 2003; Hadjesfandiari & Dargush 2016; Neuber 1966) | secondary; see `Introduction_Audit.md` §I.5 |
| `Mindlin1965`, `mindlineshel1968` | "strain-gradient theory adds the gradient of the strain to the energy" | titles | title |
| `IJESChanChen2023` | "a second-order peridynamic model has been connected to the three Mindlin first-gradient formulations" | abstract: "Connections of the second-order model with all three types of Mindlin first gradient theory are established" | abstract |
| `IJESEremeyevNaumenko2025` | "dispersion curves of bond-based peridynamics have been derived for several choices of the kernel" | abstract: "linear bond-based peridynamics … we derive dispersion curves for several kernel choices" | abstract |
| `IJESFuZhouQi2020` | "Isotropic formulations have been analysed in detail" | title | title |
| `askesaifantis2011`, `polyzosfotiadis2012` | "simplified and lattice-derived versions form a hierarchy of gradient models" | `askesaifantis2011` abstract: various formats of gradient elasticity; the general Mindlin theory has 903 parameters, reduced to three length scales; the Aifantis form has one parameter in statics. `polyzosfotiadis2012` abstract: lattice and continuum models reproducing Mindlin's first and second strain-gradient theories, with internal lengths tied to the unit cell. A Discussion by De Domenico, Askes & Aifantis (IJSS 191–192:646–651, 2020) exists, so the attribution is kept neutral | abstract |
| `zhanwei2010` | "orthotropic inclusions" | abstract: orthotropic cylindrical fillers in an isotropic host; rotating the fillers changes the pass and forbidden bands | abstract |
| `YaoWuHouXin2011`, `Kim2023`, `Liu2024anisotropic` | "anisotropic plates and nanocrystal assemblies" | titles | title |
| `Danawe2023` | "shape equal-frequency contours to steer flexural energy" | abstract: square-shaped equal-frequency contours make the group velocity perpendicular to the lens interface irrespective of frequency and incidence angle | abstract |
| `IJESLazarAgiasofitou2026` | "obtained phase and group velocities analytically in a nonlocal simplified strain-gradient theory" | abstract (search snippet): unification of Eringen's Helmholtz-type nonlocal elasticity and simplified first strain-gradient elasticity; normal or anomalous dispersion according to the two lengths | abstract (snippet) |
| `IJESAyadKarathanasopoulosGanghofferLakiss2020` | "In composite beams, micro-inertia has been found to counteract the second-gradient contribution to the eigenfrequencies" | abstract: micro-inertia counteracts the second-gradient effect on eigenfrequencies | abstract |
| `MadeoColletMiniaciBillonOuisseNeff2018` | "the relaxed-micromorphic model combines free and gradient micro-inertia in the Bloch analysis of phononic crystals" | abstract: weighted free and gradient micro-inertia; Bloch analysis of a phononic crystal; parameters calibrated on dispersion curves | abstract |
| `AmanatidouAravas2002`, `ZervosPapanicolopulosVardoulakis2009`, `Andreaus…2016`, `Beheshti2017`, `ChoiLeeSim2023`, `BacciocchiFantuzzi2025`, `Papanicolopulos2024` | "displacement-based, mixed and second-gradient elements exist" | titles; `BacciocchiFantuzzi2025` abstract: Hermite interpolation of higher-order derivatives of the displacements | title (+ abstract for one) |
| `bfs1965` | "We use a $C^1$-conforming bicubic Bogner–Fox–Schmit rectangle on structured meshes" | title; no DOI | title |
| `JinHuHu2022` | "gaps there are attributed to Bragg scattering or to local resonance" | introduction: "The band gaps arise mainly from two mechanisms, Bragg scattering and local resonance" | introduction |
| `WangMaznevLaude2016` | "Bragg gaps generally, but not always, open at the zone boundaries, and … for anisotropic constituents the Bragg surfaces need not be the flat zone-boundary planes" | abstract: Bragg gaps "generally, but not always" open at Brillouin-zone boundaries; in anisotropic crystals avoided crossings generally do not lie on traditional zone boundaries and Bragg "planes" are curved surfaces | abstract |
| `RosiAuffray2019` | "A strain-gradient continuum calibrated to the Bloch spectrum of a hexagonal lattice has been used to obtain beam focusing and steering by rotating the local material orientation" | abstract: SGE model calibrated by fitting dispersion relations from a Bloch–Floquet analysis; focusing and beam steering by acting on the local material orientation | abstract |
| `GuptaKumawatYadavMaruyamaAlmohsen2027` | "has given an orientation-dependent static and frequency response"; "neither reports a two-dimensional Bloch spectrum" | abstract and introduction: length tensor from second moments of a 3D ellipsoidal averaging domain; $C^1$ Hermite elements; rotating the orientation gives a monotonic static and frequency response; no Bloch analysis in the outline | abstract + introduction |
| `RezkKumawatLotfyYadavGupta2027` | "a conforming Bogner–Fox–Schmit formulation of Form-II elasticity with such a tensor has been analysed for simple shear and boundary layers"; "neither reports a two-dimensional Bloch spectrum" | abstract and introduction: $C^1$ BFS element with an orientation-dependent length tensor; simple shear, boundary layers and energy partition; plane strain; not calibrated; no Bloch analysis | abstract + introduction |
| `papargyribeskou2009` | "gradient-elastic beams" | title (record defective, §1) | title |
| `liweizhou2016` | "dipolar-gradient laminates" | abstract: periodically repeating two different gradient elastic solids; dipolar gradient elasticity | abstract |
| `zhengwei2009`, `li2023anchorA`, `li2024anchorB` | "imperfect interfaces", "generalized thermoelasticity", "flexoelectric coupling" | titles | title |
| `JinHuHu2023` | "size effects on the mixed and defect modes of a nano-scale phononic-crystal slab have been studied" | title | title |

**Superseded.** §3 item 1 (`IJESChanChen2023` "partially supported" for the kernel sentence) no longer applies: the key now supports a different sentence, at abstract level. §3 item 2 (`IJESBadinoBacigalupo2026` / `IJESZhaoZhangWuHu2026`) is upgraded from title to abstract level.

### 7.4 What is still not verified

- **No publisher full text was read.** Every level above is title, abstract or introduction.
- **`bfs1965`** has no DOI; its metadata is the standard citation form.
- **`papargyribeskou2009`** remains wrong in the bibliography (§1); the correction belongs to a stage that may edit the bibliography.
- **`IJESLazarAgiasofitou2026`** was read as a search snippet of the abstract, not from the article page.
- **The couple-stress sentence** rests on secondary sources; see `Introduction_Audit.md` §I.5.
- **The Crossref sweep used the `x-bibtex` transform**, which returns the deposited title, journal, volume, pages and year; it does not return abstracts for most Elsevier records.
