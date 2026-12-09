# Section 2 Literature Verification — Stage 2

**File:** `sections/sec02_continuum.tex` (working tree, commit `6e8b13a`)
**Bibliography:** `references_IJES.bib` — 71 entries, NOT modified.
**Purpose:** Verify the literature basis for each constitutive claim in Section 2, stating the actual access level for each source. No claim of full-text verification based on titles or abstracts.

---

## 1. Citation keys cited from Section 2

| Key | Authors / title / year / journal | Access level | Equations verified? | Used in Section 2 for |
|---|---|---|---|---|
| `mindlineshel1968` | Mindlin & Eshel, "On first strain-gradient theories in linear elasticity", IJSS 4(1):109-124, 1968 | Abstract only (ScienceDirect paywall) | No | Attribution of Form-II strain-gradient law |
| `GuptaKumawatYadavMaruyamaAlmohsen2027` | Gupta et al., "Finite element analysis of second-order strain-gradient elasticity with ellipsoidal nonlocal characteristic lengths", FEAD 263:104681, 2027 | Abstract only (ScienceDirect, PII S0168874X2600171X) | No | Ellipsoidal length-tensor convention; factor 1/10 consistency |
| `RezkKumawatLotfyYadavGupta2027` | Rezk et al., "A C¹-continuous BFS finite element framework for Mindlin Form-II strain-gradient elasticity with anisotropic ellipsoidal microstructures", FEAD 263:104685, 2027 | Abstract only (ScienceDirect, PII S0168874X26001757) | No | Ellipsoidal length-tensor convention; factor 1/10 consistency |

---

## 2. Access level definitions

- **Full text:** Complete article retrieved and equations inspected.
- **Abstract only:** ScienceDirect abstract page retrieved; title, authors, journal, DOI confirmed; equation content NOT inspected.
- **Metadata only:** Bibliographic record confirmed via Crossref/DOI; abstract not reliably accessible.

All three Section 2 citations are at "abstract only" access level. No equation content from these sources has been independently inspected.

---

## 3. Claim-by-claim verification status

| Claim in Section 2 | Source | Access | Verification status |
|---|---|---|---|
| Mindlin Form-II strain-gradient law adds strain-gradient energy | mindlineshel1968 | Abstract only | Not equation-verified; attribution accepted on bibliographic basis |
| Ellipsoidal length-tensor convention with squared semi-axes | Gupta 2027, Rezk 2027 | Abstract only | Not equation-verified; convention adopted as model definition |
| Factor 1/10 consistent with ellipsoidal length-tensor literature | Gupta 2027, Rezk 2027 | Abstract only | NOT verified from primary-source equations; described as adopted normalisation with limitation stated |
| $C^1$-conforming BFS for Mindlin Form-II | Rezk 2027 | Abstract only | Not equation-verified; implementation described in Section 4 |
| Dynamic natural terms include $\dot{p}$ terms | Khakalo & Niiranen 2018 | Not cited in Section 2 | N/A |

---

## 4. Sources consulted but NOT cited in Section 2

| Key | Access | Notes |
|---|---|---|
| `mindlin1964` | Abstract only | Micromorphic theory; cited in Section 1 |
| `MindlinTiersten1962` | Abstract only | Couple-stress theory; cited in Section 1 |
| `Mindlin1965` | Abstract only | Second gradient of strain; cited in Section 1 |
| `papargyribeskou2009` | Abstract only | Defective DOI noted in Stage 1; retained in bibliography |
| `KhakaloNiiranen2018` | Abstract only | Dynamic higher-gradient boundary terms |

---

## 5. Verification limitation statement

The factor 1/10 constitutive normalisation CANNOT be traced to inspected primary-source equations. Full-text access to Gupta et al. 2027 and Rezk et al. 2027 was not available (ScienceDirect paywall; abstract pages only). The claim that these sources use the same convention rests on bibliographic metadata and DOI resolution, not on inspected equation content.

**Scientifically defensible wording adopted:** Section 2 describes 1/10 as "the adopted constitutive normalisation of the gradient energy used with this ellipsoidal length-tensor convention" and explicitly states "no complete averaging derivation fixing this constitutive coefficient is reproduced here; it is retained as the adopted normalisation of the earlier model." No claim of primary-source verification is made for the 1/10 value.

The coefficient 1/10 is unchanged from the baseline model; all numerical results (S01–S08, all rc=0) are unchanged.

---

## 6. Bibliography decision

`references_IJES.bib` (71 entries) is NOT modified. No keys added, removed, or corrected. The defective `papargyribeskou2009` entry (DOI resolves to unrelated paper) remains as documented in Stage 1 (`review/Citation_Verification.md`).
