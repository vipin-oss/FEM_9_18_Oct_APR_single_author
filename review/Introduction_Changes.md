# Stage 1 — Section 1 (Introduction): marked changes

**Final revision (author-requested expansion).** Round 3 was approved; the author then asked for the Introduction to be expanded to about 2.5 printed pages, excluding the bibliography, in the existing journal format, with the round-3 content preserved. Parts A–E are the round-3 record and remain in force. **Part F** records the expansion: what was added paragraph by paragraph, what was not changed, and where the complete word-level diff is.

**Round 3.** Corrections demanded by the independent audit of round 2 are marked **[R3-n]** and set out in Part A. Round-2 corrections that remain in force are listed in Part B; round-2 items that round 3 supersedes or withdraws are listed in Part C.

**Manuscript:** IJES, *FEM_9_18_Oct_APR_single_author*
**Baseline commit:** `eed5c8a6ddb3a26d36bbf17a49592c59a9f06231` (`main`)
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**File changed in this stage:** `sections/sec01_intro.tex` — and nothing else in the manuscript. (`references_IJES.bib` is untouched; review artefacts are listed in Part D.)

| metric | baseline `eed5c8a` | round 1 | round 2 | round 3 (approved) | **final (this)** |
|---|---|---|---|---|---|
| prose words | 678 | 1048 | 800 | 710 | **1564** |
| change vs baseline | — | +55 % | +18 % | +4.7 % | **+131 %** |
| paragraphs | 7 | 8 | 8 | 8 | **9** |
| distinct `\cite` keys | 50 | 50 | 50 | 50 | **50** |
| keys removed / added | — | 0 / 0 | 0 / 0 | 0 / 0 | **0 / 0** |
| `\cite` instances | 50 | 51 | 51 | 50 | **50** |
| `.bib` entries | 71 | 71 | 71 | 71 (untouched) | **71 (untouched)** |
| compiled length, heading to end of last paragraph (text-area pages, full manuscript) | 1.250 | — | — | 1.291 | **2.505** |

Word counts are produced by `review/tools/wordcount.py`, which strips `%` comments, `$…$`, `\[…\]` and display environments, drops the `\section{…}` heading argument, strips command names but keeps brace-group content, and counts tokens containing a letter or digit. The **same script** produced every column, each from the corresponding revision of the file extracted with `git show`. A raw `wc -w` gives different figures (807 for round 2, because it counts mathematics, command names and the heading); those figures are not used anywhere.

---

## Part A — Round-3 corrections

### [R3-1] Steering cross-check corrected; the round-2 "factor of ten" is withdrawn

The round-2 audit file reported that a closed-form reconstruction gave 0.138° / 0.284° against the manuscript's 1.4146° / 2.7846°, and concluded that the manuscript's values were "reported, not verified". **That conclusion was wrong, and the error was in the reconstruction.** Round 2 substituted the nondimensional ring radius k̄ = 0.5 directly as a dimensional wavenumber. The manuscript's own Eq. `eq:nondim_defs` defines k̄ = kL/π, so the dimensional wavenumber is **k = πk̄/L = π/2**. The gradient term scales as k², so the substitution under-stated it by π² = 9.87 — the whole of the apparent discrepancy.

With k = π/2, the second-moment factor kept at ⅒ and no other parameter changed, the analytical peaks are **1.4162018°** (AR = 5) and **2.7940453°** (AR = 10) against the manuscript's 1.4146° and 2.7846°. The residual differences, 0.0016° and 0.0094°, are **not attributed to any cause**, and no exact agreement is claimed. The secular equation is also corrected to the stiffness-minus-inertia form, so ω² is positive everywhere.

Applied to the Introduction:

> The group velocity **computed from the spectra** departs from the wave-vector direction, with a peak deviation that does not vary significantly with $\theta$.

Round 2: "The group velocity departs from the wave-vector direction, and the sampled peak deviation is not significantly affected by rotating the tensor." The new wording names the quantity the statement is about (the spectra of the finite-element model) and uses the manuscript's own §6 wording for the rotation part, which the cross-check confirms exactly (peak magnitude invariant over θ = 0°…90° to 4×10⁻¹⁴°). No steering number is quoted.

Full working, the six checks and the list of withdrawn round-2 statements: `review/Steering_Crosscheck.md`. Script: `review/steering_crosscheck.py`. Output: `review/steering_crosscheck_output.txt`.

### [R3-2] "An isotropic gradient solid has one length" — replaced

Round 2 opened ¶3 with "An isotropic gradient solid has one length; an oriented microstructure needs a directional one, for which the natural generalisation is a tensor **L** contracting with the wave vector." The audit rejected this: it asserts a general proposition about isotropic gradient solids that the manuscript does not need and does not defend.

> In the reduced strain-gradient model adopted here, the isotropic characteristic length is generalised to a directional length tensor $\mathbf{L}$ contracting with the wave vector.

The claim is now scoped to the model used here. The following sentence was rewritten for the same reason — round 2 concluded "the response is a projection effect, not monotone in the shape of **L**", which asserted a general property of the response:

> The projection $\hat{\bmk}\cdot\mathbf{L}\cdot\hat{\bmk}$ is positive and varies with direction for a non-spherical $\mathbf{L}$, although the eigenvalues of $\mathbf{L}$ are rotation-invariant, so the directional behaviour follows from this projection.

### [R3-3] Non-monotonicity restricted to the sampled separation

Round 2: "the aspect ratio AR = l₁/l₂ and orientation θ change the directional reduced-zone separation of a homogeneous Form-II solid, which is not monotone in AR at fixed ellipse area."

> Within this model the aspect ratio $\mathrm{AR}=l_1/l_2$ and orientation $\theta$ change the directional reduced-zone separation of the homogeneous solid, and **the sampled separation** is non-monotone in $\mathrm{AR}$ at fixed ellipse area.

The non-monotonicity is now a statement about the sampled data, not about the separation as a function.

### [R3-4] The H² statement rewritten; "simplest" and "decisive" removed

Round 2: "The second-derivative energy requires $H^2$-conforming interpolation or a mixed formulation [7 refs]. On structured meshes the bicubic Bogner–Fox–Schmit rectangle [bfs1965] is the simplest strictly $C^1$-continuous option, and that regularity is decisive here, not merely convenient."

> A conforming primal formulation of the second-derivative energy naturally requires $H^2$ regularity, or else a mixed or weakly imposed treatment, and displacement-based, mixed and second-gradient elements exist [7 refs]. We use a $C^1$-conforming bicubic Bogner–Fox–Schmit rectangle on structured meshes [bfs1965].

Three changes: the requirement is attributed to the conforming **primal** formulation rather than stated as a property of the energy; mixed and weakly imposed treatments are named as the alternatives; the superlative "simplest" and the claim that the regularity is "decisive here, not merely convenient" are removed. The single-phase-factor argument that followed in round 2 was moved to ¶8 in shorter form (see [R3-7]).

### [R3-5] Active control and metadamping — claim reduced to what the sources support

Round 2: "Nor is periodicity the only dispersion source: active Bloch-wave control and resonant metadamping need no structural contrast [IJESBadinoBacigalupo2026, IJESZhaoZhangWuHu2026]." Only the two titles were verified; neither establishes the "need no structural contrast" claim.

> Active control and resonant metadamping provide further routes to modifying wave propagation in periodic systems [IJESBadinoBacigalupo2026, IJESZhaoZhangWuHu2026].

The keys are retained; the unsupported part of the sentence is gone.

### [R3-6] Citation grouping corrected

Three attribution changes, none of which adds or removes a key:

1. **`IJESFuZhouQi2020` moved.** Round 2 cited it inside the peridynamic/nonlocal sentence, although it is a strain-gradient paper; round 2 recorded this as a loose grouping and proposed the move without applying it. It is now cited where it belongs: "These reproduce small-scale stiffening [LamYangChongWangTong2003], **have been analysed for isotropic materials [IJESFuZhouQi2020]**, and form a hierarchy of gradient formulations […]". The nonlocal clause now reads "and length scales also enter nonlocal descriptions, where the kernel choice governs dispersion [IJESChanChen2023, IJESEremeyevNaumenko2025]."
2. **`papargyribeskou2009` — mechanism no longer attributed.** Round 2: "One-dimensional gradient-elastic beam and dipolar-gradient studies established this balance [papargyribeskou2009, liweizhou2016]". The title supports "dynamic analysis of gradient elastic flexural beams", not the micro-inertia balance. The sentence now describes the papers' own subjects: "One-dimensional dynamic analyses of gradient elastic beams [papargyribeskou2009] and dipolar-gradient crystals [liweizhou2016], and two-dimensional nonlocal strain-gradient band structures [JinHuHu2022, JinHuHu2023], address related but distinct problems." A separate bibliographic defect in this entry is recorded in `Citation_Verification.md` §1 (proposed correction, not applied).
3. **`Danawe2023` — wording matched to the abstract.** Round 2: "redirect flexural energy via equal-frequency contours". The Crossref abstract supports equal-frequency contours and the steering of flexural waves; the wording is now "shape equal-frequency contours to steer flexural energy".

### [R3-7] Analytical checks distinguished from finite-element verification

Round 2 ¶7 said the homogeneous solid is an analytical reference because "its acoustic speeds and the transverse micro-inertia limit (Appendix A) are what the spectra are checked against in Section 5", and round 2 ¶8 said the element's "spectra reproduce the acoustic limits, the micro-inertia asymptote and the consistency checks to the tolerances of Section 5". The audit asked for the analytical result and the numerical verification to be kept apart.

> The homogeneous solid is therefore an analytical reference, not a demonstration of gap formation, and no complete gap is claimed for it.

> For the transverse branch the micro-inertia and gradient lengths combine into the finite limit $v_{T,\infty}=\sqrt{\mu/\rho}\,l_{\mathrm{eff}}/(\sqrt{10}\,\ell_{\mathrm{i}})$, **obtained analytically in Appendix A**.

> The 32-degree-of-freedom Bogner–Fox–Schmit element applies the continuum Bloch phase factor to the displacement and derivative degrees of freedom alike; a separate factor for the derivatives would violate $C^1$ continuity at the cell boundary. **Its eigenvalues are verified against the long-wavelength acoustic speeds, and the implementation against the consistency tests of Section 5.**

The high-wavenumber limit is now attributed to Appendix A alone. The finite-element claims are limited to what Section 5 actually checks: the eigenvalues against the long-wavelength acoustic speeds, and the implementation against the consistency tests. No analytical result is attributed to the finite-element spectra. The separate, truncated-`\ell_i` claim of round 2 ("ℓ_i = 0 leaves the phase speed unbounded, whereas ℓ_i > 0 bounds it") was removed as a duplicate of ¶4's statement.

### [R3-8] Language

Removed, all from round 2:

| removed | reason |
|---|---|
| "The contributions demonstrated are these." | announces a list that the paragraph does not present as contributions |
| "Conversely, the two-dimensional nonlocal strain-gradient band structures of […] and the one-dimensional dipolar-gradient crystals of […] each treat their own combination." | "Conversely" had no antecedent; "each treat their own combination" is vague. Replaced by the [R3-6] sentence. |
| "and that regularity is decisive here, not merely convenient" | asserted significance without argument (see [R3-4]) |
| "No complete gap is claimed for the homogeneous solid." (¶8) | duplicate of ¶7; ¶7 now carries it |
| "Finally," / "thus" | connective padding |

No claim is stated twice. The section is 710 prose words (baseline 678; round 2 800).

### [R3-9] Review package rebuilt and verified

- All five PDFs are regenerated from the committed sources by `review/build_review.sh`. Baseline and revision are built with the same TeX distribution, class file, fonts, margins and bibliography tool, with a fixed `SOURCE_DATE_EPOCH`, so both carry the same running-footer date and the same PDF timestamps.
- Bibliography processing now uses the real **BibTeX** binary with `elsarticle-num.bst`, so the reference list is numbered and ordered by first citation, as a standard TeX build produces it. **This is a visible difference from the round-2 PDFs**, which were built with a Python `.bbl` formatter that did not order the list by citation (the first three references appeared as [31], [39], [48]). Neither the baseline source nor the revised source is affected; the baseline `Manuscript_OLD.pdf` is still the baseline commit rendered, and it now shows the reference order a standard build gives. The baseline build is still 32 pages. The revised build is 32 pages (round 2: 33, because the round-2 Introduction was 90 words longer).
- Verification is by `review/tools/verify_pdf.py`, which reads each rendered PDF and (i) measures the Introduction/bibliography page split from the banner page, (ii) locates every prose chunk of the corresponding source in the rendered text, with hyphenation-tolerant matching, (iii) confirms that no unresolved `??` is rendered, (iv) confirms that the baseline-only and revision-only passages occur in the expected PDF and in no other, and (v) confirms that every cross-reference used by the source renders with its stub number and that unused ones do not. Result: 32/32, 34/34, 66/66, 32/32 and 34/34 chunks found; overall PASS.
- `review/Introduction_COMPARE.pdf` now also reproduces the cross-check output verbatim as an appendix.
- The build prints the sha256 of the committed source and confirms that the built copy is byte-identical to it.

### [R3-10] Scope

Only `sections/sec01_intro.tex` and review artefacts changed. Sections 2–9, the appendices, `references_IJES.bib`, figures and tables are untouched; `git status` on the manuscript files shows exactly one modified file.

---

## Part B — Round-2 corrections still in force

These round-2 items were not challenged and remain in the text; details are in the round-2 record and in `Introduction_Audit.md` §C.

- **[R2-2]** The anisotropy is constitutive: "The classical elastic response stays isotropic, the anisotropy entering through the strain-gradient constitutive tensor." (Corrects a round-1 category error.)
- **[R2-3]** The Bloch condition is a property of the solution space; the single phase factor is a requirement of the conforming discretisation, now stated in ¶8 as "a separate factor for the derivatives would violate $C^1$ continuity at the cell boundary".
- **[R2-4]** Imperfect interfaces, generalized thermoelasticity and flexoelectric coupling are listed as "further mechanisms that modify band structures", without the round-1 claim that the latter two are unavailable in a single phase.
- **[R2-6]** Both 2027 references are published articles assigned to a future print issue (volume 263, article numbers 104681 and 104685, print 2027-01). No "in press" relabelling. `GuptaKumawatYadavMaruyamaAlmohsen2027` was re-queried against Crossref in round 3 and confirmed.
- **[R2-7]** The research gap is stated only in terms of what was verified about two specific papers ("neither reports a two-dimensional Bloch spectrum"), with no universal negative about the literature; the absence of a general two-dimensional closed form is stated rather than glossed.
- **[R2-8]** Claim-level citation evidence for all 50 keys is in `Citation_Verification.md`, updated for the round-3 text.

## Part C — Round-2 items superseded by round 3

| round-2 item | status in round 3 |
|---|---|
| **[R2-1]** Length 800 words (+18 %) | superseded: the section is now 710 words (+4.7 %) |
| **[R2-5]** Analytical vs numerical steering "not reproduced"; factor-of-ten table | **withdrawn** — see [R3-1] and `Steering_Crosscheck.md` §7 |
| **[R2-9]** PDF quality | superseded by [R3-9]; the page split (Introduction 1–2, bibliography 3–6) is unchanged |
| **[R2-10]** Branch pushed | re-done for the round-3 commit |
| round-2 §12.1 (`IJESFuZhouQi2020` re-attribution proposed, not applied) | **applied** — [R3-6] |
| round-2 §12.2 (`Danawe2023` title-only) | resolved: supported by the published abstract — [R3-6] |
| round-2 §12.3 (`Case H` / `Case P` labels deferred) | still deferred (Part E) |
| round-2 §12.4 (confirm the FEM convention before the 1.42°/2.79° values stand) | **withdrawn** — there is no discrepancy to resolve |

## Part D — Reproducing the artefacts

```
./review/build_review.sh
```

Requires a TeX Live installation with `elsarticle`, plus PyMuPDF for the verification step. On this sandbox the toolchain is a vendored TinyTeX at `$TINYTEX_ROOT` with three local additions (the `elsarticle` class and style, the `txfonts` typewriter fonts that `newtx` needs for `\path` in the bibliography, and a one-line `newtxmath` override for a `\Bbbk` clash); these are documented in `Introduction_Audit.md` §A. No tracked file is modified by the build.

Expected output tail (round 3):

```
---- builds ----
  Introduction_OLD           rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=6
  Introduction_NEW           rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=6
  Introduction_COMPARE       rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=10
  Manuscript_OLD             rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=32
  Manuscript_NEW_Stage1      rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=32

---- PDF verification ----
  Introduction_OLD.pdf: pages=6 introduction=1-2 bibliography=3-6 source chunks: found=32 split=0 missing=0; … PASS
  Introduction_NEW.pdf: pages=6 introduction=1-2 bibliography=3-6 source chunks: found=34 split=0 missing=0; … PASS
  Introduction_COMPARE.pdf: pages=10 source chunks: found=66 split=0 missing=0; … PASS
  Manuscript_OLD.pdf: pages=32 source chunks: found=32 split=0 missing=0; … PASS
  Manuscript_NEW_Stage1.pdf: pages=32 source chunks: found=34 split=0 missing=0; … PASS
  overall: PASS
  source identity:
    build/intro_new.tex is byte-identical to sections/sec01_intro.tex
```

Expected output tail (final revision):

```
---- builds ----
  Introduction_OLD           rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=6
  Introduction_R3_reference  rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=6
  Introduction_NEW           rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=7
  Introduction_COMPARE       rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=12
  Introduction_R3_vs_Final   rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=8
  Manuscript_OLD             rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=32
  Manuscript_NEW_Stage1      rc=0 errors=0 undefined_citations=0 undefined_references=0 pages=34
  ...
  overall: PASS
  word count: 678 (baseline) / 710 (round 3) / 1564 (final); 50 keys and 50 instances in each
  compiled length: 1.250 (baseline) / 1.299 (round 3, standalone) / 2.505 (final, manuscript) text-area pages
```

`Introduction_R3_reference` is the round-3 Introduction rebuilt from `git show 9095a5b:sections/sec01_intro.tex` as a length reference; it is not a deliverable. Two tools were added for the final revision: `review/tools/diff_intro.py` (word-level diff, standard library only) and `review/tools/measure_intro.py` (compiled length, PyMuPDF).

## Part E — Proposed changes **outside** this stage (none applied)

1. **`papargyribeskou2009` is a defective bibliography entry.** The title and the first and last authors are right; the journal, volume, issue, pages, year and DOI are not, and the second author is missing. Crossref gives the record as Papargyri-Beskou, Polyzos & Beskos, *Structural Engineering and Mechanics* **15**(6):705–716, 2003, DOI `10.12989/sem.2003.15.6.705`; the DOI in the bib resolves to an unrelated paper on concrete damage. The key is used by Section 5 and Appendix C for a closed-form micro-beam benchmark, so the entry cannot simply be deleted. A corrected entry is proposed in `Citation_Verification.md` §1. **Not applied**, because the bibliography is outside Stage 1 and the correction changes the reference list.
2. **§6 wavenumber notation.** The sentence "On the constant-wavenumber ring $|\bmk|=\bar{k}=0.5$" equates the dimensional **k** with the nondimensional k̄. A clarifying phrase would remove an ambiguity that produced the round-2 error. Section 6 is outside Stage 1.
3. **`Case H` / `Case P`.** The Introduction describes the homogeneous and periodic cases in words because the labels are not defined until §3.

---

## Part F — Final expansion requested by the author (after round 3)

**Request.** About 2.5 printed pages excluding the bibliography, in the existing journal format, measured from the heading to the end of the last paragraph; the approved round-3 content preserved and expanded meaningfully as a coherent narrative; no change to font size, margins, line spacing or paragraph spacing; no new references and no new scientific results.

**Result.** 1564 prose words (round 3: 710; baseline: 678), 9 paragraphs (8), **2.505 text-area pages** in `review/Manuscript_NEW_Stage1.pdf`: the heading sits 57.9 % down page 1 and the last line ends 8.3 % down page 4. The preamble of every document is copied verbatim from `02_Blinded_Manuscript_IJES.tex` up to `\begin{document}`; no formatting parameter was touched. The manuscript grows from 32 to 34 pages.

**What was added, by paragraph** (final numbering; round-3 paragraph in brackets). None of the added sentences carries a citation.

| ¶ | round 3 | added in the final revision |
|---|---|---|
| 1 | 1 | "Both the gaps and the shape of the dispersion surface follow from the Bloch–Floquet problem on a unit cell." "Within a pass band, energy is transported at the group velocity, which is parallel to the wave vector when the dispersion depends on its magnitude alone and departs from it otherwise." |
| 2 | 2 | Classical elasticity has no internal length (speeds fixed by moduli and density; size dependence not representable). How the generalised theories differ: couple-stress and micromorphic enlarge the kinematics, strain-gradient enlarges the energy, nonlocal replaces the differential law by an integral one. In strain-gradient elasticity the energy depends on the strain gradient, so the stiffness acquires a length scale; the phase speed then depends on wavelength even in a homogeneous solid, the long-wave limit recovering the classical speeds. |
| 3 | 3 | An oriented microstructure has different lengths along and across its orientation. The tensor is formed from the squared semi-axes of an ellipse of fixed area; the product of the two lengths is preserved, so the aspect ratio redistributes the gradient stiffness between the two directions. A wave along a principal direction samples one length, at an angle a mixture. |
| 4 | 4 | The velocity-gradient term makes the inertia depend on how rapidly the acceleration varies in space; physically it is the inertia of the microstructure's own deformation, negligible in long waves. The gradient length multiplies the fourth-order stiffness term and the micro-inertia length the velocity-gradient term; the micro-inertia length is specified independently and need not coincide with either gradient length. |
| 5 | 5 | Mixed formulations relax the continuity requirement. Two integrations by parts give an effective traction and a double traction, which cancel on the paired faces of a periodic cell. C¹ elements keep the displacement as the only unknown and carry first and mixed derivatives as nodal degrees of freedom. The rectangle suits the square cell and serves both displacement components. In a homogeneous cell the stiffness and mass integrands have degree at most six in each coordinate, so a four-point Gauss rule is exact. |
| 6 | 7 | "Bloch analysis of a periodic cell folds the dispersion of the underlying medium into the first Brillouin zone, so a branch of the medium reappears at every reciprocal-lattice translation of the wave vector." "In a periodic composite, by contrast, branch separation is produced by Bragg scattering from the material contrast. A positive separation on one leg of the path is therefore a statement about that leg, and only a positive separation over the whole zone is a complete gap." |
| 7 | — (new) | Energy-flow steering and its physical significance: constant-frequency surfaces are not circles, so the group velocity, normal to them, is not parallel to the wave vector and energy is transported at an angle to the phase fronts; for a time-harmonic wave the cycle-averaged energy flux divided by the mean stored energy is the group velocity (Appendix B); for the homogeneous solid the contour shape is set by the aspect ratio and its orientation by θ; a circular contour gives no deviation, so the effect is absent in the isotropic reference and grows with elongation; rotating the tensor turns the direction of energy flow while the constituent is unchanged. |
| 8 | 6 | "The homogeneous solid is used because it isolates the effect of the length tensor from the effect of material contrast." |
| 9 | 8 | Final sentence stating the three contributions. |

**What was not changed.** No reference, equation, figure, table, numerical result, appendix or other section was added or changed. The 50 citation keys and their 50 instances are the same, and every instance remains inside its round-3 sentence. No steering number and no gap width is quoted. The analytical-result versus finite-element-verification distinction, the composite-mesh limitation and all round-1 to round-3 corrections (Parts A–C) are intact.

**One word of round-3 wording changed.** "These reproduce small-scale stiffening" → "Strain-gradient theories reproduce small-scale stiffening", because the referent of "These" would be ambiguous after the inserted sentences. This is the only deletion in the diff.

**Paragraph order.** The round-3 paragraph on the homogeneous cell and zone folding is now ¶6, before the research-gap paragraph; the new steering paragraph is ¶7; the gap paragraph is ¶8.

**Cross-reference added.** `Appendix~\ref{app:energy_flux}` (Appendix B). The label is defined at `sections/appB_energy_flux.tex` line 2; the full build resolves it (0 undefined references).

**Diff.** `review/Introduction_R3_vs_Final.pdf` (8 pages): paragraph-by-paragraph word-level diff with deletions struck through in red and additions in bold blue, then the round-3 text and the final text unedited. Token counts: 717 unchanged, 856 added, 1 removed.

**Evidence for the added statements.** `Introduction_Audit.md` §H lists every added scientific statement with the section, equation or table of the manuscript that supports it.

---

## Part G — Final revision after the independent audit (supersedes Part F)

**Request.** The independent audit of the 2.5-page expansion (commit `3f8a7a0`) returned "revision required". The author then asked for one integrated Introduction of about 2–2.5 printed pages that applies the audit's corrections C1–C12, keeps all 50 references, adds no reference and no scientific result, and changes no other manuscript file.

**Result.** 1501 prose words by `review/tools/wordcount.py` (expansion 1564; round 3 710; baseline 678), 9 paragraphs, **2.333 text-area pages** in `review/Manuscript_NEW_Stage1.pdf` (2.341 in the standalone `Introduction_NEW.pdf`), measured from the heading to the end of the last paragraph: the heading sits 57.9 % down page 1 and the last line ends 89.1 % down page 3. The manuscript has 33 pages (baseline 32). Font size, margins, line spacing, paragraph spacing and the preamble are unchanged.

**How the text was produced.** It was written as one narrative from the approved round-3 content and the verified additions of the expansion, not by appending sentences to round 3. Each paragraph has one topic: phononic crystals and the Bloch problem (¶1); why classical elasticity has no material length and how the generalised theories differ (¶2); the length tensor (¶3); gradient micro-inertia and the short-wave limit (¶4); the conforming discretisation and the Bloch phase factor (¶5); zone folding, contrast and the meaning of a complete gap (¶6); constant-frequency surfaces, the group velocity and the energy-flux relation (¶7); what the two 2027 papers do and do not report, and the related one-dimensional studies (¶8); what the paper provides and how it is checked (¶9).

**Scope note on C1–C12.** The audit's twelve corrections were supplied in the session that requested this revision and are not stored as a file in this repository. The specification used here is the set of twelve corrections already recorded in `Introduction_Audit.md` §C (C1–C12, marked "still in force"), together with the evidence gathered for this revision (`Citation_Verification.md` §7). Table G.2 is therefore the agent's reconstruction of the mapping and should be checked against the audit text. The session record ties two further items to the audit's own numbering: the energy-flux relation of Appendix B (C8) and the analytical high-wavenumber limit of Appendix A (C10). The final text qualifies the first and keeps the second analytical, with no finite-element verification of the asymptote implied.

### Table G.1 — Statements of the expansion (`3f8a7a0`) removed, restricted or re-attributed

| # | expansion (`3f8a7a0`) | final revision | reason |
|---|---|---|---|
| 1 | "Within a pass band, energy is transported at the group velocity, which is parallel to the wave vector when the dispersion depends on its magnitude alone and departs from it otherwise." | "Within a pass band, energy is transported in the direction of the group velocity, the gradient of the frequency with respect to the wave vector." | The second clause stated a general dichotomy; the definition of $\mathbf{v}_g$ is given instead, and the direction of energy transport is the manuscript's own framing (§6). |
| 2 | "Classical elasticity has no such length: its acoustic speeds are fixed by the moduli and the density, so every wavelength propagates at the same speed, and the size dependence … cannot be represented." | "A homogeneous classical solid has no material length, and its bulk plane waves are nondispersive … Dispersion is not foreign to classical elasticity: it arises from geometry, as in guided waves, and from periodicity, as in the composites above. What is missing is a material description of the size dependence …" | "every wavelength" and "cannot be represented" were unrestricted; they are now limited to bulk plane waves in a homogeneous solid and to a *material* description of size dependence. |
| 3 | "couple-stress and micromorphic theories enlarge the kinematics" (uncited) | "The micromorphic theory introduces a micro-deformation field as an independent kinematic variable; the couple-stress theory keeps the displacement as the only kinematic field and adds a couple stress work-conjugate to the gradient of the rotation, the skew part of the displacement gradient" (cited) | In the Toupin–Mindlin–Tiersten couple-stress theory the rotation is derived from the displacement; the two families differ. The sentence now carries its references. |
| 4 | "length scales also enter nonlocal descriptions, where the kernel choice governs dispersion" (two keys) | two clauses, one per source: a second-order peridynamic model connected to the three Mindlin first-gradient formulations; dispersion curves of bond-based peridynamics for several kernels | `IJESChanChen2023` does not compare kernels; each clause now matches its source's abstract. |
| 5 | "The product of the two lengths is then preserved, so the aspect ratio redistributes the gradient stiffness between the two directions." "A wave travelling along a principal direction therefore samples one of the two lengths, and a wave travelling at an angle to them samples a mixture." | "the aspect ratio sets the two principal lengths, whose product is preserved" | "Redistributes the gradient stiffness" and the "mixture" statement go beyond the projection argument, which establishes direction dependence only. |
| 6 | "Physically, this term is the inertia associated with the deformation of the microstructure itself; it is negligible in long waves and becomes comparable to the translational inertia as the wavelength approaches the micro-inertia length." | "The velocity-gradient term in the kinetic energy makes the inertia depend on how rapidly the acceleration varies in space, so short waves carry a larger effective inertia." | The physical interpretation is not in the manuscript, and the wavelength statement is quantitatively wrong: the two inertias are equal at $k=1/\ell_{\mathrm{i}}$, that is at a wavelength of $2\pi\ell_{\mathrm{i}}$. |
| 7 | "so the gradient stiffness no longer outruns it. The gradient length multiplies the fourth-order stiffness term and the micro-inertia length the velocity-gradient term, so the two act in different parts of the balance." | "The micro-inertia length is specified independently of the gradient lengths, so the short-wave phase speed is set by their ratio rather than by either alone." | Shorter, and the statement supported by Appendix A. |
| 8 | "Integrating the double-stress term by parts twice produces an effective traction and a double traction as natural boundary terms; on the paired faces of a periodic cell the two sides cancel." "In a homogeneous cell the stiffness and mass integrands are polynomials of degree at most six in each coordinate, so a four-point Gauss rule integrates the element matrices exactly." | "the natural boundary terms on opposite faces cancel" (kept, shortened); the quadrature sentence is removed | Both are implementation details that §2 and §4 state; the quadrature sentence is not needed in an Introduction. |
| 9 | "In a periodic composite, by contrast, branch separation is produced by Bragg scattering from the material contrast." | "In a periodic composite the contrast modifies the folded spectrum; gaps there are attributed to Bragg scattering or to local resonance, mechanisms the computations reported here do not separate, so the composite result is reported as band separation under periodic material contrast." | The manuscript does not attribute the Case-C separation to a mechanism, and Bragg gaps generally, but not always, open at the zone boundaries (Wang, Maznev & Laude 2016). |
| 10 | "For a time-harmonic wave the cycle-averaged energy flux divided by the mean stored energy is the group velocity" | "For a time-harmonic wave in a lossless medium, the cell-averaged energy flux divided by the cell-averaged total energy density, the sum of the strain, strain-gradient, kinetic and gradient micro-inertial parts, equals the group velocity of a single propagating branch" | The hypotheses are stated (lossless, cell-averaged, single branch); §5 reports agreement only "in the directions and acoustic branches tested". |
| 11 | "A circular contour gives no deviation, so the effect is absent in the isotropic reference solid and grows as the tensor becomes more elongated." | "For the isotropic reference solid the group velocity stays parallel to the wave vector; at the wavenumber and aspect ratios examined the peak deviation increases with the aspect ratio" | Restricted to the sampled wavenumber and aspect ratios. |
| 12 | "Rotating the tensor therefore turns the direction of energy flow while the constituent material is unchanged: the steering is a property of the oriented microstructure, present without periodic contrast." | "rotating the tensor turns the lobes around the ring without changing the peak deviation significantly" | Descriptive statement of §6; no interpretation added. |
| 13 | "For the transverse branch the micro-inertia and gradient lengths combine into the finite limit $v_{T,\infty}=\sqrt{\mu/\rho}\,l_{\mathrm{eff}}/(\sqrt{10}\,\ell_{\mathrm{i}})$, obtained analytically in Appendix A." | "For the transverse branch of this model, Appendix A shows analytically that the phase speed tends to a finite value when the micro-inertia length is positive and grows without bound when it is zero." | The formula is not quoted in the Introduction ($l_{\mathrm{eff}}$ is defined only in Appendix A); "analytically" is kept, and no finite-element verification of the asymptote is implied. |
| 14 | "a separate factor for the derivatives would violate $C^1$ continuity at the cell boundary" | "In the Bloch reduction the same phase factor multiplies the displacement and the derivative unknowns on paired boundaries" (¶5) | The $C^1$ requirement belongs to the conforming interpolant, not to the Bloch condition. |
| 15 | "two-dimensional nonlocal strain-gradient band structures" (`JinHuHu2022`, `JinHuHu2023`) | `JinHuHu2022` is cited for the two gap mechanisms; "size effects on the mixed and defect modes of a nano-scale phononic-crystal slab have been studied" (`JinHuHu2023`) | The theory attributed to `JinHuHu2023` is not in its title and was not verified. |
| 16 | "higher-gradient beams extend the idea to structural members" (`IJESAyad…2020`) | "In composite beams, micro-inertia has been found to counteract the second-gradient contribution to the eigenfrequencies" | Matches the published abstract. |
| 17 | "has demonstrated orientation-dependent static stiffness and shifted frequencies" (`Gupta…2027`) | "has given an orientation-dependent static and frequency response" | Matches the published abstract. |
| 18 | "a conforming Bogner–Fox–Schmit formulation has been analysed for shear boundary layers" (`Rezk…2027`) | "a conforming Bogner–Fox–Schmit formulation of Form-II elasticity with such a tensor has been analysed for simple shear and boundary layers" | Matches the published abstract (plane strain, simple shear). |

**Kept from the expansion.** Zone folding and the meaning of a leg gap (¶6); the strain-gradient energy, its length scale and the long-wave limit (¶2); the independently specified micro-inertia length (¶4); cancellation of the natural boundary terms on paired faces (¶5); the nodal unknowns of the element and the single interpolation for strain and strain gradient (¶5); constant-frequency surfaces and the group velocity normal to them (¶7); the homogeneous solid as the case that isolates the length tensor from material contrast (¶8); the steering paragraph, restructured around Rosi & Auffray (¶7).

### Table G.2 — How the final revision satisfies C1–C12 as recorded in `Introduction_Audit.md` §C

| # | correction in force | final revision |
|---|---|---|
| C1 | The anisotropy is constitutive (of the strain-gradient stiffness); the classical elastic response is isotropic | ¶3: "The classical elastic response stays isotropic, the anisotropy entering through the strain-gradient constitutive tensor." |
| C2 | The $C^1$ requirement belongs to the conforming interpolant, not to the Bloch condition | ¶5: "In the Bloch reduction the same phase factor multiplies the displacement and the derivative unknowns on paired boundaries"; the "would violate $C^1$ continuity" argument is not used. |
| C3 | Generalized thermoelasticity and flexoelectricity are bulk couplings; no contrast claim | ¶8 lists them as one-dimensional studies, with no statement about phases or contrast. |
| C4 | No general 2D closed-form dispersion relation is derived | ¶6: "No general closed-form dispersion relation for the rotated tensor in two dimensions is derived here, so the homogeneous spectra come from the discretisation." |
| C5 | No universal negative about the literature; the gap is stated through two specific papers | ¶8: "neither reports a two-dimensional Bloch spectrum … These studies address related but distinct problems. The present study examines the combination …" |
| C6 | The energy-flux identity is not named | ¶7 states the relation with its hypotheses and points to Appendix B; no theorem name is used. |
| C7 | Steering: no steering number is quoted in the Introduction | ¶9 quotes no number: "at the wavenumber and aspect ratios examined the peak deviation increases with the aspect ratio". |
| C8 | The isotropic length is generalised to a tensor *in this model* | ¶3: "In the reduced strain-gradient model adopted here, the isotropic characteristic length is generalised to a directional length tensor $\mathbf{L}$ …" |
| C9 | The projection establishes direction dependence only; non-monotonicity is a statement about sampled data | ¶3: "so the directional behaviour follows from this projection"; ¶9: "the sampled separation is non-monotone in $\mathrm{AR}$ at fixed ellipse area". |
| C10 | $H^2$ regularity is required by a conforming primal formulation; no superlative about the element | ¶5: "A conforming primal formulation … naturally requires $H^2$ regularity, or else a mixed or weakly imposed treatment"; "We use a $C^1$-conforming bicubic Bogner–Fox–Schmit rectangle on structured meshes". |
| C11 | Active control and metadamping: no contrast claim | ¶1: "The spectrum of a periodic structure can also be modified by active feedback control or by the damping of local resonators" (abstract-level for both keys). |
| C12 | Appendix A's limit is analytical; §5 checks the eigenvalues against the acoustic speeds and the implementation against the consistency tests | ¶4: "Appendix A shows analytically that …"; ¶9: "The eigenvalues are verified against the long-wavelength acoustic speeds, and the implementation against the consistency tests of Section 5: …" |

### Build and verification

`bash review/build_review.sh` → rc 0, overall PASS. Seven builds, 0 LaTeX errors, 0 undefined citations, 0 undefined references; deliverables 6 / 7 / 12 / 9 / 32 / 33 pages. Word counts 678 / 710 / 1501 by the same counter. Cross-references used by the final text: `sec:continuum`, `sec:verification`, `app:asymptotics`, `app:energy_flux`. `review/Introduction_R3_vs_Final.pdf` is the word-level diff against the approved round 3 (365 tokens unchanged, 1139 added, 353 removed).

---

## Part H — Targeted patch after the reviewer's inspection (commit `1280973` → patched)

**Request.** The independent reviewer inspected the revised Introduction and the Git diff and accepted the structure, the literature coverage, the research motivation, the length of 2.333 pages and the positioning of the contributions. Five targeted corrections were requested, with no other editorial or scientific change, no recovery of the words removed, all 50 citation keys preserved, and no change to the bibliography or to any other section.

**Applied, verbatim.** Five spans of `sections/sec01_intro.tex` were replaced. A word-level diff against `1280973` shows five replacements and no other token changed.

| # | ¶ | before (`1280973`) | after |
|---|---|---|---|
| 1 | 2 | "the phase speed depends on wavelength even in a homogeneous solid" | "the phase speed **can** depend on wavelength even in a homogeneous solid" |
| 2 | 7 | "In an anisotropic medium the surfaces of constant frequency are generally not circles, so the group velocity, which is normal to them, is not parallel to the wave vector: energy is transported at an angle to the phase fronts." | "In an anisotropic medium, equal-frequency contours are generally non-circular, and the group velocity, which is normal to these contours, can deviate from the wave-vector direction. This angular deviation from the phase-front normal characterises energy-flow steering and may vanish along principal or symmetry directions." |
| 3 | 5 | "In the Bloch reduction the same phase factor multiplies the displacement and the derivative unknowns on paired boundaries, and the natural boundary terms on opposite faces cancel." | "In the Bloch reduction, the same phase factor is applied to the displacement and derivative degrees of freedom on paired boundaries." |
| 4 | 9 | "No homogeneous configuration has a complete band gap." | "No complete band gap is found in the investigated homogeneous configurations." |
| 5 | 3 | "… varies with direction for a non-spherical $\mathbf{L}$, although …" | "… varies with direction for a length tensor with unequal principal values, although …" |

**Effect.** 1508 prose words by `review/tools/wordcount.py` (was 1501), **2.374 text-area pages** in `review/Manuscript_NEW_Stage1.pdf` (was 2.333; 2.382 in the standalone `Introduction_NEW.pdf`). The growth is the reflow caused by the two-sentence replacement in ¶7; no words were removed to compensate. Distinct keys 50, `\cite` instances 50, key set unchanged; cross-references unchanged (`sec:continuum`, `sec:verification`, `app:asymptotics`, `app:energy_flux`); `references_IJES.bib` and all other manuscript files untouched.

**Records.** `Introduction_Audit.md` Section J is the evidence for the patched text. `Citation_Verification.md` §7 needs no change: no citation was added, removed or moved, and the findings F5–F13 remain recorded for the later bibliography-verification stage.
