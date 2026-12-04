# Dependent Operators

**Category:** Computational Pattern  
**Domain:** In-Situ Analysis

---

## Definition

Derived quantity operators that require **temporal history** or accumulated state. Stateful transformations that depend on prior timesteps, not just current data.

---

## Characteristics

- Requires temporal coupling (past timesteps)
- Stateful (maintains running state)
- More complex to implement in-situ
- Restart requires state restoration

---

## Examples

**Time derivatives:**
- ∂u/∂t (velocity acceleration)
- Material derivative: Du/Dt

**Running statistics:**
- Moving average: μₜ = α·xₜ + (1-α)·μₜ₋₁
- Exponential smoothing
- Variance over window

**Accumulations:**
- Integrated dissipation: ∫ε dt
- Trajectory tracking

---

## Papers Using This

- [[sources/Xu-2026-DerivedOperators]] — Defines dependent operator category
- Contrasts with independent operators used in Vigil triggers

---

## Related Concepts

- [[DerivedQuantities]] — Broader category
- [[IndependentOperators]] — Stateless counterpart
- [[DerivedQuantityOperators]] — Computational framework

---

## Implementation Complexity

**Challenges:**
1. **State management:** Must store history
2. **Restart:** Requires checkpointing operator state
3. **Synchronization:** Time-dependent operators couple timesteps

**Vigil avoids these** by using only independent operators for triggers.

---

**Status:** Core classification from Xu-2026-DerivedOperators paper
