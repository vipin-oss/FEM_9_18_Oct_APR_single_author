# Steering cross-check: analytical derivation vs reported finite element values

**Round 3. This file supersedes the round-2 version, whose central conclusion is withdrawn.** The round-2 report stated that a closed-form reconstruction gave 0.138° / 0.284° against the manuscript's 1.4146° / 2.7846°, a "factor-of-ten discrepancy", and that the manuscript's values were "reported, not verified". **That was wrong, and the error was in the cross-check, not in the manuscript.** Section 3 gives the cause and the arithmetic.

**Purpose.** The second audit round asked for the cause of a mismatch between an analytical steering calculation and the manuscript's reported values, and demanded that derivation and comparison be reported **separately**, with no cause asserted without evidence. That demand stands; only the round-2 finding is withdrawn.

**Scope note.** Nothing in this file is inserted into the Introduction. It is evidence for the audit. The values discussed are the manuscript's, in `sections/sec06_results.tex`, subsection "Group-velocity steering".

**Reproduce.** `python3 review/steering_crosscheck.py` (pure Python standard library, no third-party packages). The captured output is `review/steering_crosscheck_output.txt` and is reproduced as an appendix of `review/Introduction_COMPARE.pdf`. Every number in this file is taken from that output.

---

## 1. What the manuscript reports

From `sections/sec06_results.tex` (subsection `sec:steering`, Figure `fig:ifc_wave_steering`, Table `tab:steering_sweep`):

- "On the constant-wavenumber ring $|\bmk|=\bar{k}=0.5$ anisotropy causes the group velocity to be non-collinear with the wave vector."
- "The peak deviation rises from $0^\circ$ at $\mathrm{AR}=1$ to $1.4146^\circ$ at $\mathrm{AR}=5$ and $2.7846^\circ$ at $\mathrm{AR}=10$" (θ = 45°).
- "Directions are sampled every $5^\circ$ along the wavenumber ring and a local parabola is used to improve the estimated peak. The fitted peaks stay within $10^{-5}\,$deg of $1.4146^\circ$ and $2.7846^\circ$ … This tolerance is for the interpolation and not the actual angular accuracy."
- "The main direction is approximately $\phi^*(\theta)\simeq(45^\circ-\theta)\bmod90^\circ$. At $\mathrm{AR}=10$, its excursions are at most $5^\circ$."
- "The sampled maximum deviation is not significantly affected by a change in the orientation of the tensor."
- Table `tab:steering_sweep` (`tables/tab07_steering_sweep.tex`): δ_max = **1.4146°** (AR = 5) and **2.7846°** (AR = 10) at every sampled θ = 0°, 15°, …, 90°; φ* = 45, 30, 15, 0, 75, 60, 45 (AR = 5) and 40, 35, 20, 5, 70, 55, 50 (AR = 10).
- Case-H parameters (Table `tab:case_params`): l_iso = 0.20 m, ℓ_i = 0.20 m, λ = μ = 1 Pa, ρ = 1 kg/m³, L = 1 m.
- Length tensor: **L**₀ = diag(l₁², l₂²) with l₁ = l_iso√AR, l₂ = l_iso/√AR (`sections/sec02_continuum.tex`, line 19), so det **L**₀ = l_iso⁴ is independent of AR. Rotated components: Eqs. `eq:L11`–`eq:L12` (same file, lines 38–40).

## 2. What the cross-check computes

**Relation used.** Appendix A, Eq. `eq:appA_dispersion`, is the one-dimensional transverse relation

  ω²(k) = (μ/ρ) · k² (1 + ⅒ l_eff² k²) / (1 + ℓ_i² k²),

with l_eff² = k̂·**L**·k̂ (Appendix A, line 14). Since l_eff² k² = **k**·**L**·**k**, the cross-check evaluates the directional form

  ω²(**k**) = (μ/ρ) · k² (1 + ⅒ **k**·**L**(θ)·**k**) / (1 + ℓ_i² k²),          (1)

with the ⅒ kept exactly as in Appendix A. The manuscript does **not** publish a two-dimensional closed-form dispersion relation, and the Introduction now says so. Equation (1) is the natural directional extension of its one-dimensional result and is used here only to cross-check the reported steering angles; it is not offered as a manuscript result.

**Secular equation and sign.** Appendix A, Eq. `eq:appA_char`, reads −μk² − ⅒μ l_eff²k⁴ = −ρω² − ρℓ_i²ω²k². Multiplying by −1 gives the stiffness-minus-inertia form used here,

  μ k² (1 + ⅒ **k**·**L**·**k**) − ρ ω² (1 + ℓ_i² k²) = 0,

so ω² > 0 on every sample (Check 4). The round-2 report wrote the inertia term with the wrong sign; that is corrected.

**Group velocity.** **v**_g = ∇_**k**ω is computed two ways: (a) analytically, from the closed-form gradient of (1) in polar coordinates, and (b) by central differences on ω(**k**) as an independent check (Check 1). The deviation is δ(φ) = ∠**v**_g − ∠**k**, wrapped to (−180°, 180°]. The angular domain is the **full** range φ ∈ [0°, 360°).

## 3. The round-2 error, and its correction

**What round 2 did.** It substituted the nondimensional ring radius k̄ = 0.5 directly as a dimensional wavenumber, k = 0.5.

**What the manuscript defines.** `sections/sec03_bloch.tex`, Eq. `eq:nondim_defs` (line 45):

  k̄ = kL/π,   ω̄ = ω/ω₀,   ω₀ = √(μ/(ρL²)),   l̄_m = l_m/L,   ℓ̄_i = ℓ_i/L.

Therefore, for k̄ = 0.5 and L = 1 m,

  **k = π k̄ / L = π/2 = 1.5707963268 m⁻¹.**

**Why it mattered by a factor of ten.** In (1) the gradient term is ⅒ **k**·**L**·**k**, which scales as k². Using k = 0.5 instead of k = π/2 under-states it by (π/2)²/0.5² = π² = 9.87. The deviation angle is a ratio of gradient to classical terms, so it is under-stated by the same factor: 0.2836° × 9.87 ≈ 2.80°, the manuscript's value. The entire "discrepancy" is this substitution.

| | AR = 1 | AR = 5 | AR = 10 |
|---|---|---|---|
| round-2 cross-check (k = 0.5, wrong) | 0.0000000° | 0.1381641° | 0.2835832° |
| corrected cross-check (k = π/2) | 0.0000000° | **1.4162018°** | **2.7940453°** |
| manuscript (FEM, Table 7 / Fig. 12) | 0° | **1.4146°** | **2.7846°** |

**Consequence.** The manuscript's values are reproduced to 0.11 % (AR = 5) and 0.34 % (AR = 10). No parameter was changed to obtain this: the same l_iso, ℓ_i, AR convention, second-moment factor ⅒ and θ were used as in round 2.

**A notational trap worth one line in the body.** The manuscript writes "the constant-wavenumber ring $|\bmk|=\bar{k}=0.5$", equating the dimensional **k** with the nondimensional k̄. The finite-element values show that the computation used the nondimensional radius 0.5, i.e. dimensional k = π/2. A clarifying phrase in §6 (for example "on the ring $\bar{k}=0.5$ in the units of Eq. `eq:nondim_defs`") would remove the ambiguity that produced the round-2 error. **Not applied:** §6 is outside Stage 1.

## 4. Results of the six checks

### 4.1 Check 1 — analytic vs finite-difference gradient

| AR | φ | \|v_g\| analytic | \|v_g\| finite difference | max \|Δv\| |
|---|---|---|---|---|
| 1 | 45° | 0.8819719680 | 0.8819719679 | 8.94e-11 |
| 5 | 45° | 0.8710656098 | 0.8710656096 | 7.44e-11 |
| 10 | 45° | 0.8696972275 | 0.8696972273 | 1.41e-10 |

Worst \|analytic − finite difference\| over all 18 samples: **2.19e-10**. The closed-form gradient is verified against an independent numerical differentiation.

### 4.2 Check 2 — peak deviation on the ring

| AR | k = k̄ = 0.5 (round-2 error) | k = π/2, 3600 samples | k = π/2, 36000 samples | manuscript | \|corrected − manuscript\| |
|---|---|---|---|---|---|
| 1 | 0.0000000 | 0.0000000 | 0.0000000 | 0.0000 | 0.0000000 |
| 5 | 0.1381641 | 1.4162018 | 1.4162038 | 1.4146 | 0.0016038 |
| 10 | 0.2835832 | 2.7940453 | 2.7940476 | 2.7846 | 0.0094476 |

### 4.3 Check 3 — sampling sensitivity

| samples over 360° | 360 | 720 | 3600 | 36000 |
|---|---|---|---|---|
| peak, AR = 5 | 1.41609686 | 1.41618484 | 1.41620181 | 1.41620381 |
| peak, AR = 10 | 2.79385271 | 2.79400214 | 2.79404530 | 2.79404763 |

The peak is converged to about 2×10⁻⁶° at 36000 samples. Angular sampling is not a source of the residual difference from the manuscript (which is 1.6×10⁻³° and 9.4×10⁻³°).

### 4.4 Check 4 — sign structure

ω² ∈ [2.247971, 2.467401] > 0 on every sample (AR ∈ {1, 5, 10}, θ ∈ {0°, 45°, 90°}, 200 directions each). Minimum stiffness term 2.469836 > 0; minimum inertia term 2.469836 > 0; max \|stiffness − inertia\|/stiffness = 1.80e-16.

### 4.5 Check 5 — rotation invariance of the peak magnitude

| θ | 0° | 15° | 30° | 45° | 60° | 75° | 90° |
|---|---|---|---|---|---|---|---|
| \|peak\|, AR = 5 | 1.4162018 | 1.4162018 | 1.4162018 | 1.4162018 | 1.4162018 | 1.4162018 | 1.4162018 |
| \|peak\|, AR = 10 | 2.7940453 | 2.7940453 | 2.7940453 | 2.7940453 | 2.7940453 | 2.7940453 | 2.7940453 |

Spread over θ: 3.819e-14° (AR = 5) and 2.132e-14° (AR = 10). This is the precise form of the manuscript's "The sampled maximum deviation is not significantly affected by a change in the orientation of the tensor."

**On the sign.** The deviation field is antisymmetric about the mirror axes of the rotated tensor, so +peak and −peak occur in pairs of equal magnitude; which one a search returns depends on tie-breaking. The manuscript reports magnitudes ("The peak deviation rises from 0° … to 1.4146° … and 2.7846°"), and so does this cross-check.

### 4.6 Check 6 — lobe directions against Table 7

| θ | AR = 5: + lobe φ | − lobe φ | Table 7 φ* | distance | AR = 10: + lobe φ | − lobe φ | Table 7 φ* | distance |
|---|---|---|---|---|---|---|---|---|
| 0° | 43.6° | 46.4° | 45° | 1.4° | 42.3° | 47.7° | 40° | 2.3° |
| 15° | 28.6° | 31.4° | 30° | 1.4° | 27.3° | 32.7° | 35° | 2.3° |
| 30° | 13.6° | 16.4° | 15° | 1.4° | 12.3° | 17.7° | 20° | 2.3° |
| 45° | 88.6° | 1.4° | 0° | 1.4° | 87.3° | 2.7° | 5° | 2.3° |
| 60° | 73.6° | 76.4° | 75° | 1.4° | 72.3° | 77.7° | 70° | 2.3° |
| 75° | 58.6° | 61.4° | 60° | 1.4° | 57.3° | 62.7° | 55° | 2.3° |
| 90° | 43.6° | 46.4° | 45° | 1.4° | 42.3° | 47.7° | 50° | 2.3° |

(Directions reduced to the first quadrant; both lobes carry the same magnitude, ±1.4162018° and ±2.7940453°.) Every Table 7 φ* lies 1.4° (AR = 5) or 2.3° (AR = 10) from the nearest analytic lobe. The manuscript samples the ring every 5°, so its directions are resolved to 5°; the analytic directions are consistent with it at that resolution.

## 5. The comparison, reported separately

### 5.1 What the corrected reconstruction gives

| AR | corrected analytical peak (3600 samples) | manuscript (FEM) | difference |
|---|---|---|---|
| 1 | 0.0000000° | 0° | 0 |
| 5 | 1.4162018° | 1.4146° | 0.0016038° (0.11 %) |
| 10 | 2.7940453° | 2.7846° | 0.0094453° (0.34 %) |

At 36000 samples the analytical peaks are 1.4162038° and 2.7940476°, and the differences 0.0016038° and 0.0094476°; the sampling step changes the comparison by 2×10⁻⁶°.

### 5.2 What this establishes

- The manuscript's 1.4146° / 2.7846° are **independently reproduced to within 0.11 % and 0.34 %** by a closed-form calculation that uses only the manuscript's own definitions (Eq. `eq:nondim_defs`, Eqs. `eq:L11`–`eq:L12`, the ⅒ factor and parameters of Appendix A and Table `tab:case_params`). No fitting was performed.
- The qualitative facts are reproduced exactly: zero at AR = 1, increase with AR, peak magnitude independent of θ, and lobe directions φ*(θ) ≈ (45° − θ) mod 90° to within the 5° sampling step.
- The round-2 claim of a factor-of-ten discrepancy is **withdrawn**. Its sole cause was the substitution k = 0.5 for k = π/2.

### 5.3 What this does not establish

- **The residual differences of 0.0016° and 0.0094° are not explained here, and no cause is asserted.** They are small (0.11 % and 0.34 %) but they are not zero, and "exact agreement" is not claimed. Candidate explanations exist (finite-element discretisation error on the 16×16 mesh at this k-point, the parabola fit, the difference between the two-dimensional finite-element spectrum and the one-dimensional Appendix-A relation extended directionally), but none was tested, so none is endorsed.
- The cross-check does **not** verify that the finite-element implementation is correct in general; it verifies that one reported number pair is consistent with the closed-form relation to within a third of a percent.
- The cross-check does not extend to the periodic Case P/C cell, where the homogeneous relation (1) does not apply.

## 6. Consequences for the Introduction

The Introduction quotes **no steering number**. It says:

> The group velocity computed from the spectra departs from the wave-vector direction, with a peak deviation that does not vary significantly with $\theta$.

This is the manuscript's own §6 statement about rotation, restricted to what the spectra show. The cross-check supports the rotation part exactly (Check 5) and the magnitude part to within 0.34 % (Check 2); since no magnitude is quoted in the Introduction, the residual difference does not propagate into this stage.

## 7. Round-2 statements withdrawn

For the avoidance of doubt, the following round-2 statements are void and must not be reused:

1. "The reconstruction is low by a factor of 10.2 at AR = 5 and 9.8 at AR = 10."
2. "The reported 1.4146° / 2.7846° are not independently reproduced … they should be treated as reported, not verified."
3. The candidate-cause table in round-2 §3.2 (angular sampling, finite-difference step, branch scaling, second-moment factor, length-scaling convention). Every entry was computed at the wrong wavenumber, so none of its conclusions carries over. In particular "the second-moment factor has the right order of magnitude and is the most likely single cause" was an artefact of that error.
4. "The peak is located near φ* ≈ 76°."
5. The round-2 §6 recommendation to confirm the ⅒ factor and l_eff convention in the FEM assembly **as the explanation of a factor of ten**. There is no factor of ten to explain. Confirming the implementation remains reasonable practice, but it is not a response to a discrepancy.
6. The signed-peak table in round-2 §5 (−0.1382 … +0.1382 and −0.2836 … +0.2836), for the same reason as 1.

## 8. Files

| file | content |
|---|---|
| `review/steering_crosscheck.py` | the cross-check, pure standard library; constants L_CELL = 1.0, L_ISO = ELL_I = 0.20, K_BAR = 0.5, SECOND_MOMENT = 0.1; six checks |
| `review/steering_crosscheck_output.txt` | captured output of the run quoted above |
| `review/Introduction_COMPARE.pdf`, appendix | the same output, typeset verbatim |
| `sections/sec03_bloch.tex`, Eq. `eq:nondim_defs` | k̄ = kL/π |
| `sections/sec02_continuum.tex`, Eqs. `eq:L11`–`eq:L12`, `eq:eigenvalues_invariant` | rotated tensor components; rotation invariance of the eigenvalues |
| `sections/appA_asymptotics.tex`, Eqs. `eq:appA_char`, `eq:appA_dispersion` | secular equation and one-dimensional relation |
