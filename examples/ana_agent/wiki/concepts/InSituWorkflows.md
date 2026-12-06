# In-Situ Workflows

**Category:** Workflow Pattern  
**Domain:** HPC / Scientific Computing

---

## Definition

**Workflows where analysis, visualization, and decision-making happen during simulation runtime**, not as post-processing. Data flows through memory/network, bypassing storage.

---

## Characteristics

1. **Co-located:** Analysis runs on same allocation as simulation
2. **Online:** Results available during run
3. **Adaptive:** Can steer based on intermediate results
4. **Ephemeral:** Data not necessarily saved (stream and discard)

---

## Examples from Papers

**Vigil:** Monitor → detect → reason (in-situ pipeline)  
**Recycler:** Simulation → in-transit ML training  
**Command-Control:** Workflow steering based on in-situ analysis  

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — In-situ monitoring workflow
- [[sources/Mehta-2025-CommandControl]] — In-situ steering workflow
- [[sources/Recycler-InTransitML]] — In-transit training workflow
- [[sources/Xu-2026-DerivedOperators]] — In-situ operator evaluation

---

## Related Concepts

- [[In-SituAnalysis]] — Broader category
- [[In-SituMonitoring]] — Specific use case
- [[In-TransitStreaming]] — Data movement
- [[CommandAndControl]] — Steering based on in-situ results

---

## Advantages

1. **Storage savings:** Don't write full datasets
2. **Latency reduction:** No wait for I/O
3. **Adaptivity:** Respond to conditions during run
4. **Resource efficiency:** Shared allocation

---

**Status:** Foundational HPC pattern — pervasive across papers
