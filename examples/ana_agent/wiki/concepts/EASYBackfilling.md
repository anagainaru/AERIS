# EASY Backfilling

**Category:** Scheduling Algorithm  
**Domain:** HPC Job Scheduling

---

## Definition

**Extensible Argonne Scheduling sYstem (EASY) backfilling algorithm.** Schedules jobs out-of-order to fill idle resources while preserving priority queue head job's reservation.

---

## Algorithm Logic

1. **Priority queue:** Jobs ordered by arrival/priority
2. **Head reservation:** Reserve nodes for queue head job
3. **Backfilling:** Schedule later jobs if they won't delay head
4. **Constraint:** Backfilled jobs must finish before head's reservation

---

## Runtime Prediction Connection

**Without prediction:**
- Use user-provided estimates (often inaccurate)
- Conservative backfilling (risk of delaying head)

**With prediction** ([[sources/Sun-2026-RuntimePrediction]]):
- ML predicts actual runtimes
- More aggressive backfilling (better utilization)
- Fewer violations of head reservation

---

## Papers Using This

- [[sources/Sun-2026-RuntimePrediction]] — ML-enhanced EASY backfilling

---

## Related Concepts

- [[RuntimePrediction]] — Improves backfilling decisions
- [[InputSensitiveWorkloads]] — Complicates prediction
- [[EstimationBias]] — User estimate errors

---

## Impact

**Better utilization:**
- More idle slots filled
- Reduced waste
- Lower average wait time (without hurting priority jobs)

---

**Status:** Standard HPC scheduling algorithm — improved with ML predictions
