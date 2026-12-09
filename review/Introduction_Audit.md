# Stage 1 — Section 1 (Introduction): audit record

**Final revision (author-requested expansion).** Round 3 was approved; the author then asked for an Introduction of about 2.5 printed pages excluding the bibliography. Sections A–G are the round-3 record. **Section H** is the evidence for the final expansion: compiled length, the added scientific statements with their basis in the manuscript, the build and verification results, and the items the auditor should check.

**Round 3.** Supersedes the round-2 file. This is the evidence pack for **Gate A**. It is written by the agent that performed the revision and is therefore **not** an independent assessment.

**Baseline:** `eed5c8a6ddb3a26d36bbf17a49592c59a9f06231`
**Scope:** `sections/sec01_intro.tex` only.
**Companion records:** `Introduction_Changes.md` (what changed and why), `Citation_Verification.md` (claim-to-reference table), `Steering_Crosscheck.md` (the corrected analytical/numerical comparison).

---

## A. Build verification

| target | pages | Introduction pages | LaTeX errors | undefined citations | undefined references |
|---|---|---|---|---|---|
| `Introduction_OLD.pdf` | 6 | **1–2** | 0 | 0 | 0 |
| `Introduction_NEW.pdf` | 7 | **1–3** | 0 | 0 | 0 |
| `Introduction_COMPARE.pdf` | 12 | complete old + new text, corrections, bibliography, cross-check output | 0 | 0 | 0 |
| `Introduction_R3_vs_Final.pdf` | 8 | word-level diff, round-3 text, final text | 0 | 0 | 0 |
| `Manuscript_OLD.pdf` | 32 | — | 0 | 0 | 0 |
| `Manuscript_NEW_Stage1.pdf` | 34 | — | 0 | 0 | 0 |

`./review/build_review.sh` exits 0. The verification block it prints (final revision):

```
---- PDF verification ----
  Introduction_OLD.pdf: pages=6 introduction=1-2 bibliography=3-6 source chunks: found=32 split=0 missing=0; unresolved '??'=False; baseline-only passage present=True; revision-only passage absent=True; cross-refs: section 2 not rendered (unused), section 5 not rendered (unused), appendix a rendered, appendix b not rendered (unused)=True; PASS
  Introduction_NEW.pdf: pages=7 introduction=1-3 bibliography=4-7 source chunks: found=40 split=0 missing=0; unresolved '??'=False; revision-only passage present=True; baseline-only passage absent=True; cross-refs: section 2 rendered, section 5 rendered, appendix a rendered, appendix b rendered=True; PASS
  Introduction_COMPARE.pdf: pages=12 source chunks: found=72 split=0 missing=0; unresolved '??'=False; PASS
  Introduction_R3_vs_Final.pdf: pages=8 source chunks: found=74 split=0 missing=0; unresolved '??'=False; round-3-only passage present=True; revision-only passage present=True; cross-refs: section 2 rendered, section 5 rendered, appendix a rendered, appendix b rendered=True; PASS
  Manuscript_OLD.pdf: pages=32 source chunks: found=32 split=0 missing=0; unresolved '??'=False; PASS
  Manuscript_NEW_Stage1.pdf: pages=34 source chunks: found=40 split=0 missing=0; unresolved '??'=False; PASS
  overall: PASS
  source identity:
    build/intro_new.tex is byte-identical to sections/sec01_intro.tex
    sha256 b1a32e6234faf5f83b5f4627e95264e4
```

Deliverables (sha256, final revision):

```
2cf1586baf23908445686fc968e70b19234f83be9ea058d61814fad4570a2c1a  Introduction_OLD.pdf
1e645e36b5aaefd2e30f263ba33e1e586bd2b817e6874266d14661ccaf34018f  Introduction_NEW.pdf
8bcfa070f1ab5cd2a2133c427234fa51fd696610c9981140b1dfaccd9abab221  Introduction_COMPARE.pdf
751a2191b88c6ec6bb0c60afecfed538d6dbe810ac00e44f23fb48f51442325d  Introduction_R3_vs_Final.pdf
986eec8e2757558b4f5185f3ab4c17accba9672b0eff9b0c6b23f07d0297f5d9  Manuscript_OLD.pdf
5881dbe628aed193686e118e5a10d0a2ea6fb57f3b833e9eaf33c121c6fc5e1f  Manuscript_NEW_Stage1.pdf
```

`Introduction_OLD.pdf` and `Manuscript_OLD.pdf` are byte-identical to the round-3 builds (the same baseline source and the same toolchain and `SOURCE_DATE_EPOCH`).

### A.1 What the verification actually does

Five checks, all performed on the rendered PDFs by `review/tools/verify_pdf.py`:

1. **Page separation.** The bibliography in the standalone PDFs is preceded by a rule and the banner *BIBLIOGRAPHY ONLY (not part of the Introduction)* on a new page. The verifier locates the banner page and reports the Introduction as everything before it. "Introduction = pages 1–2" is measured, not assumed.
2. **Source presence.** The source is split into prose chunks (mathematics, citations, labels, command names and the section heading removed; chunks of six or more tokens). Every chunk must be located in the rendered text, with hyphenated line and page breaks normalised. 32/32 (baseline) and 40/40 (revision) chunks found in each of the standalone and full-manuscript PDFs; 72/72 in the comparison document, which contains both; 74/74 in the round-3-versus-final document.
3. **Difference witnesses.** The longest baseline-only and revision-only chunks must be present in the corresponding PDF and absent from the other. This shows that the two renderings differ where the two sources differ, and that neither PDF is a copy of the other.
4. **Cross-references.** Every label used by the source must render with its stub number, and a label the source does not use must not appear. Baseline: "Appendix A" only. Revision: "Section 2", "Section 5", "Appendix A", "Appendix B".
5. **Source identity.** `review/build/intro_new.tex` is byte-identical to the committed `sections/sec01_intro.tex` (`cmp`, sha256 printed). The PDF is a rendering of the committed source, not of a stale copy.
6. **Compiled length.** `review/tools/measure_intro.py` (new in the final revision) measures, from the rendered PDF, the distance from the bottom of the Introduction heading to the bottom of the last line of the last paragraph, in units of the text-area height (697.89 pt). Section H.1 reports the figures.

**Correction to the round-3 record (check 4).** In the round-3 build the `unresolved '??'` test was ineffective: it searched the *normalised* text, from which every non-alphanumeric character, `?` included, had been stripped, so it could never fire. The test now searches the raw page text. It was exercised during the final revision: an intermediate build of `Introduction_R3_vs_Final.pdf` in which `app:energy_flux` failed to resolve was caught by the cross-reference check and by the corrected `??` test, and the cause (an escaping error in the diff generator) was fixed. All six documents pass both tests in the final build.

### A.2 Toolchain, and what is local to the sandbox

Baseline and revision are built by the same script with the same TeX distribution (TeX Live 2024, pdfTeX 1.40.26, BibTeX 0.99d), the same class file, fonts and margins, and a fixed `SOURCE_DATE_EPOCH`, so that both carry the same running-footer date and identical PDF timestamps. The build is reproducible: a second run reproduced all five sha256 values above exactly.

Three additions live in the sandbox TeX tree and are **not** part of the repository:

| addition | why | effect on output |
|---|---|---|
| `elsarticle.cls`, `elsarticle-num.bst` | the vendored TinyTeX does not ship Elsevier's class | none; this is the class the manuscript declares |
| `txfonts` typewriter fonts (`t1xtt` and companions) | `newtx` sets `\ttdefault` to `ntxtt`, which `\path` in the `.bbl` uses for DOI strings; the fonts were missing from the vendored tree | none on the manuscript text; without them the bibliography cannot be typeset |
| `newtxmath.sty` override | `newtxmath` and `amssymb` both define `\Bbbk`, which is a fatal error in this TeX Live release | none; the override removes one `\Bbbk` definition, and `\Bbbk` is not used anywhere in the manuscript |

No tracked file is modified by the build. On a standard TeX Live installation with `elsarticle` and `txfonts` installed, only the `newtxmath` clash needs attention, and it is a known packaging issue rather than a property of this manuscript.

### A.3 Two corrections to the round-2 build record

1. **"pdfTeX font-map warnings" — withdrawn.** The round-2 record stated that "the pdfTeX font-map warnings (`file …/pdftex.map`) appear identically for baseline and revision". In the current logs `pdftex.map` occurs exactly once per run, inside the ordinary page-1 font-loading line; it is not a warning. The font-related warnings that do occur are three LaTeX Font Warnings (`U/rsfs/m/n` in size <5.5> not available; `\small` invalid in math mode on input line 119; size substitutions with differences up to 0.5pt), and they are identical in the baseline and revised manuscripts, as are the box warnings (3 overfull, 11 underfull in each). The revision introduces no new typographic warning.
2. **Reference order.** The round-2 PDFs were built with a Python `.bbl` formatter that did not order the reference list by first citation; the first three references appeared as [31], [39], [48]. The round-3 PDFs use BibTeX with `elsarticle-num.bst`, so the list is in citation order, as a standard TeX build produces. The baseline source is the unchanged baseline commit (`git archive eed5c8a`); only the bibliography tool differs. Page counts are unaffected (baseline 32 pages before and after).

### A.4 Cross-references and the manuscript effect

**Cross-references.** The revision references `Section 2`, `Section 5`, `Appendix A` and `Appendix B`; the baseline references `Appendix A` only. `Appendix B` is the new reference of the final revision; its label is `app:energy_flux` in `sections/appB_energy_flux.tex` (line 2). In the standalone PDFs those numbers come from `review/tools/xref_stub.tex`, which supplies the same numbers the labels carry in the full manuscript. This is scaffolding inside the review artefact.

**Manuscript effect (round 3):** 32 → 32 pages. Comparing the two rendered manuscripts page by page, the pages that differ beyond citation-number changes are **1–2** (the Introduction) and **29–32** (the bibliography, whose order follows first citation). Every other page is identical once digits are masked. Section 2 begins on page 2 in both.

**Manuscript effect (final revision):** 32 → 34 pages. The Introduction occupies the lower part of page 1, pages 2 and 3, and the first lines of page 4; Section 2 begins on page 4. The three overfull boxes reported by the baseline build (front matter, §5, `tab11_caseC_resolution.tex`) are unchanged, and the expanded Introduction adds none. No other section, equation, figure, table or reference was touched.

## B. Word count, with the method stated

Correction 1 of the first audit round asked for old and new counts **by the same method**. `review/tools/wordcount.py`:

1. strips `%` comments;
2. strips `$…$`, `$$…$$`, `\[…\]` and the display environments, so mathematics does not inflate the count;
3. drops the `\section{…}` heading argument;
4. strips command *names* but keeps brace-group content, so `\cite{key}` contributes its key;
5. splits on whitespace and counts tokens containing a letter or digit.

| | prose words | vs baseline |
|---|---|---|
| baseline (`git show eed5c8a:sections/sec01_intro.tex`) | **678** | — |
| round 1 | 1048 | +55 % |
| round 2 | 800 | +18 % |
| round 3 (approved) | 710 | +4.7 % |
| **final revision** | **1564** | **+131 %** |

The same script produced all five figures from the corresponding revisions of the file. A raw `wc -w` gives 807 for round 2 because it counts mathematics, command names and the heading; that figure is not used. The 700–800-word target of rounds 1–3 was superseded by the author's request for about 2.5 printed pages; the length is reported in Section H.1.

## C. Scientific corrections

### C.1 Round-1 errors, corrected in round 2 and still in force

| # | round-1 error | corrected statement | how the auditor can check it |
|---|---|---|---|
| **C1** | The anisotropy "is not constitutive anisotropy of the base material" | "The classical elastic response stays isotropic, the anisotropy entering through the strain-gradient constitutive tensor." | The strain-gradient stiffness in §2 **is** constitutive. The classical elastic response is separately isotropic. Two different tensors, two different statements. |
| **C2** | "Differentiating the Bloch condition is legitimate only under C¹ continuity" | "a separate factor for the derivatives would violate $C^1$ continuity at the cell boundary" | A Bloch condition is a constraint on the solution space and can be posed with weak derivatives. The C¹ requirement belongs to the *conforming interpolant*. `sections/sec03_bloch.tex` line 39 makes the same statement in the body. |
| **C3** | Interfaces, thermoelasticity and flexoelectricity all act "through interphase contrast" and are "unavailable in a single phase" | "Imperfect interfaces, generalized thermoelasticity and flexoelectric coupling provide further mechanisms that modify band structures" | Generalized thermoelasticity and flexoelectricity are bulk constitutive couplings; neither requires two phases. The round-3 sentence no longer says anything about contrast. |
| **C4** | "The exact two-dimensional dispersion relations of this model follow in closed form (Section 2)" | "No general closed-form dispersion relation for the rotated tensor in two dimensions is derived here, so the homogeneous spectra come from the discretisation." | `sections/sec02_continuum.tex` contains no general closed-form dispersion relation. What exists is Appendix A's **1D transverse** derivation, plus the long-wavelength acoustic speeds and the micro-inertia asymptote used as checks in §5. |

**(C5)** The universal negative about the literature ("do not combine …") remains replaced by a statement about **two specific 2027 papers**, both verified. **(C6)** The energy-flux identity remains unnamed in the Introduction.

### C.2 Round-3 corrections

| # | round-2 statement | round-3 statement | how the auditor can check it |
|---|---|---|---|
| **C7** | Review artefact: "a closed-form reconstruction gives 0.138° / 0.284° … the manuscript's values are reported, not verified" | "k = πk̄/L = π/2; analytical 1.4162018° / 2.7940453° against the manuscript's 1.4146° / 2.7846°" | Eq. `eq:nondim_defs` (`sections/sec03_bloch.tex`, line 45) defines k̄ = kL/π. The gradient term scales as k², so the round-2 substitution under-stated it by π² = 9.87. The script prints both columns. The manuscript was right; the review artefact was wrong. Residual differences (0.0016°, 0.0094°) are not attributed to a cause. |
| **C8** | "An isotropic gradient solid has one length; an oriented microstructure needs a directional one" | "In the reduced strain-gradient model adopted here, the isotropic characteristic length is generalised to a directional length tensor **L**" | The round-2 sentence asserted a general proposition about isotropic gradient solids. The round-3 sentence is a description of the model in §2. |
| **C9** | "the response is a projection effect, not monotone in the shape of **L**"; "which is not monotone in AR at fixed ellipse area" | "so the directional behaviour follows from this projection"; "the **sampled** separation is non-monotone in AR at fixed ellipse area" | The projection argument establishes direction dependence, not a shape property of the response. Non-monotonicity is now a statement about the sampled data. |
| **C10** | "The second-derivative energy requires $H^2$-conforming interpolation or a mixed formulation"; "the bicubic BFS rectangle is the simplest strictly $C^1$-continuous option, and that regularity is decisive here" | "A conforming primal formulation of the second-derivative energy naturally requires $H^2$ regularity, or else a mixed or weakly imposed treatment"; "We use a $C^1$-conforming bicubic Bogner–Fox–Schmit rectangle on structured meshes" | The requirement belongs to a conforming primal formulation; mixed and weakly imposed treatments avoid it. The superlative and the claim of decisiveness are removed. |
| **C11** | "active Bloch-wave control and resonant metadamping need no structural contrast" | "Active control and resonant metadamping provide further routes to modifying wave propagation in periodic systems" | Only the two titles were verified. Neither establishes the contrast claim. |
| **C12** | "its acoustic speeds and the transverse micro-inertia limit are what the spectra are checked against in Section 5"; "its spectra reproduce the acoustic limits, the micro-inertia asymptote and the consistency checks" | "the finite limit … obtained analytically in Appendix A"; "Its eigenvalues are verified against the long-wavelength acoustic speeds, and the implementation against the consistency tests of Section 5" | Appendix A's limit is analytical and is not a finite-element result. §5 checks the eigenvalues against the long-wavelength acoustic speeds (Table `tab:consistency_suite`) and the implementation against the consistency tests. |

## D. Claim-by-claim sourcing

Every substantive statement of the round-3 Introduction, and where it comes from. "Manuscript" = established in a section this stage did not modify. Key-level evidence is in `Citation_Verification.md`. Paragraph numbers are the eight content paragraphs of the **round-3** text. In the final revision the numbering is: ¶1–¶5 unchanged, round-3 ¶7 → ¶6, new steering paragraph = ¶7, round-3 ¶6 → ¶8, round-3 ¶8 → ¶9. The statements added in the final revision are listed separately in Section H.2.

| # | ¶ | claim | basis | status |
|---|---|---|---|---|
| 1 | 1 | Complete 2D band gaps established early on | `SigalasEconomou1992`, `kushwaha1993`, `vasseur2001` | supported (title) |
| 2 | 1 | Gap position depends on lattice geometry and constituent distribution; lattice dynamics; topology optimisation; frequency-targeted and multi-material designs; reviewed | `MartinssonMovchan2003`, `SigmundJensen2003`, `Dalklint2022`, `He2026`, `Nakayama2025`, `Vasileiadis2021` | supported (title) |
| 3 | 1 | A single-path gap need not survive a full zone scan; directional and complete measures reported separately | manuscript's gap hierarchy (§3) | manuscript |
| 4 | 1 | Active control and resonant metadamping are further routes to modifying wave propagation in periodic systems | `IJESBadinoBacigalupo2026`, `IJESZhaoZhangWuHu2026` | supported (title); claim reduced in **C11** |
| 5 | 2 | Strain-gradient elasticity supplies a constitutive internal length | `toupin1962`, `MindlinTiersten1962`, `mindlin1964`, `Mindlin1965`, `mindlineshel1968`, `Germain1973` | supported (title) |
| 6 | 2 | Small-scale stiffening; analysed for isotropic materials; hierarchy of formulations; higher-gradient beams | `LamYangChongWangTong2003`, `IJESFuZhouQi2020`, `askesaifantis2011`, `polyzosfotiadis2012`, `IJESAyadKarathanasopoulosGanghofferLakiss2020` | supported (title); re-grouped in [R3-6] |
| 7 | 2 | Length scales also enter nonlocal descriptions, where the kernel choice governs dispersion | `IJESChanChen2023`, `IJESEremeyevNaumenko2025` | supported (title); `IJESChanChen2023` partially — its title names a peridynamic second-order model, not a comparison of kernels with gradient expansions |
| 8 | 2 | Local Form-II elasticity retains a differential constitutive law | manuscript §2 | manuscript |
| 9 | 3 | In the reduced model the isotropic characteristic length is generalised to a directional length tensor **L** contracting with the wave vector; classical response isotropic, anisotropy in the strain-gradient constitutive tensor | manuscript §2 | manuscript — **C8** |
| 10 | 3 | `k̂·L·k̂` is positive and varies with direction for non-spherical **L**; the eigenvalues of **L** are rotation-invariant; the directional behaviour follows from this projection | elementary; `eq:eigenvalues_invariant` | **checkable** — eigenvalues l₁², l₂² for all θ — **C9** |
| 11 | 3 | Others place orientation in the constituents (orthotropic inclusions, anisotropic plates, nanocrystal assemblies) and shape equal-frequency contours to steer flexural energy | `zhanwei2010`, `YaoWuHouXin2011`, `Kim2023`, `Liu2024anisotropic`; `Danawe2023` | supported (title); `Danawe2023` supported (abstract) |
| 12 | 4 | With classical inertia the transverse phase speed is unbounded; an independent gradient micro-inertia is needed to bound it, introducing a second length | manuscript §2, Appendix A | manuscript |
| 13 | 4 | The relaxed-micromorphic model combines free and gradient micro-inertia | `MadeoColletMiniaciBillonOuisseNeff2018` | supported (title) |
| 14 | 4 | Lazar & Agiasofitou obtained phase and group velocities analytically in a nonlocal simplified strain-gradient theory; its high-wavenumber limits do not transfer to the local model | `IJESLazarAgiasofitou2026` | supported (title) |
| 15 | 4 | Imperfect interfaces, generalized thermoelasticity and flexoelectric coupling are further mechanisms that modify band structures | `zhengwei2009`, `li2023anchorA`, `li2024anchorB` | supported (title) — **C3** |
| 16 | 5 | A conforming primal formulation of the second-derivative energy naturally requires `H²` regularity, or else a mixed or weakly imposed treatment; displacement-based, mixed and second-gradient elements exist | `AmanatidouAravas2002`, `ZervosPapanicolopulosVardoulakis2009`, `Andreaus…2016`, `Beheshti2017`, `ChoiLeeSim2023`, `BacciocchiFantuzzi2025`, `Papanicolopulos2024` | supported (title) — **C10** |
| 17 | 5 | We use a `C¹`-conforming bicubic Bogner–Fox–Schmit rectangle on structured meshes | `bfs1965` | supported (title) |
| 18 | 6 | Ellipsoidal-length FEM: orientation-dependent static stiffness, shifted frequencies; BFS analysed for shear boundary layers; **neither reports a 2D Bloch spectrum** | `Gupta…2027`, `Rezk…2027` | supported (title); both verified via Crossref, the first re-confirmed in round 3 |
| 19 | 6 | 1D dynamic analyses of gradient elastic beams; dipolar-gradient crystals; 2D nonlocal strain-gradient band structures; related but distinct problems | `papargyribeskou2009`, `liweizhou2016`, `JinHuHu2022`, `JinHuHu2023` | supported (title/abstract); `papargyribeskou2009` has a bibliographic defect (F3) |
| 20 | 7 | Homogeneous cell has no contrast → reduced-zone intervals are folding with no Bragg attenuation | `WangMaznevLaude2016` | supported (title) |
| 21 | 7 | Homogenised continua describe steering in lattices | `RosiAuffray2019` | supported (title) |
| 22 | 7 | Homogeneous solid is an **analytical reference**, not a demonstration of gap formation; no complete gap claimed; no general 2D closed form derived | manuscript §5, Appendix A | manuscript — **C4** |
| 23 | 7 | Composite: contrast gives band separation of a different character; mesh study is a resolution test only, no converged width claimed | manuscript §6 (2.5732 → 1.9179 across five meshes) | manuscript |
| 24 | 8 | AR and θ change the directional reduced-zone separation; the **sampled** separation is non-monotone in AR at fixed ellipse area | as #10 | **no number quoted** — **C9** |
| 25 | 8 | The micro-inertia and gradient lengths combine into the finite limit `v_T,∞ = √(μ/ρ)·l_eff/(√10·ℓ_i)`, obtained analytically in Appendix A | Appendix A, Eq. `eq:appA_vp_bounded` | manuscript — **C12** |
| 26 | 8 | The group velocity computed from the spectra departs from the wave-vector direction, with a peak deviation that does not vary significantly with θ | manuscript §6; `Steering_Crosscheck.md` (peak magnitude invariant over θ to 4×10⁻¹⁴°; 1.4162° / 2.7940° analytical vs 1.4146° / 2.7846° reported) | manuscript, corroborated — **C7** |
| 27 | 8 | The 32-dof BFS element applies the continuum Bloch phase factor to displacement and derivative dofs alike; a separate factor would violate `C¹` continuity at the cell boundary | manuscript §3 (line 39), §4 | manuscript — **C2** |
| 28 | 8 | Its eigenvalues are verified against the long-wavelength acoustic speeds, and the implementation against the consistency tests of Section 5 | manuscript §5 | manuscript — **C12** |

**On the two prohibitions.** (i) The numerical Bloch spectrum is nowhere claimed as novel, and the Introduction states that no general closed form is derived. (ii) No new analytical or numerical result was inserted; nothing the Introduction promises is absent from §2, §4, §5, §6 or Appendix A.

## E. Citation integrity

- Distinct keys: **50 → 50**; `removed = []`, `added = []`; `\cite` instances 50 → 50 (round 2 had 51).
- `references_IJES.bib`: **71 entries, file unmodified** (`git status` shows no change to it in this stage).
- No key renamed; no `\cite` commented out; no `\nocite` used. Checked by regex extraction on both sources.
- Labels: `sec:intro` and `app:asymptotics` preserved; two further **pre-existing** labels are referenced (`sec:continuum`, `sec:verification`). No label renamed.
- **Claim-level evidence is in `Citation_Verification.md`**, which lists all 50 keys with the sentence each supports, the source title, DOI, a verification status and an explicit limitation: no publisher full texts were read. Ten distinct DOIs have been queried against Crossref across the rounds; the remaining entries are recorded from the bib.
- Round 3 re-queried `10.1016/j.finel.2026.104681` and **confirmed** `GuptaKumawatYadavMaruyamaAlmohsen2027` (title, five authors, *Finite Elements in Analysis and Design* 263:104681, print 2027-01, created 2026-11-03).
- One entry, `papargyribeskou2009`, has a verified **bibliographic defect** (F3). The key is retained; no bib edit was made in this stage.

## F. Open concerns for the independent auditor

**F1 — steering magnitudes: the round-2 concern is resolved; a small residual is not explained.** With the manuscript's own definition k = πk̄/L, the closed-form cross-check gives 1.4162018° / 2.7940453° against the reported 1.4146° / 2.7846°, i.e. agreement to 0.11 % and 0.34 %. Peak magnitude is invariant under rotation of the tensor to 4×10⁻¹⁴°, and the lobe directions agree with Table 7 to within its 5° sampling step. The residual differences of 0.0016° and 0.0094° are **not attributed to a cause**; candidate explanations (discretisation error at this k-point, the parabola fit, the difference between the finite-element spectrum and the one-dimensional relation extended directionally) were not tested. The Introduction quotes no steering number. Full working in `Steering_Crosscheck.md`.

**F2 — `IJESFuZhouQi2020` grouping: resolved.** The key is now cited in the strain-gradient clause ("have been analysed for isotropic materials"), not in the nonlocal/kernel sentence. See [R3-6].

**F3 — `papargyribeskou2009` is a defective bibliography entry (new, verified).** The bib records Papargyri-Beskou & Beskos, "Dynamic analysis of gradient elastic flexural beams", *International Journal of Solids and Structures* 46(10):2151–2159, 2009, DOI `10.1016/j.ijsolstr.2009.01.024`. Crossref gives the paper as Papargyri-Beskou, **Polyzos** & Beskos, *Structural Engineering and Mechanics* **15**(6):705–716, **2003**, DOI `10.12989/sem.2003.15.6.705`; the DOI in the bib resolves to an unrelated paper on concrete damage; and three ISSN-restricted Crossref searches found no such paper in the IJSS. The key is required by §5 and Appendix C (closed-form micro-beam benchmark), so it cannot be dropped. A corrected entry is proposed in `Citation_Verification.md` §1; **no bib edit was made**, because the bibliography is outside Stage 1. The Introduction's use of the key is title-level only ("One-dimensional dynamic analyses of gradient elastic beams").

**F4 — `Danawe2023`: resolved to supported (abstract).** The Crossref abstract supports equal-frequency contours and the steering of flexural waves. The earlier "partially supported" marking no longer applies.

**F5 — `Case H` / `Case P` deferred.** The Introduction describes the cases in words because the labels are first defined in §3.

**F6 — length (superseded).** At round 3 the section was 710 words, inside the 700–800 target. The author then replaced that target with about 2.5 printed pages; the final revision is 1564 words and 2.505 pages (Section H.1).

**F7 — two round-1 bibliographic "corrections" remain withdrawn.** The `IJESLazarAgiasofitou2026` title mismatch **does not exist** (the bib already carries the published title verbatim). The "in press" relabelling of the two 2027 references was **wrong**: both are published articles with assigned volume 263, article number and 2027-01 print issue. Details and Crossref records in `Citation_Verification.md` §1 and §4.

**F8 — reference order differs from the round-2 PDFs.** See §A.3. The baseline source is unchanged; the bibliography tool is not.

**F9 — audit independence.** Written by the agent that made the revision. It is an evidence pack for Gate A, not Gate A.

## G. What the auditor is asked to decide

1. Are the corrections C1–C4 and C8–C12 themselves correct? Each replaces a statement I got wrong or overstated; the correction should be checked, not trusted.
2. Is C7 right — is the factor-of-ten discrepancy fully explained by k = πk̄/L, and is the refusal to attribute the 0.1 % / 0.3 % residual to a cause the right call?
3. Is 710 words (+4.7 %) conceivable as "concise polishing", and has the compression removed only redundancy?
4. Is the research gap stated only in terms of what was verified about two specific papers, with no universal negative about the literature?
5. Is the homogeneous model correctly presented as an analytical reference and verification problem, with the analytical limit (Appendix A) kept distinct from the finite-element verification (§5)?
6. Is the directional reduced-zone separation kept distinct from a complete band gap, and is the composite correctly framed as a contrast study with no converged width claimed?
7. Is the citation evidence sufficient — specifically the title-only marking of `IJESChanChen2023`, `IJESBadinoBacigalupo2026` and `IJESZhaoZhangWuHu2026` — and should the `papargyribeskou2009` bibliography correction (F3) be applied now or in a later stage?

---

## H. Final expansion: evidence

The author's request after the approval of round 3: an Introduction of about 2.5 printed pages, excluding the bibliography, in the existing journal format, measured from the heading to the end of the last paragraph; the approved round-3 content preserved and expanded meaningfully; no change to font size, margins, line spacing or paragraph spacing; no new references and no new scientific results. `Introduction_Changes.md` Part F lists the additions paragraph by paragraph; this section is the evidence.

### H.1 Compiled length

Method: `review/tools/measure_intro.py`, run on the rendered PDF. It locates the heading `1. Introduction` and the last text line before the next heading (or before the `BIBLIOGRAPHY ONLY` banner in the standalone documents) and reports the distance between their lower edges in units of the text-area height, 697.89 pt (A4, 1 in margins; unchanged). The preamble of every document is copied verbatim from `02_Blinded_Manuscript_IJES.tex` up to `\begin{document}`.

| document | heading | last line of the last paragraph | length |
|---|---|---|---|
| `Manuscript_OLD.pdf` (baseline `eed5c8a`) | page 1, 57.9 % down | page 2, 82.9 % down | 872.4 pt = **1.250 pages** |
| round-3 `Manuscript_NEW_Stage1.pdf` (commit `9095a5b`) | page 1, 57.9 % down | page 2, 87.0 % down | 901.3 pt = **1.291 pages** |
| **`Manuscript_NEW_Stage1.pdf` (final revision)** | page 1, 57.9 % down | page 4, 8.3 % down | 1748.1 pt = **2.505 pages** |
| `Introduction_NEW.pdf` (standalone, final revision) | page 1, 15.6 % down | page 3, 66.3 % down | 1749.2 pt = 2.506 pages |

The target is 2.5 pages; the final revision measures 2.505 pages in the full manuscript, which is the authoritative document. The standalone figure is a cross-check on the same text with the same preamble.

Length was adjusted by adding and removing content only: the word count was measured after each build and the text was revised until the compiled length reached the target (1197 words → 2.030 pages; 1407 → 2.299; 1539 → 2.465; 1574 → 2.506; 1566 → 2.527; 1564 → 2.505).

### H.2 Scientific statements added in the final revision

Each row is a statement that is not in the round-3 text. "Manuscript" means it is established in a section, equation, table or appendix that this stage did not modify. None of these statements carries a citation, and none is a new result of the paper.

| # | ¶ | statement | basis | status |
|---|---|---|---|---|
| N1 | 1 | Both the gaps and the shape of the dispersion surface follow from the Bloch–Floquet problem on a unit cell | manuscript §3 | manuscript |
| N2 | 1 | Within a pass band, energy is transported at the group velocity, which is parallel to the wave vector when the dispersion depends on its magnitude alone and departs from it otherwise | manuscript §3, Eq. `eq:group_velocity`; Appendix B | manuscript |
| N3 | 2 | Classical elasticity has no internal length: its acoustic speeds are fixed by the moduli and the density, so every wavelength propagates at the same speed, and size dependence at the microstructural scale cannot be represented | standard; manuscript §2 | manuscript |
| N4 | 2 | Couple-stress and micromorphic theories enlarge the kinematics, strain-gradient theories enlarge the energy, and nonlocal theories replace the differential law by an integral one | textbook characterisation of the four families; §2 uses the local differential (Form-II) law | background, no citation attached |
| N5 | 2 | In strain-gradient elasticity the strain energy depends on the strain gradient as well as on the strain, so the stiffness acquires a length scale; the phase speed then depends on wavelength even in a homogeneous solid, the long-wave limit recovering the classical acoustic speeds, the short-wave behaviour being governed by the internal lengths | manuscript §2, Eq. `eq:strain_energy_W`; §5 (acoustic limits 1 and √3); Appendix A | manuscript |
| N6 | 3 | An oriented microstructure has a different characteristic length along and across its orientation. The tensor is formed from the squared semi-axes of an ellipse of fixed area; the product of the two lengths is preserved, so the aspect ratio redistributes the gradient stiffness between the two directions. A wave along a principal direction samples one length, at an angle a mixture | manuscript §2, Eqs. (2)–(3), `eq:L0_mat`, `eq:L_rotation`, `eq:L_components` | manuscript |
| N7 | 4 | The velocity-gradient term in the kinetic energy makes the inertia depend on how rapidly the acceleration varies in space; physically it is the inertia associated with the deformation of the microstructure itself, negligible in long waves | manuscript §2, Eq. `eq:kinetic_energy_T` and the strong form | manuscript |
| N8 | 4 | The gradient length multiplies the fourth-order stiffness term and the micro-inertia length the velocity-gradient term; the micro-inertia length is specified independently of the gradient lengths and need not coincide with either | manuscript §2 (line 105: "independent micro-inertia length parameter"); §4, Eqs. `eq:Kg_int`, `eq:Mg_int` | manuscript |
| N9 | 5 | Mixed formulations introduce additional fields so that the second derivatives are not taken of the displacement interpolant. Integrating the double-stress term by parts twice produces an effective traction and a double traction as natural boundary terms; on the paired faces of a periodic cell the two sides cancel | manuscript §2 (lines 131, 139: "work-conjugate double traction and the effective elastic traction"; "paired cell faces carry Bloch phase conditions") | manuscript |
| N10 | 5 | C¹ elements keep the displacement as the only unknown and carry its first derivatives and its mixed derivative as nodal degrees of freedom. The rectangle suits the square cell and the same basis serves both displacement components | manuscript §4 (4 dof per component per node, 32 per element) | manuscript |
| N11 | 5 | In a homogeneous cell the stiffness and mass integrands are polynomials of degree at most six in each coordinate, so a four-point Gauss rule integrates the element matrices exactly | manuscript §4, line 51 (verbatim: "degree at most six in each coordinate. Four Gauss–Legendre points integrate polynomials up to degree seven exactly") | manuscript |
| N12 | 6 | Bloch analysis folds the dispersion of the underlying medium into the first Brillouin zone, so a branch of the medium reappears at every reciprocal-lattice translation of the wave vector. In a periodic composite, branch separation is produced by Bragg scattering from the material contrast; a positive separation on one leg is a statement about that leg, and only a positive separation over the whole zone is a complete gap | manuscript §3 (leg/path/complete gap definitions and hierarchy) | manuscript |
| N13 | 7 | In an anisotropic medium the surfaces of constant frequency are not circles and the group velocity, being normal to them, is not parallel to the wave vector: energy is transported at an angle to the phase fronts. For a time-harmonic wave the cycle-averaged energy flux divided by the mean stored energy is the group velocity | manuscript §3, Eqs. `eq:group_velocity`, `eq:steering_angle`; §6 ("Anisotropic dispersion thus affects the direction of energy transport"); Appendix B, Eq. `eq:appB_vg_identity` (residual 6.91×10⁻¹⁰) | manuscript |
| N14 | 7 | For the homogeneous solid the anisotropy comes from the length tensor alone, so the contour shape is set by the aspect ratio and its orientation by θ. A circular contour gives no deviation, so the effect is absent in the isotropic reference solid and grows as the tensor becomes more elongated | manuscript §6, line 81: "The peak deviation rises from 0° at AR = 1 to 1.4146° at AR = 5 and 2.7846° at AR = 10"; abstract: "tilted by up to 2.78°" | manuscript (qualitative; no number quoted in the Introduction) |
| N15 | 7 | Rotating the tensor turns the direction of energy flow while the constituent material is unchanged: the steering is a property of the oriented microstructure, present without periodic contrast | manuscript §6–§7 | manuscript |
| N16 | 8 | The homogeneous solid is used because it isolates the effect of the length tensor from the effect of material contrast | manuscript §5–§6 | manuscript |
| N17 | 9 | The three contributions, in one sentence | summary of §2–§7 | manuscript |

**Limits observed.** No steering number and no gap width is quoted. No complete band gap is claimed for the homogeneous solid. The composite mesh study is still described as a resolution test with no converged width. The analytical limit of Appendix A is still kept apart from the finite-element verification of §5. The gap statement is still restricted to the two verified 2027 papers. No universal negative about the literature was added.

### H.3 What the expansion did not change

- **References:** none added, removed or moved. 50 distinct keys and 50 `\cite` instances, each in its round-3 sentence. `references_IJES.bib` untouched (71 entries). The only new cross-reference is `app:energy_flux` (Appendix B), a label inside the manuscript.
- **Results:** no equation, figure, table, numerical value, appendix or other section was added or changed. `git status` on manuscript files shows `sections/sec01_intro.tex` only.
- **Formatting:** no change to font size, margins, line spacing, paragraph spacing or the preamble. The only new document is `Introduction_R3_vs_Final.pdf`, a review artefact.
- **Round-3 wording:** one word changed ("These" → "Strain-gradient theories", to keep the referent unambiguous after the inserted sentences). Everything else is addition.

### H.4 Build and verification

All six documents build with the same toolchain (TeX Live 2024, pdfTeX 1.40.26, BibTeX 0.99d, `elsarticle-num.bst`, fixed `SOURCE_DATE_EPOCH`): 0 LaTeX errors, 0 undefined citations, 0 undefined references. The PDF verification (Section A) reports `overall: PASS`. The word counts and the compiled lengths are printed by `review/build_review.sh` at the end of every run.

### H.5 What the auditor is asked to decide about the expansion

1. Is each of N1–N17 correct, and is its basis in the manuscript (or, for N3–N4, in the standard literature) sufficient? N4 is the only one that is a general characterisation of the literature and is not cited; is that acceptable, or should it be hedged or cited?
2. Is "grows as the tensor becomes more elongated" (N14) supported by the three sampled aspect ratios in §6, or should it be restricted to the sampled cases?
3. Is the 2.505-page length (target 2.5) acceptable, and does the expansion read as one narrative rather than as appended material?
4. Are the physical explanations in ¶2 (why classical elasticity has no length), ¶4 (what the velocity-gradient inertia means) and ¶7 (what steering means for energy transport) accurate and appropriately restrained?
5. Does the new `Appendix B` cross-reference (energy-flux identity) sit correctly in the Introduction, given that the round-3 audit left the identity unnamed?

---

## I. Final revision after the independent audit: evidence

The audit of the 2.5-page expansion (commit `3f8a7a0`) returned "revision required". The Introduction was then rewritten as one integrated narrative; `Introduction_Changes.md` Part G lists what changed and why. This section is the evidence pack for the next audit. **This section records the revision committed as `1280973`.** The targeted patch that followed the reviewer's inspection is recorded in Section J, which supersedes the affected rows of §I.2 and the hash table of §I.4.

### I.1 Compiled length

Method unchanged: `review/tools/measure_intro.py` on the rendered PDF, heading to the last line of the last paragraph, in units of the text-area height 697.89 pt.

| document | heading | last line of the last paragraph | length |
|---|---|---|---|
| `Manuscript_OLD.pdf` (baseline `eed5c8a`) | page 1, 57.9 % down | page 2, 82.9 % down | 872.4 pt = **1.250 pages** |
| round-3 `Manuscript_NEW_Stage1.pdf` (`9095a5b`) | page 1, 57.9 % down | page 2, 87.0 % down | 901.3 pt = **1.291 pages** |
| expansion `Manuscript_NEW_Stage1.pdf` (`3f8a7a0`) | page 1, 57.9 % down | page 4, 8.3 % down | 1748.1 pt = 2.505 pages |
| **`Manuscript_NEW_Stage1.pdf` (final revision)** | page 1, 57.9 % down | page 3, 89.1 % down | 1628.1 pt = **2.333 pages** |
| `Introduction_NEW.pdf` (standalone, final revision) | page 1, 15.6 % down | page 3, 47.7 % down | 1633.7 pt = 2.341 pages |

Prose words by `review/tools/wordcount.py`: baseline 678, round 3 710, expansion 1564, final revision **1501**. The target of about 2–2.5 pages is met in the full manuscript, which is the authoritative document.

### I.2 Scientific statements in the final revision

No statement of the final revision is new to the paper. Every sentence is either approved round-3 content, an addition of the expansion that survived verification, or a re-wording of one of those; `Introduction_Changes.md` Table G.1 lists each removed or restricted statement with its reason, and Table G.2 maps the twelve corrections C1–C12 as recorded in §C onto the final text.

Statements that are supported by the manuscript rather than by a citation:

| ¶ | statement | basis |
|---|---|---|
| 1 | The gaps and the shape of the dispersion surface follow from the Bloch–Floquet problem on a unit cell; a gap on one path need not survive a full-zone scan; energy is transported in the direction of the group velocity | §3 (`eq:group_velocity`, leg/path/complete hierarchy); §6 |
| 2 | A homogeneous classical solid has no material length and its bulk plane waves are nondispersive; dispersion arises in classical elasticity from geometry and periodicity; the Form-II energy depends on the strain gradient, so the stiffness carries a length scale, the long-wave limit recovers the classical speeds and the short-wave behaviour is governed by the internal lengths | §2 (`eq:strain_energy_W`, reductions (i)–(ii)); §5 (`eq:acoustic_limits`); Appendix A |
| 3 | The tensor is formed from the squared semi-axes of an ellipse of fixed area; the aspect ratio sets the two principal lengths, whose product is preserved; the classical response is isotropic and the anisotropy is in the strain-gradient constitutive tensor; the projection is positive, direction-dependent and has rotation-invariant eigenvalues | §2 (`eq:L0_mat`, `eq:volume_equivalent`, `eq:L_rotation`, `eq:eigenvalues_invariant`, `eq:double_stress`); §6 ("The direction changes are due to the projection of the rotated length tensor onto the propagation direction") |
| 4 | With classical inertia the transverse phase speed is unbounded; the velocity-gradient term makes the inertia depend on how rapidly the acceleration varies in space; the micro-inertia length is independent of the gradient lengths, so the short-wave phase speed is set by their ratio; Appendix A's limit is analytical | §2 (`eq:kinetic_energy_T`, `eq:strong_form`, reduction (iii)); Appendix A (`eq:appA_vp`, `eq:appA_vp_zero`, `eq:appA_vp_bounded`) |
| 5 | A conforming primal formulation requires $H^2$ regularity; mixed formulations introduce additional fields; the nodal unknowns per component are the displacement, its two first derivatives and its mixed derivative; the same phase factor multiplies displacement and derivative unknowns; the natural boundary terms on opposite faces cancel | §4 (`eq:nodal_dof_vector`, 32 dof per element, `eq:T_bloch`, boundary-work paragraph); §3 (`eq:bloch_derivatives`) |
| 6 | Bloch analysis folds the medium's dispersion into the first zone; a homogeneous cell has no contrast, so reduced-zone intervals come from folding and carry no Bragg attenuation; a positive separation on one leg is a statement about that leg; no general 2D closed form is derived; the composite mesh study is a resolution test | §3 (gap hierarchy and the sentence "In homogeneous Case H it reflects reduced-zone folding and does not imply physical attenuation"); §6 (Case C, 2.5732 → 1.9179 across five meshes) |
| 7 | Constant-frequency surfaces are not circles, so the group velocity is not parallel to the wave vector; in a lossless medium the cell-averaged flux over the cell-averaged total energy density equals the group velocity of a single propagating branch | §3 (`eq:steering_angle`); §6; Appendix B (`eq:appB_vg_identity`) |
| 8 | The homogeneous solid isolates the effect of the length tensor from the effect of material contrast | §5–§6 |
| 9 | The aspect ratio and orientation change the directional reduced-zone separation; the sampled separation is non-monotone in AR; no homogeneous configuration has a complete gap; for the isotropic reference the group velocity is parallel to the wave vector; at the sampled wavenumber and aspect ratios the peak deviation increases with AR; rotation turns the lobes without changing the peak deviation significantly; the eigenvalues are checked against the long-wavelength acoustic speeds and the implementation against the consistency tests | §6; Table `tab:consistency_suite`; §5 |

**Limits observed.** No steering number and no gap width is quoted. No complete band gap is claimed for the homogeneous solid. The composite mesh study is still a resolution test with no converged width. The analytical limit of Appendix A is kept apart from the finite-element verification of §5; the Introduction does not say that the finite-element spectra reproduce the asymptote. The gap statement is restricted to the two verified 2027 papers. No universal negative about the literature is made.

### I.3 Citation integrity

- Distinct keys **50 → 50**; `\cite` instances **50 → 50**; `removed = []`, `added = []` against the baseline key set; every key resolves in `references_IJES.bib` (71 entries, file unmodified).
- Labels: `sec:intro` preserved; cross-references `sec:continuum`, `sec:verification`, `app:asymptotics`, `app:energy_flux`, all resolved in the full build (0 undefined references).
- The claim attached to each key was re-checked against the source's title or abstract; `Citation_Verification.md` §7 records the Crossref metadata for all 49 DOI-bearing keys and the findings.
- Several keys now support a sentence different from the one they supported in round 3, and each was re-checked: `mindlin1964` and `Germain1973` (micromorphic sentence), `toupin1962` and `MindlinTiersten1962` (couple-stress sentence), `Mindlin1965` and `mindlineshel1968` (strain-gradient sentence), `IJESChanChen2023` ("connected to the three Mindlin first-gradient formulations", its abstract), `IJESAyadKarathanasopoulosGanghofferLakiss2020` ("micro-inertia counteracts the second-gradient contribution to the eigenfrequencies", its abstract), `JinHuHu2022` (Bragg scattering or local resonance, its introduction), `JinHuHu2023` (title-level statement), `zhengwei2009`, `li2023anchorA` and `li2024anchorB` (moved to ¶8, same claim). The wording for `Gupta…2027` and `Rezk…2027` was matched to their abstracts.

### I.4 Build and verification

`bash review/build_review.sh` → rc 0; PDF verification `overall: PASS`. Seven builds with 0 LaTeX errors, 0 undefined citations and 0 undefined references; deliverables 6 / 7 / 12 / 9 / 32 / 33 pages. The manuscript build reports the same 14 overfull/underfull boxes as the baseline build (2 overfull, 12 underfull, all in tables and captions of §5–§7); the Introduction produces none.

| file | sha256 |
|---|---|
| `Introduction_OLD.pdf` | `2cf1586baf23908445686fc968e70b19234f83be9ea058d61814fad4570a2c1a` |
| `Introduction_NEW.pdf` | `a213da9215766b6b9b1458895449d0fb412ab5ac512aa08380f5ae75c655fa35` |
| `Introduction_COMPARE.pdf` | `97c6641ecb4149ff6e97480d474da923752ed2cf29d17549bf1451c0375dd9af` |
| `Introduction_R3_vs_Final.pdf` | `8e360b93600e0c8035db68ba7eb7df0478793ee4fd37b22ec2c15a214fbaa603` |
| `Manuscript_OLD.pdf` | `986eec8e2757558b4f5185f3ab4c17accba9672b0eff9b0c6b23f07d0297f5d9` |
| `Manuscript_NEW_Stage1.pdf` | `b148950ed0b5799a4a39fb6eb9bb95bc8ba9cfcba8ceee0b535dac0704967b5d` |

### I.5 Open concerns

**I5.1 — the audit's C1–C12 text is not in the repository.** The twelve corrections were given in the session that requested this revision. The mapping in `Introduction_Changes.md` Table G.2 is the agent's reconstruction from the corrections recorded in §C and from the evidence in `Citation_Verification.md` §7. The auditor should check the mapping against the audit text; if an item was meant differently, the sentence it governs is identified in the table.

**I5.2 — couple-stress kinematics rest on secondary sources.** The statement that the couple-stress theory keeps the displacement as the only kinematic field and adds a couple stress work-conjugate to the gradient of the rotation is textbook knowledge for the Toupin–Mindlin–Tiersten theory, but the 1962 papers are paywalled. The support is: Crossref metadata for both papers (titles, journal, volume, pages); a technical-report abstract of Mindlin (1964) stating that the couple-stress theory follows by eliminating the difference between cell and medium deformation and then the symmetric part of the strain gradient; and secondary literature (Lubarda 2003; Hadjesfandiari & Dargush 2016; Neuber 1966). It is not used anywhere else in the paper.

**I5.3 — `JinHuHu2023` is cited at title level only.** Its theory is not named in the Introduction because the title does not name it and no abstract was available.

**I5.4 — bibliography findings are proposals only.** `askesaifantis2011` (first page), `polyzosfotiadis2012` (title), `BacciocchiFantuzzi2025`, `IJESZhaoZhangWuHu2026` and `IJESFuZhouQi2020` (missing volume or pages) and `papargyribeskou2009` (wrong record) are recorded in `Citation_Verification.md` §7.1; none was edited, because the bibliography is outside Stage 1.

**I5.5 — audit independence.** Written by the agent that made the revision. It is an evidence pack for the next audit, not the audit.

### I.6 What the auditor is asked to decide about the final revision

1. Is each row of Table G.1 justified: is the removed or restricted statement of the expansion indeed unsupported, and is the replacement supported by the manuscript or the cited source?
2. Does the final revision read as one narrative, with each paragraph on one topic, rather than as round-3 text plus appended sentences?
3. Is the couple-stress sentence (¶2) accurate and sufficiently supported, or should it be removed?
4. Is the qualified energy-flux sentence (¶7) correctly stated: lossless medium, cell-averaged flux and energy density, single propagating branch?
5. Is the 2.333-page length (1501 words) within the requested 2–2.5 pages, and is the length used for substance rather than for repetition?
6. Is the citation evidence sufficient — in particular the abstract-level support for `IJESChanChen2023`, `IJESAyad…2020`, `IJESBadinoBacigalupo2026`, `IJESZhaoZhangWuHu2026` and `RosiAuffray2019`, and the title-level support for the remaining keys?

---

## J. Targeted patch after the reviewer's inspection: evidence

The reviewer accepted the revision committed as `1280973` and requested five targeted corrections; `Introduction_Changes.md` Part H lists them verbatim. This section is the evidence for the patched text. **Section I above records the state at `1280973`**; the rows of §I.2 affected by the patch are ¶2 (phase speed), ¶3 (non-spherical **L**), ¶5 (boundary-term cancellation), ¶7 (steering sentence) and ¶9 (complete-gap claim), and the hash table of §I.4 is the one of that commit.

### J.1 Wording as rendered

Each replacement was checked on the rendered PDFs by text extraction (whitespace and hyphenated line breaks normalised):

| check | `Manuscript_NEW_Stage1.pdf` | `Introduction_NEW.pdf` | `Introduction_COMPARE.pdf` |
|---|---|---|---|
| six new spans present | yes | yes | yes |
| seven superseded spans absent from the Introduction | yes | yes | yes |

The sentence "No homogeneous configuration has a complete band gap." still occurs on page 16 of the manuscript because Section 6 (`sections/sec06_results.tex`, line 40) contains it. It is no longer in the Introduction (pages 1–3). That body sentence was not changed, because other sections are outside Stage 1.

### J.2 Compiled length

Method unchanged (`review/tools/measure_intro.py`, heading to the last line of the last paragraph, text-area height 697.89 pt).

| document | heading | last line of the last paragraph | length |
|---|---|---|---|
| `Manuscript_NEW_Stage1.pdf` at `1280973` | page 1, 57.9 % down | page 3, 89.1 % down | 1628.1 pt = 2.333 pages |
| **`Manuscript_NEW_Stage1.pdf` (patched)** | page 1, 57.9 % down | page 3, 95.3 % down | 1656.9 pt = **2.374 pages** |
| `Introduction_NEW.pdf` (standalone, patched) | page 1, 15.6 % down | page 3, 53.9 % down | 1662.6 pt = 2.382 pages |

Prose words: 1508 (1501 at `1280973`; 1564 in the expansion; 710 at round 3; 678 at the baseline). The seven additional words and the reflow of ¶7 account for the 0.041-page increase; no words were removed to compensate.

### J.3 Scientific effect of the five corrections

| # | correction | what it changes in the claim | where the manuscript supports the new wording |
|---|---|---|---|
| 1 | "can depend on wavelength" | no longer excludes a cancellation between gradient stiffness and gradient micro-inertia | §2 (`eq:strain_energy_W`, `eq:kinetic_energy_T`); Appendix A (`eq:appA_vp`) |
| 2 | steering sentence | equal-frequency contours are generally non-circular; the group velocity can deviate from the wave-vector direction; the deviation may vanish along principal or symmetry directions | §3 (`eq:group_velocity`, `eq:steering_angle`); §6 (zero deviation at $\mathrm{AR}=1$; deviation field mirror co-symmetric, line 116); `Steering_Crosscheck.md` (field antisymmetric about the mirror axes of the rotated tensor) |
| 3 | boundary-term clause removed | the cancellation of the natural boundary terms is no longer asserted in the Introduction | §4 keeps the statement; no change was made there |
| 4 | "No complete band gap is found in the investigated homogeneous configurations" | a statement about the investigated configurations, not a general proof | §6 ("No homogeneous configuration has a complete band gap", Table `tab:gap_summary`); Appendix C |
| 5 | "a length tensor with unequal principal values" | two-dimensional terminology; the tensor is not a three-dimensional object | §2 (`eq:L0_mat`, `eq:volume_equivalent`, `eq:eigenvalues_invariant`) |

### J.4 Citation integrity

Distinct keys **50**, `\cite` instances **50**, key set identical to the baseline (`removed = []`, `added = []`); every key resolves in `references_IJES.bib` (71 entries, file unmodified). Cross-references `sec:continuum`, `sec:verification`, `app:asymptotics`, `app:energy_flux` are unchanged and resolve. No citation was added, removed or moved by the patch.

### J.5 Build and verification

`bash review/build_review.sh` → rc 0; PDF verification `overall: PASS`. Seven builds with 0 LaTeX errors, 0 undefined citations and 0 undefined references; deliverables 6 / 7 / 12 / 9 / 32 / 33 pages. The manuscript build reports the same 14 overfull/underfull boxes as the baseline build; none is in the Introduction. A second run of the build reproduced the same hashes for `Introduction_NEW.pdf`, `Introduction_R3_vs_Final.pdf` and `Manuscript_NEW_Stage1.pdf`.

| file | sha256 |
|---|---|
| `Introduction_OLD.pdf` | `2cf1586baf23908445686fc968e70b19234f83be9ea058d61814fad4570a2c1a` |
| `Introduction_NEW.pdf` | `3168eb262bdd054c7880d840544f869251c77eebcea81bb5d4b0172ed15a0108` |
| `Introduction_COMPARE.pdf` | `f2311cd60396df3cd8705dcec36977c6df32dcf24bbe03ed60f3ec1928a0adc2` |
| `Introduction_R3_vs_Final.pdf` | `e5515516323ce1ccc266822f02bd4533602c037b55fa77eaf7387868c8fc2240` |
| `Manuscript_OLD.pdf` | `986eec8e2757558b4f5185f3ab4c17accba9672b0eff9b0c6b23f07d0297f5d9` |
| `Manuscript_NEW_Stage1.pdf` | `191335d53de42d1125de033f7ffb271765522603e5f5bf85719b8dd34bef29ed` |

`Introduction_R3_vs_Final.pdf` is the word-level diff of the approved round 3 against the patched text (363 tokens unchanged, 1147 added, 355 removed).

### J.6 Still open

- **Bibliography findings F5–F13** (`Citation_Verification.md` §7.2) are unchanged and remain proposals for the bibliography-verification stage.
- **Section 6 wording.** The body sentence "No homogeneous configuration has a complete band gap." (page 16) now differs from the Introduction's "No complete band gap is found in the investigated homogeneous configurations." The body was not touched.
- **I5.1–I5.5** of Section I are unaffected by the patch: the couple-stress sentence still rests on secondary sources, `JinHuHu2023` is still cited at title level, and no full text has been read.
