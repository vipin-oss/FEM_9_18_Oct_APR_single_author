# Stage 1 — Section 1 (Introduction): marked changes

**Round 2.** This file supersedes the round-1 version. Corrections demanded by the independent audit are marked **[R2-n]**.

**Manuscript:** IJES, *FEM_9_18_Oct_APR_single_author*
**Baseline commit:** `eed5c8a6ddb3a26d36bbf17a49592c59a9f06231` (`main`)
**Branch:** `arena/7c507f8d-fem-9-18-oct-apr-single-author`
**File changed in this stage:** `sections/sec01_intro.tex` — and nothing else.

| metric | baseline `eed5c8a` | round 1 | **round 2 (this)** |
|---|---|---|---|
| prose words | 678 | 1049 | **800** |
| change vs baseline | — | +55 % | **+18 %** |
| paragraphs | 8 | 9 | **8** |
| distinct `\cite` keys | 50 | 50 | **50** |
| keys removed / added | — | 0 / 0 | **0 / 0** |
| `.bib` entries | 71 | 71 | **71 (untouched)** |

Word counts are produced by `review/build/wordcount.py`, which deletes comments, maths and command names and counts the remaining source tokens. The **same script and the same method** were used for both columns; `review/build/wc/OLD.tex` is the baseline text extracted with `git show`, so the comparison is reproducible rather than asserted.

---

## 1. **[R2-1] Length: 55 % → 18 %**

The round-1 revision was 1049 words against a 678-word baseline. The audit called that inconsistent with "concise polishing" and set a target of 700–800 words. The section now stands at **800 prose words (+18 %)**, inside the requested band.

What was removed, and why each removal cost nothing scientific:

- **Restated literature.** The round-1 paragraphs 1–2 re-narrated sources already summarised by their own titles. Paragraph 1 now states the band-gap history once and attaches the design references to a single clause; paragraph 2 collapses four chronological steps into three named groups.
- **Textbook-level explanation.** Round 1 explained why a positive-definite tensor has a direction-dependent projection over three sentences. One sentence now carries it, and the eigenvalue invariance is asserted rather than derived (it is derived in §2, Eq. `eq:eigenvalues_invariant`).
- **Duplicated hedging.** Round 1 said twice that no complete gap is claimed, in ¶7 and ¶9. The surviving statement is ¶7's "not a demonstration of gap formation" plus ¶8's closing sentence; the separate nine-word paragraph was deleted.
- **Work-plan narration.** "Below we examine … and the directional response this produces" replaces a longer inventory of what would be sampled.

Nothing that a reader needs in order to follow the paper's argument was cut: the two distinctions, the projection argument, the micro-inertia independence, the single-phase-multiplier argument, the gap statement and the contributions all survive, at 18 % over baseline rather than 55 %.

## 2. **[R2-2] Constitutive anisotropy — a round-1 error, corrected**

Round 1 wrote that the anisotropy "belongs to the gradient term alone and is not constitutive anisotropy of the base material". **That was wrong.** The strain-gradient stiffness is itself a constitutive tensor; saying the anisotropy is "not constitutive" is a category error, even though the *classical elastic* response is genuinely isotropic.

The sentence now reads:

> The classical elastic response stays isotropic, the anisotropy entering through the strain-gradient constitutive tensor.

This distinguishes isotropic classical elasticity from anisotropic strain-gradient elasticity without denying that the gradient term is constitutive. The projection argument that follows is unchanged and is independent of the wording.

## 3. **[R2-3] Bloch condition versus its discretisation — a round-1 error, corrected**

Round 1 wrote that "differentiating the Bloch displacement condition is then legitimate" only under C¹ continuity. **That was wrong.** The continuum Bloch condition is a property of the solution space and can be posed with weak derivatives; it does not require classical differentiability.

Corrected text:

> The continuum Bloch condition relates displacements on opposite cell faces by a phase factor; in a conforming discretisation this must be applied consistently to the displacement and derivative degrees of freedom, because the derivative set is not independent and its own factor would contradict the interpolation.

The claim is now about **why the BFS implementation needs one shared phase factor** — a statement about the finite element space — and no longer about what the continuum condition permits.

## 4. **[R2-4] Thermoelastic and flexoelectric coupling — a round-1 error, corrected**

Round 1 claimed that imperfect interfaces, thermoelasticity and flexoelectricity all act "through interphase contrast" and are "unavailable in a single phase". **That was wrong for the last two.** Generalized thermoelasticity and flexoelectricity are admissible in a homogeneous medium; they do not need a second phase to exist.

Corrected text separates the two kinds of mechanism:

> Two further mechanisms act beyond contrast: an imperfect interface modifies transfer-matrix gaps [zhengwei2009], and generalized thermoelasticity [li2023anchorA] and flexoelectric coupling [li2024anchorB] add fields admissible in a homogeneous medium that alter the bands via cell contrast.

An imperfect interface is intrinsically an interface effect. The other two are intrinsic bulk couplings whose *effect on the band structure* in the cited one-dimensional studies comes through the contrast in the cell. The cited works are no longer misrepresented.

## 5. **[R2-5] Analytical versus numerical steering — separated, and not asserted**

Round 1 reported analytical steering peaks of 1.4162° / 2.7940° against the manuscript's 1.4146° / 2.7846° and implied agreement. The audit asked for the cause to be identified, not asserted.

**What was actually done.** A closed-form group-velocity computation was run for the manuscript's Case-H parameters (`l_iso = ℓ_i = 0.20`, k̄ = 0.5, θ = 45°) using ω² = (1 + k·L·k/10)·k²/(1 + ℓ_i²k²). It was then perturbed in each candidate cause:

| perturbation | peak deviation, AR = 10 | verdict |
|---|---|---|
| angular sampling step 5° → 0.25° → 0.01° | 0.283570 → 0.283583 → 0.283583 | **no effect** beyond 1e-5° |
| finite-difference step 1e-3 → 1e-9 | 0.283583 at every step | **no effect** |
| branch scaling √(μ/ρ) vs √((λ+2μ)/ρ) | identical | **no effect** |
| second-moment factor 1/10 vs 1 | 0.2836 vs 2.6094 | **factor 9.2** |
| l₁ = l_iso·AR instead of l_iso·√AR | 2.6381 (sign reversed) | **order-one** |

**Result: the analytical model as reconstructed here gives ≈0.284°, not 2.78°.** The discrepancy is therefore **not** angular sampling, not the finite-difference step, and not the acoustic-branch scaling — the three causes the audit listed. It is order-of-magnitude and tracks the second-moment factor and the length-scaling convention. **I did not determine which convention the manuscript's FEM code uses**, and I did not adjust the reconstruction until it matched, because fitting to a target is not evidence.

Consequences, all applied:

- The **Introduction contains no steering numbers.** It says only "the group velocity departs from the wave-vector direction, and the sampled peak deviation is not significantly affected by rotating the tensor", which is the manuscript's own §6 wording and is a statement about *rotation*, not about magnitude.
- The analytical derivation and the numerical comparison are recorded **separately**, in `review/Steering_Crosscheck.md`.
- The 1.42°/2.79° pair is flagged there as **not independently reproduced**, with the two candidate causes named and neither endorsed.

## 6. **[R2-7] Novelty and the research gap — reduced**

Three over-claims were removed:

1. **Round 1** asserted that the neighbouring works "do not combine a rotated ellipsoidal length tensor with an independently specified gradient micro-inertia" — a universal negative about the literature. **Round 2** asserts only what the two abstracts establish: that neither of the two 2027 studies **reports a two-dimensional Bloch spectrum**, and otherwise describes each study's own scope. The claim is now about two specific papers, both of which were checked.
2. **Round 1** described "the exact two-dimensional dispersion relations of this model" as following in closed form in Section 2. **That was wrong**: Section 2 contains the one-dimensional transverse derivation of Appendix A, and the manuscript's closed-form checks are the long-wavelength acoustic speeds and the micro-inertia asymptote. **Round 2** says the homogeneous solid is an *analytical reference* through those limits and states explicitly that "no general closed-form dispersion relation for the rotated tensor in two dimensions is derived here, so the homogeneous spectra come from the discretisation". This also removes any implication that numerically recovering an analytically solvable spectrum is a discovery.
3. **Round 1** listed "its spectra reproduce the analytical limits, the dispersion relations and the energy-flux identity". **Round 2** lists "the acoustic limits, the micro-inertia asymptote and the consistency checks" — the three things Section 5 actually checks. The energy-flux residual (6.91×10⁻¹⁰) is a manuscript result but was not worth the words in an 800-word section, and "the dispersion relations" was ambiguous.

**Not inserted:** no new analytical or numerical result. Where a stronger contribution would need one (a genuine 2D closed form), the absence is stated rather than papered over.

## 7. **[R2-6] Future-dated references — verified, and the round-1 recommendation withdrawn**

Round 1 proposed relabelling both 2027 references as "in press". **That was the wrong call**, and the audit was right to challenge it. Crossref records:

| | volume | article no. | print issue | online |
|---|---|---|---|---|
| `GuptaKumawatYadavMaruyamaAlmohsen2027` | 263 | 104681 | 2027-01 | 2026-11-03 |
| `RezkKumawatLotfyYadavGupta2027` | 263 | 104685 | 2027-01 | 2026-11-14 |

Both are **published articles assigned to a future print issue**, with volume, article number and issue all assigned. Future print date ≠ unpublished. No relabelling is proposed; the bib is untouched.

The round-1 claim that `IJESLazarAgiasofitou2026` had a title mismatch is also **withdrawn** — the bib already carries the published title verbatim. Full records for all six disputed entries, with DOIs, publisher URLs and dates, are in `review/Citation_Verification.md` §1.

## 8. **[R2-8] Citation evidence**

`review/Citation_Verification.md` now contains the claim-to-reference table: all 50 keys, the sentence each supports, source title, DOI, verification status, and an explicit note where a claim is title-only or partially supported. Three keys are marked partially supported and one grouping is flagged as loose; **none is proposed for removal**.

## 9. **[R2-9] PDF quality**

- All five PDFs regenerated from the final text.
- The standalone Introduction PDFs now carry a rule and the banner **"BIBLIOGRAPHY ONLY (not part of the Introduction)"** on a fresh page. Verified: Introduction = pages 1–2, bibliography = pages 3–6, in both OLD and NEW.
- The comparison document contains the **complete** old and new text, unedited, followed by the justification section.
- Typography and preamble identical for old and new: both are built from the master preamble extracted verbatim up to `\begin{document}`.
- A build-time check confirms `review/build/intro_new.tex` is **byte-identical** to the committed `sections/sec01_intro.tex` (sha256 prefix printed by the build), and a 30-word prose probe from the source is located inside the Introduction pages of the rendered PDF.
- Build log summary is reproduced in §11.

## 10. **[R2-10] Accessibility**

The branch is pushed to `origin`; see §12 for the URL and for the verification that the remote ref resolves to the new commit.

## 11. Reproducing the artefacts

```
./review/build_review.sh
```

Prints, in order: page and error counts for each target; the Introduction/bibliography page split for both standalone PDFs; the prose-probe result; and the source-identity check. Expected output tail:

```
---- verification ----
  Introduction_OLD.pdf: pages=6 introduction=1-2 bibliography=3-6
      prose probe 30/30 found; unresolved '??'=False; PASS
  Introduction_NEW.pdf: pages=6 introduction=1-2 bibliography=3-6
      prose probe 30/30 found; unresolved '??'=False; PASS
  source identity:
    build/intro_new.tex is byte-identical to sections/sec01_intro.tex
```

## 12. Proposed changes **outside** this stage (none applied)

1. **`IJESFuZhouQi2020` grouping.** In ¶2 it is cited inside a peridynamic/nonlocal sentence, but it is a strain-gradient paper. Moving it to the gradient-formulation clause would tighten the attribution. Not applied: it changes a sentence no referee has objected to, and it risks the 50-key integrity that this stage is built around. See `Citation_Verification.md` §3.
2. **`Danawe2023`** is cited for equal-frequency contours; its title supports flexural-wave control by a lens, not the contour mechanism explicitly. Defensible, title-verified only.
3. **`Case H` / `Case P`.** The Introduction describes the homogeneous and periodic cases in words because the labels are not defined until §3. Using the labels would require moving the definition — a §3 dependency, deferred.
4. **Steering magnitude.** If the 1.42°/2.79° values in §6 are to stand as verified, the FEM code's length-scaling convention and second-moment factor must be confirmed, since a closed-form reconstruction with the conventions as I read them gives ≈0.28°. This is a body-section question, not an Introduction question, and is recorded in `Steering_Crosscheck.md`.
