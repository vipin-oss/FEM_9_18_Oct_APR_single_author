# Section 2 Literature Verification — Stage 2

**File:** `sections/sec02_continuum.tex` (working tree, commit `94a8a76`)
**Bibliography:** `references_IJES.bib` — 71 entries, NOT modified.
**Purpose:** Verify the literature basis for each constitutive claim in Section 2, stating the actual access level for each source. No claim of full-text verification based on titles or abstracts.

---

## 1. Citation keys cited from Section 2

| Key | Authors / title / year / journal | Access level | Equations verified? | Used in Section 2 for |
|---|---|---|---|---|
| `mindlineshel1968` | Mindlin & Eshel, "On first strain-gradient theories in linear elasticity", IJSS 4(1):109-124, 1968 | Abstract only (ScienceDirect paywall) | No | Attribution of Form-II strain-gradient law |
| `GuptaKumawatYadavMaruyamaAlmohsen2027` | Gupta et al., "Finite element analysis of second-order strain-gradient elasticity with ellipsoidal nonlocal characteristic lengths", FEAD 263:104681, 2027 | Abstract only (ScienceDirect, PII S0168874X2600171X) | No | Ellipsoidal length-tensor convention; factor 1/10 context |
| `RezkKumawatLotfyYadavGupta2027` | Rezk et al., "A C¹-continuous BFS finite element framework for Mindlin Form-II strain-gradient elasticity with anisotropic ellipsoidal microstructures", FEAD 263:104685, 2027 | Abstract only (ScienceDirect, PII S0168874X26001757) | No | Ellipsoidal length-tensor convention; factor 1/10 context |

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

## 4. Constitutive normalisation statement (C4)

The manuscript adopts $1/10$ as the constitutive normalisation of the gradient energy used with the ellipsoidal length-tensor convention. References to Gupta et al. 2027 and Rezk et al. 2027 are retained as relevant background to ellipsoidal characteristic-length models, where their abstracts support that attribution.

**The manuscript does NOT assert that these papers use exactly the 1/10 coefficient**, since their primary-source equations were not inspected.

The normalised geometric second moment of a uniformly filled three-dimensional ellipsoid is $l_i^2/5$ along a principal axis. This quantity and the constitutive normalisation $1/10$ are distinct; they are not equated. No complete averaging derivation fixing the constitutive coefficient is reproduced. The numerical coefficient 1/10 is unchanged from the baseline model.

---

## 5. Sources consulted but NOT cited in Section 2

| Key | Access | Notes |
|---|---|---|
| `mindlin1964` | Abstract only | Micromorphic theory; cited in Section 1 |
| `MindlinTiersten1962` | Abstract only | Couple-stress theory; cited in Section 1 |
| `Mindlin1965` | Abstract only | Second gradient of strain; cited in Section 1 |
| `papargyribeskou2009` | Abstract only | Defective DOI noted in Stage 1; retained in bibliography |
| `KhakaloNiiranen2018` | Abstract only | Dynamic higher-gradient boundary terms |

---

## 6. Verification limitation statement

Full-text access to Gupta et al. 2027 and Rezk et al. 2027 was not available (ScienceDirect paywall; abstract pages only). Any claim about the 1/10 coefficient relating to these sources rests on bibliographic metadata and DOI resolution, not on inspected equation content. Section 2 describes 1/10 as "the adopted constitutive normalisation of the gradient energy used with this ellipsoidal length-tensor convention" and explicitly states "no complete averaging derivation fixing this constitutive coefficient is reproduced here."

The coefficient 1/10 is unchanged from the baseline model; all numerical results (S01–S08, all rc=0) are unchanged.

---

## 7. Bibliography decision

`references_IJES.bib` (71 entries) is NOT modified. No keys added, removed, or corrected. The defective `papargyribeskou2009` entry (DOI resolves to unrelated paper) remains as documented in Stage 1 (`review/Citation_Verification.md`).