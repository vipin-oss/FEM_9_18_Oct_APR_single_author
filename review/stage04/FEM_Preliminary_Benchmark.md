# FEM Preliminary Benchmark

## Benchmark File

`computational/scripts/benchmark_folded_spectrum.py`

## Output Files

- `computational/outputs/benchmark_folded_spectrum_output.txt` (human-readable)
- `computational/outputs/benchmark_folded_spectrum_data.json` (machine-readable)

## Execution Command

```bash
python3 computational/scripts/benchmark_folded_spectrum.py
```

## Benchmark Method

BFS FEM eigenvalues compared against the exact folded homogeneous analytical
spectrum from approved Section 2:

    ω_α²(k) = c_α² |q|² [1 + qᵀLq/10] / [1 + ell_i²|q|²]

where q = k + G, G = (2π/L)(m,n), α ∈ {T, L}.

Observed convergence order calculated from actual errors:

    p = log(E_h / E_hnew) / log(h / hnew)

where h = L/N, so h/hnew = N_new/N.

## Test Configurations

| Config | AR | θ | l_iso | ell_i | Description |
|--------|----|---|-------|-------|-------------|
| Isotropic reference | 1 | 0° | 0.2 | 0.2 | Isotropic, full gradient model |
| Anisotropic unrotated | 5 | 0° | 0.2 | 0.2 | Anisotropic, principal axes aligned |
| Anisotropic rotated | 5 | 30° | 0.2 | 0.2 | Anisotropic, rotated tensor |
| Classical elasticity | 1 | 0° | 0 | 0 | l_iso=0 AND ell_i=0 (no gradient terms) |
| Micro-inertia only | 1 | 0° | 0 | 0.2 | l_iso=0, ell_i=0.2 (gradient stiffness only via mass) |

Note: The classical elasticity limit requires BOTH l_iso=0 (no gradient
stiffness) AND ell_i=0 (no gradient mass). The micro-inertia-only limit has
l_iso=0 but ell_i>0, giving a finite accumulation frequency.

## Wave Vectors

Gamma (0,0), X (π/L, 0), M (π/L, π/L), Generic (0.37π/L, 0.21π/L)

## Mesh Sizes

4×4, 8×8, 12×12 BFS elements per cell

## Modes Compared

First 8 frequency-ordered eigenvalues per configuration

## Solver Path

Dense reference path (use_sparse=False). Sparse path available via
use_sparse=True; verified to agree with dense to machine precision.

## Results Summary

### All Configurations Converge

Every configuration shows error reduction under mesh refinement at every wave
vector. Observed convergence orders range from ~1.65 to ~5.9.

### Observed Convergence Orders (from actual errors)

| Config | Gamma orders | X orders | M orders | Generic orders |
|--------|-------------|----------|----------|----------------|
| Isotropic | 4.04, 4.04 | 4.04, 4.03 | 3.88, 3.96 | 3.94, 3.99 |
| Anisotropic unrotated | 4.85, 3.92 | 4.31, 4.22 | 4.03, 4.10 | 4.07, 3.91 |
| Anisotropic rotated | 3.86, 3.94 | 3.92, 3.98 | 1.65, 3.51 | 3.80, 3.86 |
| Classical elasticity | 5.24, 5.67 | 5.30, 5.70 | 5.73, 5.90 | 5.20, 5.65 |
| Micro-inertia only | 5.13, 5.57 | 4.98, 5.49 | 4.90, 5.38 | 5.10, 5.56 |

Orders are [p(N=4→8), p(N=8→12)]. Higher orders for classical elasticity and
micro-inertia-only reflect the smoother problem (no gradient stiffness).

### Maximum Relative Errors at N=12

| Config | Gamma | X | M | Generic |
|--------|-------|---|---|---------|
| Isotropic | ~10⁻⁵ | ~10⁻⁵ | ~10⁻⁴ | ~10⁻⁵ |
| Anisotropic unrotated | ~10⁻⁴ | ~10⁻⁵ | ~10⁻⁵ | ~10⁻⁴ |
| Anisotropic rotated | ~10⁻⁴ | ~10⁻⁵ | ~10⁻³ | ~10⁻³ |
| Classical elasticity | ~10⁻⁶ | ~10⁻⁶ | ~10⁻⁸ | ~10⁻⁶ |
| Micro-inertia only | ~10⁻⁶ | ~10⁻⁶ | ~10⁻⁶ | ~10⁻⁶ |

## Verification of Upper Bound Property

All FEM eigenvalues are upper bounds on the exact analytical eigenvalues,
consistent with the Rayleigh-Ritz principle for conforming finite elements.

## Limitations

- Sparse path available for large meshes; dense path used for benchmark
- Homogeneous benchmark (Case C composite verification in unit tests only)
- Benchmark is preliminary; detailed convergence study belongs to Stage 5
- PDF author-review deliverables blocked: no LaTeX in environment