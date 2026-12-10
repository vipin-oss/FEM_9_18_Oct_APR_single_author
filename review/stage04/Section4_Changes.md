# Section 4 Changes — All Applied Corrections

All corrections below have been applied to `sections/sec04_fem.tex`. Equation labels
and cross-references are preserved. No equations are renumbered. All existing
citations are retained.

## Change 1: T_SM is Rectangular, Not Diagonal Unitary

**Location:** Section 4, subsection "Bloch reduction and eigenproblem"

**Corrected:** T_SM(k) maps slave DOFs to master DOFs with exactly one nonzero
entry of unit modulus per row. It is rectangular (not square) and not diagonal
unitary in the full sense. The full transformation T(k) is rectangular with
full column rank; it is NOT unitary.

## Change 2: Distinct Symbols for Element Dimensions and Vertex Indices

**Location:** Section 4, subsection "Bogner–Fox–Schmit Bicubic Hermite Element"

**Corrected:** The symbol `a` was used both for element half-width and vertex
index. Vertex index changed from `a` to `v` to avoid confusion with element
dimension `a`. Interpolation equation now uses `sum_{v=1}^4` instead of
`sum_{a=1}^4`.

## Change 3: Consistent Mesh Notation

**Location:** Section 4, subsection "Bogner–Fox–Schmit Bicubic Hermite Element"

**Corrected:** Removed the specific claim "All reported band structures and
design maps use a uniform mesh of n×n = 16×16 BFS elements per unit cell. This
gives h=L/n=0.0625." Replaced with parametric description: "The mesh size is
denoted by N (number of elements per direction); the element size is h=L/N."
DOF counts given as 8(N+1)² full and 8N² reduced (without hardcoded 2312/2048
in the main text; those values are verified computationally).

## Change 4: Engineering Strain Explicitly Defined

**Location:** Section 4, subsection "Element matrices"

**Added:** Explicit definition of engineering strain vector:
ε_eng = [ε₁₁, ε₂₂, γ₁₂]ᵀ with ε₁₁ = ∂u₁/∂x, ε₂₂ = ∂u₂/∂y, γ₁₂ = ∂u₁/∂y + ∂u₂/∂x.

## Change 5: Vector Displacement Interpolation Matrix Defined

**Location:** Section 4, subsection "Element matrices"

**Added:** Definition of N(x) mapping 32 element DOFs to displacement vector
[u₁, u₂]ᵀ at any point x ∈ Ω_e. N(x) is a (2×32) matrix assembled from the
16 BFS shape functions.

## Change 6: Mass Matrix Definiteness

**Location:** Section 4, subsection "Mass and micro-inertia matrices"

**Corrected:** M0 is symmetric and positive definite for ρ > 0. Mg is symmetric
and positive semidefinite. Their sum Me = M0 + ell_i²Mg is strictly positive
definite for any ρ > 0.

## Change 7: Gradient Stiffness Off-Diagonal Terms

**Location:** Section 4, subsection "Element matrices"

**Added:** For rotated anisotropic length tensors, both off-diagonal contributions
L₁₂ and L₂₁ are retained in the double sum. Omitting either term would break
rotational covariance and violate the approved constitutive model.

## Change 8: Phase-Dependent Coefficients Inside Heterogeneous Integrals

**Location:** Section 4, subsections "Element matrices" and "Mass and micro-inertia matrices"

**Added:** For heterogeneous elements, L_tensor(x), C(x), ρ(x), ell_i(x) are
phase-dependent and evaluated inside the integral at each integration point.
Micro-inertia contribution accumulated as ρ(x)·ell_i(x)² per integration point.

## Change 9: Subcell Integration Algorithm Described

**Location:** Section 4, subsection "Element matrices"

**Added:** For elements intersected by the inclusion, subcell integration is
used: the element is divided into n_sub × n_sub subcells, each subcell center
classified as matrix or inclusion material based on whether it lies inside the
inclusion circle, and Gauss–Legendre quadrature applied within each subcell
using corresponding material properties. Element matrix = sum of all subcell
contributions. No O(h) convergence rate claimed without supporting evidence.

## Change 10: Rigid-Body vs Zero Modes Distinguished

**Location:** Section 4, subsection "Element matrices"

**Added:** A single unconstrained homogeneous element has three rigid-body null
modes (two translations and one rotation) for which both strain and strain
gradient vanish. These are distinct from the two translational zero modes of
the periodic cell at the Gamma point under Bloch boundary conditions.

## Change 11: Branch Tracking Deferred

**Location:** Section 4, subsection "Branch tracking"

**Corrected:** Automated MAC-based branch tracking with adaptive step halving
is deferred to Stage 5. MAC framework is described (Eq. mac_def) but not
claimed as implemented in the current solver. Band gaps computed from
frequency-ordered eigenvalues independently of mode labels.

## Equations Preserved

All equation labels and cross-references are preserved. No equations are renumbered.

## Citations

All existing citations are retained. No new references are introduced.