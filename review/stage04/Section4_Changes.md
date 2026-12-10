# Section 4 Changes — Minimum Necessary Revisions

## Change 1: Bloch Transformation Description

**Location:** Section 4, subsection "Bloch reduction and eigenproblem"

**Current text:**
"Here T_SM(k) is a diagonal complex phase matrix. Its entries are e^(ik_x L), e^(ik_y L) or e^(i(k_x+k_y)L) for each periodic node pair. The phase multiplier for both degrees of freedom of displacement and derivative are identical."

**Revised text:**
"Here T_SM(k) is the phase subblock of the Bloch transformation: a diagonal matrix with unit-modulus entries e^(ik_x L), e^(ik_y L) or e^(i(k_x+k_y)L) for each periodic node pair. The full transformation T(k) is rectangular with full column rank; it is NOT unitary. Only the phase subblock T_SM is diagonal unitary. The phase multiplier for all eight degrees of freedom (displacement and derivatives) at a slave node is identical."

## Change 2: DOF Count Clarification

**Location:** Section 4, subsection "Bogner–Fox–Schmit Bicubic Hermite Element"

**Current text:**
"All reported band structures and design maps use a uniform mesh of n×n = 16×16 BFS elements per unit cell. This gives h=L/n=0.0625 and 8n²=2048 independent degrees of freedom per cell. Here 8n² is the count after Bloch reduction. The Case-C mesh data instead use the assembled count 8(N+1)² before reduction."

**Revised text:**
"All reported band structures and design maps use a uniform mesh of n×n = 16×16 BFS elements per unit cell. This gives h=L/n=0.0625. The full assembled system has 8(N+1)² = 2312 degrees of freedom; after Bloch reduction there are 8N² = 2048 independent degrees of freedom per cell."

## Change 3: Mass Matrix Definiteness

**Location:** Section 4, subsection "Mass and micro-inertia matrices"

**Current text:**
"Both M0 and Mg are symmetric and positive semi-definite. Their sum Me is strictly positive definite for any ρ > 0."

**Revised text:**
"M0 is symmetric and positive definite for ρ > 0. Mg is symmetric and positive semidefinite. Their sum Me = M0 + ell_i²Mg is strictly positive definite for any ρ > 0."

## Change 4: Gradient Stiffness Off-Diagonal Terms

**Location:** Section 4, subsection "Element matrices"

**Current text:** (No explicit mention of L12/L21)

**Addition:**
"For rotated anisotropic length tensors, both off-diagonal contributions L12 and L21 are retained in the double sum. Omitting either term would break rotational covariance and violate the approved constitutive model."

## Change 5: Quadrature for Cut Elements

**Location:** Section 4, subsection "Element matrices"

**Current text:**
"For elements intersected by the inclusion, we use sub-cell Gauss sampling with an O(h) geometric approximation."

**Revised text:**
"For elements intersected by the inclusion, subcell integration is required. The specific subcell algorithm and its convergence properties are documented in the computational record (review/stage04/); no O(h) convergence rate is claimed without supporting evidence."

## Change 6: Rigid-Body vs Zero Modes Distinction

**Location:** Section 4, subsection "Element matrices"

**Addition:**
"A single unconstrained homogeneous element has three rigid-body null modes (two translations and one rotation) for which both strain and strain gradient vanish. These are distinct from the two translational zero modes of the periodic cell at the Gamma point under Bloch boundary conditions."

## Equations Preserved

All equation labels and cross-references are preserved. No equations are renumbered.

## Citations

All existing citations are retained. No new references are introduced.
