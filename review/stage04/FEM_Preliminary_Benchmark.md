# FEM Preliminary Benchmark

## Benchmark File

`computational/scripts/benchmark_folded_spectrum.py`

## Output File

`computational/outputs/benchmark_folded_spectrum_output.txt`

## Execution Command

```bash
python3 computational/scripts/benchmark_folded_spectrum.py
```

## Benchmark Method

BFS FEM eigenvalues compared against the exact folded homogeneous analytical
spectrum from approved Section 2:

    ω_α²(k) = c_α² |q|² [1 + qᵀLq/10] / [1 + ell_i²|q|²]

where q = k + G, G = (2π/L)(m,n), α ∈ {T, L}.

## Test Configurations

| Config | AR | θ | l_iso | ell_i | Description |
|--------|----|---|-------|-------|-------------|
| Isotropic | 1 | 0° | 0.2 | 0.2 | Isotropic reference |
| Anisotropic unrotated | 5 | 0° | 0.2 | 0.2 | Anisotropic, principal axes aligned |
| Anisotropic rotated | 5 | 30° | 0.2 | 0.2 | Anisotropic, rotated tensor |
| Classical limit | 1 | 0° | 0 | 0.2 | No gradient stiffness |
| Zero micro-inertia | 1 | 0° | 0.2 | 0 | No gradient inertia |

## Wave Vectors

Gamma (0,0), X (π/L, 0), M (π/L, π/L), Generic (0.37π/L, 0.21π/L)

## Mesh Sizes

4×4, 8×8, 12×12 BFS elements per cell

## Modes Compared

First 8 frequency-ordered eigenvalues per configuration

## Results Summary

### Isotropic Reference

| Mesh | Gamma max_err | X max_err | M max_err | Generic max_err |
|------|--------------|-----------|-----------|-----------------|
| 4×4  | 5.38e-03 | 2.95e-03 | 2.77e-02 | 6.66e-03 |
| 8×8  | 3.27e-04 | 1.79e-04 | 1.89e-03 | 4.33e-04 |
| 12×12| 6.36e-05 | 3.50e-05 | 3.79e-04 | 8.61e-05 |

Convergence ratio: ~15× per mesh doubling (consistent with ~O(h²) for BFS elements)

### All Configurations Converge

Every configuration shows error reduction under mesh refinement at every wave vector.
Convergence ratios range from ~5× to ~35× per mesh doubling.

### Classical Limit

Best convergence: errors down to ~10⁻⁶ at N=12. This is the smoothest case (no gradient terms).

### Anisotropic Rotated

Largest errors at M and Generic points (off-diagonal L₁₂ terms create more complex mode shapes), but still converges.

## Verification of Upper Bound Property

All FEM eigenvalues are upper bounds on the exact analytical eigenvalues, consistent
with the Rayleigh-Ritz principle for conforming finite elements.

## Limitations

- Dense eigensolver limits practical mesh size (~16×16 = 2048 reduced DOFs is feasible)
- Homogeneous elements only (no composite subcell integration)
- Benchmark is preliminary; detailed convergence study belongs to Stage 5
