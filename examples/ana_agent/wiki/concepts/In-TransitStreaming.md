# In-Transit Streaming

**Category:** Data Movement Pattern  
**Domain:** HPC I/O / In-Situ Infrastructure

---

## Definition

**Streaming data from simulation processes to analysis/visualization nodes** via publish-subscribe messaging, bypassing file system. Data flows through memory, not storage.

---

## Architecture

```
Simulation processes → Network fabric → Analysis/Vis processes
      (publishers)                        (subscribers)
```

**Key property:** Data never touches file system.

---

## ADIOS2 SST (Sustainable Staging Transport)

**Primary implementation** in papers:
- Publish-subscribe semantics
- Low-latency streaming
- Flexible data placement (SSD, remote nodes, memory)
- Supports multiple subscribers

---

## Papers Using This

- [[sources/Xu-2026-Vigil]] — Streams flagged timesteps to ParaView via ADIOS2 SST
- [[sources/Xu-2026-DerivedOperators]] — Infrastructure for operator dataflow
- [[sources/Recycler-InTransitML]] — Streams from multiple simulations to ML training
- [[sources/Cernuda-2024-Hades]] — Active storage with in-transit

---

## Related Concepts

- [[In-SituAnalysis]] — Broader category
- [[DerivedQuantities]] — What gets streamed
- [[TriggerGatedInference]] — Conditional streaming (only flagged data)

---

## Advantages Over File-Based

1. **Lower latency:** Direct memory transfer
2. **No I/O bottleneck:** Bypass parallel file system
3. **Ephemeral data:** Stream and discard (no storage cost)
4. **Online coupling:** Real-time feedback possible

---

**Status:** Critical infrastructure pattern — enables real-time HPC workflows
