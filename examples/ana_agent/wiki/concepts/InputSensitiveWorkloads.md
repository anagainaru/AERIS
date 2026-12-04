# Input-Sensitive Workloads

**Category:** Performance Characteristic  
**Domain:** HPC Workloads

---

## Definition

**Workloads where runtime varies dramatically based on input data**, not just code and allocation size. Same code on different inputs → vastly different execution times.

---

## Examples

**Scientific codes:**
- **Mesh refinement:** More complex geometry → longer runtime
- **Convergence:** Different initial conditions → varying iteration counts
- **Data-dependent branching:** Control flow affected by input values

**ML training:**
- Dataset size
- Model complexity
- Convergence criteria

---

## Challenge for Runtime Prediction

**Simple features insufficient:**
- Application name: ✅ (easy to extract)
- Allocation size: ✅ (easy to extract)
- Input characteristics: ❌ (hard to characterize)

**Result:** Prediction accuracy varies by workload class.

---

## Papers Using This

- [[sources/Sun-2026-RuntimePrediction]] — Identifies input-sensitivity as prediction challenge

---

## Related Concepts

- [[RuntimePrediction]] — Complicated by input-sensitivity
- [[EASYBackfilling]] — Scheduling with uncertain runtimes
- [[EstimationBias]] — Users struggle to estimate input-sensitive runtimes

---

## Mitigation Strategies

1. **Input profiling:** Extract input characteristics (size, complexity)
2. **Workload classification:** Separate input-sensitive from stable
3. **Conservative bounds:** Use prediction intervals, not point estimates
4. **Online learning:** Update predictions as job runs

---

**Status:** Fundamental challenge for ML-based HPC performance modeling
