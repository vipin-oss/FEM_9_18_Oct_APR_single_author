# Stage 5 Verification Ledger

## Items Carried Forward from Stage 4

### Item 1: Cutoff Bound Qualification (from Stage 3, PART F)

**Description:** The Stage 3 cutoff script labels a maximum estimated from 201 sampled points as an analytical upper bound. This is not a rigorous continuous-domain upper bound.

**Status:** Recorded. Not resolved in Stage 4.

**Stage 5 Action:** Replace with a valid conservative bound or classify existing evidence as numerical cutoff verification. Example approach: on Gamma–X, bound |q|² over the entire interval, use max eigenvalue of length tensor for gradient contribution, construct conservative upper bound on 4th ordered frequency from four retained trial modes. Compare with omitted-mode lower bound.

### Item 2: Full Convergence Study

**Description:** Stage 4 preliminary benchmark used meshes up to 12×12. Stage 5 needs full convergence study including 16×16 mesh (as used in manuscript).

**Status:** Not started.

**Stage 5 Action:** Run convergence study at N=16 for all Case H configurations. Verify errors decrease monotonically.

### Item 3: Composite Case C Implementation

**Description:** Stage 4 verified composite material assignment and interface integration at the element level. Stage 5 needs full composite simulation with subcell integration.

**Status:** Element-level verification only. No subcell integration implemented.

**Stage 5 Action:** Implement subcell integration for elements cut by circular inclusion. Verify integrated inclusion area matches analytical area (πr₀² = π·0.3² = 0.2827). Verify convergence with subcell resolution.

### Item 4: Branch Tracking Implementation

**Description:** Section 4 describes MAC-based branch tracking, but no implementation exists.

**Status:** Not implemented.

**Stage 5 Action:** Implement MAC-based branch tracking if needed for band structure continuity. Otherwise use frequency-ordered eigenvalues for band-gap calculations.

### Item 5: Figure 3 Verification

**Description:** Figure 3 (BFS DOF / Bloch mapping) may need correction.

**Status:** Not reviewed in Stage 4.

**Stage 5 Action:** Review Figure 3 for accuracy. Prepare separate candidate if correction needed. Do not silently overwrite historical figure.

### Item 6: 16×16 Mesh Adequacy

**Description:** Section 4 states "All reported band structures and design maps use a uniform mesh of 16×16 BFS elements per unit cell."

**Status:** Not verified that 16×16 is sufficient.

**Stage 5 Action:** Verify 16×16 mesh gives converged results. Do not claim sufficiency without evidence.

## Items Not to Be Reopened

- Approved Sections 1–3: Locked, no changes
- Approved Section 4: Changes limited to those in Section4_Changes.md
- No Section 5 work in Stage 4

## Dependencies

- numpy 2.4.6 (dense eigensolver)
- Python 3.10+
