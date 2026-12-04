# Independent Operators

**Category:** Computational Pattern  
**Domain:** In-Situ Analysis

---

## Definition

Derived quantity operators that compute from **current timestep data only**, without temporal coupling or history. Stateless transformations: input current field → output derived quantity.

---

## Characteristics

- ✅ No temporal state
- ✅ Idempotent (same input → same output)
- ✅ Parallelizable across timesteps
- ✅ Restart-friendly (no accumulated history to restore)

---

## Examples

**Spatial derivatives:**
- Vorticity: ω = ∇ × v
- Divergence: ∇ · v
- Laplacian: ∇²T

**Statistical (per-timestep):**
- Instantaneous variance: σ² = ⟨(x - μ)²⟩
- Spatial min/max
- Block-level reductions (mean, sum)

**Physics-semantic:**
- Q-criterion (vortex identification)
- Enstrophy
- Strain rate tensor

---

## Papers Using This

- [[sources/Xu-2026-DerivedOperators]] — Defines independent vs. dependent classification
- [[sources/Xu-2026-Vigil]] — Vigil triggers use independent operators (stateless evaluation)

---

## Related Concepts

- [[DerivedQuantities]] — Broader category
- [[DependentOperators]] — Stateful counterpart
- [[DerivedQuantityOperators]] — Computational framework
- [[BlockLevelReductions]] — Scalable independent operator pattern

---

## Vigil Usage

**All Vigil triggers use independent operators:**
- Variance (statistical)
- Conservation ratios (instantaneous budgets)
- Physics constraints (current-state bounds)

This design choice keeps triggers **stateless and restart-friendly**.

---

**Status:** Core classification from Xu-2026-DerivedOperators paper
