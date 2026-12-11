# Section 3 Symmetry Verification — Stage 3

**File:** `sections/sec03_bloch.tex` (working tree, commit `72ebe94`)
**Script:** `review/stage03/scripts/s03_symmetry_verification.py` (rc=0)
**Output:** `review/stage03/outputs/s03_symmetry_verification_output.txt`

--


## 1. Direct and reciprocal lattice vectors

| Quantity | Value | Verified |
|---|---|---|
| a₁ | (L, 0) = (1.0, 0.0) | PASS |
| a₂ | (0, L) = (0.0, 1.0) | PASS |
| b₁ | (2π/L, 0) = (6.283..., 0.0) | PASS |
| b₂ | (0, 2π/L) = (0.0, 6.283...) | PASS |
| a₁·b₁ | 2π = 6.283... | PASS |
| a₁·b₂ | 0 | PASS |
| a₂·b₁ | 0 | PASS |
| a₂·b₂ | 2π = 6.283... | PASS |

Orthogonality aᵢ·bⱼ = 2πδᵢⱼ: **PASS** (max deviation 0.00e+00).

## 2. First Brillouin zone and high-symmetry points

| Point | Coordinates |
|---|---|
| Γ | (0, 0) |
| X | (π/L, 0) = (3.141593, 0) |
| Y | (0, π/L) = (0, 3.141593) |
| M | (π/L, π/L) = (3.141593, 3.141593) |

First Brillouin zone: ℬ = [-π/L, π/L]² = [-3.141593, 3.141593]².

## 3. Point-group symmetry of L(θ) via QᵀLQ = L

| AR | θ | C₄ᵥ | C₂ᵥ axial | C₂ᵥ diagonal | C₂ |
|---|---|---|---|---|---|
| 1 | 0° | ✅ | ✅ | ✅ | ✅ |
| 1 | 45° | ✅ | ✅ | ✅ | ✅ |
| 1 | 30° | ✅ | ✅ | ✅ | ✅ |
| 1 | 90° | ✅ | ✅ | ✅ | ✅ |
| 5 | 0° | ❌ | ✅ | ❌ | ✅ |
| 5 | 45° | ❌ | ❌ | ✅ | ✅ |
| 5 | 30° | ❌ | ❌ | ❌ | ✅ |
| 5 | 90° | ❌ | ✅ | ❌ | ✅ |
| 10 | 0° | ❌ | ✅ | ❌ | ✅ |
| 10 | 45° | ❌ | ❌ | ✅ | ✅ |
| 10 | 30° | ❌ | ❌ | ❌ | ✅ |
| 10 | 90° | ❌ | ✅ | ❌ | ✅ |

**Classification confirmed:**
- AR = 1: C₄ᵥ (all θ equivalent by rotation)
- AR > 1, θ = 0° and 90°: C₂ᵥ with axial reflection symmetries
- AR > 1, θ = 45°: C₂ᵥ with diagonal reflection symmetries
- AR > 1, generic θ: C₂ (180° rotation only)

## 4. k → -k spectral symmetry

| Configuration | max\|ω(-k) - ω(k)\| | Verified |
|---|---|---|
| AR=10, θ=30°, k=(0.3,0.2)π/L | 0.00e+00 | PASS |
| AR=5, θ=60°, k=(0.7,-0.4)π/L | 0.00e+00 | PASS |
| AR=10, θ=45°, k=(1.0,0.0)π/L | 0.00e+00 | PASS |

Time-reversal / reciprocity symmetry confirmed for a real conservative system.

## 5. Case C symmetry

Case C (epoxy-YBCO periodic cell, circular inclusion r₀/L = 0.30, isotropic phases):
- Inclusion geometry is circular → invariant under C₄ᵥ
- Material contrast is isotropic within each phase
- Case C symmetry: C₄ᵥ (orientation-independent)
- Case C does NOT inherit Case H's orientation-dependent symmetry reduction

**Do not generalise Case H symmetry to Case C without verification.**

--


## 6. Correction applied to manuscript

Original text: "For the orientations considered, the symmetry reduces to C₂v at θ=0° and 90°
and to C₂ otherwise."

This is **incorrect** at θ = 45°, where the symmetry is C₂v with diagonal reflection
symmetries, not C₂.

Corrected text: "C₂v with diagonal reflection symmetries for AR>1 at θ=45°, and C₂ at
generic orientations. Complete-gap measures use the full Brillouin zone; the Γ–X–M–Γ path
is a conventional comparison contour, not the irreducible Brillouin zone for lower-symmetry
cases."

--


**STAGE 3 — SYMMETRY VERIFICATION COMPLETE.**