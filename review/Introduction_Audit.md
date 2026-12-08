# Stage 1 — Section 1 (Introduction): audit record

**Round 2.** Supersedes the round-1 file. This is the evidence pack for **Gate A**. It is written by the agent that performed the revision and is therefore **not** an independent assessment.

**Baseline:** `eed5c8a6ddb3a26d36bbf17a49592c59a9f06231`
**Scope:** `sections/sec01_intro.tex` only.
**Companion records:** `Introduction_Changes.md` (what changed and why), `Citation_Verification.md` (claim-to-reference table), `Steering_Crosscheck.md` (the analytical/numerical comparison of Correction 5).

---

## A. Build verification

| target | pages | Introduction pages | LaTeX errors | undefined citations | undefined references |
|---|---|---|---|---|---|
| `Introduction_OLD.pdf` | 6 | **1–2** | 0 | 0 | 0 |
| `Introduction_NEW.pdf` | 6 | **1–2** | 0 | 0 | 0 |
| `Introduction_COMPARE.pdf` | 12 | complete old + new text | 0 | 0 | 0 |
| `Manuscript_OLD.pdf` | 32 | — | 0 | 0 | 0 |
| `Manuscript_NEW_Stage1.pdf` | 33 | — | 0 | 0 | 0 |

`./review/build_review.sh` exits 0. The verification block it prints:

```
  Introduction_OLD.pdf: pages=6 introduction=1-2 bibliography=3-6
      prose probe 30/30 found; unresolved '??'=False; PASS
  Introduction_NEW.pdf: pages=6 introduction=1-2 bibliography=3-6
      prose probe 30/30 found; unresolved '??'=False; PASS
  source identity:
    build/intro_new.tex is byte-identical to sections/sec01_intro.tex
    sha256 cfb22d7f79abd8ebc9998e202ba7db9b
```

Three independent checks are behind that output:

1. **Page separation.** The bibliography in the standalone PDFs is preceded by a rule and the banner *BIBLIOGRAPHY ONLY (not part of the Introduction)* on a new page. The build locates the banner page and reports the Introduction as everything before it. So "Introduction = pages 1–2" is measured, not assumed.
2. **Source identity.** `review/build/intro_new.tex` is byte-identical to the committed `sections/sec01_intro.tex` (`diff -q`, sha256 printed). The PDF is therefore a rendering of the committed source, not of a stale copy.
3. **Text presence.** A 30-word prose probe drawn from the *source* is located inside the Introduction pages of the rendered PDF, with hyphenation and justification whitespace normalised away. 30/30 found in both OLD and NEW.

The pdfTeX font-map warnings (`file …/pdftex.map`) appear identically for baseline and revision and are a property of the sandbox TeX tree.

**Cross-references.** The Introduction references `Section 2`, `Section 5` and `Appendix A`. In the standalone PDFs those numbers come from `review/build/xref_stub.tex`, which sets each pre-existing label's `\@currentlabel` to the number it carries in `Manuscript_NEW_Stage1.pdf`; verified identical. This is scaffolding inside the review artefact and adds nothing to the manuscript.

**Manuscript effect:** 32 → 33 pages. The Introduction grew by 122 words (+18 %), which is well under a page in `elsarticle` single column; the page increase is the Introduction's own and no other section reflowed.

## B. Word count, with the method stated

Correction 1 asked for old and new counts **by the same method**. `review/build/wordcount.py`:

1. strips `%` comments;
2. strips `$…$`, `\[…\]` and `equation`/`align` environments so mathematics does not inflate the count;
3. strips command *names* but keeps brace-group content, so `\cite{key}` contributes its key;
4. splits on whitespace and counts tokens containing a letter or digit.

| | prose words | vs baseline |
|---|---|---|
| baseline (`git show eed5c8a:sections/sec01_intro.tex`) | **678** | — |
| round 1 | 1049 | +55 % |
| **round 2 (final)** | **800** | **+18 %** |

Both figures in the final row come from the same script run on the same extracted file. The baseline copy is `review/build/wc/OLD.tex`; the revision is `sections/sec01_intro.tex`.

The 700–800 target is met. What was cut to get there — and why no scientific content was lost — is itemised in `Introduction_Changes.md` §1.

## C. Scientific corrections made in round 2

Four round-1 statements were **wrong**, not merely awkward. Each is corrected in the text; the audit should check the correction rather than the original.

| # | round-1 error | corrected statement | how the auditor can check it |
|---|---|---|---|
| **C1** | The anisotropy "is not constitutive anisotropy of the base material" | "The classical elastic response stays isotropic, the anisotropy entering through the strain-gradient constitutive tensor." | The strain-gradient stiffness `τ_ijk = L_pq ℂ_ijkpq η_pqr`-type term in §2 **is** constitutive. The classical elastic response is separately isotropic. Two different tensors, two different statements. |
| **C2** | "Differentiating the Bloch condition is legitimate only under C¹ continuity" | "The continuum Bloch condition relates displacements on opposite cell faces by a phase factor; in a conforming discretisation this must be applied consistently to the displacement and derivative degrees of freedom." | A Bloch condition is a constraint on the solution space and can be posed with `H²`- or lower-regularity weak derivatives. The C¹ requirement belongs to the *conforming interpolant*, not to the continuum condition. Re-derive: the Bloch multiplier relates nodal values; if derivative dofs carry an independent multiplier the two sides of a shared edge disagree. |
| **C3** | Interfaces, thermoelasticity and flexoelectricity all act "through interphase contrast" and are "unavailable in a single phase" | An interface effect needs an interface; thermoelastic and flexoelectric coupling are admissible in a **homogeneous** medium and act on the bands through the contrast **in the cell**. | This is the audit's own Correction 4. Generalized thermoelasticity and flexoelectricity are bulk constitutive couplings; neither requires two phases. |
| **C4** | "The exact two-dimensional dispersion relations of this model follow in closed form (Section 2)" | "No general closed-form dispersion relation for the rotated tensor in two dimensions is derived here, so the homogeneous spectra come from the discretisation." | `sections/sec02_continuum.tex` contains no general closed-form dispersion relation. What exists is Appendix A's **1D transverse** derivation, plus the long-wavelength acoustic speeds and the micro-inertia asymptote used as checks in §5. The round-1 sentence over-stated the manuscript. |

Two further reductions of scope **(C5)**: the universal negative about the literature ("do not combine …") is replaced by a statement about **two specific 2027 papers**, both verified; and **(C6)** the energy-flux identity is no longer named in the contributions paragraph, since "the dispersion relations" was ambiguous and the other two checks are what §5 actually verifies.

## D. Claim-by-claim sourcing

Every substantive statement, and where it comes from. "Manuscript" = established in a section this stage did not modify. Key-level evidence is in `Citation_Verification.md`.

| # | ¶ | claim | basis | status |
|---|---|---|---|---|
| 1 | 1 | Complete 2D band gaps established early on | `SigalasEconomou1992`, `kushwaha1993`, `vasseur2001` | supported (title) |
| 2 | 1 | Gap position depends on lattice geometry and constituent distribution; studied by lattice dynamics and topology optimisation, incl. frequency-targeted and multi-material designs; reviewed | `MartinssonMovchan2003`, `SigmundJensen2003`, `Dalklint2022`, `He2026`, `Nakayama2025`, `Vasileiadis2021` | supported (title) |
| 3 | 1 | A single-path gap need not survive a full zone scan; directional and complete measures reported separately | manuscript's gap hierarchy (§3) | manuscript |
| 4 | 1 | Active Bloch control and resonant metadamping need no structural contrast | `IJESBadinoBacigalupo2026`, `IJESZhaoZhangWuHu2026` | supported (title) |
| 5 | 2 | Strain-gradient elasticity supplies a constitutive internal length | `toupin1962`, `MindlinTiersten1962`, `mindlin1964`, `Mindlin1965`, `mindlineshel1968`, `Germain1973` | supported (title) |
| 6 | 2 | Small-scale stiffening; hierarchy of formulations; higher-gradient beams | `LamYangChongWangTong2003`, `askesaifantis2011`, `polyzosfotiadis2012`, `IJESAyadKarathanasopoulosGanghofferLakiss2020` | supported (title) |
| 7 | 2 | In peridynamic/nonlocal models the kernel rather than a gradient expansion governs dispersion | `IJESChanChen2023`, `IJESFuZhouQi2020`, `IJESEremeyevNaumenko2025` | **partially supported** — one key is a strain-gradient paper cited in a kernel sentence; flagged, not removed |
| 8 | 2 | Local Form-II elasticity retains a differential constitutive law | manuscript §2 | manuscript |
| 9 | 3 | `L` contracts with the wave vector; classical response isotropic, anisotropy in the strain-gradient constitutive tensor | manuscript §2 | manuscript |
| 10 | 3 | `k̂·L·k̂` varies with direction while `spec(L)` is rotation-invariant; response is a projection, not monotone in shape | elementary; `eq:eigenvalues_invariant`; matched by the tabulated reduced-zone separations | **checkable** — eigenvalues ℓ₁², ℓ₂² for all θ |
| 11 | 3 | Others place orientation in the constituents | `zhanwei2010`, `YaoWuHouXin2011`, `Kim2023`, `Liu2024anisotropic`, `Danawe2023` | supported (title); `Danawe2023` partially (contour mechanism is an inference) |
| 12 | 4 | Unbounded transverse phase speed with classical inertia; gradient micro-inertia gives a finite asymptote; the two lengths are distinct | manuscript §2, Appendix A | manuscript |
| 13 | 4 | 1D gradient-elastic beam and dipolar-gradient studies established the balance; gradient + free micro-inertia in a relaxed-micromorphic model | `papargyribeskou2009`, `liweizhou2016`, `MadeoColletMiniaciBillonOuisseNeff2018` | supported (title); `papargyribeskou2009` partially |
| 14 | 4 | Lazar & Agiasofitou give phase/group velocities analytically, different structure, limits do not transfer | `IJESLazarAgiasofitou2026` | supported (title) |
| 15 | 4 | Imperfect interface modifies transfer-matrix gaps; thermoelastic and flexoelectric fields admissible in a homogeneous medium, altering bands via cell contrast | `zhengwei2009`, `li2023anchorA`, `li2024anchorB` | supported (title) — **and C3 corrected** |
| 16 | 5 | Second-derivative energy requires `H²` conformity or a mixed formulation; a range of elements exists | `AmanatidouAravas2002`, `ZervosPapanicolopulosVardoulakis2009`, `Andreaus…2016`, `Beheshti2017`, `ChoiLeeSim2023`, `BacciocchiFantuzzi2025`, `Papanicolopulos2024` | supported (title) |
| 17 | 5 | BFS is the simplest strictly C¹ rectangle on structured meshes | `bfs1965` | supported (title) |
| 18 | 5 | Continuum Bloch condition = phase factor on opposite faces; conforming discretisation needs one consistent factor on displacement and derivative dofs | manuscript §4 | manuscript — **and C2 corrected** |
| 19 | 6 | Ellipsoidal-length FEM: orientation-dependent static stiffness, shifted frequencies; BFS analysed for shear boundary layers; **neither reports a 2D Bloch spectrum** | `Gupta…2027`, `Rezk…2027` | supported (title), both verified via Crossref |
| 20 | 6 | 2D nonlocal SGE band structures; 1D dipolar-gradient crystals; each treats its own combination | `JinHuHu2022`, `JinHuHu2023`, `liweizhou2016` | supported (title/abstract) |
| 21 | 7 | Homogeneous cell has no contrast → reduced-zone intervals are folding with no Bragg attenuation | `WangMaznevLaude2016` | supported (title) |
| 22 | 7 | Homogenised continua describe steering in lattices | `RosiAuffray2019` | supported (title) |
| 23 | 7 | Homogeneous solid is an **analytical reference**: acoustic speeds and the transverse micro-inertia limit are the checks; no general 2D closed form derived | manuscript §5, Appendix A | manuscript — **C4 corrected** |
| 24 | 7 | Composite: contrast gives band separation of a different character; mesh study is a resolution test only, no converged width claimed | manuscript §6 (2.5732 → 1.9179 across five meshes) | manuscript |
| 25 | 8 | AR and θ change directional reduced-zone separation; not monotone in AR at fixed ellipse area | as #10 | **no number quoted** |
| 26 | 8 | ℓ_i = 0 unbounded; ℓ_i > 0 bounds at `v_T,∞ = √(μ/ρ)·l_eff/(√10·ℓ_i)` | Appendix A verbatim | manuscript |
| 27 | 8 | Group velocity departs from the wavevector; sampled peak deviation not significantly affected by rotating the tensor | manuscript §6; magnitude-invariance confirmed in `Steering_Crosscheck.md` §5 | manuscript |
| 28 | 8 | 32-dof BFS applies a single Bloch phase; spectra reproduce acoustic limits, micro-inertia asymptote and consistency checks to §5 tolerances | manuscript §4, §5 | manuscript |
| 29 | 8 | No complete gap claimed for the homogeneous solid | scope statement, consistent with #21 | manuscript |

**On the two prohibitions.** (i) The numerical Bloch spectrum is nowhere claimed as novel, and the Introduction now states that no general closed form is derived, so the relationship between analysis and computation is described accurately in both directions. (ii) No new analytical contribution was inserted; nothing the Introduction promises is absent from §2, §4, §5, §6 or Appendix A.

## E. Citation integrity

- Distinct keys: **50 → 50**; `removed = []`, `added = []`; `cite` instances 50 → 51.
- `references_IJES.bib`: **71 entries, file unmodified** (`git status` shows no change in this stage).
- No key renamed; no `\cite` commented out; no `\nocite` used. Checked by regex extraction on both sources.
- Three keys were lost in an intermediate round-1 draft and restored; the final audit is clean.
- Labels: `sec:intro` preserved; `app:asymptotics` preserved; two further **pre-existing** labels now referenced (`sec:continuum`, `sec:verification`). No label renamed.
- **Claim-level evidence is in `Citation_Verification.md`**, which lists all 50 keys with the sentence each supports, the source title, DOI, a verification status, and an explicit limitation: no publisher full texts were read, and 8 of 71 DOIs were queried against Crossref this session. Four keys are marked partially supported or loosely grouped; **none is proposed for removal**.

## F. Open concerns for the independent auditor

**F1 — steering magnitudes are not independently reproduced.** A closed-form reconstruction with the conventions as I read them gives 0.138° / 0.284° against the manuscript's 1.4146° / 2.7846°. Angular sampling, the finite-difference step and the branch scaling are **ruled out** by direct test at the 10⁻⁵ level. The second-moment factor (⅒ vs 1) has the right order of magnitude (9.2 vs the required ~10) but does not fully close the gap. **I have not identified the cause and do not assert one.** The Introduction quotes no steering number, so the defect does not propagate into this stage — but the manuscript's §6 values should be treated as *reported, not verified*. Full working in `Steering_Crosscheck.md`.

**F2 — `IJESFuZhouQi2020` is loosely placed.** It is a strain-gradient paper cited inside a peridynamic/nonlocal (kernel) sentence. Defensible as part of a ¶2 survey, but the least tight attribution in the section. Proposed re-attribution recorded, **not applied** — it would change a sentence no referee has raised and risks the 50-key integrity this stage is built around.

**F3 — two keys are title-verified only for the mechanism they are cited for.** `Danawe2023` (equal-frequency contours) and `papargyribeskou2009` (micro-inertia balance). Neither title states the mechanism; both papers very likely contain it. `papargyribeskou2009` cannot be dropped in any case — §5 uses it for the 10⁻¹⁵ beam benchmark.

**F4 — `Case H` / `Case P` deferred.** The Introduction describes the cases in words because the labels are first defined in §3. Using them requires moving the definition — a §3 dependency.

**F5 — length is at the top of the band.** 800 words is inside the 700–800 target but not comfortably. If a referee asks for more compression, ¶2 and ¶5 are the candidates; ¶3, ¶6 and ¶7 carry the paper's defensible novelty claims and should not be cut.

**F6 — two round-1 bibliographic "corrections" were withdrawn.** The `IJESLazarAgiasofitou2026` title mismatch **does not exist** (the bib already carries the published title verbatim). The "in press" relabelling of the two 2027 references was **wrong**: both are published articles with assigned volume 263, article number and 2027-01 print issue. Details and Crossref records in `Citation_Verification.md` §1 and §4.

**F7 — audit independence.** Written by the agent that made the revision. It is an evidence pack for Gate A, not Gate A.

## G. What the auditor is asked to decide

1. Are the four scientific corrections (C1–C4) themselves correct? Each is a claim I got wrong once; the correction should be checked, not trusted.
2. Is 800 words (+18 %) conceivable as "concise polishing", and has the compression in `Introduction_Changes.md` §1 removed only redundancy?
3. Is the research gap now stated only in terms of what was verified about two specific papers, with no universal negative about the literature?
4. Is the homogeneous model correctly presented as an analytical reference and verification problem, with the absence of a general 2D closed form stated rather than glossed?
5. Is the directional reduced-zone separation kept distinct from a complete band gap, and is the composite correctly framed as a contrast study with no converged width claimed?
6. Is the citation evidence sufficient — specifically, is the partially-supported marking of `IJESChanChen2023` / `IJESFuZhouQi2020` / `IJESEremeyevNaumenko2025` acceptable, or should the sentence be rebuilt?
7. Does F1 (steering magnitudes) need to block approval of an Introduction stage that quotes no steering number?
