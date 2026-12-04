# In-Situ Analysis

**Category:** HPC Pattern  
**Domain:** Scientific Computing Infrastructure

---

## Definition

**Analysis and visualization executed during simulation runtime**, without writing full data to storage. Processes data while still in memory or via in-transit streaming.

---

## Key Benefits

1. **Storage savings:** Avoid writing terabytes/petabytes
2. **Real-time insights:** See results while simulation runs
3. **Adaptive workflows:** Steer based on early results
4. **I/O reduction:** Analyze in-memory, only save analysis products

---

## Implementation Patterns

**Tightly coupled:** Analysis runs on simulation nodes  
**Loosely coupled:** Analysis on dedicated nodes via in-transit streaming  
**Hybrid:** Mix of on-node and off-node processing

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — In-situ triggers + visualization
- [[sources/Xu-2026-DerivedOperators]] — In-situ operator evaluation
- [[sources/Cernuda-2024-Hades]] — Active storage for in-situ
- [[sources/Mehta-2025-CommandControl]] — In-situ workflow control
- [[sources/Recycler-InTransitML]] — In-transit ML training

---

## Related Concepts

- [[In-SituMonitoring]] — Specific use case
- [[In-TransitStreaming]] — Data movement pattern
- [[DerivedQuantities]] — What gets computed in-situ

---

## Infrastructure

**Frameworks:**
- ADIOS2 (streaming)
- ParaView Catalyst (visualization)
- Ascent (ECP in-situ)
- SENSEI (generic interface)

---

**Status:** Fundamental HPC pattern — pervasive across papers
