# Block-Level Reductions

**Category:** Computational Pattern  
**Domain:** Parallel Computing / In-Situ Analysis

---

## Definition

**Pooled statistics computed per data block** (mean, variance, min, max, sum) to enable scalable trigger evaluation. Reduces full fields to summary values without global communication.

---

## Pattern

```
Full field → Per-block reductions → Trigger evaluation
(GB/timestep)   (KB/timestep)        (boolean)
```

**Key benefit:** Triggers operate on compact summaries, not full data.

---

## Example (Vigil)

**Variance trigger:**
1. Each simulation block computes local variance
2. Blocks report summary statistics
3. Trigger evaluates: `variance > threshold`
4. No need to stream full velocity field

**Cost:** Sub-10 μs per timestep (negligible vs. simulation)

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Triggers use block-level reductions
- [[sources/Xu-2026-DerivedOperators]] — Infrastructure for reductions

---

## Related Concepts

- [[PhysicsAwareTriggers]] — Consumer of block-level reductions
- [[DerivedQuantities]] — Reductions are derived quantities
- [[IndependentOperators]] — Reductions are independent operators
- [[In-SituMonitoring]] — Scalable via block reductions

---

## Implementation

**Parallel pattern:**
- MPI_Reduce or local-only (no global sync)
- Computed during output phase (amortized cost)
- Minimal overhead vs. simulation timestep

---

**Status:** Scalability enabler — makes always-on triggers feasible
