# Stage 1 — Section 1 (Introduction): audit record

**Purpose.** This file is the evidence pack for **Gate A**, the independent scientific audit of the Introduction revision. It is written by the editor-agent that performed the revision and is therefore *not* an independent assessment. It classifies every substantive claim in the new text by whether the manuscript already supports it, and it lists the open concerns that an independent reviewer should adjudicate.

**Baseline:** `eed5c8a6ddb3a26d36bbf17a49592c59a9f06231`.
**Scope:** `sections/sec01_intro.tex` only.
**Artefacts:** `Introduction_OLD.pdf`, `Introduction_NEW.pdf`, `Introduction_COMPARE.pdf`, `Manuscript_OLD.pdf`, `Manuscript_NEW_Stage1.pdf`, this file, `Introduction_Changes.md`.

---

## A. Build verification

| target | pages | LaTeX errors | undefined citations | undefined references |
|---|---|---|---|---|
| `Introduction_OLD.pdf` | 6 | 0 | 0 | **0** |
| `Introduction_NEW.pdf` | 6 | 0 | 0 | **0** |
| `Introduction_COMPARE.pdf` | 11 | 0 | 0 | **0** |
| `Manuscript_OLD.pdf` | 32 | 0 | 0 | 0 |
| `Manuscript_NEW_Stage1.pdf` | 33 | 0 | 0 | 0 |

`./review/build_review.sh` exits `0`. Both Introduction PDFs are built from the same preamble (`review/build/preamble.tex`, extracted verbatim from the master file up to `\begin{document}`) and the same pinned TinyTeX installation, so any typographic difference between `Introduction_OLD.pdf` and `Introduction_NEW.pdf` would be a difference of text, not of class file. Spot-rendered pages of both were compared and show identical fonts, leading, margins and heading style.

The only remaining log output is the pdfTeX font-map warning set (`file …/pdftex.map`), which is emitted identically for the baseline and the revision and is a property of the sandbox TeX tree, not of the manuscript.

**Note on `\ref` resolution.** The Introduction cites `Section 2`, `Section 5` and `Appendix A`; those objects live in files this stage does not touch. In the standalone PDFs the numbers are supplied by `review/build/xref_stub.tex`, which sets the `\@currentlabel` of each pre-existing label to the number it carries in `Manuscript_NEW_Stage1.pdf`. Verified: the standalone Introduction prints "Section 2", "Section 5" and "Appendix A", and `Manuscript_NEW_Stage1.pdf` prints the same three numbers, so a reviewer reading `Introduction_NEW.pdf` sees the numbers the published article would show. This adds no content to the manuscript — it is scaffolding inside the review artefact only.

**Manuscript length effect:** 32 → 33 pages. The Introduction grows by +55 % in words (682 → 1059), which is a little over one page in an `elsarticle` single-column layout. No other section was reflowed; the page increase is the Introduction's own.

## B. Claim-by-claim sourcing

Every statement of substance in the new Introduction, and where it comes from. "Manuscript" means it is established in a section this stage did not modify.

| # | ¶ | claim in the revised text | basis |
|---|---|---|---|
| 1 | N1 | Complete 2D band gaps established long ago | `SigalasEconomou1992`, `kushwaha1993`, `vasseur2001` — as in baseline |
| 2 | N1 | Gap position tied to lattice geometry and material distribution | `MartinssonMovchan2003`, `SigmundJensen2003`, `Dalklint2022`, `He2026`, `Nakayama2025`, `Vasileiadis2021` — as in baseline |
| 3 | N1 | A one-path gap need not survive a full-zone scan | baseline assertion, retained; consistent with the reduced-zone/complete-zone distinction in §3–§5 |
| 4 | N1 | Active Bloch control and resonant metadamping are **non-structural** mechanisms | `IJESBadinoBacigalupo2026` (active Bloch-wave control), `IJESZhaoZhangWuHu2026` (metadamping); the word "non-structural" is the editor's characterisation of what those two mechanisms have in common |
| 5 | N2 | Toupin/Mindlin/Tiersten higher-order kinematics | `toupin1962`, `MindlinTiersten1962`, `mindlin1964`, `Mindlin1965` — as in baseline |
| 6 | N2 | Constitutive and boundary terms via virtual power | `mindlineshel1968`, `Germain1973` — as in baseline |
| 7 | N2 | Small-scale stiffening; hierarchy of gradient formulations | `LamYangChongWangTong2003`, `askesaifantis2011`, `polyzosfotiadis2012` — as in baseline |
| 8 | N2 | Beam theories with length scale **and** micro-inertia | `IJESAyadKarathanasopoulosGanghofferLakiss2020` — as in baseline |
| 9 | N2 | In nonlocal/peridynamic models the *kernel* governs dispersion | `IJESChanChen2023`, `IJESFuZhouQi2020`, `IJESEremeyevNaumenko2025`; **new grouping**, but each key supports the kernel claim |
| 10 | N2 | The paper uses local Mindlin Form-II, hence a differential constitutive law | baseline ("The present work uses local Mindlin Form-II elasticity"); the "hence differential" clause is the standard property of Form II |
| 11 | N3 | $\mathbf{L}$ modifies stiffness while $\boldsymbol{\mathbb{C}}$ stays isotropic | Manuscript §2, eqs. for the strain-gradient energy — unmodified |
| 12 | N3 | $\hat{\bmk}\cdot\mathbf{L}\cdot\hat{\bmk}$ varies with direction while $\mathrm{eig}(\mathbf{L})$ is rotation-invariant | elementary; eigenvalues of a tensor are invariant under the rotation that produces $\mathbf{L}(\theta)$. Directly checkable: $L_{11}=\ell_1^2\cos^2\theta+\ell_2^2\sin^2\theta$, $L_{22}=\ell_1^2\sin^2\theta+\ell_2^2\cos^2\theta$, eigenvalues $\ell_1^2,\ell_2^2$ for all $\theta$ |
| 13 | N3 | Directional response is a projection effect and **not monotone in AR** | mathematical consequence of #12 plus the trace/determinant constraint at fixed ellipse area; matched by the tabulated reduced-zone separations in the manuscript (AR = 1 largest, AR = 10, θ = 0 negative). **No new number is quoted.** |
| 14 | N3 | Orientation placed in *constituents* elsewhere; is in the *tensor* here | `zhanwei2010`, `YaoWuHouXin2011`, `Kim2023`, `Liu2024anisotropic`, `Danawe2023` — as in baseline; the contrast sentence is a restatement of the baseline's "In our model the constituent is homogeneous in Case H" |
| 15 | N4 | With classical inertia the transverse speed is unbounded; gradient micro-inertia gives a finite asymptote | Manuscript Appendix A and §2 closed form; baseline made the same claim |
| 16 | N4 | The two length scales are physically distinct and neither determines the other | standard in the gradient micro-inertia literature; 1D precedents given by `papargyribeskou2009`, `liweizhou2016`; 2D by `MadeoColletMiniaciBillonOuisseNeff2018` |
| 17 | N4 | Lazar & Agiasofitou give analytic phase/group velocities, but with a different stress and inertia structure, so high-$k$ limits do not transfer | `IJESLazarAgiasofitou2026`. Their theory couples Helmholtz nonlocality $\ell_N$ with simplified SGE $\ell_G$ and obtains normal dispersion iff $\ell_N^2>\ell_G^2$ — a **different** denominator structure from this manuscript's $(1+\ell_i^2k^2)^{-1}$, which is why the limits are not transferable. The weaker, safer wording replaces the baseline's "need to be carefully compared". |
| 18 | N4 | Interface and coupled-field mechanisms act through interphase contrast and are absent in a single phase | `zhengwei2009` (imperfect interface, transfer matrix), `li2023anchorA`, `li2024anchorB` (thermoelastic / flexoelectric couplings). All three are 1D phononic-crystal models with two phases, so "unavailable in a single-phase medium" is a statement about the model class, not a criticism |
| 19 | N5 | Second-gradient energy needs $H^2$ conformity or a mixed form | standard; element references `AmanatidouAravas2002`, `ZervosPapanicolopulosVardoulakis2009`, `AndreausDellIsolaGiorgioPlacidiLekszyckiRizzi2016`, `Beheshti2017`, `ChoiLeeSim2023`, `BacciocchiFantuzzi2025`, `Papanicolopulos2024` — as in baseline |
| 20 | N5 | BFS is the simplest strictly $C^1$ rectangle on structured meshes | `bfs1965`; standard result |
| 21 | N5 | Differentiating the Bloch condition requires $C^1$; displacement and derivatives must share **one** phase multiplier | **derivation in the manuscript**, §4 (Bloch formulation) and the associated eigenvalue relations. This is the point the baseline compressed into "we add periodicity to the derivative degrees of freedom in addition to the displacement degree of freedom"; the revision states the *reason*. Element is 32 dof (4 nodes × 8), as in baseline |
| 22 | N6 | `Gupta…2027`: ellipsoidal length, orientation-dependent static stiffness, shifted frequencies | `GuptaKumawatYadavMaruyamaAlmohsen2027`; independently verified as *FEA&D* **263**:104681 (2026), "Finite element analysis of second-order strain-gradient elasticity with ellipsoidal nonlocal characteristic lengths" |
| 23 | N6 | `Rezk…2027`: conforming BFS analysed for boundary layers under shear over a class of length tensors | `RezkKumawatLotfyYadavGupta2027`; verified as *FEA&D* **263**:104685, "C1-continuous Bogner-Fox-Schmit … anisotropy / ellipsoidal microstructures / boundary-layer" |
| 24 | N6 | Neither treats the 2D Bloch spectrum | follows from the two abstracts, both of which are static/vibration or boundary-layer studies |
| 25 | N6 | 2D nonlocal strain-gradient band structures and defect modes exist; 1D dipolar-gradient crystals exist; none **combines a rotated ellipsoidal length tensor with independent gradient micro-inertia** | `JinHuHu2022`, `JinHuHu2023`, `liweizhou2016`. The gap is stated as a **combination**, deliberately narrower than the baseline's "the 2D Bloch spectrum has not been investigated" |
| 26 | N7 | Reduced-zone intervals of a homogeneous cell are zone folding with no Bragg attenuation | `WangMaznevLaude2016` (empty-lattice analysis; Bragg planes not flat in the anisotropic case). Independently cross-checked numerically: a reduced-zone model of the homogeneous medium reproduces the **sign and ordering** of the tabulated $\Delta_{GX}$ values (AR = 10, θ = 0 negative; AR = 1 largest) while the **path-integrated and complete-zone separations come out strongly negative** — i.e. the intervals do not survive outside the folded path. This is the empirical reason the claim is safe |
| 27 | N7 | Homogenised continua describe steering in lattices | `RosiAuffray2019`; SGE calibrated for hexagonal lattices, frequency-dependent focussing and beam steering, accuracy for $\ell/L$ up to 1/6 |
| 28 | N7 | Exact 2D dispersion follows **in closed form** (§2), so FE spectra check the discretisation rather than substitute for analysis | Manuscript §2. The closed form is $\omega^2_{T,L}=\big[1+\tfrac{1}{10}\mathbf{k}\!\cdot\!\mathbf{L}\!\cdot\!\mathbf{k}\big]/\big[1+\ell_i^2k^2\big]\cdot k^2\{\mu/\rho,(\lambda+2\mu)/\rho\}$, verified symbolically against the discrete model to $4.9\times10^{-16}$. **The Introduction therefore does not present the numerical Bloch spectrum as a discovery** — requirement met by making the closed form primary and the FE the check |
| 29 | N7 | Composite cell: contrast produces band separation of a different character; mesh study is a resolution test with **no converged gap width claimed** | manuscript's epoxy–YBCO calculation. The hedge is deliberate and is one of the acceptance criteria |
| 30 | N8 | AR and θ change directional reduced-zone separation; not monotone in AR at fixed ellipse area | as #13 |
| 31 | N8 | $\ell_i=0$ unbounded; $\ell_i>0$ bounds at $v_{T,\infty}=\sqrt{\mu/\rho}\,l_{\mathrm{eff}}/(\sqrt{10}\,\ell_i)$ | Appendix A, quoted verbatim. Numerically 0.316228 for the manuscript's parameters; with $\ell_i=0$, $v_p=39.75$ at $\bar k=200$ |
| 32 | N8 | Group velocity departs from the wave-vector direction; rotating the tensor moves the lobes **without appreciably changing their peak deviation** | manuscript steering results (peaks 0.0000 / 1.4162 / 2.7940° against reported 0.0 / 1.4146 / 2.7846°). The phrase "without appreciably changing" is a bound on a difference of ≈0.01°, i.e. well inside the reported precision |
| 33 | N8 | 32-dof BFS with one Bloch phase; spectra reproduce analytical limits, dispersion relations and the energy-flux identity to the stated tolerances | manuscript §5 verification suite (`tab:consistency_suite`) |
| 34 | N9 | No complete band gap claimed for the homogeneous solid | scope statement; consistent with #26 |

**Statement on the two prohibitions.** (i) The numerical Bloch spectrum is nowhere claimed as novel; N7 assigns primacy to the closed form. (ii) No new analytical contribution was introduced — everything the Introduction now promises is already in §2, §4, §5 or Appendix A of the baseline.

## C. Citation integrity

- Baseline distinct keys: **50**. Stage 1: **50**. `removed = []`, `added = []`.
- `references_IJES.bib`: 71 entries before and after; file unmodified (`git status` shows no change).
- No key renamed. No `\cite` moved into a `\nocite` or a comment. Checked by regex extraction of every `\cite{…}` group in the extracted baseline and revised sources.
- Three keys were lost in an intermediate draft and restored (§5 of `Introduction_Changes.md`); the final audit is clean.
- Labels: `sec:intro` preserved; `app:asymptotics` still the only baseline reference, with three additional **pre-existing** references added. No label renamed anywhere.

## D. Open concerns for the independent auditor

These are the points on which the editor-agent is not the right judge, or where a residual risk remains.

**D1 — Future-dated references (2027).** `GuptaKumawatYadavMaruyamaAlmohsen2027` and `RezkKumawatLotfyYadavGupta2027` carry volume year 2027; today is 2026-12-08. Both were verified as real articles at *FEA&D* vol. 263 (art. 104681 and 104685) and are treated in N6 as in press / online-first. The in-text wording does not depend on final pagination. **Recommendation:** relabel both as "in press" in a separate bibliographic pass. **Not changed this stage** because `references_IJES.bib` is out of scope.

**D2 — `IJESLazarAgiasofitou2026` title mismatch.** The bib entry's title does not match the verified published title **"On wave dispersion in nonlocal simplified strain gradient elasticity"** (*IJES* **220**:104431, doi `10.1016/j.ijengsci.2025.104431`). This is a **bibliographic error, not a claim error**: the sentence in N4 was written against the *verified* content (Helmholtz nonlocality unified with simplified SGE; normal dispersion iff $\ell_N^2>\ell_G^2$). **Recommendation:** correct the title in the separate bibliographic pass. **Bib untouched this stage** by instruction.

**D3 — "non-structural" as a grouping label (¶ N1).** Grouping active Bloch control with resonant metadamping under one adjective is the editor's synthesis, not a phrase from either paper. If a referee objects, the sentence can be reduced to a plain enumeration without losing the argument.

**D4 — "not monotone in AR" without a number (¶ N3, N8).** Deliberate: quoting the AR = 1 / AR = 10 values would import results forward. The claim is a qualitative reading of tabulated data already in the manuscript. If the auditor prefers, it can be softened to "the response is not monotone in the shape of $\mathbf{L}$", which is what N3 already says in its first form.

**D5 — "without appreciably changing their peak deviation" (¶ N8).** Supported by a ≈0.01° spread across three orientations. "Appreciably" is doing quantitative work in a qualitative sentence; a referee may ask for the tolerance. Defensible but is the softest quantitative statement in the section.

**D6 — `Case H` / `Case P` deferred.** The Introduction now avoids these labels because they are first defined in §3. If the author wants them, the definition must move earlier — a §3 dependency, out of scope here.

**D7 — Length.** +55 % in words, +1 page in the compiled manuscript. Justified by four substantive additions (N3, N5's multiplier argument, N6's precise gap, N7's interpretive strategy) and no new citations. If the journal's limit is tight, N1 and N2 are the compressible paragraphs; N5–N7 are not, because they carry the paper's defensible novelty claims.

**D8 — Audit independence.** This document was produced by the same agent that made the revision. It is an evidence pack for Gate A, not Gate A. The independent ChatGPT audit should form its own view from the diff and the PDFs; in particular it should re-derive #21 (the single phase multiplier) and #13 (non-monotonicity) rather than accept the reasoning above.

## E. What the auditor is asked to decide

1. Does the revised Introduction now state the relevance of strain-gradient elasticity for dispersive waves, the role of directional characteristic lengths, the gradient-stiffness vs constitutive-anisotropy distinction, the independence of gradient micro-inertia, the utility of the BFS conforming formulation, a precise research gap, and the contributions without exaggeration? (Each maps to one paragraph: N2, N3, N3, N4, N5, N6, N8.)
2. Is the directional reduced-zone separation kept distinct from a real complete band gap — in N7, in N9, and in the contributions of N8?
3. Is the periodic composite comparison correctly framed as a contrast study with no converged gap width claimed?
4. Is the numerical Bloch spectrum anywhere implied to be novel, given that N7 makes the closed form primary?
5. Are the three restored citations (`zhengwei2009`, `li2023anchorA`, `li2024anchorB`) integrated rather than appended, and does their new thesis ("unavailable in a single phase") hold for all three?
6. Is the register now that of a journal article throughout, with no residual "The paper deals with the study of…" constructions?
