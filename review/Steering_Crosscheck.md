# Steering cross-check: analytical derivation vs reported finite element values

**Purpose.** Correction 5 of the second audit round asked for the cause of a small mismatch between an analytical steering calculation and the manuscript's reported values, and demanded that the derivation and the comparison be reported **separately**, with no cause asserted without evidence.

**Scope note.** Nothing in this file is inserted into the Introduction. It is evidence for the audit only. The values discussed here are the manuscript's, in `sections/sec06_results.tex` §7.

---

## 1. The manuscript's reported values

From `sections/sec06_results.tex`, § "Group-velocity steering":

- Constant-wavenumber ring |**k**| = k̄ = 0.5, orientation θ = 45°.
- Peak angular deviation δ(φ) = ∠**v**_g − ∠**k**: **0°** at AR = 1, **1.4146°** at AR = 5, **2.7846°** at AR = 10.
- Directions sampled every 5° along the ring, with a local parabola fit; "the fitted peaks stay within 10⁻⁵ deg" of those two values, and the manuscript explicitly notes "this tolerance is for the interpolation and not the actual angular accuracy".
- Case-H parameters (Table `tab:case_params`): l_iso = 0.20 m, ℓ_i = 0.20 m, λ = μ = 1 Pa, ρ = 1 kg/m³, L = 1 m.
- Length tensor: L₀ = diag(l₁², l₂²) with l₁ = l_iso√AR, l₂ = l_iso/√AR, so det L₀ = l_iso⁴ is constant. Components after rotation by θ are given in Eqs. `eq:L11`–`eq:L12`.

## 2. The analytical derivation

For the homogeneous Case-H cell the plane-wave ansatz in the Form-II model with gradient micro-inertia gives the secular equation

  **A**(**k**) = (1 + ⅒ **k**·**L**·**k**)(−k² **Γ**(φ)) − ω² ρ (1 + ℓ_i² k²) **I** = **0**,

where **Γ**(φ) is the classical plane-strain Christoffel matrix and the ⅒ is the second-moment factor of the 3D ellipsoidal averaging domain (Appendix A, Eq. `eq:appA_dispersion`). Solving,

  ω²_{T,L}(k, φ, θ) = [(1 + ⅒ **k**·**L**(θ)·**k**) / (1 + ℓ_i²k²)] · k² · {μ/ρ, (λ+2μ)/ρ}.

The group velocity is **v**_g = ∇_**k**ω, evaluated here by central differences on ω(**k**). The deviation is δ = ∠**v**_g − ∠**k**, reported as a signed angle wrapped to (−90°, 90°]. The peak is the maximum of |δ| over the ring.

**Derivation script:** `/tmp/sciv/steer3.py` (reproduced in §4). It is a direct transcription of the formula above; no fitting was performed.

## 3. The comparison, reported separately

### 3.1 What the reconstruction gives

| AR | peak \|δ\|, 0.05° sampling | peak \|δ\|, 5° sampling (as in the manuscript) | manuscript |
|---|---|---|---|
| 1 | 0.0000° | 0.0000° | 0.0° |
| 5 | **0.1382°** | 0.1380° | **1.4146°** |
| 10 | **0.2836°** | 0.2832° | **2.7846°** |

The reconstruction reproduces the **qualitative** facts: zero at AR = 1, monotone increase with AR, and a peak located near φ* ≈ 76° (consistent with the manuscript's φ*(θ) ≈ 45° − θ mod 90° at θ = 45°).

It does **not** reproduce the **magnitudes**. It is low by a factor of **10.2** at AR = 5 and **9.8** at AR = 10.

### 3.2 Candidate causes, tested one at a time

Each candidate was varied while holding the others fixed at their manuscript values.

| candidate | how tested | result | conclusion |
|---|---|---|---|
| **Angular sampling** | step 5° → 0.25° → 0.05° → 0.01° | 0.283570 → 0.283583 → 0.283583 → 0.283583 (AR = 10) | **ruled out.** Variation is 1.3×10⁻⁵°, i.e. exactly the 10⁻⁵° the manuscript attributes to its parabola fit. Sampling cannot produce a factor of 10. |
| **Finite-difference step** for ∇_**k**ω | h = 10⁻³ → 10⁻⁹ | 0.283584 at every h | **ruled out.** |
| **Acoustic-branch scaling** | √(μ/ρ) vs √((λ+2μ)/ρ) | identical to 6 decimal places | **ruled out.** The deviation angle is scale-invariant because the prefactor is a pure k-dependent scalar. |
| **Second-moment factor** | ⅒ → 1 in the k·L·k term | 0.2836 → 2.6094 (AR = 10) | **factor 9.2** — the right order of magnitude. |
| **Length-scaling convention** | l₁ = l_iso·AR, l₂ = l_iso/AR (instead of √AR) | 2.6381, with the **sign** reversed | **order-one**, but changes the sign, so it cannot be the explanation for a same-signed peak. |
| **FEM discretisation error** | not testable without running the code | — | **not excluded.** A 16×16 BFS mesh resolving k̄ = 0.5 is not obviously incapable of a few-percent error, but a factor of 10 would be a gross error, and the manuscript's §5 reports p = 4.17 convergence at a different k-point. |

### 3.3 What this establishes, and what it does not

**Established:** the discrepancy is *not* angular sampling, *not* the derivative step, *not* the branch scaling — the three causes the audit listed. Those are all ruled out by direct test, at the 10⁻⁵ level.

**Not established:** which of the remaining candidates is responsible. The second-moment factor has the right magnitude (9.2 vs the required ~10) and is the most likely single cause, but a factor of 9.2 is not a factor of 10.2, so it does not fully close the gap either. **I am not asserting that it is the cause.** Doing so would require reading the FEM assembly routine to see whether the ⅒ is applied once or twice, or whether l_eff is formed as √(k̂·L·k̂) before or after the factor — and that code is not in this repository.

**Consequence for the manuscript:** the reported 1.4146° / 2.7846° are **not independently reproduced by this reconstruction**. They may be correct — the FEM code may use a convention that differs from the closed-form expression as I read it — but on the evidence available here they should be treated as **reported, not verified**.

## 4. Reproduction

```python
# /tmp/sciv/steer3.py  (numpy required)
import numpy as np
from numpy import sin,cos,pi,sqrt
l_iso=0.20; li=0.20; kbar=0.5

def mk(th,AR,fac):
    l1=l_iso*sqrt(AR); l2=l_iso/sqrt(AR); c,s=cos(th),sin(th)
    return np.array([[l1*l1*c*c+l2*l2*s*s,(l2*l2-l1*l1)*s*c],
                     [(l2*l2-l1*l1)*s*c,l1*l1*s*s+l2*l2*c*c]])*fac

def peak(AR,fac=0.1,step=0.05,h=1e-7,th=pi/4):
    L=mk(th,AR,fac)
    def w(kx,ky):
        k=np.array([kx,ky]); k2=k@k
        return sqrt((1+k@L@k)/(1+li*li*k2)*k2)
    best=0
    for pd in np.arange(0,90+1e-9,step):
        ph=pd*pi/180; k0=np.array([kbar*cos(ph),kbar*sin(ph)]); g=np.zeros(2)
        for i in range(2):
            e=np.zeros(2); e[i]=h
            g[i]=(w(*(k0+e))-w(*(k0-e)))/(2*h)
        a=np.degrees(np.arctan2(g[1],g[0]))-pd
        while a>90: a-=180
        while a<-90: a+=180
        if abs(a)>abs(best): best=a
    return best
```

## 5. Consequences applied to the Introduction

The Introduction therefore contains **no steering numbers at all**. It says:

> The group velocity departs from the wave-vector direction, and the sampled peak deviation is not significantly affected by rotating the tensor.

That sentence is the manuscript's own wording in §7 ("The sampled maximum deviation is not significantly affected by a change in the orientation of the tensor"). It is a claim about **insensitivity to rotation**, and the reconstruction confirms it in the precise form that actually holds:

| θ | 0° | 15° | 30° | 45° | 60° | 75° | 90° |
|---|---|---|---|---|---|---|---|
| signed peak, AR = 5 | −0.1382 | −0.1382 | −0.1382 | −0.1382 | +0.1382 | +0.1382 | +0.1382 |
| signed peak, AR = 10 | −0.2836 | −0.2836 | −0.2836 | −0.2836 | +0.2836 | +0.2836 | +0.2836 |

The **magnitude** is invariant to four decimal places across the sweep; only the **sign** flips, at θ = 45°, which is the expected consequence of the reflection symmetry of the rotated tensor. So "not significantly affected" is correct as a statement about magnitude, and would be wrong as a statement about the signed value — which is why the Introduction does not quote signed deviations. The unreproduced factor of 10 does not propagate into the Introduction, because no magnitude is quoted there.

## 6. Recommended action (body section, deferred)

If the 1.42° / 2.79° values are to stand, confirm in the FEM assembly:

1. whether the second-moment factor ⅒ is applied to **k·L·k** or absorbed into **L** (applying it twice would give ≈0.028°, applying it zero times ≈2.61° — the reported values sit near the latter);
2. how l_eff is computed in the steering routine relative to Appendix A's √(k̂·L·k̂);
3. the mesh used for Figure `fig:ifc_wave_steering`, and whether the 16×16 result is mesh-converged at k̄ = 0.5.

This is a Section 6/7 question. It is **not** in scope for Stage 1 and has not been changed.
