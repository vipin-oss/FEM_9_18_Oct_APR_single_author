# Stage 1 — Section 1 (Introduction): audit record

**Round 3.** Supersedes the round-2 file. This is the evidence pack for **Gate A**. It is written by the agent that performed the revision and is therefore **not** an independent assessment.

**Baseline:** `eed5c8a6ddb3a26d36bbf17a49592c59a9f06231`
**Scope:** `sections/sec01_intro.tex` only.
**Companion records:** `Introduction_Changes.md` (what changed and why), `Citation_Verification.md` (claim-to-reference table), `Steering_Crosscheck.md` (the corrected analytical/numerical comparison).

---

## A. Build verification

| target | pages | Introduction pages | LaTeX errors | undefined citations | undefined references |
|---|---|---|---|---|---|
| `Introduction_OLD.pdf` | 6 | **1–2** | 0 | 0 | 0 |
| `Introduction_NEW.pdf` | 6 | **1–2** | 0 | 0 | 0 |
| `Introduction_COMPARE.pdf` | 10 | complete old + new text, corrections, bibliography, cross-check output | 0 | 0 | 0 |
| `Manuscript_OLD.pdf` | 32 | — | 0 | 0 | 0 |
| `Manuscript_NEW_Stage1.pdf` | 32 | — | 0 | 0 | 0 |

`./review/build_review.sh` exits 0. The verification block it prints:

```
---- PDF verification ----
  Introduction_OLD.pdf: pages=6 introduction=1-2 bibliography=3-6 source chunks: found=32 split=0 missing=0; unresolved '??'=False; baseline-only passage present=True; revision-only passage absent=True; cross-refs: section 2 not rendered (unused), section 5 not rendered (unused), appendix a rendered=True; PASS
  Introduction_NEW.pdf: pages=6 introduction=1-2 bibliography=3-6 source chunks: found=34 split=0 missing=0; unresolved '??'=False; revision-only passage present=True; baseline-only passage absent=True; cross-refs: section 2 rendered, section 5 rendered, appendix a rendered=True; PASS
  Introduction_COMPARE.pdf: pages=10 source chunks: found=66 split=0 missing=0; unresolved '??'=False; PASS
  Manuscript_OLD.pdf: pages=32 source chunks: found=32 split=0 missing=0; unresolved '??'=False; PASS
  Manuscript_NEW_Stage1.pdf: pages=32 source chunks: found=34 split=0 missing=0; unresolved '??'=False; PASS
  overall: PASS
  source identity:
    build/intro_new.tex is byte-identical to sections/sec01_intro.tex
    sha256 84053379b9dd7ffdc39b426c8800e34d
```

Deliverables (sha256):

```
2cf1586baf23908445686fc968e70b19234f83be9ea058d61814fad4570a2c1a  Introduction_OLD.pdf
55f4de9b3a668194abd3099100272d0e6ba04e727f6d1ab653267461089097a4  Introduction_NEW.pdf
fe8925b3745f75025fa7202c4e2ab76cd24c70b3d5fb8ab336853da46cec0e8e  Introduction_COMPARE.pdf
986eec8e2757558b4f5185f3ab4c17accba9672b0eff9b0c6b23f07d0297f5d9  Manuscript_OLD.pdf
c6e99a24fc9368310ca3f775a1f717c634c4316645526907037c04b46659063c  Manuscript_NEW_Stage1.pdf
```

### A.1 What the verification actually does

Five checks, all performed on the rendered PDFs by `review/tools/verify_pdf.py`:

1. **Page separation.** The bibliography in the standalone PDFs is preceded by a rule and the banner *BIBLIOGRAPHY ONLY (not part of the Introduction)* on a new page. The verifier locates the banner page and reports the Introduction as everything before it. "Introduction = pages 1–2" is measured, not assumed.
2. **Source presence.** The source is split into prose chunks (mathematics, citations, labels, command names and the section heading removed; chunks of six or more tokens). Every chunk must be located in the rendered text, with hyphenated line and page breaks normalised. 32/32 (baseline) and 34/34 (revision) chunks found in each of the standalone and full-manuscript PDFs; 66/66 in the comparison document, which contains both.
3. **Difference witnesses.** The longest baseline-only and revision-only chunks must be present in the corresponding PDF and absent from the other. This shows that the two renderings differ where the two sources differ, and that neither PDF is a copy of the other.
4. **Cross-references.** Every label used by the source must render with its stub number, and a label the source does not use must not appear. Baseline: "Appendix A" only. Revision: "Section 2", "Section 5", "Appendix A". No `??` is rendered anywhere.
5. **Source identity.** `review/build/intro_new.tex` is byte-identical to the committed `sections/sec01_intro.tex` (`cmp`, sha256 printed). The PDF is a rendering of the committed source, not of a stale copy.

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

**Cross-references.** The revision references `Section 2`, `Section 5` and `Appendix A`; the baseline references `Appendix A` only. In the standalone PDFs those numbers come from `review/tools/xref_stub.tex`, which supplies the same numbers the labels carry in the full manuscript. This is scaffolding inside the review artefact.

**Manuscript effect:** 32 → 32 pages. Comparing the two rendered manuscripts page by page, the pages that differ beyond citation-number changes are **1–2** (the Introduction) and **29–32** (the bibliography, whose order follows first citation). Every other page is identical once digits are masked. Section 2 begins on page 2 in both.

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
| **round 3 (final)** | **710** | **+4.7 %** |

The same script produced all four figures from the corresponding revisions of the file. A raw `wc -w` gives 807 for round 2 because it counts mathematics, command names and the heading; that figure is not used. The 700–800 target is met with margin.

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

Every substantive statement of the revised Introduction, and where it comes from. "Manuscript" = established in a section this stage did not modify. Key-level evidence is in `Citation_Verification.md`. Paragraph numbers are the eight content paragraphs of `sections/sec01_intro.tex`.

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

**F6 — length.** 710 words is inside the 700–800 target and 4.7 % above baseline. If a referee asks for more compression, ¶2 and ¶5 are the candidates; ¶3, ¶6 and ¶7 carry the paper's defensible novelty claims and should not be cut.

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
