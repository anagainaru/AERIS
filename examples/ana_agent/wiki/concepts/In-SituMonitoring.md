# In-Situ Monitoring

**Category:** HPC Pattern  
**Domain:** Scientific Simulation Infrastructure

---

## Definition

Runtime monitoring executing **alongside** simulation processes without requiring data to be written to storage. Analysis and decision-making happen during execution, not post-hoc.

---

## Key Properties

1. **No storage roundtrip:** Data analyzed in memory or in-transit
2. **Real-time response:** Can detect issues during run
3. **Attached via I/O hooks:** Minimal simulation code modification
4. **Scalable:** Monitoring overhead must be negligible vs. simulation cost

---

## Contrast with Post-Processing

| **In-Situ** | **Post-Processing** |
|-------------|---------------------|
| During run | After completion |
| Can intervene | Only retrospective |
| Memory/in-transit data | File system I/O |
| Saves storage | Requires full output |

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — In-situ triggers + agent reasoning
- [[sources/Mehta-2025-CommandControl]] — In-situ workflow steering
- [[sources/Cernuda-2024-Hades]] — Active storage for in-situ analysis
- [[sources/Xu-2026-DerivedOperators]] — In-situ operator evaluation

---

## Related Concepts

- [[In-SituAnalysis]] — Broader category
- [[In-TransitStreaming]] — Data movement pattern
- [[DerivedQuantities]] — Computed in-situ from raw fields
- [[PhysicsAwareTriggers]] — In-situ condition evaluation

---

## Infrastructure

**Common frameworks:**
- ADIOS2 (in-transit streaming)
- ParaView Catalyst (in-situ visualization)
- SENSEI (generic in-situ interface)
- Ascent (ECP in-situ infrastructure)

---

**Status:** Foundational HPC pattern — appears across multiple papers
