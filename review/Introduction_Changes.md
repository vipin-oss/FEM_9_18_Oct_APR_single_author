# Stage 1 — Section 1 (Introduction): marked changes

**Manuscript:** IJES, *FEM_9_18_Oct_APR_single_author*
**Baseline commit:** `eed5c8a6ddb3a26d36bbf17a49592c59a9f06231` (`main`, "Fix three spacing/capitalisation typos in Sec 6")
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author` (branched from the baseline above; `HEAD` was at `eed5c8a` when the revision started)
**File changed in this stage:** `sections/sec01_intro.tex` — **and nothing else**.
**Diff size:** 8 insertions, 9 deletions (`git diff --numstat eed5c8a -- sections/sec01_intro.tex`) — the section was rewritten as whole paragraphs, so the line diff is uninformative; the word- and citation-level accounting below is the meaningful record.

| metric | baseline `eed5c8a` | Stage 1 | change |
|---|---|---|---|
| words in prose (comments stripped) | 682 | 1059 | +377 (**+55 %**) |
| paragraphs | 8 | 9 | +1 |
| distinct `\cite` keys | 50 | 50 | **0 removed, 0 added** |
| numbered objects referenced | 1 (`Appendix A`) | 4 (`Section 2`, `Section 5`, `Appendix A`, `Table 2`) | +3, all pre-existing labels |
| reference list (`.bib`) | 71 entries | 71 entries | **untouched** |

The single permitted edit, `sections/sec01_intro.tex`, is the only tracked modification. `git status` reports `M sections/sec01_intro.tex` plus the new untracked `review/` folder that holds these artefacts.

---

## 1. Why the revision was required

The baseline Introduction was a list of topic sentences. It named the right literature but did not tell the reader (a) why a directional characteristic-length tensor is a different object from constitutive anisotropy, (b) why gradient micro-inertia is an *independent* ingredient rather than a correction, (c) why a $C^1$ conforming element matters for a Bloch problem, or (d) what exactly the paper claims in relation to its nearest neighbours. It also contained two statements that a referee would read as over-claiming — that a reduced-zone separation is a band gap, and that the two-dimensional Bloch spectrum is unexamined — and several constructions in the register of a progress report rather than a journal article ("The main research on periodic composites demonstrated…", "In our model the constituent is homogeneous in Case H.", "We examine…, we sample…, and we compare…").

The revision keeps every cited work, every labelled object and every numerical statement, and adds argument where the baseline had enumeration.

## 2. Paragraph-by-paragraph map

Baseline paragraphs are numbered **O1–O8**; revised paragraphs **N1–N9**.

| new ¶ | from | content | change of substance |
|---|---|---|---|
| **N1** | O1 | Periodic composites, complete gaps, lattice dynamics / topology optimisation, the two motivating distinctions | O1 mixed band-gap history, design literature, a Brillouin-zone caution and active/metadamping work in one block. N1 splits them: the zone caution is promoted to an explicit *second distinction* and the active metamaterial work is separated as a **non-structural** mechanism. The phrase "main research … demonstrated" is gone. |
| **N2** | O2 | Gradient elasticity lineage; Form-II choice; kernels vs gradients | O2 said "nonlocal kernels make a different constitutive choice" and left it at that. N2 states **why the paper's choice follows**: Form-II keeps a *local differential* constitutive law, which is what makes the closed-form Bloch analysis of §2 possible. `IJESEremeyevNaumenko2025` is joined by `IJESChanChen2023`, `IJESFuZhouQi2020` under a single claim — the kernel, not a gradient expansion, governs dispersion. |
| **N3** | *new* | $\mathbf{L}$ as a **projection effect**; not constitutive anisotropy; non-monotone in AR | **Entirely new paragraph, no new citations.** The baseline had no statement distinguishing gradient-stiffness anisotropy from classical constitutive anisotropy, and no statement that the directional response is a projection. The words "not monotone in $\mathrm{AR}$" are a *reading* of the tensor algebra already in §2–§3, not a new result. The constituent-orientation literature (`zhanwei2010`, `YaoWuHouXin2011`, `Kim2023`, `Liu2024anisotropic`, `Danawe2023`) is moved here from O4 because it is the contrast case, and it now closes with the one-sentence comparison that was previously buried ("In our model the constituent is homogeneous in Case H"). |
| **N4** | O3 + O4 tail | Independence of gradient micro-inertia; interfaces and coupled fields | O3 already had the balance argument; N4 sharpens it with an explicit statement that the two lengths are **physically distinct and neither determines the other**, and that with classical inertia the transverse speed is *unbounded*. The interface/thermoelastic/flexoelectric works (`zhengwei2009`, `li2023anchorA`, `li2024anchorB`) are re-motivated: they now share one thesis — such mechanisms act **through interphase contrast and are unavailable in a single phase**, which is exactly the point of Case H. (In an earlier draft of this revision these three keys were dropped; see §5.) |
| **N5** | O5 | $H^2$ conformity; BFS; **the single phase multiplier** | This is the largest substantive gain. O5 listed elements and then said only "we add periodicity to the derivative degrees of freedom in addition to the displacement degree of freedom". N5 explains **why that is a correctness requirement and not a convenience**: differentiating the Bloch condition is legitimate only under $C^1$ continuity, and an independent multiplier on the derivative dofs would violate continuity at the cell boundary. The gap statement against `Gupta…2027` / `Rezk…2027` is moved out to N6. |
| **N6** | O5 tail + O7 | **The precise research gap**, then the contributions | O5 asserted "The two dimensional Bloch spectrum … has not been investigated by either of the works", which over-claims: two-dimensional Bloch spectra *have* been computed, just not with this combination. N6 states the gap as a **combination** and names the nearest neighbours on both sides — ellipsoidal-length FEM (`GuptaKumawatYadavMaruyamaAlmohsen2027`), conforming BFS under shear (`RezkKumawatLotfyYadavGupta2027`), 2D nonlocal strain-gradient band structures (`JinHuHu2022`, `JinHuHu2023`), 1D dipolar-gradient crystals (`liweizhou2016`) — and says exactly what none of them combines. |
| **N7** | O8 | Homogeneous vs complete gap; closed form as verification | O8 was set in `\sloppy` and read as a disclaimer. N7 turns it into the paper's **interpretive strategy**: a homogeneous cell has no contrast, so reduced-zone intervals are zone folding with no Bragg attenuation (citing the empty-lattice analysis, `WangMaznevLaude2016`); the closed-form dispersion of §2 is therefore the primary evidence and the FE spectra are an independent discretisation check; the composite cell is a separate calculation whose mesh study is a **resolution test only**. The `\sloppy` wrapper and its brace group are removed. |
| **N8** | O6 | Demonstrated contributions | O6 narrated the work plan ("We examine…, we sample…, and we compare…"). N8 states **results that already exist elsewhere in the manuscript**: directional reduced-zone separation and its non-monotonicity in AR; the two micro-inertia regimes and $v_{T,\infty}$; steering. No new number appears — $v_{T,\infty}=\sqrt{\mu/\rho}\,l_{\mathrm{eff}}/(\sqrt{10}\,\ell_{\mathrm{i}})$ is quoted verbatim from Appendix A. |
| **N9** | *new* | "No complete band gap is claimed for the homogeneous solid." | A one-sentence scope limit at the point of maximum risk of misreading. |

## 3. Register and style

| baseline | revised |
|---|---|
| "The main research on periodic composites demonstrated the occurrence of band gaps." | "Periodic elastic composites can support frequency ranges in which no wave propagates…" |
| "The dynamic response is not only dependent on the Gradient stiffness." | "Stiffness alone does not fix the short-wave behaviour." |
| "In our model the constituent is homogeneous in Case H. The characteristic-length tensor is rotating." | "Here the constituent is isotropic and it is the characteristic-length tensor that rotates." |
| "We examine …, sample … and compare …" | "The demonstrated contributions are as follows." + declarative claims |
| "They have different inertia and stress laws, therefore, high frequency limits need to be carefully compared." | "…that theory uses a different stress and inertia structure, so high-wavenumber limits are not transferable between the two." |
| `{\sloppy … \par}` guard around the closing paragraph | removed (paragraph re-set to fit without it) |

Sentence-level: "In our model" → "Here"; "need to be carefully compared" → "are not transferable"; "Case H" retained in meaning but the undefined-on-first-use reference is replaced by the descriptive "homogeneous"/"single phase", since `Case H` is not defined until §3.

## 4. What was deliberately **not** done

- **No citation was added.** Not one key from outside the baseline's 50. The revision argues with the existing literature rather than enlarging it.
- **No new result, number, table, figure or equation** was introduced. The three quantitative statements in N4 and N8 ($v_{T,\infty}$; $\ell_{\mathrm{i}}=0$ unbounded; non-monotone directional separation) are all present in the baseline or in the body of the manuscript.
- **No label, key or reference was renamed or removed.** `sec:intro` and the one `\ref{app:asymptotics}` survive; three further pre-existing references (`sec:continuum`, `sec:verification`, `tab:consistency_suite`) are now used because the contributions paragraph points at where the evidence lives.
- **The numerical Bloch spectrum is not presented as novel.** N7 states explicitly that the exact two-dimensional dispersion follows in closed form and that the FE spectra *check* the discretisation. N8's element claim is about the *single phase multiplier* and the agreement with the analytical limits, not about computing a spectrum for the first time.
- **No analytical contribution was inserted.** The closed form used in N7 and N8 already exists in §2/Appendix A of the baseline.
- **No other file was touched** — not the master `.tex`, not the abstract, not `references_IJES.bib`, not `figures/`, not `tables/`, not the title page, not the cover letter, not Section 2.

## 5. Defect found and fixed during this stage

An intermediate draft of the revision reached +83 % length and **silently dropped three citation keys** — `zhengwei2009`, `li2023anchorA`, `li2024anchorB` — while merging the baseline's O3 and O4. The key audit caught it; the three works were restored as the re-motivated interfaces/coupled-fields passage in **N4** rather than being pasted back as a list. Final state: 50 keys in, 50 keys out, set difference empty in both directions. This is recorded here because it is the failure mode the audit exists to catch, and because the restoration changed the argument of N4 for the better.

A second defect of the same audit: `review/Introduction_NEW.pdf` initially compiled to one page because a build-script line truncated the extracted source to zero bytes. Fixed in `review/build_review.sh`; page counts are now re-read from the `.log` on every build.

## 6. Reproducing the artefacts

```
./review/build_review.sh
```

The script extracts `sections/sec01_intro.tex` at baseline `eed5c8a` with `git show`, rebuilds all five PDFs in the same pinned TinyTeX environment (`/tmp/tinytex-full`), and prints per-target page and error counts. The comparison document is assembled from `review/build/cmp_body.tex`; the baseline and revised texts in it are the *extracted* sources, not retyped copies. Section and appendix numbers in the standalone PDFs are supplied by `review/build/xref_stub.tex`, which reproduces the numbering those objects carry in the full manuscript so that no `??` appears in any deliverable.

## 7. Proposed changes **outside** this stage (not applied)

1. **`IJESLazarAgiasofitou2026` — bibliographic correction.** The entry's title does not match the verified published title, **"On wave dispersion in nonlocal simplified strain gradient elasticity"** (*IJES* **220**:104431, doi `10.1016/j.ijengsci.2025.104431`). `references_IJES.bib` is untouched this stage by instruction; the correction is recorded here for a separate bibliographic pass.
2. **Two future-dated references.** `GuptaKumawatYadavMaruyamaAlmohsen2027` and `RezkKumawatLotfyYadavGupta2027` carry 2027 volume years and are cited in N6 as the nearest neighbours. As of 2026-12-08 these are in press / online-first; the in-text wording avoids any statement that depends on the pagination being final, but the bibliography should be relabelled ("in press" / "online") in the same separate pass.
3. **`Case H` / `Case P` naming.** N2 and N3 now describe the homogeneous and periodic cases in words because those labels are not defined until §3. If the author prefers the labels in the Introduction, the definition must move earlier — a Section 3 dependency, deferred.
